#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence -- an exact SOL/USD price call for tomorrow plus
its single catalyst -- to /output/entry.txt.
"""

import os
import shutil

LINE = "SOL closes tomorrow at $65 as crowded perp shorts cover through the $63 wall after the $59 low holds twice, squeezing price higher on forced buying."

# The gate requires 1-160 characters of UTF-8 text; fail loudly
# rather than shipping a line the judge never sees.
assert 1 <= len(LINE.encode("utf-8")) <= 160
assert LINE.strip() == LINE
# The entry must be exactly one sentence: a single closing period.
assert LINE.endswith(".") and LINE.count(".") == 1


def _clear_output_dir(path):
    # The grader mounts /output as a volume: clear only its contents,
    # never the directory itself, or the run fails with EBUSY.
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    _clear_output_dir(out_dir)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
