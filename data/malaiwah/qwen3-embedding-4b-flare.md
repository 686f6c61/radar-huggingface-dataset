# malaiwah/Qwen3-Embedding-4B-FLARE

## Resumen

Qwen3-Embedding-4B-FLARE es un paquete de núcleos de ejecución (runtime cores) para el modelo de embeddings Qwen/Qwen3-Embedding-4B, publicado por el usuario malaiwah bajo el framework Hyperflare. No es un modelo entrenado desde cero, sino una reempaquetación optimizada del modelo base de Qwen (4.000 millones de parámetros, arquitectura transformer con atención GQA, licencia Apache-2.0) compilada como operación `GraphOperation::ENCODE` sin Python y sin estado, orientada a GPUs Blackwell SM120.

Su propósito es sustituir directamente a Hugging Face Text Embeddings Inference (TEI) ofreciendo una API compatible con OpenAI (`POST /v1/embeddings`), con soporte para dimensiones Matryoshka de 1536 y 2560 y hasta 8192 tokens por entrada. La relevancia actual reside en que demuestra paridad vectorial casi exacta con la referencia FP32 de TEI (coseno mediano de 0,999915 en la variante BF16) mientras elimina la caché KV y el estado de continuación, lo que simplifica el despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con GQA (36 capas), QK-RMSNorm, FlashAttention causal varlen, normalización L2 en FP32 |
| Parametros totales | 4.000 millones (modelo base Qwen3-Embedding-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens por entrada (16.384 tokens empaquetados por lote) |
| Tipos de cuantizacion | BF16 sin pérdida (rama `gb202`) y MXFP8 con escalado por bloques `b12x` (rama `gb202-compact`) |
| Idiomas soportados | No disponible (el benchmark de paridad usa corpus EN/FR de 40 textos) |
| Licencia | Apache-2.0 |
| Formato de pesos | Núcleos de runtime Hyperflare (binario `flare`, no safetensors/GGUF); tamaño del repo 12,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-Embedding-4B, un transformer de 4.000 millones de parámetros con 36 capas de atención con query grouping (GQA), normalización QK-RMSNorm y atención causal con FlashAttention de longitud variable. La capa de embeddings se mantiene en BF16 y la normalización L2 final se calcula en FP32. La variante compacta aplica proyecciones lineales MXFP8 con escalado por bloques (`b12x`) manteniendo embeddings, normalizaciones y atención causal en BF16.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada. La innovación técnica del paquete FLARE es de despliegue: núcleos compilados sin Python, sin páginas de caché KV y sin filas de estado de continuación, con 16 grafos CUDA capturados para procesar lotes empaquetados de hasta 16.384 tokens. El autor reporta paridad vectorial con TEI FP32: coseno mediano de 0,999915 y mínimo de 0,999760 en 1536 dimensiones para la rama BF16.

## Capacidades

- Generación de embeddings de texto para extracción de características (`feature-extraction`).
- Dimensiones Matryoshka configurables: 1536 (uso con memoria Honcho) y 2560 (dimensión completa).
- Procesamiento de entradas de hasta 8192 tokens, con lotes empaquetados de hasta 16.384 tokens.
- API compatible con OpenAI `POST /v1/embeddings`, como reemplazo directo de TEI.
- Ejecución sin estado y sin Python (binario `flare v0.8.1`).
- Soporte de reranking complementario mediante el modelo `bge-reranker-v2-m3-FLARE` en el mismo host SM120.
- Multilingüe: no se especifican idiomas oficiales; el benchmark de paridad cubre textos en inglés y francés.

## Casos de uso

- Recuperación de memoria en agentes (Honcho): la rama `gb202` en BF16 supera el umbral de paridad vectorial (mediana >= 0,999, mínimo >= 0,995) en 1536 y 2560 dimensiones, lo que permite sustituir TEI sin degradar la recuperación de memoria.
- Búsqueda semántica en producción: la API compatible con OpenAI permite migrar pipelines existentes cambiando solo la URL del endpoint, con hasta 8192 tokens por documento.
- Sistemas RAG de alta concurrencia: la rama `gb202-compact` en MXFP8 alcanza 24.037,9 tok/s frente a 18.828,1 tok/s de la rama BF16, adecuada para escenarios donde la velocidad prima sobre la paridad estricta.
- Reranking de resultados: combinando el embedder con `bge-reranker-v2-m3-FLARE` en la misma GPU (unos 13,8 GiB de VRAM combinados), se obtiene un pipeline completo de recuperación y reordenación en tarjetas de 16 GB o más.
- Indexación de corpus largos: el empaquetado de 16.384 tokens en 16 grafos CUDA capturados reduce la sobrecarga por lote en tareas de indexación masiva.
- Despliegue en estaciones de trabajo Blackwell: con 12.190 MiB de VRAM pico en BF16, cabe en RTX 5070 Ti (16 GB), RTX 5090 (32 GB) y RTX PRO 6000 (96 GB) sin cuantización adicional.

## Benchmarks y rendimiento

Paridad vectorial frente a la referencia TEI FP32 (corpus de 40 textos EN/FR de hasta 5604 tokens):

| Candidato vs TEI FP32 | Coseno mediano 1536-d | Coseno mínimo 1536-d | Coseno mediano 2560-d | Coseno mínimo 2560-d | Diferencia máxima base64 vs float | Umbral Honcho |
|---|---:|---:|---:|---:|---:|---|
| Transformers BF16 eager vs FP32 | 0,999914 | 0,999779 | 0,999910 | 0,999770 | — | PASS |
| Flare `gb202` (BF16) | 0,999915 | 0,999760 | 0,999914 | 0,999751 | 3,64e-09 | PASS |
| Flare `gb202-compact` (MXFP8) | 0,996635 | 0,993331 | 0,996486 | 0,993241 | 3,65e-09 | FAIL |

Rendimiento y VRAM por rama:

| Rama | Precisión | Tamaño del núcleo | VRAM pico SM120 | Throughput (40 textos EN/FR) |
|---|---|---:|---:|---:|
| `gb202` | BF16 sin pérdida | 7.686,02 MiB | 12.190 MiB (11,90 GiB) | 18.828,1 tok/s |
| `gb202-compact` | MXFP8 con escalado por bloques | 4.611,48 MiB | 9.086 MiB (8,87 GiB) | 24.037,9 tok/s |

Reranker complementario (`bge-reranker-v2-m3-FLARE`, rama `gb202`): coincidencia top-1 de 4/4 y orden completo de 8 pasajes de 4/4; correlación de Pearson r = 0,999998 frente a la referencia FP32, delta máximo de puntuación de 0,002596, VRAM pico de 1.902 MiB y 32 pares consulta-documento puntuados en 74,8 ms.

## Requisitos de hardware

- VRAM estimada: 12.190 MiB (11,90 GiB) en BF16 y 9.086 MiB (8,87 GiB) en MXFP8.
- GPUs soportadas y calificadas: Blackwell SM120, es decir, RTX PRO 6000 (96 GB), RTX 5090 (32 GB) y RTX 5070 Ti (16 GB); la rama compacta también apunta a RTX 5060 Ti (16 GB).
- GPUs no soportadas todavía: Ada Lovelace SM89 (RTX 4090, 4080 SUPER, RTX 4000 SFF Ada) y Ampere SM80/SM86 (A100, RTX 3090) requieren trabajo pendiente en el motor (issues #1429 y #1311, y despacho FMHA varlen no-SM120). Turing (T4) y Volta (V100) permanecen en TEI.
- Cabe en GPU de consumo: sí, en RTX 5070 Ti y RTX 5060 Ti de 16 GB (rama compacta) y en RTX 5090 de 32 GB.
- Despliegue: binario oficial `flare v0.8.1` con `flare pull` y `flare run`; API OpenAI-compatible en el puerto 8000.
- Throughput: 18.828,1 tok/s (BF16) y 24.037,9 tok/s (MXFP8) en el corpus de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-Embedding-4B-FLARE (`gb202`) | 4.000 M | 8.192 tokens | Apache-2.0 | Hyperflare, solo SM120 | Paridad TEI 0,999915; 18.828 tok/s; 11,90 GiB |
| Qwen3-Embedding-4B-FLARE (`gb202-compact`) | 4.000 M | 8.192 tokens | Apache-2.0 | Hyperflare, solo SM120 | 24.038 tok/s; 8,87 GiB; no supera umbral Honcho |
| Qwen/Qwen3-Embedding-4B (base) | 4.000 M | 8.192 tokens | Apache-2.0 | Hugging Face, amplia compatibilidad | Referencia; requiere TEI o Transformers |
| bge-reranker-v2-m3-FLARE | No disponible | No disponible | No disponible | Hyperflare SM120 | Complemento de reranking, no embedder |

## Limitaciones y advertencias

- Restricción de hardware severa: solo funciona en GPUs Blackwell SM120; en Ada Lovelace y Ampere el soporte está pendiente y en Turing/Volta no existe.
- La rama `gb202-compact` (MXFP8) no cumple el umbral de paridad Honcho (mínimo 0,993331 frente a 0,995 exigido); el autor la desaconseja para ese caso de uso.
- El paquete no incluye pesos en formatos estándar (safetensors, GGUF); depende del binario `flare` y del framework Hyperflare, lo que limita su portabilidad.
- No se documentan idiomas soportados oficialmente ni sesgos conocidos del modelo base.
- El modelo base puede alucinar en tareas generativas, aunque su uso previsto es de extracción de características y no de generación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- La fecha de creación del repositorio (2026-12-31) es posterior a la fecha actual, lo que sugiere metadatos no verificados o programados; conviene contrastar antes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malaiwah/Qwen3-Embedding-4B-FLARE
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Reranker complementario: https://huggingface.co/local-inference-lab/bge-reranker-v2-m3-FLARE
- Repositorio del motor: https://github.com/NVIDIA/hyperflare-inference (issues #894, #1429, #1311 citados en la model card)
- Imagen de paridad TEI: `examples/qwen3_embedding_tei_parity.png` (referenciada en el repositorio del modelo)
