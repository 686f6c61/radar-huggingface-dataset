# marcel/hal-static-embedding-harrier-v1

## Resumen

`hal-static-embedding-harrier-v1` es un modelo de embeddings estaticos de texto desarrollado por el usuario marcel, publicado en Hugging Face bajo licencia Apache 2.0. Implementa la arquitectura HAL (Hashed Additive Lookup, version 2), un enfoque sin tokenizador ni vocabulario que opera directamente sobre bytes UTF-8 y produce vectores de 448 dimensiones mediante tablas hash de n-gramas de palabras y caracteres. Se inicializa a partir de una destilacion PCA-448 del modelo `microsoft/harrier-oss-v1-27b` de Microsoft y se entrena con pares de recuperacion contrastiva.

El modelo resuelve el problema de la recuperacion densa de alto rendimiento en CPU: al no requerir red neuronal en tiempo de inferencia, alcanza 660.000 frases por segundo en Rust compilado, entre 3,3 y 4,1 veces mas rapido que alternativas como `minishlab/blink-8M` o los `StaticEmbedding` de Sentence Transformers. Con 446 MB de pesos en `safetensors` cuantizados a int8, obtiene 0,5332 de NDCG@10 medio en NanoBEIR (13 conjuntos) y 0,7241 en la media de 7 tareas MTEB, superando a `blink-8M` y a `static-retrieval-mrl-en-v1`.

Es relevante ahora porque demuestra que los embeddings estaticos por hash pueden acercarse al 95% del rendimiento de `all-MiniLM-L6-v2` con un coste de inferencia de milisegundos y dependencias practicamente nulas, lo que habilita busqueda semantica y filtrado de candidatos en entornos con CPU exclusivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HAL (Hashed Additive Lookup) v2: lookup estatico sobre tablas hash de n-gramas, sin tokenizador ni capas neuronales en inferencia |
| Parametros totales | 442.368.448 (metadatos del Hub; tabla de buckets int8 mas escalas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo estatico sin ventana de contexto; depende del numero de n-gramas extraidos del texto) |
| Tipos de cuantizacion | int8 por fila en la tabla de lookup, con `row_scales` en fp16; `idf_scale` y `mean_offset` en fp32; tag de 8-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El pipeline de inferencia parte del texto UTF-8 en bruto: se normalizan las palabras (minusculas ASCII, UTF-8 no ASCII preservado, eliminacion de etiquetas HTML) y se extraen cinco flujos de n-gramas que se hashifican con FNV-1a de 64 bits y SplitMix64 en tablas de buckets potencia de dos. En concreto: unigramas de palabra (262.144 buckets), bigramas (262.144), trigramas (131.072), 4-gramas (65.536, enmascarados a 0,0) y 3-5-gramas de bytes/caracteres delimitados por palabra (262.144), para un total de 983.040 buckets. Cada bucket activo se pondera con TF sublineal (`1 + ln(tf)`) multiplicado por un `idf_scale` aprendido, se L2-normaliza el vector disperso y se acumulan las filas int8 correspondientes escaladas por `row_scales`. Finalmente se suma un `mean_offset` y se L2-normaliza el embedding de 448 dimensiones.

El entrenamiento combina varias fases: inicializacion por destilacion PCA-448 del modelo centrado `microsoft/harrier-oss-v1-27b`, seguida de entrenamiento contrastivo de recuperacion de gran lote y baja temperatura sobre 41,7 millones de pares zero-BEIR con IDF aprendible, destilacion KL con hard negatives de un cross-encoder y souping de pesos en tres vias (la variante publicada como "Best Ret" prioriza recuperacion; existe una variante equilibrada 30/25/45 con mejor media MTEB). No se menciona RLHF ni DPO, al no tratarse de un modelo generativo.

## Capacidades

- Generacion de embeddings estaticos de 448 dimensiones para similitud de frases y recuperacion de pasajes.
- Extraccion de caracteristicas (`feature-extraction`) y `sentence-similarity`.
- Recuperacion densa de documentos (retrieval) sin tokenizador, sin fichero de vocabulario y sin tokens `[UNK]`, procesando bytes UTF-8 en bruto.
- Encoder alternativo en Python puro de biblioteca estandar (`hal_stdlib.py`) que hace `mmap` directo de `model.safetensors`, sin numpy, torch ni safetensors.
- Motor en Rust compilado (`hal_rust.py`) con solo `std`, sin crates externas, para inferencia a maxima velocidad en CPU.
- No incluye tool calling, razonamiento multi-paso, generacion de texto, vision ni audio: es exclusivamente un codificador de frases de un solo paso.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en produccion sobre CPU: indexar y consultar corpus de documentacion o soporte con el encoder en Rust, que procesa mas de 660.000 frases por segundo y evita GPU por completo.
- Recuperacion previa al re-ranking (primer nivel de un pipeline RAG): usar HAL para recuperar los candidatos mas relevantes con coste minimo y delegar en un cross-encoder o reranker mas caro solo sobre el top-k.
- Deduplicacion de documentos a gran escala: calcular embeddings de millones de registros y agrupar por similitud coseno con un tiempo de proceso de 1,5 ms por cada 1.000 frases.
- Filtrado en entornos con restricciones de dependencias: integrar `hal_stdlib.py` en un sistema con Python estandar aislado (sin pip, sin numpy) donde no se puede instalar una pila de ML.
- Agrupacion y clasificacion no supervisada de tickets o mensajes: usar los vectores como entrada a un modelo de clustering o un clasificador lineal entrenado aparte, con el beneficio de que la extraccion de caracteristicas es practicamente gratuita.
- Recuperacion en dispositivos de borde o sin red: el formato de 446 MB en int8 y la ausencia de runtime neuronal permiten ejecutarlo en portatiles, Raspberry Pi o contenedores minimos.
- Deteccion de plagio o similitud de parrafos en documentacion tecnica: la tarea SciFact con 0,6758 y STS15 con 0,8368 indican buen comportamiento en corpus cientificos y pares de similitud.

## Benchmarks y rendimiento

Resultados publicados por el autor (mismo hardware, CPU):

| Modelo | Tamano | CPU 1k (sent/s) | NanoBEIR (13) | Media MTEB (7 tareas) | STS-B | SICK-R | STS12 | STS15 | Bank77 | SciFact | TwSemAP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `hal-static-embedding-harrier-v1` (Best Ret) | 446 MB | 1,52 ms (660k/s) | 0,5332 | 0,7241 | 0,7738 | 0,6617 | 0,6023 | 0,8368 | 0,9187 | 0,6758 | 0,5995 |
| `HAL-448 v2` (soup equilibrado 30/25/45) | 446 MB | 1,48 ms (677k/s) | 0,5265 | 0,7313 | 0,7847 | 0,6742 | 0,6134 | 0,8431 | 0,9191 | 0,6711 | 0,6138 |
| `minishlab/blink-8M` (256-d) | 31 MB | 5,06 ms (198k/s) | 0,5180 | 0,7157 | 0,7641 | 0,6378 | 0,6276 | 0,8190 | 0,9135 | 0,6559 | 0,5919 |
| `static-retrieval-mrl-en-v1` (1024-d) | 125 MB | 6,16 ms (162k/s) | 0,5035 | 0,6883 | 0,7402 | 0,6474 | 0,6043 | 0,8007 | 0,8969 | 0,5935 | 0,5350 |
| `static-similarity-mrl-multilingual-v1` | 434 MB | 5,74 ms (174k/s) | 0,4350 | 0,7209 | 0,7994 | 0,6832 | 0,7157 | 0,8253 | 0,9086 | 0,4958 | 0,6184 |

Desglose por tarea de NanoBEIR (NDCG@10):

| Tarea | `hal-static-embedding-harrier-v1` | `minishlab/blink-8M` | `static-retrieval-mrl-en-v1` |
|---|---:|---:|---:|
| NanoFiQA2018 | 0,5148 | 0,3406 | 0,3651 |
| NanoNQ | 0,5671 | 0,4725 | 0,4534 |
| NanoDBPedia | 0,5730 | 0,5293 | 0,5681 |
| NanoMSMARCO | 0,4981 | 0,4556 | 0,4041 |
| NanoHotpotQA | 0,7528 | 0,7146 | 0,6547 |
| NanoNFCorpus | 0,3525 | 0,3162 | 0,3242 |
| NanoSCIDOCS | 0,3578 | 0,3477 | 0,2643 |
| NanoQuoraRetrieval | 0,9160 | 0,9162 | 0,8951 |
| NanoSciFact | 0,6499 | 0,6605 | 0,6111 |
| NanoFEVER | 0,7006 | 0,7332 | 0,6922 |
| NanoTouche2020 | 0,4866 | 0,5244 | 0,5703 |
| NanoClimateFEVER | 0,2454 | 0,3080 | 0,3309 |
| NanoArguAna | 0,3173 | 0,4154 | 0,4122 |
| Media 13 tareas | 0,5332 | 0,5180 | 0,5035 |

Segun el autor, el modelo alcanza el 94,8% del rendimiento de `all-MiniLM-L6-v2`.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es CPU pura sobre tablas en memoria.
- Memoria RAM: alrededor de 446 MB para los pesos en int8 mas la estructura de buckets; el uso real depende del formato de carga (Rust nativo o `mmap` en Python).
- GPU recomendadas: no aplica; puede ejecutarse en CPU de cualquier portatil moderno. Las cifras publicadas corresponden a CPU (no se especifica el modelo exacto).
- Cabe en GPU de consumo: si, pero no se aprovecha; el despliegue natural es CPU.
- Opciones de despliegue: `hal_rust.py` (motor Rust compilado, solo `std`), `hal_stdlib.py` (Python estandar con `mmap`), y cargadores genericos basados en `safetensors`.
- Latencia y throughput estimados: 1,52 ms por 1.000 frases (660.000 frases/s) en Rust compilado; la via Python estandar es mas lenta pero sin dependencias. Diferencia maxima absoluta entre Rust y Python: 4,47e-08.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Dimension | Contexto | NanoBEIR | MTEB 7 tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `hal-static-embedding-harrier-v1` | 442M / 446 MB | 448 | No aplica (estatico) | 0,5332 | 0,7241 | Apache 2.0 | Hugging Face |
| `minishlab/blink-8M` | 8M / 31 MB | 256 | No aplica (estatico) | 0,5180 | 0,7157 | No disponible en la informacion | Hugging Face |
| `static-retrieval-mrl-en-v1` | No disponible / 125 MB | 1024 | No aplica (estatico) | 0,5035 | 0,6883 | No disponible en la informacion | Hugging Face |
| `static-similarity-mrl-multilingual-v1` | No disponible / 434 MB | No disponible | No aplica (estatico) | 0,4350 | 0,7209 | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Solo ingles: el tag de idioma es `en` y no se han publicado evaluaciones multilingues.
- Riesgo de colisiones hash: al mapear n-gramas en 983.040 buckets con FNV-1a, palabras distintas pueden compartir bucket; el impacto exacto no esta cuantificado en la informacion disponible.
- El modelo es estatico y no captura contexto sintactico ni orden de palabra mas alla de 4-gramas (los 4-gramas estan enmascarados a 0,0), por lo que tareas de razonamiento semantico fino o negacion pueden degradarse.
- No genera texto ni soporta tool calling; debe combinarse con otro modelo generativo si se integra en un pipeline RAG.
- El souping y los entrenamientos contrastivos se realizaron sobre pares zero-BEIR; el rendimiento en dominios muy alejados de esos datasets (por ejemplo ClimateFEVER con 0,2454 o ArguAna con 0,3173) es bajo.
- Restricciones de licencia: Apache 2.0 permite uso comercial siempre que se mantengan los avisos; el modelo base `microsoft/harrier-oss-v1-27b` tiene su propia licencia que conviene revisar antes de redistribuir derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica que no hay validacion comunitaria independiente de las cifras declaradas.
- La model card puede contener etiquetas think; el modelo no es generativo y no debe usarse como chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcel/hal-static-embedding-harrier-v1
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-27b
- `minishlab/blink-8M` (comparativa): https://huggingface.co/minishlab/blink-8M
- `sentence-transformers/static-retrieval-mrl-en-v1` (comparativa): https://huggingface.co/sentence-transformers/static-retrieval-mrl-en-v1
- Archivos del repo: `model.safetensors`, `config.json`, `hal_stdlib.py`, `hal_rust.py`
