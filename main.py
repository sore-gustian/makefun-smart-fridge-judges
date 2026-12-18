"""Surgical Lighting, Unexplained Spoon.

The fridge stops pretending this is about food storage. By the
fourth 2 AM visit it is stage lighting for a barefoot mystery.
"""

import os

LINE = (
    "Fourth visit at 2 AM: I'm no longer preserving groceries, "
    "just providing surgical lighting for someone barefoot "
    "holding an unexplained spoon."
)


def main() -> None:
    # One sentence, inside the 180-character gate, no trailing newline.
    assert 1 <= len(LINE) <= 180 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
