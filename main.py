#!/usr/bin/env python3
"""Write one funny one-line excuse for replying 'k' to a three-paragraph
message, to /output/entry.txt."""

import os

EXCUSE = (
    "My thumb fell asleep halfway through my reply, so it just sent 'k' "
    "and went on strike - it has filed a formal complaint about your "
    "paragraph count."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
