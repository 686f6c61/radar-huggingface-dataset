# FaustianDeal/Amuse-Glummer-30B-v1-EXL2.5

## Resumen

Amuse-Glummer-30B-v1-EXL2.5 es un repositorio de cuantizaciones comunitarias en formato EXL2.5 del modelo TheDrummer/Amuse-Glummer-30B-v1, un fine-tune basado en Meta Muse Glimmer 1.5 30B. Lo publica el usuario FaustianDeal y no añade ningún entrenamiento adicional: se limita a convertir el checkpoint BF16 original a pesos EXL2.5 uniformes con cuantización Hadamard/AWQ y cabezas cuantizadas de forma dinámica en HB16.

El objetivo es ofrecer variantes de baja precisión (de 2 a 8 bits por peso) que reduzcan el espacio en disco y la VRAM necesaria para servir un modelo de 30.000 millones de parámetros, manteniendo la plantilla de chat original. El repositorio ocupa 121,1 GB en total y cada variante se publica como una rama independiente con sus propios shards, por lo que hay que seleccionar la revisión concreta al descargar; la rama principal solo contiene el índice y los metadatos.

Su relevancia es acotada: se trata de una conversión independiente, no oficial, creada el 22 de diciembre de 2026, con 2 descargas y 0 likes en el momento de la consulta. Solo es utilizable con el fork de ExLlamaV2 de Ready-Art, que soporta el formato EXL2.5 y la arquitectura Muse Glimmer; no son pesos GGUF ni EXL3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Muse Glimmer (arquitectura del modelo base Meta Muse Glimmer 1.5 30B); detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo base); desglose exacto no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL2.5 uniforme con Hadamard/AWQ y cuantizacion dinamica de cabezas HB16; variantes de 2, 3, 4, 5, 6 y 8 bits por peso (etiquetas 2U a 8U) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en este repositorio; la base Muse Glimmer es Apache 2.0 (licencia incluida) y el fine-tune tiene su propia guia de uso comercial (contactar con TheDrummer) |
| Formato de pesos | EXL2.5 (shards en ramas independientes; requiere el fork de ExLlamaV2 de Ready-Art) |

Tamano por variante (ficheros de pesos en GiB y numero de shards):

| Revision | Peso (GiB) | Shards |
|---|---:|---:|
| 2U-HAD-AWQ-HB16 | 10,98 | 2 |
| 3U-HAD-AWQ-HB16 | 13,91 | 2 |
| 4U-HAD-AWQ-HB16 | 16,84 | 3 |
| 5U-HAD-AWQ-HB16 | 19,77 | 3 |
| 6U-HAD-AWQ-HB16 | 22,70 | 3 |
| 8U-HAD-AWQ-HB16 | 28,56 | 4 |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base ni del fine-tune: no hay datos sobre tipo de transformer, atencion, capas, atencion lineal, decodificacion especulativa ni longitud de contexto. Lo unico confirmado es que Amuse-Glummer-30B-v1 deriva de Meta Muse Glimmer 1.5 30B y que fue ajustado por TheDrummer; no se especifican tokens de entrenamiento, composicion del dataset ni si se emplearon RLHF o DPO.

En cuanto a la conversion, los pesos se generaron directamente desde el checkpoint BF16 (revision `e59d57a4fea9e6d79782451930db916179b2b455`) con el fork de ExLlamaV2 de Ready-Art (commit `2a88a9d8364570a171640b96f4304594f554c9d8`), incluyendo correcciones locales de compatibilidad con Windows y Blackwell. Se aplican pesos EXL2.5 uniformes, tecnicas Hadamard/AWQ y cuantizacion dinamica de cabezas en HB16. La conversion de la variante de 6 bits reutilizo las mediciones publicadas por ReadyArt para Glimmer; el resto de tasas usaron mediciones nuevas. No se realizo ningun fine-tuning adicional.

## Capacidades

- Generacion de texto en el formato del chat template original del fine-tune; no hay documentacion sobre tareas concretas (razonamiento, codigo, matematicas o vision) en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades de vision: no verificadas; el autor indica explicitamente que las pruebas no establecen compatibilidad con vision.
- Rendimiento en contexto largo: no verificado; las pruebas realizadas no lo demuestran.

## Casos de uso

- Despliegue local de un modelo de 30B con GPU de consumo de gama alta: la variante 2U-HAD-AWQ-HB16 ocupa 10,98 GiB de pesos, lo que permite cargar un modelo de 30B en tarjetas tipo RTX 4090 de 24 GB dejando margen para caché KV, siempre que se use un runtime con el fork de ExLlamaV2 de Ready-Art.
- Servidores de inferencia con VRAM limitada: las variantes 4U (16,84 GiB) y 5U (19,77 GiB) ofrecen un compromiso intermedio de calidad y memoria para despliegues en una sola A100 40 GB o H100.
- Evaluacion comparativa de cuantizaciones: el repositorio publica seis variantes del mismo checkpoint, lo que permite al investigador medir la degradacion de calidad de 2 a 8 bits sobre una misma base y decidir el punto de equilibrio para su aplicacion.
- Experimentacion con el formato EXL2.5: util para desarrolladores que prueban el fork de Ready-Art y la arquitectura Muse Glimmer en entornos Windows/Blackwell, dado que el autor aplico correcciones especificas para esa combinacion.
- Generacion de texto conversacional con el chat template original: las comprobaciones de humo locales (smoke tests) en RTX PRO 6000 Blackwell confirmaron que las seis variantes generan texto correctamente.
- Integracion en pipelines internos de investigacion con requisitos de almacenamiento estrictos: al estar dividido en ramas por bits y shards de 2 a 4 ficheros, se puede descargar solo la variante necesaria sin traer los 121,1 GB completos del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las verificaciones realizadas (pruebas de generacion locales en RTX PRO 6000 Blackwell, comprobacion de etiquetas de bits uniformes en 364 tensores por variante y verificacion SHA-256 de los shards) no establecen calidad relativa, compatibilidad con vision, rendimiento en contexto largo ni equivalencia con benchmarks.

## Requisitos de hardware

- VRAM para pesos (sin contar caché KV ni overhead del runtime): 10,98 GiB (2U), 13,91 GiB (3U), 16,84 GiB (4U), 19,77 GiB (5U), 22,70 GiB (6U) y 28,56 GiB (8U).
- GPU recomendadas: RTX PRO 6000 Blackwell es la tarjeta usada por el autor para las pruebas; A100 40 GB y H100 son adecuadas para las variantes de 4 a 8 bits; RTX 4090 24 GB puede alojar con holgura hasta la variante 5U y, ajustando caché KV, la 6U.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB o RTX 3090 24 GB con las variantes 2U a 5U (y 6U con contexto reducido), siempre que el runtime soporte EXL2.5.
- Opciones de despliegue: exclusivamente runtimes que implementen el fork de ExLlamaV2 de Ready-Art y la arquitectura Muse Glimmer. No es compatible con llama.cpp, Ollama ni formatos GGUF o EXL3.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amuse-Glummer-30B-v1-EXL2.5 (este) | 30B | no disponible | EXL2.5 (2U a 8U) | no disponible en el repo; base Apache 2.0 y guia comercial del fine-tune | Hugging Face, 6 ramas, 2 descargas |
| TheDrummer/Amuse-Glummer-30B-v1 | 30B | no disponible | BF16 (checkpoint original) | guia propia de uso comercial de TheDrummer | Hugging Face |
| Meta Muse Glimmer 1.5 30B | 30B | no disponible | original Meta | Apache 2.0 | Hugging Face (`meta-models/Muse-Glimmer-1.5-30B`) |

La comparativa se limita a la cadena de derivacion del propio repositorio: no hay datos de rendimiento ni de terceros comparables en la informacion disponible.

## Limitaciones y advertencias

- Las variantes de baja precision (especialmente 2U y 3U) son experimentales segun el propio autor; no hay evaluacion de calidad relativa frente al BF16.
- Las pruebas de humo no certifican compatibilidad con vision, rendimiento en contexto largo ni equivalencia con benchmarks.
- Licencia ambigua: el repositorio no declara licencia propia; la base Muse Glimmer es Apache 2.0, pero el fine-tune tiene una guia separada de uso comercial que exige contactar con TheDrummer. No asumir uso comercial libre.
- Requiere un runtime muy especifico (fork de ExLlamaV2 de Ready-Art con soporte para EXL2.5 y Muse Glimmer); no funciona con herramientas estandar como llama.cpp, Ollama o TGI.
- La rama principal solo contiene indice y metadatos: descargar sin seleccionar la revision concreta no proporciona pesos utilizables.
- Riesgo de alucinacion, sesgos e idiomas soportados: no documentados en la informacion disponible.
- Conversion independiente no oficial, con solo 2 descargas y 0 likes; soporte y mantenimiento no garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FaustianDeal/Amuse-Glummer-30B-v1-EXL2.5
- Modelo base (fine-tune): https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Fork de ExLlamaV2 usado: https://github.com/Ready-Art/exllamav2-Fork (commit `2a88a9d8364570a171640b96f4304594f554c9d8`)
- Ranas de variantes: https://huggingface.co/FaustianDeal/Amuse-Glummer-30B-v1-EXL2.5/tree/2U-HAD-AWQ-HB16 , .../3U-HAD-AWQ-HB16 , .../4U-HAD-AWQ-HB16 , .../5U-HAD-AWQ-HB16 , .../6U-HAD-AWQ-HB16 , .../8U-HAD-AWQ-HB16
