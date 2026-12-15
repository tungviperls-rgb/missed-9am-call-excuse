#!/usr/bin/env python3
"""Entry for the make.fun bounty "Missed the 9 AM Call? Best One-Line Excuse Wins".

Writes the one-line excuse to entry.txt inside $MAKEFUN_OUTPUT_DIR
(falling back to ./output) and prints it to stdout.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I missed the 9 AM call: my dentist's 8:30 numbing shot "
    "left me unable to say 'quarterly' until 9:12."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(EXCUSE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    print(EXCUSE)


if __name__ == "__main__":
    main()
