cache = {}

while True:
    print("1.Set 2.Get 0.Exit")
    c = input("> ")

    if c == "1":
        key = input("Key: ")
        value = input("Value: ")
        cache[key] = value

    elif c == "2":
        key = input("Key: ")
        print(cache.get(key, "Not found"))

    else:
        break
