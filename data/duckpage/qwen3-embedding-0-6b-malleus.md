# duckpage/qwen3-embedding-0.6b-malleus

## Resumen

`duckpage/qwen3-embedding-0.6b-malleus` es una conversion cuantizada a 4 bits del modelo de embeddings `Qwen/Qwen3-Embedding-0.6B` para el motor de inferencia Malleus. El objetivo es servir embeddings de texto en el endpoint `POST /v1/embeddings` desde el mismo servidor que aloja el modelo de chat, ejecutandose integramente en CPU sin necesidad de GPU. La cuantizacion MLS4 reduce el peso del fichero de 1,20 GB (bf16) a 0,32 GB, a costa de una perdida medible de calidad en recuperacion.

El modelo base es un transformer denso de 28 capas con pooling de ultimo token, que produce vectores de 1024 dimensiones (reducibles mediante el parametro `dimensions`) y soporta una ventana de contexto nativa de 32 768 tokens, de los cuales el servidor sirve 8192 por defecto. Es relevante para despliegues de RAG en entornos sin GPU o con recursos limitados, donde interesa co-localizar generacion y recuperacion en un unico proceso.

La conversion no esta calibrada (MLS4 round-to-nearest), el tokenizador va embebido en el fichero y requiere una version de Malleus con soporte de embeddings (issue #390), no incluida en la release v0.3.5 ni anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 28 capas, pooling de ultimo token |
| Parametros totales | No disponible (modelo base de 0,6B, cuantizado a 4 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens nativos; 8192 servidos por defecto (`MALLEUS_EMBED_CTX`) |
| Tipos de cuantizacion | MLS4 (4 bits, round-to-nearest, sin calibrar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.malleus` (fichero unico de 318 756 512 bytes, tokenizador incluido) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Qwen/Qwen3-Embedding-0.6B`: un transformer denso de 28 capas con pooling de ultimo token que genera embeddings de 1024 dimensiones. La conversion se realizo desde la revision `97b0c614` de los pesos originales mediante cuantizacion MLS4 round-to-nearest a 4 bits, sin calibracion y con la tabla de tokens incluida dentro del fichero `.malleus`.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada. La innovacion tecnica de esta ficha es la propia cuantizacion MLS4, que permite ejecutar el modelo en CPU con un consumo de memoria de aproximadamente 0,5 GB una vez cargado, frente a los 1,20 GB de los pesos bf16.

## Capacidades

- Generacion de embeddings de texto para recuperacion y RAG.
- Reduccion de dimensionalidad del vector de salida mediante el parametro `dimensions` (hasta 1024 dimensiones).
- Ejecucion en CPU sin GPU, con soporte para AVX-512, AVX2 y NEON (aarch64 no medido).
- Servicio via HTTP en el endpoint `POST /v1/embeddings` del servidor Malleus.
- Coexistencia con un modelo de chat en el mismo servidor, compartiendo proceso.
- Soporte de instrucciones de consulta (prefijo `Instruct:` / `Query:`) que el servidor no anade automaticamente.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el benchmark de recuperacion usa preguntas en italiano e ingles).

## Casos de uso

- RAG en entornos sin GPU: indexar y recuperar pasajes desde un servidor Malleus en CPU, con 248 tok/s en Ryzen AI 9 HX PRO 370 y 247 tok/s en Core i7-8700, suficiente para cargas de indexacion por lotes y consultas interactivas.
- Busqueda semantica local en estaciones de trabajo: desplegar un indice vectorial junto al modelo de chat en el mismo proceso, evitando la dependencia de APIs externas de embeddings.
- Atencion al cliente con recuperacion de conocimiento: usar el prefijo `Instruct: Given a web search query, retrieve relevant passages that answer the query` sobre las consultas para recuperar pasajes relevantes de una base documental antes de pasar el contexto al modelo de chat.
- Clasificacion y deduplicacion de documentos: generar embeddings de 1024 dimensiones (o reducidas) y agrupar por similitud coseno para detectar duplicados o categorizar contenido.
- Prototipado de pipelines de recuperacion en portatiles: el modelo ocupa 0,32 GB en disco y unos 0,5 GB en memoria, lo que permite ejecutarlo en equipos consumer sin GPU dedicada.
- Servicio unificado de chat y embeddings: exponer ambos endpoints desde un unico servidor Malleus, simplificando el despliegue y la gestion de recursos en produccion.
- Evaluacion de calidad de cuantizacion: usar el benchmark `bench/embed_recall.py` (24 preguntas en italiano e ingles sobre 40 pasajes) para medir la perdida de recall antes de adoptar el fichero en un indice productivo.

## Benchmarks y rendimiento

| Metrica | bf16 (original) | Este fichero (MLS4) |
|---|---|---|
| Tamano en disco | 1,20 GB | 0,32 GB |
| Pasaje correcto en primera posicion | 20 de 24 | 19 de 24 |
| Pasaje correcto en el top 5 | 23 de 24 | 22 de 24 |
| Similitud coseno con transformers (12 textos) | 0,9999999 o mas | 0,864 a 0,958 |

Rendimiento en CPU:

| CPU | Rendimiento |
|---|---|
| Ryzen AI 9 HX PRO 370 (AVX-512), 8 hilos | 248 tok/s, 0,6 s por consulta corta |
| Core i7-8700 (AVX2), 4 hilos | 247 tok/s |
| aarch64 (NEON) | No medido |

Impacto en co-localizacion: junto a NemoChonk-Nano-95B-A7B en gfx1150, el modelo de chat decodifica a 16,4 tok/s en lugar de 18,0 tok/s mientras se indexan textos, y a velocidad completa en caso contrario.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU sin GPU.
- Memoria RAM: aproximadamente 0,5 GB una vez cargado; fichero de 0,32 GB en disco.
- GPU recomendadas: no aplica (ejecucion en CPU).
- Cabe en cualquier equipo consumer: medido en Ryzen AI 9 HX PRO 370 y Core i7-8700; aarch64 con NEON no medido.
- Opciones de despliegue: servidor Malleus con `MALLEUS_EMBED_MODEL=qwen3-embedding-0.6b-mls4 malleus serve`, exponiendo `POST /v1/embeddings`.
- Latencia y throughput: 248 tok/s en Ryzen AI 9 HX PRO 370 (8 hilos) y 247 tok/s en Core i7-8700 (4 hilos); 0,6 s por consulta corta en el Ryzen.
- Requisito de version: Malleus con soporte de embeddings (issue #390); v0.3.5 y anteriores no lo cargan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `duckpage/qwen3-embedding-0.6b-malleus` | 0,6B (4 bits) | 32 768 nativo / 8192 servido | 1024 | Apache 2.0 | `.malleus` | Solo CPU, requiere Malleus con embeddings |
| `Qwen/Qwen3-Embedding-0.6B` (original bf16) | 0,6B | 32 768 | 1024 | Apache 2.0 | safetensors | 1,20 GB; recall 20/24 en primera posicion |
| Otros modelos de embeddings de 0,6B | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion MLS4 round-to-nearest sin calibrar degrada la calidad: el recall en primera posicion baja de 20/24 a 19/24 y la similitud coseno con los pesos originales cae a 0,864-0,958.
- Los vectores generados difieren de los de los pesos originales, por lo que hay que indexar y buscar con el mismo fichero; mezclar indices de distintas versiones produce resultados incoherentes.
- Requiere una version de Malleus con soporte de embeddings (issue #390); v0.3.5 y anteriores no cargan el fichero.
- El servidor no anade automaticamente el prefijo de instruccion a las consultas; si se omite, la calidad de recuperacion puede degradarse.
- El contexto servido por defecto es de 8192 tokens, inferior a los 32 768 nativos; hay que ajustar `MALLEUS_EMBED_CTX` para textos largos.
- El benchmark de recuperacion es pequeno (24 preguntas, 40 pasajes), por lo que muestra una perdida grande pero no cuantifica con precision el impacto en dominios reales.
- No hay datos sobre sesgos, riesgo de alucinacion ni idiomas soportados en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero los pesos subyacentes son del equipo de Qwen.
- El rendimiento en aarch64 (NEON) no se ha medido.

## Enlaces

- Hugging Face: https://huggingface.co/duckpage/qwen3-embedding-0.6b-malleus
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Repositorio Malleus: https://github.com/duckpage/malleus
- Issue de soporte de embeddings: https://github.com/duckpage/malleus/issues/390
