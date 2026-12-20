"""One-line alarm clock review (at most 140 characters).

Construction: it opens as a genuine five-star review, then convicts the
clock with two concrete details -- the snooze button as a trap with its
exact nine-minute bargain, and the scream recast as a debt collector.
The final turn flips the power dynamic: the owner ends up apologizing
to the appliance.
"""

import os

ENTRY = (
    "Five stars: its snooze button is a trap — nine extra minutes, "
    "then it screams like I owe it money and I apologize."
)

LIMIT = 140  # contest cap; asserted before writing so edits stay safe


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "./entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    path = output_path()
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
