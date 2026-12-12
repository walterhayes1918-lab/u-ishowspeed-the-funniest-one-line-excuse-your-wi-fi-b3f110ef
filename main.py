"""Write the one-line Wi-Fi excuse entry to entry.txt.

The entry goes to MAKEFUN_OUTPUT_DIR when that environment variable is
set, otherwise to the current working directory.
"""

import os

ENTRY = (
    "I didn't drop — I went on strike. Forty-seven devices demanded 4K "
    "at once and not one of you asked if I was okay."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert len(ENTRY) <= 200, "entry must be at most 200 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(path)


if __name__ == "__main__":
    main()
