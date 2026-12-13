import os

LINE = (
    "I watched you eat Jake's name-labeled cheesecake at 3 a.m., "
    "whispering 'the label looked lonely'; at breakfast Jake gets "
    "blamed\u2014for trusting ink over you."
)


def main() -> None:
    # Gate: one line, at most 160 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 160
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
