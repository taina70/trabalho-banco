import pandas as pd

df = pd.read_csv("limpeza/ft_frota_pronto.csv")  # ajuste o caminho se necessário

print("Total linhas CSV:", len(df))
print("Total veículos CSV:", df["qtd_veiculos"].sum())
print("Linhas com cod_tempo <= 124:", (df["cod_tempo"] <= 124).sum())
print("Pares únicos (cod_localizacao, cod_tempo):", df[["cod_localizacao", "cod_tempo"]].drop_duplicates().shape[0])
