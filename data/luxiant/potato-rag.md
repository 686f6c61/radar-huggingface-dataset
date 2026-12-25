# luxiant/potato-rag

## Resumen

`potato-rag` (identificador `luxiant/potato-rag`) es un modelo de embeddings de texto multilingüe de 768 dimensiones, publicado por el usuario luxiant bajo licencia Apache 2.0. Se construye sobre `Alibaba-NLP/gte-multilingual-base` como modelo base (305.368.320 parámetros) y se obtiene mediante destilación offline con dos profesores (`Qwen/Qwen3-Embedding-4B` y `BAAI/bge-m3`) combinada con entrenamiento consciente de cuantización (QAT) de tipo K-Quant mixto (`Q4_K`/`Q3_K`/FP32).

El objetivo del modelo es ofrecer recuperación densa multilingüe para pipelines RAG en entornos con recursos limitados: distribuye una versión GGUF v3 de 156,03 MiB (un 74,5 % menos que el checkpoint FP16 de 611 MB) que funciona en CPU con un motor Rust sin dependencias externas, con 160,61 MiB de memoria residente y un arranque en frío de 175,29 ms.

Su relevancia actual radica en que mantiene la calidad de recuperación del modelo base (e incluso la mejora ligeramente en la evaluación MIRACL reportada) mientras reduce drásticamente el coste de almacenamiento y memoria, lo que permite desplegar búsqueda semántica multilingüe en hardware commodity. El repositorio incluye tanto los pesos en `safetensors` para `transformers` y `sentence-transformers` como el artefacto GGUF cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia GTE, base `Alibaba-NLP/gte-multilingual-base`), pooling `[CLS]` + normalización L2 |
| Parametros totales | 305.368.320 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita; los ejemplos de la model card usan `max_length=512` |
| Tipos de cuantizacion | QAT con K-Quant mixto: `Q4_K`, `Q3_K` y `FP32`; GGUF v3 de 156,03 MiB |
| Idiomas soportados | 18: ar, bn, de, en, es, fa, fi, fr, hi, id, ja, ko, ru, sw, te, th, yo, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (FP16 con rejilla QAT discretizada) y GGUF v3 (`potato-rag-q4k-q3k.gguf`) |
| Dimension de embedding | 768 |
| Libreria | `sentence-transformers`; compatible con `transformers >= 5.18` (`GteModel`, `trust_remote_code=False`) |
| Tamano del repositorio | 0,8 GB |
| Pipeline | `feature-extraction` |

## Arquitectura y entrenamiento

El modelo parte de `Alibaba-NLP/gte-multilingual-base`, un encoder transformer multilingüe de 305 millones de parámetros que produce representaciones de 768 dimensiones. Sobre esa base se aplica un proceso de destilación offline con dos profesores: `Qwen/Qwen3-Embedding-4B`, que aporta similitud densa, y `BAAI/bge-m3`, que aporta puntuaciones híbridas Dense, Sparse y ColBERT. El resultado se somete después a un entrenamiento consciente de cuantización (QAT) con una rejilla de pesos mixta `Q4_K`/`Q3_K`/`FP32`.

La innovación principal es que ambos formatos publicados (GGUF y `safetensors`) proceden exactamente de la misma rejilla de pesos discretizada por QAT, de modo que la inferencia cuantizada y la de precisión completa comparten representación. El autor reporta una paridad bit a bit verificada frente a PyTorch con una similitud coseno media de 0,999758 (mínima de 0,999564) sobre 24 frases en 18 idiomas, con un error absoluto máximo por elemento de 0,004405. El repositorio incluye además una especificación formal en Lean 4 y un motor de inferencia en Rust puro (`dq-embedder-rs`, sin dependencias externas y con `#![deny(unsafe_code)]`).

Los datos de evaluación proceden del conjunto `miracl/miracl`. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO (en un modelo de embeddings no son habituales).

## Capacidades

- Generación de embeddings de texto de 768 dimensiones para búsqueda semántica y recuperación densa.
- Recuperación multilingüe en 18 idiomas, incluidos alfabetos no latinos (árabe, bengalí, hindi, japonés, coreano, ruso, telugu, tailandés, chino).
- Soporte de pooling `[CLS]` y normalización L2 configurado de serie en `sentence-transformers` mediante `modules.json` y `1_Pooling/config.json`.
- Compatibilidad nativa con `transformers >= 5.18` a través de `GteModel` sin necesidad de código remoto (`trust_remote_code=False`).
- Inferencia en CPU mediante GGUF v3 y el motor Rust `dq-embedder-rs`, con verificación de integridad por SHA256.
- No es un modelo generativo: no soporta tool calling, function calling, razonamiento multi-paso ni modo de pensamiento.
- No dispone de capacidades de visión ni de audio.

## Casos de uso

- Búsqueda semántica multilingüe en CPU: el modelo puede indexar y consultar corpus en 18 idiomas con 160,61 MiB de memoria residente y un arranque en frío de 175,29 ms, lo que lo hace adecuado para servicios de recuperación desplegados en servidores sin GPU.
- RAG sobre documentación técnica en varios idiomas: al generar embeddings de 768 dimensiones normalizados, se integra como recuperador denso en pipelines RAG que consultan manuales, wikis o bases de conocimiento con contenido mezclado en español, inglés, alemán, japonés, etc.
- Búsqueda en dispositivos con memoria limitada: el GGUF de 156,03 MiB permite embeber el modelo en aplicaciones de escritorio o contenedores pequeños donde el checkpoint FP16 de 611 MB no cabría.
- Filtrado y deduplicación de datasets multilingües: la similitud coseno entre embeddings permite detectar documentos casi duplicados o agrupar pasajes por temática en corpus de entrenamiento.
- Sistemas de preguntas y respuestas sobre base documental: combinado con un generador, el modelo recupera pasajes relevantes en el idioma de la consulta, incluso cuando el corpus está en otro idioma.
- Clasificación y clustering de textos por similitud: los embeddings sirven para agrupar tickets de soporte, reseñas o noticias por temas sin entrenar un clasificador específico.
- Evaluación de calidad de recuperación en entornos de investigación: el repositorio incluye vectores dorados de paridad (`parity_golden_vectors.json`) que permiten validar implementaciones propias frente a la referencia.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación del autor sobre MIRACL en el límite de puntuación FP32 (pooling `[CLS]`, normalización L2 en FP32 y similitud coseno en FP32).

| Metrica | Base FP16 (`gte-multilingual-base`) | `potato-rag` v1.0 (Q4_K + Q3_K QAT) | Delta |
|---|---:|---:|---:|
| Tamano GGUF v3 serializado | 611 MB (safetensors FP16) | 156,03 MiB | -74,5 % |
| Memoria residente en CPU (`VmRSS`) | No disponible | 160,61 MiB (`VmHWM` 532,75 MiB) | No disponible |
| Arranque en frío en CPU | No disponible | 175,29 ms | No disponible |
| Paridad PyTorch ↔ Rust (18 idiomas, 24 muestras) | No disponible | 0,999758 coseno medio (0,999564 mínimo) | Error absoluto máximo 0,004405 |
| MIRACL dev, 16 idiomas vistos (nDCG@10 macro) | 0,8433 | 0,8537 | +1,09 pp (IC 95 % [+0,0091, +0,0127]) |
| MIRACL dev, 2 idiomas no vistos (`de`, `yo`) | 0,8381 | 0,8457 | +0,49 pp |
| MIRACL corpus completo, 4 idiomas multi-escritura (4,19 M documentos) | 0,6392 | 0,6503 | +1,11 pp |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint FP16 en `safetensors` ocupa 611 MB y el GGUF cuantizado 156,03 MiB. En CPU, el motor Rust reporta 160,61 MiB de memoria residente (`VmRSS`) y un pico (`VmHWM`) de 532,75 MiB.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo está orientado a CPU y no se publican requisitos de GPU.
- Cabe en GPU de consumo: sí, por tamaño (611 MB en FP16 y 156,03 MiB en GGUF), aunque no se especifican modelos concretos.
- Opciones de despliegue: `transformers >= 5.18` con `GteModel`, `sentence-transformers`, y el motor Rust puro `dq-embedder-rs` sobre el GGUF v3. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: arranque en frío de 175,29 ms en CPU Linux x86_64 con 4 hilos y 10 iteraciones de benchmark (parámetros `--threads 4 --bench-iters 10`). No se publican cifras de throughput de embeddings por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MIRACL nDCG@10) | Licencia | Formato |
|---|---|---|---|---|---|
| `luxiant/potato-rag` | 305.368.320 | No disponible | 0,8537 (16 idiomas vistos, dev) | Apache 2.0 | safetensors, GGUF v3 |
| `Alibaba-NLP/gte-multilingual-base` | 305.368.320 | No disponible | 0,8433 (16 idiomas vistos, dev) | No disponible en la información | safetensors FP16 |
| `Qwen/Qwen3-Embedding-4B` | No disponible | No disponible | No disponible | No disponible en la información | No disponible |
| `BAAI/bge-m3` | No disponible | No disponible | No disponible | No disponible en la información | No disponible |

`Qwen/Qwen3-Embedding-4B` y `BAAI/bge-m3` aparecen únicamente como profesores en el proceso de destilación; la información disponible no incluye sus especificaciones completas ni sus resultados en MIRACL, por lo que la comparativa con ellos queda limitada a su papel en el entrenamiento.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no razona de forma explícita y no soporta tool calling ni agentes.
- La longitud máxima de contexto no se documenta de forma explícita; los ejemplos usan truncamiento a 512 tokens, por lo que pasajes más largos pueden perder información.
- El modelo se evalúa principalmente en recuperación MIRACL; no hay datos publicados sobre sesgos, robustez ante dominios especializados (médico, legal, financiero) ni comportamiento fuera de los 18 idiomas declarados.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de recuperación irrelevante si los embeddings se usan con corpus muy alejados de la distribución de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `Alibaba-NLP/gte-multilingual-base` tiene su propia licencia que conviene verificar antes de desplegar en producción; la información disponible no la detalla.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026, por lo que se trata de un artefacto muy reciente y sin validación independiente de la comunidad.
- Las métricas de mejora (+1,09 pp y +0,49 pp) proceden del propio autor y no de una evaluación de terceros.
- El motor Rust `dq-embedder-rs` solo se ha verificado en Linux x86_64 según la información disponible; no se documenta soporte en otros sistemas operativos o arquitecturas.

## Enlaces

- Hugging Face: https://huggingface.co/luxiant/potato-rag
- Repositorio de código, especificación Lean 4 y motor Rust: https://github.com/luxiant/dq_mt5
- Dataset MIRACL: https://huggingface.co/datasets/miracl/miracl
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Profesor denso: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Profesor híbrido: https://huggingface.co/BAAI/bge-m3
- Paper referenciado (arXiv:2506.05176): https://arxiv.org/abs/2506.05176
