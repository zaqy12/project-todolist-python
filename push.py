import os
import time

todo_list = []


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def loading():
    print("\nMemproses", end="")
    for i in range(3):
        print(".", end="", flush=True)
        time.sleep(0.3)
    print()


def tampilkan_judul():
    print("=" * 40)
    print("          TO-DO LIST APP")
    print("=" * 40)


def tampilkan_menu():
    print("\n[1] Tambah Tugas")
    print("[2] Lihat Tugas")
    print("[3] Tandai Selesai")
    print("[4] Hapus Tugas")
    print("[5] Keluar")


def tambah_tugas():
    tugas = input("\nMasukkan tugas baru : ")

    data = {
        "nama": tugas,
        "selesai": False
    }

    todo_list.append(data)

    loading()
    print(" Tugas berhasil ditambahkan!")


def lihat_tugas():
    print("\n DAFTAR TUGAS")
    print("-" * 40)

    if len(todo_list) == 0:
        print("Belum ada tugas.")
    else:
        for i, tugas in enumerate(todo_list, start=1):

            status = "" if tugas["selesai"] else "❌"

            print(f"{i}. {status} {tugas['nama']}")


def tandai_selesai():
    lihat_tugas()

    if len(todo_list) == 0:
        return

    try:
        nomor = int(input("\nNomor tugas selesai : "))

        if 1 <= nomor <= len(todo_list):
            todo_list[nomor - 1]["selesai"] = True

            loading()
            print(" Tugas ditandai selesai!")

        else:
            print(" Nomor tidak valid.")

    except:
        print(" Input harus angka.")


def hapus_tugas():
    lihat_tugas()

    if len(todo_list) == 0:
        return

    try:
        nomor = int(input("\nNomor tugas yang dihapus : "))

        if 1 <= nomor <= len(todo_list):

            tugas = todo_list.pop(nomor - 1)

            loading()
            print(f" Tugas '{tugas['nama']}' berhasil dihapus!")

        else:
            print(" Nomor tidak valid.")

    except:
        print(" Input harus angka.")



while True:

    clear()
    tampilkan_judul()
    tampilkan_menu()

    pilihan = input("\nPilih menu : ")

    if pilihan == "1":
        tambah_tugas()

    elif pilihan == "2":
        lihat_tugas()

    elif pilihan == "3":
        tandai_selesai()

    elif pilihan == "4":
        hapus_tugas()

    elif pilihan == "5":
        print("\n Terima kasih sudah menggunakan To-Do List!")
        break

    else:
        print("Menu tidak tersedia.")

    input("\nTekan ENTER untuk lanjut...")