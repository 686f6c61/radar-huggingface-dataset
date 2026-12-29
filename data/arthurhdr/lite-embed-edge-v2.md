# arthurhdr/lite-embed-edge-v2

## Resumen

`lite-embed-edge-v2` es un modelo de embeddings semánticos bilingüe (portugués y inglés) desarrollado por el usuario `arthurhdr` y publicado bajo licencia Apache-2.0. Está orientado a entornos de borde (edge) y despliegues offline de recursos muy limitados: sus pesos cuantizados ocupan entre 18,6 MiB (ONNX INT4) y 22,2 MiB (GGUF Q4_K_M), con un pico de memoria medido de 40 MiB en un contenedor de 64 MB sin swap.

El modelo parte de una arquitectura transformer de 12 capas (`XLMRobertaModel`) inicializada desde `intfloat/multilingual-e5-small` (MIT) y destilada mediante un ensemble multi-profesor (`BAAI/bge-m3` y `Qwen/Qwen3-Embedding-0.6B`) con minería de negativos duros usando un cross-encoder (`BAAI/bge-reranker-v2-m3`). Con 27.931.008 parámetros totales y una dimensión de salida de 384 (con soporte Matryoshka hasta 64 dimensiones), obtiene 68,97 de puntuación global en MTEB v2 en formato GGUF Q4_K_M, superando ligeramente al modelo original de 470 MiB del que deriva con un tamaño en disco entre 21 y 25 veces menor.

Su relevancia actual reside en la combinación de licencia totalmente permisiva (sin los términos de Gemma), tamaños de peso por debajo de 30 MiB, cuantización con entrenamiento consciente de cuantización (QAT) a nivel de bloque de 32, y compatibilidad nativa con `SentenceTransformers`, ONNX Runtime, Rust, `llama.cpp` y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `XLMRobertaModel` de 12 capas (encoder bidireccional) |
| Parametros totales | 27.931.008 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX INT4 (QAT, bloques de 32), ONNX INT8, GGUF F16, GGUF Q8_0, GGUF Q4_K_M, GGUF Q4_0 |
| Idiomas soportados | Portugués (PT-BR) e inglés (EN) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, GGUF |
| Dimension de embedding | 384 (Matryoshka nativo: 384 / 256 / 128 / 64) |
| Tokenizador | Unigram podado de 16.384 tokens, con paridad entre `tokenizer.json` y `sentencepiece.bpe.model` |
| Tamano del repositorio | 0,4 GB |
| Tamano de pesos cuantizados | 18,6 MiB (ONNX INT4) / 22,2 MiB (GGUF Q4_K_M) / 28,6 MiB (ONNX INT8) |

## Arquitectura y entrenamiento

La arquitectura es un `XLMRobertaModel` puro de 12 capas, inicializado desde `intfloat/multilingual-e5-small` (licencia MIT), sin capa de proyección `2_Dense` adicional, lo que permite ejecutar el modelo sin modificaciones en `SentenceTransformers`, ONNX Runtime, el componente Rust `core-rs`, `llama.cpp` y Ollama. La dimensión de salida es 384 con reducción Matryoshka nativa a 256, 128 y 64 dimensiones, también sin proyección extra.

El entrenamiento combina destilación de conocimiento multi-profesor con un ensemble adaptativo de `BAAI/bge-m3` (MIT) y `Qwen/Qwen3-Embedding-0.6B` (Apache-2.0), junto con minería de negativos duros mediante el cross-encoder `BAAI/bge-reranker-v2-m3` (Apache-2.0). Las dos fases de entrenamiento se fusionan con WiSE-FT en una proporción 0,80·Stage1 + 0,20·Stage2, seguida de cuantización consciente de cuantización (QAT) INT4 multi-escala con bloques de tamaño 32. El tokenizador se podó a un vocabulario Unigram de 16.384 tokens, sincronizado con precisión bit a bit entre Python `tokenizers`, Rust `core-rs` y C++ `llama.cpp`. El autor declara paridad numérica bit a bit entre Python ORT y Rust `core-rs` (40.0 MiB RAM / 40,02 MiB pico cgroup, 0 diferencias de bit en 38.400 comprobaciones sobre 100 sondas adversariales). No se detalla el número de tokens de entrenamiento ni la composición específica del dataset.

## Capacidades

- Generación de embeddings semánticos de frases y pasajes bilingües portugués-inglés.
- Similitud semántica y recuperación de información (paralelo, bilingüe PT↔EN).
- Dimensiones Matryoshka nativas de 384, 256, 128 y 64 sin necesidad de reentrenamiento.
- Cuantización QAT INT4 con degradación mínima: 68,69 sobre 68,97 en MTEB v2.
- Inferencia 100 % offline, sin dependencias de PyTorch, mediante ONNX Runtime, Rust `core-rs`, `llama.cpp` o Ollama.
- Ejecución en contenedores con límite estricto de memoria (verificado en 64 MB sin swap).
- Compatibilidad declarada con Text Embeddings Inference y endpoints compatibles (tag `endpoints_compatible`).
- Soporte de búsqueda semántica multilingüe (PT↔EN), validado en XL Belebele con 86,70.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica bilingüe en dispositivos de borde: el modelo puede indexar y consultar documentos en portugués e inglés con 384 dimensiones y 22,2 MiB en disco, apto para dispositivos con menos de 64 MB de RAM.
- Recuperación aumentada en aplicaciones de escritorio sin conexión: integrable con `llama.cpp` o `ollama run hf.co/arthurhdr/lite-embed-edge-v2-GGUF:Q4_K_M` para pipelines RAG locales sin GPU.
- Deduplicación y clustering de contenido en servidores de recursos limitados: embeddings de 384 dimensiones con Matryoshka a 64/128 dimensiones permiten reducir coste de almacenamiento en índices vectoriales.
- Filtrado semántico en tiempo real en microservicios Rust: latencia cálida p50 de 15,5 ms (INT4) y 8,1 ms (INT8) con 94,1 ms de arranque en frío, 1 núcleo de CPU.
- Clasificación de texto por similitud en aplicaciones móviles o embebidas: 40,0 MiB de pico de memoria (INT4) permiten ejecutarlo en contenedores con límite de 64 MB sin swap.
- Búsqueda cross-lingüe portugués-inglés en catálogos de producto: puntuación XL Belebele PT↔EN de 86,70, frente a 87,17 de `multilingual-e5-small` (470 MiB), con 21–25 veces menos espacio.
- Moderación de contenido basada en similitud con taxonomías predefinidas: inference en CPU a 123 qps por núcleo en INT8, adecuado para flujos de alta concurrencia en hardware modesto.
- Aprovechamiento del espacio 384d con Matryoshka nativa para búsqueda jerárquica: índice rápido en 64d (63,91 MTEB v2) y refinamiento en 384d sin reentrenar.

## Benchmarks y rendimiento

El autor publica evaluación sobre 12 tareas oficiales de MTEB v2 (14 subconjuntos, excluyendo Tatoeba por contaminación) con `mteb==2.28.16`, en CPU a 1 hilo con perfilado unificado:

| Modelo | Licencia | Dim | Disco | RAM pico (1T) | Cold-start (1T) | p50 en caliente | PT Avg (6) | XL PT↔EN (2) | EN BEIR (3) | Short-7 Avg | Overall (14) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `google/embeddinggemma-300m` | Gemma | 768 | 1.210,8 MiB | 1.226,6 MiB | 8.095 ms | 156,0 ms | 78,65 | 95,58 | 60,67 | 82,72 | 78,86 |
| `arthurhdr/lite-embed-core-v1` (INT4) | Gemma | 256 | 240,4 MiB | 356,3 MiB (Rust) | 1.665 ms | 63,3 ms | 77,25 | 92,97 | 58,29 | 82,01 | 77,27 |
| `Qwen/Qwen3-Embedding-0.6B` (profesor) | Apache-2.0 | 1024 | ~1.200 MiB | — | — | — | 74,76 | 93,74 | 57,15 | 75,94 | 74,62 |
| `BAAI/bge-m3` (profesor) | MIT | 1024 | ~2.270 MiB | — | — | — | 76,43 | 92,41 | 49,50 | 77,93 | 73,56 |
| `lite-embed-edge-v2` GGUF Q4_K_M 384d | Apache-2.0 | 384 | 22,2 MiB | 64,9 MiB (llama) | 146,5 ms | 16,7 ms | 71,70 | 87,27 | 46,09 | 72,80 | 68,97 |
| `intfloat/multilingual-e5-small` | MIT | 384 | 470,0 MiB | 981,4 MiB | 8.260 ms | 33,7 ms | 72,06 | 87,17 | 45,96 | 72,31 | 68,78 |
| `lite-embed-edge-v2` ONNX INT4 384d | Apache-2.0 | 384 | 18,6 MiB | 40,0 MiB (Rust) | 94,1 ms | 15,5 ms | 71,54 | 86,70 | 45,79 | 72,41 | 68,69 |
| `lite-embed-edge-v2` ONNX INT4 256d MRL | Apache-2.0 | 256 | 18,6 MiB | 40,0 MiB (Rust) | 94,1 ms | 15,5 ms | 71,55 | 86,55 | 45,79 | 72,39 | 68,65 |
| `lite-embed-edge-v2` ONNX INT8 384d | Apache-2.0 | 384 | 28,6 MiB | 49,3 MiB (Rust) | 93,6 ms | 8,1 ms | 71,44 | 86,53 | 45,42 | 72,62 | 68,49 |
| `lite-embed-edge-v2` ONNX INT4 128d MRL | Apache-2.0 | 128 | 18,6 MiB | 40,0 MiB (Rust) | 94,1 ms | 15,5 ms | — | — | — | — | — |

Datos adicionales reportados por el autor: NanoMSMARCO_pt = 54,88 (+13,38 frente a `edge-v1`), SciFact = 61,33, ArguAna = 50,01 en ONNX INT4 384d; a 128d MRL obtiene 67,67 (por encima de `ibm-granite/granite-embedding-107m-multilingual`, 67,26) y a 64d MRL obtiene 63,91 (por encima de `paraphrase-multilingual-MiniLM-L12-v2`, 62,27).

## Requisitos de hardware

- VRAM estimada: el modelo está orientado a CPU; la inferencia en memoria reportada es de 40,02 MiB pico de cgroup (Rust, INT4) y 49,33 MiB (INT8), no se requiere GPU.
- GPU recomendadas: no disponible; el modelo no está optimizado para aceleración por GPU según los datos publicados.
- Consumer GPU: no aplica; el perfil objetivo es CPU y contenedores con límite de 64 MB.
- Opciones de despliegue: `SentenceTransformers`, ONNX Runtime, Rust `core-rs`, `llama.cpp`, Ollama (`ollama run hf.co/arthurhdr/lite-embed-edge-v2-GGUF:Q4_K_M`), Text Embeddings Inference; etiqueta `endpoints_compatible` para despliegues gestionados.
- Latencia y throughput: 94,1 ms cold-start y 15,5 ms p50 en caliente (INT4, 1 hilo de CPU); 8,1 ms p50 en caliente con 123 qps por núcleo (INT8); GGUF Q4_K_M: 146,5 ms cold-start, 16,7 ms p50.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall MTEB v2 | Licencia | Tamano en disco | Disponibilidad |
|---|---|---|---|---|---|---|
| `lite-embed-edge-v2` | 27,9 M | No disponible | 68,97 (GGUF Q4_K_M) | Apache-2.0 | 18,6–22,2 MiB | Hugging Face, GGUF, ONNX, Rust |
| `intfloat/multilingual-e5-small` | no disponible en la informacion | No disponible | 68,78 | MIT | 470,0 MiB | Hugging Face |
| `BAAI/bge-m3` | no disponible en la informacion | No disponible | 73,56 | MIT | ~2.270 MiB | Hugging Face |
| `Qwen/Qwen3-Embedding-0.6B` | ~0,6 B | No disponible | 74,62 | Apache-2.0 | ~1.200 MiB | Hugging Face |
| `arthurhdr/lite-embed-core-v1` (INT4) | no disponible en la informacion | No disponible | 77,27 | Gemma | 240,4 MiB | Hugging Face |
| `google/embeddinggemma-300m` | 300 M | No disponible | 78,86 | Gemma | 1.210,8 MiB | Hugging Face |

Las alternativas de mayor calidad (los profesores y `embeddinggemma-300m`) tardan entre 1.665 ms y 8.260 ms en arranque en frío y consumen entre 356 MiB y 1.226 MiB de RAM, mientras que `lite-embed-edge-v2` lo hace en 94–146 ms y 40–65 MiB.

## Limitaciones y advertencias

- Cobertura idiomática limitada: el modelo solo declara portugués (PT-BR) e inglés; otras lenguas no están soportadas oficialmente.
- Riesgo de alucinación: aunque no es un modelo generativo, los embeddings pueden producir similitudes engañosas con textos fuera de dominio o con codificación de texto muy corta.
- Longitud de contexto no documentada: no hay datos publicados sobre el máximo de tokens por secuencia; conviene validar el comportamiento con documentos largos antes de producción.
- Licencia Apache-2.0: totalmente permisiva para uso comercial; no incluye los términos de Gemma que sí aplican a `embeddinggemma-300m` y `lite-embed-core-v1`.
- Rendimiento en inglés BEIR (45,79–46,09) inferior al de Bosque de profesores; si la tarea es mayoritariamente en inglés y el espacio en disco no es limitante, los modelos de mayor tamaño rinden mejor.
- Cuantización INT4 aplicada con QAT a bloques de 32; el descenso de calidad es pequeño pero no nulo (0,28 puntos entre GGUF Q4_K_M y ONNX INT4 384d).
- El modelo GGUF se publica en un repositorio separado (`arthurhdr/lite-embed-edge-v2-GGUF`), no en el repositorio principal; hay que apuntar a la ruta correcta en despliegues con `llama.cpp` u Ollama.
- Solo 18 descargas y 1 like en el repositorio principal en el momento de redactar la ficha; el mantenimiento y la comunidad son escasos.
- Los benchmarks son autoinformados por el autor (sin replicación independiente publicada en la información disponible) y la evaluación excluye Tatoeba; la puntuación debe tratarse con cautela.

## Enlaces

- Hugging Face (repositorio principal): https://huggingface.co/arthurhdr/lite-embed-edge-v2
- Hugging Face (pesos GGUF): https://huggingface.co/arthurhdr/lite-embed-edge-v2-GGUF
- Repositorio GitHub del ecosistema lite-embedding-agent: https://github.com/arthurhdr/lite-embedding-agent
- Modelo base (profesor): https://huggingface.co/BAAI/bge-m3
- Modelo base (profesor): https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo base (inicialización): https://huggingface.co/intfloat/multilingual-e5-small
- Modelo relacionado de la misma familia: https://huggingface.co/arthurhdr/lite-embed-core-v1
