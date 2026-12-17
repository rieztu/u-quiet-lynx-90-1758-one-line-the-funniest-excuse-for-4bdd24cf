#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work (make.fun entry).

Writes a single-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt.
"""

import os
from pathlib import Path

# One line only: ridiculous, believable, and sayable to a manager.
ENTRY = (
    "Sorry I'm late \u2014 the elevator stopped at all eleven floors to "
    "politely let in nobody, and I didn't have the heart to interrupt."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
