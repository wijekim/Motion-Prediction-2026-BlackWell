import argparse
import os


def make_symlinks(list_path, base_dir, out_dir):
    os.makedirs(out_dir, exist_ok=True)

    created = 0
    missing = 0
    skipped = 0

    with open(list_path, "r") as f:
        for line in f:
            rel_path = line.strip()

            if not rel_path:
                continue

            # txt에 pkl/xxx.pkl 형태로 들어있는 경우
            src = os.path.abspath(os.path.join(base_dir, rel_path))

            if not os.path.exists(src):
                print(f"[MISSING] {src}")
                missing += 1
                continue

            dst = os.path.join(out_dir, os.path.basename(src))

            if os.path.lexists(dst):
                skipped += 1
                continue

            os.symlink(src, dst)
            created += 1

    print(f"{out_dir}")
    print(f"  created: {created}")
    print(f"  missing: {missing}")
    print(f"  skipped: {skipped}")


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--base_dir",
        type=str,
        required=True,
        help="txt에 적힌 상대경로의 기준 디렉토리"
    )

    parser.add_argument(
        "--train_txt",
        type=str,
        required=True
    )

    parser.add_argument(
        "--val_txt",
        type=str,
        required=True
    )

    parser.add_argument(
        "--output_dir",
        type=str,
        required=True
    )

    args = parser.parse_args()

    train_out = os.path.join(args.output_dir, "train")
    val_out = os.path.join(args.output_dir, "val")

    make_symlinks(
        args.train_txt,
        args.base_dir,
        train_out
    )

    make_symlinks(
        args.val_txt,
        args.base_dir,
        val_out
    )


if __name__ == "__main__":
    main()
