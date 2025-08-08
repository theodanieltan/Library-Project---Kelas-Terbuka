from time import time
from . import Database
from .Util import random_string
import time
import os

import os
from . import Database  # pastikan path Database sesuai struktur folder Anda

def delete(no_buku):
    try:
        # Baca semua data dari file
        with open(Database.DB_NAME, 'r', encoding='utf-8') as file:
            lines = file.readlines()

        # Validasi apakah no_buku valid
        if no_buku < 1 or no_buku > len(lines):
            print("Nomor buku tidak valid.")
            return

        # Tulis ulang semua data kecuali yang ingin dihapus
        with open("data_temp.txt", 'w', encoding='utf-8') as temp_file:
            for index, line in enumerate(lines):
                if index != no_buku - 1:
                    temp_file.write(line)

        # Hapus file lama jika ada
        if os.path.exists(Database.DB_NAME):
            os.remove(Database.DB_NAME)

        # Ganti nama file sementara jadi data utama
        os.rename("data_temp.txt", Database.DB_NAME)

        print("Data berhasil dihapus.")

    except Exception as e:
        print("Terjadi kesalahan saat menghapus data:", str(e))

def update(no_buku, pk, data_add, tahun, judul, penulis):
    data = Database.TEMPLATE.copy()
    data["pk"] = pk
    data["date_add"] = data_add
    data["penulis"] = penulis + Database.TEMPLATE["penulis"][len(penulis):]
    data["judul"] = judul + Database.TEMPLATE["judul"][len(judul):]
    data["tahun"] = str(tahun)

    data_str = f'{data["pk"]},{data["date_add"]},{data["penulis"]},{data["judul"]},{data["tahun"]}\n'

    try:
        with open(Database.DB_NAME, 'r', encoding='utf-8') as file:
            data_lines = file.readlines()

        if no_buku - 1 < len(data_lines):
            data_lines[no_buku - 1] = data_str

            with open(Database.DB_NAME, 'w', encoding='utf-8') as file:
                file.writelines(data_lines)
        else:
            print("Nomor buku tidak valid")

    except Exception as e:
        print("Error saat update data:", e)

def create(tahun,judul,penulis):
    data = Database.TEMPLATE.copy()

    data["pk"] = random_string(6)
    data["date_add"] = time.strftime("%Y-%m-%d-%H-%M-%S%z",time.gmtime())
    data["penulis"] = penulis + Database.TEMPLATE["penulis"][len(penulis):]
    data["judul"] = judul + Database.TEMPLATE["judul"][len(judul):]
    data["tahun"] = str(tahun)

    data_str = f'{data["pk"]},{data["date_add"]},{data["penulis"]},{data["judul"]},{data["tahun"]}\n'
    
    try:
        with open(Database.DB_NAME,'a',encoding="utf-8") as file:
            file.write(data_str)
    except:
        print("Data sulit ditambahkan boooos, gagal maning")

def create_first_data():
    penulis = input("Penulis: ")
    judul = input("Judul: ")
    while(True):
        try:
            tahun = int(input("Tahun\t: "))
            if len(str(tahun)) == 4:
                break
            else:
                print("tahun harus angka, silahkan masukan tahun lagi (yyyy)")    
        except:
            print("tahun harus angka, silahkan masukan tahun lagi (yyyy)")

    data = Database.TEMPLATE.copy()

    data["pk"] = random_string(6)
    data["date_add"] = time.strftime("%Y-%m-%d-%H-%M-%S%z",time.gmtime())
    data["penulis"] = penulis + Database.TEMPLATE["penulis"][len(penulis):]
    data["judul"] = judul + Database.TEMPLATE["judul"][len(judul):]
    data["tahun"] = str(tahun)

    data_str = f'{data["pk"]},{data["date_add"]},{data["penulis"]},{data["judul"]},{data["tahun"]}\n'
    print(data_str)
    try:
        with open(Database.DB_NAME,'w',encoding="utf-8") as file:
            file.write(data_str)
    except:
        print("Udah lah Gagal booooos")

def read(**kwargs):
    try:
        with open(Database.DB_NAME, 'r') as file:
            content = file.readlines()
            jumlah_buku = len(content)
            if "index" in kwargs:
                index_buku = kwargs["index"]-1
                if index_buku < 0 or index_buku > jumlah_buku:
                    return False
                else:    
                    return content[index_buku]
            else:
                return content
    except:
        print("Membaca database error")
        return False
    