# altomar-br/ambore-1

## Resumen

Amborê-1 es un modelo de recuperación esparsa estática para portugués brasileño desarrollado por altomar-br. No es un modelo generativo: produce representaciones dispersas de 32.768 dimensiones (una por token del vocabulario) que se puntúan mediante producto escalar esparso, pensadas para sustituir directamente a BM25 en índices invertidos. Su matriz de pesos es CSR de 32.768 × 32.768 con 136.062 parámetros no nulos (esparsidad del 99,987 %), sin capas de atención, sin IDF ni estadísticas de corpus como `avgdl`, y con un tokenizador propio de 32.768 tokens (Sururu-32k).

El modelo sigue la formulación de los modelos estáticos tipo Model2Vec/shimmer de MinishLab y está pensado para ejecutarse íntegramente en CPU en microsegundos, ocupando 1,35 MB en disco. En la suite oficial MTEB-BR v1 (8 tareas search-only) obtiene 0,5397 nDCG@10 en Retrieval y 0,4024 MAP en Reranking, superando al baseline oficial `mteb/baseline-bm25s` y a `minishlab/shimmer-multilingual`, que tiene 22 veces más parámetros. Su relevancia actual radica en que ofrece calidad de recuperación de un modelo neuronal con el coste operativo de un índice léxico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recuperación esparsa estática (`static-sparse-v1`), matriz CSR canónica, cero capas de atención |
| Parametros totales | 136.062 parámetros no nulos (metadatos del Hub: 304.893 pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible; pesos publicados en float32 |
| Idiomas soportados | portugués (pt, variante brasileña) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1.350.960 bytes) |

## Arquitectura y entrenamiento

La arquitectura es una recuperación esparsa estática: una única matriz CSR de 32.768 × 32.768 (dimensión igual al vocabulario del tokenizador Sururu-32k) con una media de 4,15 entradas no nulas por token y esparsidad del 99,987 %. No hay capas de atención ni transformadores apilados; el modelo aplica dos rutas diferenciadas: `document` (expansión semántica estática con `min_similarity = 0,48`, `n_neighbours = 8`, `min_diag_expand = 0,25`, compresión 0,7, normalización de longitud 0,45 y saturación `k1 = 0,2`) y `query` (sin expansión, `sqrt(tf) * diag(t)^{1,0}`). La puntuación se realiza por producto escalar esparso. No se emplean IDF ni `avgdl`.

El tokenizador es Sururu-32k (`altomar-br/sururu-ptbr-32k`), con 32.768 tokens, 0 tokens UNK, 64 tokens especiales, dígitos 1–3 y normalización `Sequence([NFC, Lowercase])` embebida en `tokenizer.json`. La model card indica filtrado anti-contaminación contra el MTEB-BR, pero no detalla el volumen de tokens de entrenamiento, la composición del corpus ni si hubo etapas de ajuste supervisado o preferencias. El runtime de referencia es Atlântico, escrito en Rust, sin dependencias de Python, GPU ni stemmer externo.

## Capacidades

- Extracción de características para recuperación de información: genera representaciones dispersas compatibles con índice invertido.
- Búsqueda léxica-semántica en portugués brasileño con expansión estática de términos en la ruta de documento.
- Reranking de candidatos recuperados mediante producto escalar esparso.
- Ejecución en CPU sin GPU, sin Python y sin stemmer externo (runtime Atlântico en Rust).
- Interoperabilidad de layout CSR con `model2vec.sparse.SparseStaticModel`.
- Integración como pierna esparsa en arquitecturas de búsqueda híbrida.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Sustituto directo de BM25 en índices invertidos: el modelo produce vectores dispersos sobre el espacio canónico de 32.768 tokens, por lo que se puede reemplazar la puntuación léxica por producto escalar esparso sin cambiar la infraestructura de índice.
- Búsqueda local en edge y dispositivos con recursos limitados: con 1,35 MB en disco y 17,6–19,8 MiB de RSS, cabe en entornos sin GPU y sin Python, lo que permite búsqueda embebida en aplicaciones de escritorio o móviles.
- Recuperación en dominio jurídico brasileño: en `JurisTCU` obtiene 0,5231 nDCG@10 con 0,6633 Recall@100, adecuado para búsqueda de jurisprudencia con requisitos de baja latencia.
- Atención al cliente y FAQ sobre documentación financiera: en `FaqBacenRetrieval` alcanza 0,4827 nDCG@10 y 0,8552 Recall@100, útil para recuperar respuestas en bases de preguntas frecuentes del Banco Central.
- Búsqueda en corpus médicos en portugués: en `MedPTRetrieval` obtiene 0,5259 nDCG@10, el mejor resultado de la comparativa frente a BM25 y shimmer-multilingual, para recuperación de literatura clínica.
- Reranking de resultados en pipelines de búsqueda: con 0,4024 MAP en las dos tareas de Reranking de MTEB-BR v1, puede reordenar candidatos recuperados por un primer estadio léxico.
- Pierna esparsa de búsqueda híbrida: combinado con un recuperador denso, aporta coincidencia léxica exacta con expansión semántica estática y coste de CPU despreciable.
- Procesamiento de alto volumen: con 1.166.640 docs/s en Apple M3 (b64, 20 tokens, 4 hilos) y 329.897 docs/s en AMD EPYC 7763 (b64, 20 tokens, 2 hilos), es viable para indexación masiva por lotes.

## Benchmarks y rendimiento

Resultados en MTEB-BR v1 oficial (PR #5936, suite search-only 8/8):

| Modelo | Parámetros | Retrieval (6 tareas, nDCG@10) | Reranking (2 tareas, MAP) | Media 8/8 |
|---|---:|---:|---:|---:|
| Amborê-1 (sin IDF) | 136k | 0,5397 | 0,4024 | 0,5054 |
| `mteb/baseline-bm25s` (IDF global) | — | 0,5383 | 0,3498 | 0,4912 |
| `minishlab/shimmer-multilingual` | 3,02M (22×) | 0,5378 | 0,4028 | 0,5041 |
| `minishlab/shimmer` | 76k | 0,4249 | 0,3463 | 0,4053 |

Detalle por tarea:

| Tarea | Tipo | `bm25s` | `BM25-PT` | `shimmer-multi` | Amborê-1 | Recall@100 |
|---|---|---:|---:|---:|---:|---:|
| `JurisTCU` | Retrieval | 0,5251 | 0,5564 | 0,5717 | 0,5231 | 0,6633 |
| `FaqBacenRetrieval` | Retrieval | 0,4925 | 0,4674 | 0,4649 | 0,4827 | 0,8552 |
| `BRTaxQAR` | Retrieval | 0,4109 | 0,4148 | 0,3599 | 0,3534 | 0,6869 |
| `FaQuADIR` | Retrieval | 0,8977 | 0,8887 | 0,8946 | 0,8935 | 0,9878 |
| `MedPTRetrieval` | Retrieval | 0,4808 | 0,4868 | 0,5094 | 0,5259 | 0,8360 |
| `Quati` | Retrieval | 0,4228 | 0,4114 | 0,4265 | 0,4596 | 0,8020 |
| `QuatiReranking` | Reranking | 0,2873 | — | 0,3325 | 0,3529 | — |
| `JurisTCUReranking` | Reranking | 0,4124 | — | 0,4731 | 0,4518 | — |

Según la model card, entre los 28 modelos PT-BR nativos del leaderboard MTEB-BR v1 en Retrieval, Amborê-1 ocupa el 5.º puesto general y el 1.º por debajo de 150M de parámetros, por delante de `serafim-900m-ir` (0,5285), `serafim-335m-ir` (0,5244) y `serafim-100m-ir` (0,5185).

Rendimiento en CPU con el runtime Atlântico:

| Plataforma | Configuración | Latencia / throughput |
|---|---|---|
| Apple M3 (aarch64, 4 hilos) | b1, 20 tokens, 1 hilo | 1,6 µs |
| Apple M3 (aarch64, 4 hilos) | b1, 456 tokens, 1 hilo | 24,6 µs |
| Apple M3 (aarch64, 4 hilos) | b64, 20 tokens, 4 hilos | 1.166.640 docs/s |
| Apple M3 (aarch64, 4 hilos) | b64, 456 tokens, 4 hilos | 149.204 docs/s (68,07M tok/s) |
| AMD EPYC 7763 (x86_64, 1 núcleo / 2 hilos, MSVC) | b1, 20 tokens, 1 hilo | 6,7 µs por documento |
| AMD EPYC 7763 (x86_64, 1 núcleo / 2 hilos, MSVC) | b1, 20 tokens, 1 hilo | 2,5 µs por query (387.597 queries/s) |
| AMD EPYC 7763 (x86_64, 1 núcleo / 2 hilos, MSVC) | b64, 20 tokens, 2 hilos | 329.897 docs/s |

Carga del modelo: 24,0 ms; RSS del modelo: 17,6–19,8 MiB en M3 y 17,9 MiB en EPYC.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU.
- Memoria RAM: 17,6–19,8 MiB de RSS para el modelo en Apple M3 y 17,9 MiB en AMD EPYC 7763.
- Almacenamiento: 1.350.960 bytes (1,35 MB / 1,29 MiB) para `model.safetensors`.
- GPU: no requiere GPU; no se han publicado requisitos ni soporte para A100, H100 o RTX 4090.
- CPU: funciona en aarch64 (Apple M3) y x86_64 (AMD EPYC 7763 con MSVC); el rendimiento escala con el número de hilos.
- Despliegue: runtime nativo Atlântico (CLI, C ABI v1 y SDK de Python basado en `ctypes` con la biblioteca estándar); interoperable con `model2vec.sparse.SparseStaticModel`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 1,6 µs por documento de 20 tokens y 24,6 µs por documento de 456 tokens en M3 (1 hilo); 6,7 µs por documento y 2,5 µs por query en EPYC (1 hilo).
- Throughput: hasta 1.166.640 docs/s (M3, b64, 20 tokens, 4 hilos) y 329.897 docs/s (EPYC, b64, 20 tokens, 2 hilos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Retrieval MTEB-BR v1 | Reranking MTEB-BR v1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Amborê-1 | 136k | 2.048 tokens | 0,5397 | 0,4024 | Apache 2.0 | Hugging Face (`altomar-br/ambore-1`) |
| `mteb/baseline-bm25s` | — | no disponible | 0,5383 | 0,3498 | no disponible | Hugging Face (baseline oficial MTEB) |
| `minishlab/shimmer-multilingual` | 3,02M | no disponible | 0,5378 | 0,4028 | MIT (según la model card) | Hugging Face |
| `minishlab/shimmer` | 76k | no disponible | 0,4249 | 0,3463 | MIT (según la model card) | Hugging Face |
| `BM25-PT` (con stemmer) | — | no disponible | 0,5376 | no disponible | no disponible | no disponible |

Amborê-1 iguala o supera a los baselines léxicos y a shimmer-multilingual en Retrieval con 22 veces menos parámetros, y supera a BM25 en Reranking en 5,26 puntos. Frente a shimmer (76k parámetros), la ventaja es de 11,5 puntos en Retrieval. Sus puntos débiles relativos son `BRTaxQAR` (0,3534 frente a 0,4109 de bm25s) y `JurisTCU` (0,5231 frente a 0,5717 de shimmer-multilingual).

## Limitaciones y advertencias

- El modelo no genera texto: es un extractor de características; no debe usarse para tareas generativas, razonamiento o diálogo.
- Solo cubre portugués brasileño; no hay soporte multilingüe declarado.
- La ventana de contexto está limitada a 2.048 tokens, lo que restringe documentos largos sin troceado previo.
- El rendimiento es inferior a los baselines en `BRTaxQAR` (0,3534 frente a 0,4109 de `bm25s`) y en `JurisTCU` (0,5231 frente a 0,5717 de `shimmer-multilingual`); conviene validar por dominio antes de sustituir BM25.
- La expansión semántica estática puede introducir términos no presentes en el documento original, con riesgo de falsos positivos en consultas muy específicas.
- La model card no documenta el corpus de entrenamiento, el número de tokens vistos ni el proceso de ajuste; la reproducibilidad del entrenamiento no está garantizada.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan condiciones adicionales sobre los datos de entrenamiento ni sobre el tokenizador Sururu-32k.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni de mantenimiento continuado.
- El despliegue depende del runtime Atlântico (Rust) o de la interoperabilidad con `model2vec.sparse.SparseStaticModel`; no hay soporte documentado en los servidores de inferencia habituales.
- No se han publicado datos de sesgo, robustez ante dominios fuera de MTEB-BR ni comportamiento con texto ruidoso o con errores ortográficos.

## Enlaces

- Hugging Face: https://huggingface.co/altomar-br/ambore-1
- Tokenizador Sururu-32k: https://huggingface.co/altomar-br/sururu-ptbr-32k
- Baseline oficial MTEB-BR (PR #5936): https://github.com/embeddings-benchmark/mteb/pull/5936
- `mteb/baseline-bm25s`: https://huggingface.co/mteb/baseline-bm25s
- `minishlab/shimmer-multilingual`: https://huggingface.co/minishlab/shimmer-multilingual
- `minishlab/shimmer`: https://huggingface.co/minishlab/shimmer
- Model2Vec (MinishLab): https://github.com/MinishLab/model2vec
