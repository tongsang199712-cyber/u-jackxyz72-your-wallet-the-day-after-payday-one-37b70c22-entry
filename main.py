"""Your Wallet the Day After Payday: One Honest Line.

The wallet speaks for itself, first person, the morning after. The
collapse is itemised the way a wallet would feel it: yesterday it
held a full salary, today its contents are a $47 Steam sale
receipt, a kebab wrapper, and a promise to repay a cousin on
Friday. One exact amount and one exact promise beat a generic
broke joke, because that is precisely the Monday everyone knows.
"""

import os

LINE = (
    "I held a full salary yesterday; today I'm a $47 Steam receipt, "
    "a kebab wrapper, and a promise to repay my cousin Friday."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "gate: entry must be 1-200 characters"
    assert "\n" not in LINE, "brief: one line"
    assert LINE == " ".join(LINE.split()), "tidy: no stray or doubled spaces"
    assert LINE.endswith("."), "brief: one complete sentence, full stop included"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{LINE}  ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
