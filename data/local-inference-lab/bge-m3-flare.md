# local-inference-lab/bge-m3-FLARE

## Resumen

bge-m3-FLARE es una implementación de inferencia del modelo de embeddings BAAI/bge-m3, desarrollada por local-inference-lab, empaquetada como un núcleo GraphOperation::ENCODE de HyperFlare para GPU NVIDIA Blackwell de arquitectura SM120 (gb202). Se distribuye como un checkpoint sin modificar de BAAI/bge-m3 en BF16 sin pérdida (100% lossless), con licencia MIT, orientado a tareas de recuperación densa (dense retrieval) multilingüe y de contexto largo.

El modelo resuelve un problema concreto de despliegue: servir POST /v1/embeddings compatible con la API de OpenAI, con soporte de truncamiento Matryoshka (dimensions), codificación float/base64 y entradas pretokenizadas, hasta 8.192 tokens de contexto en solo 1,53 GiB de VRAM. En una RTX PRO 6000 Blackwell alcanza 445.411 tokens/s en su configuración BF16 sin cuantización, con una similitud coseno de 0,99990 frente a PyTorch BF16 en textos cortos y 0,99970 en documentos de ~4.000 tokens.

Su relevancia actual radica en que ofrece paridad numérica prácticamente exacta con la referencia en PyTorch, sin estado KV, sin sobrecarga de runtime Python y con una huella de memoria muy reducida, lo que facilita despliegues RAG de alta concurrencia. Existe un reranker complementario (bge-reranker-v2-m3-FLARE) para formar un stack RAG nativo completo en torno a 3,1 GiB de VRAM.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa-Large de 24 capas (hidden=1024, heads=16, intermediate=4096, vocab=250.002) con normalización L2 CLS en FP32 |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | BF16 sin pérdida (variante `gb202` por defecto); rebuild opcional `--online-mxfp8` |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`; lista concreta de idiomas no disponible) |
| Licencia | MIT |
| Formato de pesos | Núcleo HyperFlare SM120 firmado (4 payloads); tamaño del repo 1,2 GB |

## Arquitectura y entrenamiento

Se trata de un transformer encoder XLM-RoBERTa-Large de 24 capas con dimensión oculta 1024, 16 cabezas de atención, dimensión intermedia 4096 y vocabulario de 250.002 tokens, derivado del checkpoint upstream BAAI/bge-m3 (revisión 5617a9f61b028005a4858fdac845db406aefb181). El checkpoint no ha sido modificado: la contribución del autor es la compilación del modelo en un grafo de inferencia HyperFlare con kernels CuTe-DSL específicos para SM120, que fusionan Embed+LayerNorm con encadenamiento PDL, bias y split de QKV, Post-LN, GELU con erf exacto y normalización L2 CLS en FP32, además de GEMM BF16 b12x con autotuning y atención variable-length (PreparedVarlenAttention).

La ejecución es completamente stateless: usa la ruta GraphOperation::ENCODE con salida EMBEDDING_F32, cero páginas KV, cero filas de estado de continuación y cero runtime Python. El motor dispone de 21 buckets de CUDA graphs que empaquetan peticiones concurrentes desde consultas de 64 tokens hasta lotes de 64 peticiones y documentos de 8.192 tokens en una arena compartida de scratch (packed_tokens <= 16.384). No se dispone de datos sobre proceso de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; esa información corresponde al modelo base upstream y no está detallada en la información proporcionada.

## Capacidades

- Generación de embeddings densos de 1024 dimensiones con normalización L2 (norma exacta 1,000000 verificada entre 1,000000 y 1,000000).
- Truncamiento Matryoshka mediante el parámetro `dimensions` (p. ej. 512), con renormalización L2 acumulada en f64 (diferencia máxima 1,49e-08 entre base64 y float truncado).
- Codificación de salida en `float` y `base64`.
- Acepta entradas de texto simples, arrays de strings y entradas pretokenizadas.
- Recuperación densa (dense retrieval) multilingüe con contexto de hasta 8.192 tokens.
- API compatible con OpenAI: `POST /v1/embeddings`.
- Concurrencia de hasta 64 peticiones simultáneas con empaquetado automático por buckets de longitud (21 CUDA graphs).
- No dispone de tool calling, razonamiento multi-paso, modo thinking, visión ni audio: es un modelo exclusivamente de extracción de características (feature-extraction).
- Emparejable con bge-reranker-v2-m3-FLARE para pipelines RAG de dos fases (recuperación + reranking).

## Casos de uso

- Búsqueda semántica multilingüe en bases de conocimiento: el modelo genera vectores de 1024 dimensiones alineados semánticamente a través de idiomas, lo que permite indexar documentos en varios idiomas y recuperar por similitud coseno con consultas en otro idioma. El contexto de 8.192 tokens permite vectorizar pasajes largos sin troceado agresivo.
- Pipeline RAG de dos fases: combinado con bge-reranker-v2-m3-FLARE (1,55 GiB) se obtiene un stack completo de recuperación densa más cross-encoder en ~3,1 GiB de VRAM, con latencia de 2,27 ms por petición individual en embeddings y 2,01 ms en reranking.
- Deduplicación y clustering de documentos a gran escala: la truncación Matryoshka permite reducir a 512 dimensiones para ahorrar memoria y acelerar comparaciones por similitud, manteniendo fidelidad numérica (diferencia máxima 1,49e-08).
- Indexación masiva de corpus: con 445.411 tokens/s en la configuración BF16 (lotes de 64 peticiones, concurrencia 8) y 678.482 tokens/s en la variante MXFP8 opcional, es adecuado para vectorizar millones de documentos en tiempos reducidos sobre una sola GPU.
- Migración sin fricción de aplicaciones existentes que usan la API de OpenAI: el endpoint `/v1/embeddings` acepta los mismos parámetros (`encoding_format`, `dimensions`, entradas pretokenizadas), de modo que los clientes OpenAI apuntan al servidor Flare cambiando únicamente `base_url`.
- Búsqueda en atención al cliente con consultas cortas: las consultas de 64 tokens responden en 2,27 ms de ida y vuelta HTTP, lo que permite integrar la búsqueda semántica en flujos interactivos de chat o soporte.
- Recuperación sobre documentos legales o técnicos largos: la consistencia entre buckets (similitud mínima de 0,999930 entre lotes de 16×4096 y 4×256) asegura que los embeddings de documentos largos y de consultas cortas son comparables en el mismo espacio vectorial.

## Benchmarks y rendimiento

Rendimiento medido extremo a extremo sobre HTTP (`POST /v1/embeddings`, ~276 tokens por texto) en una NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GB) frente a PyTorch BF16 (`transformers.AutoModel`):

| Variante | VRAM residente | Paridad corto/medio (12 textos, cos) | Paridad documento 4K (cos) | Latencia BS=1 | Throughput BS=16 | Throughput BS=64 | Pico C=8 × BS=64 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BF16 sin pérdida (gb202, por defecto) | 1,53 GiB | 0,99990 (mín. 0,99977) | 0,99970 | 2,27 ms (121k tok/s) | 14,92 ms (296k tok/s) | 50,80 ms (348k tok/s) | 445.411 tok/s (25,2 req/s) |
| `--online-mxfp8` (rebuild opcional) | 1,29 GiB | 0,99412 (mín. 0,99210) | 0,97888 | 1,95 ms (142k tok/s) | 12,73 ms (347k tok/s) | 37,56 ms (470k tok/s) | 678.482 tok/s (38,4 req/s) |

Verificaciones adicionales sobre el núcleo BF16 distribuido:

| Comprobación | Resultado |
|---|---|
| Norma de vectores de salida | min_norm = 1,000000; max_norm = 1,000000 |
| Consistencia entre buckets (b=16/t=4096 vs b=4/t=256) | min_cos = 0,999930 |
| base64 + Matryoshka dimensions=512 vs float truncado y renormalizado | max_abs_diff = 1,49e-08 |

Suite de recuperación FLARE SM120 (gb202 BF16 sin pérdida):

| Modelo | Tarea / Endpoint | Licencia | VRAM | Paridad vs PyTorch BF16 | Latencia BS=1 | Pico C=8 × 64 |
| --- | --- | --- | ---: | --- | ---: | ---: |
| bge-m3-FLARE | Embeddings densos (`/v1/embeddings`) | MIT | 1,53 GiB | cos 0,99990 (0,99970 @ 4K) | 2,27 ms | 445.411 tok/s |
| bge-reranker-v2-m3-FLARE | Reranking cross-encoder (`/v1/rerank`, `/rerank`) | Apache-2.0 | 1,55 GiB | Pearson 0,99998, MAE 0,00060 | 2,01 ms | 473.013 tok/s |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, MTEB, BEIR u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada: 1,53 GiB en la variante BF16 distribuida (1,13 GiB de pesos + 0,43 GiB de scratch compartido, 21 CUDA graphs, 4 payloads firmados). La variante `--online-mxfp8` requiere 1,29 GiB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GB), única GPU sobre la que se han publicado mediciones. Los kernels son específicos de SM120 (gb202) y requieren HyperFlare con GraphOperation::ENCODE y el arreglo EncodeRuntime::wait() (PR NVIDIA/hyperflare-inference#1563, posterior a v0.8.0 / nightly).
- Cabe holgadamente en cualquier GPU contemporánea con 2 GB o más de VRAM dedicada, pero la compatibilidad de los kernels firmados está limitada a la arquitectura SM120; no se detallan otros modelos de GPU probados.
- Opciones de despliegue: CLI nativa (`flare run local-inference-lab/bge-m3-FLARE --port 8080`) y contenedor Docker (imagen `ghcr.io/local-inference-lab/flare:nightly` con `--gpus all`). No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,27 ms por petición individual (121k tok/s), 14,92 ms para lote de 16 (296k tok/s), 50,80 ms para lote de 64 (348k tok/s), con pico de 445.411 tok/s y 25,2 req/s en régimen C=8 × BS=64.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bge-m3-FLARE (este modelo) | No disponible (XLM-RoBERTa-Large de 24 capas) | 8.192 tokens | cos 0,99990 vs PyTorch BF16; 445.411 tok/s en SM120 | MIT | Hugging Face + CLI/Docker Flare |
| BAAI/bge-m3 (upstream) | No disponible | 8.192 tokens | Referencia base (PyTorch BF16) | MIT | Hugging Face, PyTorch/Transformers |
| bge-reranker-v2-m3-FLARE | No disponible | No disponible | Pearson 0,99998 vs PyTorch BF16; 473.013 tok/s | Apache-2.0 | Hugging Face, complemento de reranking |

No se dispone de datos en la información proporcionada para comparar con otros modelos de embeddings de terceros (por ejemplo, familia E5 o GTE); no se han incluido cifras de esos modelos para no inventar datos.

## Limitaciones y advertencias

- Modelo derivado del upstream BAAI/bge-m3: hereda sus sesgos y sus posibles errores de recuperación; no se han publicado evaluaciones de sesgo en la información disponible.
- Riesgo de alucinación: no aplica en generación (no genera texto), pero una similitud coseno alta no implica relevancia factual; debe combinarse con reranking si se requiere precisión.
- Lista explícita de idiomas soportados no disponible, aunque está etiquetado como multilingüe.
- Contexto máximo de 8.192 tokens; los documentos más largos deben trocearse y la comprobación de paridad a ~4.000 tokens arroja coseno 0,99970 frente a 0,99990 en textos cortos, ligeramente inferior.
- Restricciones de licencia: MIT, permite uso comercial y modificación; el reranker complementario tiene licencia Apache-2.0, distinta de la del modelo principal.
- Dependencia estricta de HyperFlare en versión nightly o posterior a v0.8.0 con GraphOperation::ENCODE y el arreglo EncodeRuntime::wait(); no se documenta compatibilidad con runtimes alternativos.
- Los kernels firmados son específicos de SM120 (Blackwell, gb202); el despliegue en otras arquitecturas de GPU no está acreditado en la información disponible.
- La variante opcional MXFP8 reduce la paridad (cos 0,97888 en documentos de 4K) y solo debe considerarse cuando prima el throughput sobre la fidelidad numérica.
- Estado del repositorio al consultar: 0 descargas y 0 likes, creado el 2026-12-28; no hay evidencia de adopción comunitaria ni de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/local-inference-lab/bge-m3-FLARE
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Reranker complementario: https://huggingface.co/local-inference-lab/bge-reranker-v2-m3-FLARE
- Pull request de HyperFlare: https://github.com/NVIDIA/hyperflare-inference/pull/1563
- Imagen Docker: ghcr.io/local-inference-lab/flare:nightly
