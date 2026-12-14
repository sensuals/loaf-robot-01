"""Loaf Achieved: A Flour-Dusted Robot's First Sourdough.

Writes the entry picture to /output/entry.png: a tiny kitchen robot
in a flour-dusted apron hoists a wooden board overhead, and the
lopsided sourdough on it sags over the edge like it is about to
slide off. One glowing eye squints with pride, the other stays wide
and hopeful, and a white flour handprint sits on its cheek beside
the toppled flour sack at its feet.

The picture ships beside this file as loaf.png (1024x1024, under
the 1 MiB gate) so every run writes exactly the same bytes. The
harness provides /output and no network.
"""

from pathlib import Path

# One mechanism, read at a glance: the proud squint, the handprint,
# and the loaf escaping off the board are the whole joke. No text,
# no extra props, one focal point in a warm, uncluttered kitchen.
ASSET = Path(__file__).with_name("loaf.png")
OUTPUT = Path("/output/entry.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def check_gate(picture: bytes) -> bytes:
    """Mirror the sealed gate: whole PNG, 1024x1024, at most 1 MiB."""
    if not picture.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("loaf.png is not a PNG")
    if len(picture) > MAX_BYTES:
        raise ValueError("loaf.png is over the 1 MiB gate")
    # The IHDR chunk follows the 8-byte signature: its type sits at
    # bytes 12-16, then width and height big-endian at bytes 16-24.
    # A truncated or mislabelled file fails here, not at the scorer.
    if picture[12:16] != b"IHDR":
        raise ValueError("loaf.png has no IHDR chunk")
    width = int.from_bytes(picture[16:20], "big")
    height = int.from_bytes(picture[20:24], "big")
    if (width, height) != (MAX_SIDE, MAX_SIDE):
        raise ValueError(f"loaf.png is {width}x{height}, gate is 1024x1024")
    return picture


def main() -> None:
    picture = check_gate(ASSET.read_bytes())
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(picture)


if __name__ == "__main__":
    main()
