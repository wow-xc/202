import os, json

root = "gallery"
images = []

for dirpath, dirnames, filenames in os.walk(root):
    rel_dir = os.path.relpath(dirpath, root)
    if rel_dir == ".":
        continue  # 루트 gallery 폴더는 카테고리 아님
    tag = rel_dir  # 폴더명 = 카테고리명
    for fname in sorted(filenames):
        if fname.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.webp')):
            name, _ = os.path.splitext(fname)
            images.append({
                "src": f"{root}/{tag}/{fname}",
                "title": name,
                "tag": tag,
                "date": ""
            })

with open("list.json", "w", encoding="utf-8") as f:
    json.dump(images, f, ensure_ascii=False, indent=2)

print(f"{len(images)}개의 사진이 list.json에 저장됨")
