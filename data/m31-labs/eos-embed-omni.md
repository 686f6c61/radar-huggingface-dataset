# M31-Labs/eos-embed-omni

## Resumen

M31-Labs/eos-embed-omni (v2.1.0) es una familia de modelos de embeddings de recuperación (retrieval) de propósito general y para código, publicada por M31-Labs y empaquetada en archivos únicos con extensión `.mll` (formatos propietarios `XPBT` y `XSTE`). El modelo está co-diseñado para el runtime Eos, la cuantización TurboQuant (QAT de 4 bits con Block-FWHT) y la base de datos CorkscrewDB, que combina búsqueda híbrida BM25 con recorte Matryoshka de dimensiones. Su propuesta principal es ofrecer recuperación de alta calidad sin runtime de Python, sin ONNX y sin CGO, ejecutándose en CPU con ensamblador AVX2/NEON y aceleración opcional en CUDA, Metal y Vulkan.

La familia incluye seis artefactos principales que abarcan desde un modelo estático Model2Vec de 7,9 MB (30.522 tokens WordPiece con SVD, SIF y cuantización QAT 4/4/2) hasta un BERT de 24 capas y 335M parámetros en 325,1 MB (Q8). Todas las variantes admiten recorte Matryoshka (64, 128, 256, 384, 512, 768 o 1024 dimensiones según el modelo) y compresión vectorial TurboQuant de 4 bits con retención de calidad declarada entre el 94,1% y el 99,9% frente a la versión densa. Además, se publica una familia Omni-563K de ~555 KB con tabla de embeddings de 1 bit por coordenada y pooling `focus_rotation`.

El modelo es relevante ahora porque aborda un nicho concreto: despliegues de búsqueda semántica en entornos con restricciones de tamaño, sin dependencias de Python y con evaluación pública sobre BEIR (SciFact, NFCorpus, FiQA) y NanoBEIR. Su licencia Apache-2.0 facilita la integración comercial, aunque el ecosistema de ejecución (Eos, CorkscrewDB) es propio del autor y no estándar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (variantes mini 3L, pro 12L y large 24L) y Model2Vec estático (variante static); pooling `masked_mean` o `focus_rotation` según variante |
| Parametros totales | 110M (pro-12l), 335M (large-24l); no disponible para mini-3l y static-256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card no declara ventana de contexto para esta familia; el flagship de 32k es otro modelo) |
| Tipos de cuantizacion | TurboQuant QAT 4 bits (Block-FWHT, esquemas 4/4/2 y 4/4/2/2), Q4 y Q8; tabla de 1 bit por coordenada en la familia Omni-563K |
| Idiomas soportados | en, code |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mll` (paquetes `XPBT` / `XSTE`), `.omni` (archivo único de la familia Omni-563K), `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

La familia se divide en dos ramas arquitectónicas. La rama estática (`eos-embed-omni-static-256-q8`) usa Model2Vec: un vocabulario WordPiece de 30.522 tokens con embeddings derivados por SVD, ponderación SIF y cuantización TurboQuant QAT 4/4/2 en Q8, con dimensión nativa de 256 y recorte Matryoshka a 64 y 128. La rama contextual usa BERT de 3, 12 o 24 capas con pooling `masked_mean`, entrenado con LoRA más un término de anclaje (anchor) en las variantes pro y large, y cuantización QAT 4/4/2/2 con Block-FWHT. Las dimensiones nativas son 384 (mini-3l), 768 (pro-12l) y 1024 (large-24l), todas con recortes Matryoshka.

El entrenamiento se realizó sobre un corpus multidominio de 80.000 pares con filtrado estricto de fuga de datos de BEIR y destilación listwise por divergencia KL desde `BAAI/bge-reranker-v2-m3`. La cuantización TurboQuant es consciente de la cuantización (QAT) y se declara una compresión de vectores de 7,68× a 7,88× en 4 bits, con retención de calidad frente a la versión densa. La familia Omni-563K empaqueta un vocabulario WordPiece de 8.192 tokens, una tabla de embeddings de 1 bit por coordenada y pooling contextual `focus_rotation` en unos 555 KB, ejecutable de forma nativa en Go sin Python ni ONNX.

## Capacidades

- Generación de embeddings de texto para recuperación semántica (retrieval) en inglés y código.
- Búsqueda híbrida: los artefactos están co-diseñados con CorkscrewDB para combinar vectores densos con BM25; la model card reporta puntuaciones híbridas superiores a las densas en la variante estática.
- Recorte Matryoshka de dimensiones: 64, 128, 256, 384, 512, 768 o 1024 según el artefacto, permitiendo equilibrar calidad y huella de almacenamiento.
- Cuantización TurboQuant de 4 bits con retención declarada del 94,1% al 99,9% de la calidad densa.
- Ejecución sin runtime de Python, sin ONNX y sin CGO en CPU (ensamblador AVX2/NEON), con aceleración GPU en CUDA, Apple Silicon Metal y Vulkan.
- Integración mediante CLI de Eos (`eos pull`, `eos embed --dim`) y SDK de Go de CorkscrewDB (`OpenEosOmniMini3LProvider`).
- No se declaran capacidades de generación de texto, razonamiento, tool calling, agentes, visión ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en aplicaciones Go sin dependencias de Python: la variante `mini-3l-q8` (18,4 MB) o `pro-12l-q8` (107,5 MB) se integra mediante el SDK de CorkscrewDB con `OpenEosOmniMini3LProvider` y dimensión configurable (64 a 384), evitando añadir un servicio Python al despliegue.
- Recuperación de código en herramientas de desarrollo: el modelo soporta el idioma `code` y puede indexar fragmentos de repositorio para búsqueda por similitud semántica dentro de un IDE o un pipeline de revisión.
- Búsqueda híbrida BM25 + vectorial en bases documentales: CorkscrewDB combina las puntuaciones densas del modelo con BM25; en la variante estática la model card reporta mejoras claras (por ejemplo, 0,2240 híbrido frente a 0,1407 denso en FiQA).
- Despliegue en entornos con memoria muy limitada: la familia Omni-563K (~555 KB) permite ejecutar búsqueda semántica embebida en binarios Go, dispositivos edge o contenedores mínimos sin extracción de archivos temporales.
- Indexación a gran escala con control de coste de almacenamiento: el recorte Matryoshka a 128 o 256 dimensiones con TurboQuant 4 bits reduce el vector entre 22× y 30× respecto a fp32 a dimensión completa, según declara la model card.
- Reranking y filtrado previo en pipelines RAG: los embeddings de 768 o 1024 dimensiones (`pro-12l-q8`, `large-24l-q8`) pueden usarse como primera etapa de recuperación antes de un reranker más costoso.
- Búsqueda multilingüe: no aplica; el modelo solo declara inglés y código, por lo que no es adecuado para corpus en castellano sin evaluación adicional.

## Benchmarks y rendimiento

Resultados BEIR `nDCG@10` publicados en la model card (Denso / TurboQuant 4 bits / Retención):

| Modelo | Tamano | SciFact | NFCorpus | FiQA |
|---|---:|---:|---:|---:|
| `eos-embed-omni-static-256-q8` | 7,9 MB | 0,5117 / 0,5034 (98,4%) | 0,2435 / 0,2397 (98,4%) | 0,1407 / 0,1324 (94,1%) |
| `eos-embed-omni-mini-3l-q8` | 18,4 MB | 0,6235 / 0,6175 (99,0%) | 0,2908 / 0,2906 (99,9%) | 0,2105 / 0,2048 (97,3%) |
| `eos-embed-omni-pro-12l-q4` | 55,2 MB | 0,6848 / 0,6625 (96,7%) | 0,3342 / 0,3267 (97,8%) | 0,3040 / 0,3007 (98,9%) |
| `eos-embed-omni-pro-12l-q8` | 107,5 MB | 0,7334 / 0,7228 (98,5%) | 0,3715 / 0,3652 (98,3%) | 0,3811 / 0,3715 (97,5%) |
| `eos-embed-omni-large-24l-q4` | 165,2 MB | 0,6940 / 0,6837 (98,5%) | 0,3332 / 0,3306 (99,2%) | 0,3705 / 0,3634 (98,1%) |
| `eos-embed-omni-large-24l-q8` | 325,1 MB | 0,7327 / 0,7229 (98,7%) | 0,3772 / 0,3717 (98,5%) | 0,4297 / 0,4234 (98,5%) |

Recorte Matryoshka con TurboQuant 4 bits:

| Modelo | SciFact 256d | SciFact 128d | NFCorpus 256d | NFCorpus 128d | FiQA 256d | FiQA 128d |
|---|---:|---:|---:|---:|---:|---:|
| `eos-embed-omni-mini-3l-q8` | — | 0,5523 | — | 0,2403 | — | 0,1620 |
| `eos-embed-omni-pro-12l-q8` | 0,6869 | 0,6407 | 0,3367 | 0,2966 | 0,3379 | 0,2764 |
| `eos-embed-omni-large-24l-q8` | 0,6756 | 0,6310 | 0,3408 | 0,2967 | 0,3754 | 0,3176 |

Familia Omni-563K (512 dimensiones, `focus_rotation`):

| Archivo | Tamano | BEIR 6 tareas | NanoBEIR 8 tareas | Híbrido 14 tareas |
|---|---:|---:|---:|---:|
| `omni-563k-refined.omni` | 554.900 B | 0,36513 | 0,58729 | 0,51377 |
| `omni-563k-retdistill.omni` | 555.193 B | 0,36234 | 0,59028 | 0,51667 |
| `omni-563k-retbinary.omni` | 555.120 B | 0,36348 | 0,58401 | — |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU o HumanEval) en la información disponible; el modelo es de embeddings y no de generación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño de artefacto, la variante estática (7,9 MB) y la mini (18,4 MB) caben en cualquier GPU consumer, la pro (55,2–107,5 MB) y la large (165,2–325,1 MB) también caben holgadamente en GPUs de 4 GB o más.
- GPU recomendadas: no se especifican modelos concretos; la model card declara aceleración en CUDA, Apple Silicon Metal y Vulkan.
- CPU: ejecución nativa con ensamblador AVX2/NEON y `CGO_ENABLED=0`, sin Python ni ONNX; la familia Omni-563K corre en Go puro.
- Opciones de despliegue: CLI de Eos (`eos pull`, `eos embed`), SDK de Go de CorkscrewDB (`OpenEosOmniMini3LProvider`), y uso embebido como proveedor por defecto en CorkscrewDB. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato `.mll` es propietario).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento BEIR declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `M31-Labs/eos-embed-omni` (pro-12l-q8) | 110M | no disponible | SciFact 0,7334; NFCorpus 0,3715; FiQA 0,3811 (denso) | Apache-2.0 | Hugging Face, formato `.mll` propietario |
| `BAAI/bge-reranker-v2-m3` | no disponible | no disponible | usado como profesor de destilación; no se reportan sus cifras en la model card | no disponible en la información | Hugging Face |
| `M31-Labs/eos-embed-omni-qwen3-0.6b` (flagship del mismo autor) | 600M | 32k | FiQA 0,4520; retención SciFact TQ4 100,1% | no disponible en la información | Hugging Face |

No se dispone de comparativas con otros modelos de embeddings (por ejemplo, familias E5, BGE o GTE) en la información proporcionada; las cifras anteriores no son directamente comparables entre sí porque provienen de harness distintos.

## Limitaciones y advertencias

- Idiomas: solo inglés y código; no hay evaluación ni soporte declarado para castellano u otros idiomas.
- Ecosistema propietario: los pesos están en formatos `.mll` (`XPBT`/`XSTE`) y `.omni` que requieren el runtime Eos o CorkscrewDB; no son compatibles con bibliotecas estándar como sentence-transformers, transformers u ONNX Runtime.
- Contexto: la model card no declara longitud máxima de secuencia para esta familia; para contexto de 32k remite a otro modelo (`eos-embed-omni-qwen3-0.6b`).
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir recuperaciones irrelevantes en dominios fuera de la distribución de entrenamiento (80.000 pares multidominio).
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia: Apache-2.0 permite uso comercial, pero la model card está truncada en la sección de avisos upstream; conviene revisar el texto completo antes de producción.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la librería `eos` no es estándar; el soporte comunitario y la documentación externa son limitados.
- Las cifras de retención TurboQuant y de compresión (7,68×–7,88×, 22×–30×) son declaraciones del autor en su propio harness; no se han verificado de forma independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/M31-Labs/eos-embed-omni
- Modelo flagship relacionado: https://huggingface.co/M31-Labs/eos-embed-omni-qwen3-0.6b
- Profesor de destilación citado: `BAAI/bge-reranker-v2-m3` (no se proporciona URL en la información disponible)
- Manifiestos de benchmarks y checksums mencionados en la model card: `benchmark_manifest.json`, `benchmark_manifest_pro_v1.json`, `omni_563k_manifest.json`, `SHA256SUMS.txt` (incluidos en el repositorio)
- Repositorios de Eos y CorkscrewDB: no se proporcionan URL en la información disponible
