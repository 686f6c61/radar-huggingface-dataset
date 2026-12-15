# IA0x00/codesage-embed-jina-v2-12l

## Resumen

CodeSage Embed Jina v2 12L es un modelo de embeddings especializado en recuperación semántica de código, desarrollado por el usuario IA0x00 y publicado bajo licencia Apache-2.0. Se trata de un destilado de 161 millones de parámetros y 12 capas de la arquitectura JinaBERT con sesgo posicional ALiBi, derivado del modelo base `jinaai/jina-embeddings-v2-base-code`, y se distribuye exclusivamente en formato ONNX con dos grafos listos para inferencia (fp32 portable y fp16 CUDA). Su propósito es actuar como embedder de primera etapa dentro de la herramienta CodeSage, un sistema de búsqueda semántica sobre repositorios de código.

La relevancia del modelo reside en su pipeline de destilación dual: se entrenó con supervisión conjunta de `Qwen/Qwen3-Embedding-8B` y `Qwen/Qwen3-Reranker-4B` sobre 15.205 grupos de consulta (243.265 candidatos minados) extraídos de 32 repositorios públicos permisivos en 8 lenguajes (C, C++, Go, JavaScript, PHP, Python, Rust y TypeScript), combinando 1.559 consultas limpias de commits de Git con 13.646 consultas sintéticas generadas por `Qwen/Qwen2.5-Coder-14B-Instruct-AWQ`. Incorpora Matryoshka Representation Learning sobre dimensiones `[768, 512, 384, 256]`, destilación KL con cross-encoder, destilación de maestro denso e InfoNCE con filtrado de falsos negativos.

El modelo está orientado a producción: los grafos ONNX ya emiten vectores `[batch, 768]` con mean pooling y normalización L2 integrados en el grafo, lo que simplifica el despliegue y reduce la sobrecarga de preprocesado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JinaBERT con sesgo posicional ALiBi, 12 capas |
| Parametros totales | 161 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (CodeSage trunca las entradas a 1024) |
| Tipos de cuantizacion | fp32 (ONNX portable) y fp16 (ONNX CUDA) |
| Idiomas soportados | no disponible (orientado a código en C, C++, Go, JavaScript, PHP, Python, Rust y TypeScript) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`, `onnx/model_cuda_fp16.onnx`) y `tokenizer.json` BPE |

## Arquitectura y entrenamiento

La arquitectura subyacente es JinaBERT con sesgo posicional ALiBi y 12 capas, con 161 millones de parámetros. El grafo CUDA fp16 contiene 12 bloques `MultiHeadAttention`, 12 `BiasSplitGelu` y 24 `SkipLayerNormalization`, con backbone en fp16 y pooling y normalización L2 en fp32 nativo de GPU. El grafo portable fp32 integra `token_type_embeddings[0]` plegado, mean pooling y normalización L2 dentro del propio grafo; frente a la implementación en PyTorch presenta una diferencia absoluta máxima de `1.71e-07` y un coseno mínimo de `0.99999994`. El grafo fp16 CUDA presenta una diferencia absoluta máxima de `6.93e-04` y un coseno mínimo de `0.999998` frente al fp32.

El entrenamiento combinó destilación dual con supervisión de `Qwen/Qwen3-Embedding-8B` (maestro denso) y `Qwen/Qwen3-Reranker-4B` (cross-encoder) sobre 15.205 grupos de consulta y 243.265 candidatos minados de 32 repositorios públicos permisivos en 8 lenguajes. El dataset de consultas integra 1.559 consultas limpias de commits de Git y 13.646 consultas sintéticas generadas por `Qwen/Qwen2.5-Coder-14B-Instruct-AWQ`. Se aplicaron conjuntamente Matryoshka Representation Learning sobre dimensiones `[768, 512, 384, 256]`, destilación KL con cross-encoder, destilación de maestro denso e InfoNCE con filtrado de falsos negativos. El pipeline de entrenamiento y exportación se encuentra en `bench/embedder_distill/` del repositorio de CodeSage (ONNX 1.21.0, ONNX Runtime 1.24.4).

## Capacidades

- Generación de embeddings densos de código con vectores de 768 dimensiones, mean-pooled y normalizados en L2 dentro del grafo ONNX.
- Recuperación semántica de código en primera etapa (first-stage retrieval) en 8 lenguajes: C, C++, Go, JavaScript, PHP, Python, Rust y TypeScript.
- Soporte de Matryoshka Representation Learning: el modelo se entrenó con dimensiones anidadas `[768, 512, 384, 256]`, lo que permite truncar los embeddings a 512, 384 o 256 dimensiones para reducir coste de índice y memoria.
- Compatibilidad con reordenación posterior mediante un cross-encoder (el reranker recomendado por el autor es `IA0x00/codesage-reranker-minilm-l6-header`).
- Ejecución en CPU (grafo ONNX fp32 portable) y en GPU NVIDIA con CUDA (grafo ONNX fp16 con operadores nativos de GPU).
- Integración directa con CodeSage: el modelo es el embedder por defecto escrito por `codesage init` en `.codesage/config.toml`.
- No dispone de capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo puramente de extracción de características (pipeline `feature-extraction`).

## Casos de uso

- Búsqueda semántica en repositorios de código: indexar todos los chunks de un repositorio con `codesage index` y recuperar fragmentos relevantes para una consulta en lenguaje natural o en código. El modelo está optimizado para esta tarea como primera etapa antes de un reranker.
- Asistente de exploración de bases de código heredadas: dada una pregunta funcional ("¿dónde se gestiona la autenticación OAuth?"), recuperar los chunks relevantes en C, C++, Go, JavaScript, PHP, Python, Rust o TypeScript sin necesidad de conocer la estructura del proyecto.
- Búsqueda de commits y cambios históricos: el entrenamiento incluye 1.559 consultas limpias de commits de Git, lo que permite localizar código relacionado con cambios históricos descritos en lenguaje natural.
- Integración en pipelines de CI/CD para detección de código duplicado o búsqueda de implementaciones equivalentes: los embeddings normalizados permiten comparar chunks con similitud coseno y umbralizar duplicados.
- Sistemas de recomendación de código en IDE: recuperar fragmentos relevantes para autocompletado contextual o sugerencias de funciones similares en el repositorio, con latencia baja gracias al tamaño de 161 M de parámetros.
- Indexación masiva en entornos con recursos limitados: el grafo fp32 portable permite ejecutar la indexación en CPU, mientras que el grafo fp16 CUDA acelera el proceso en GPU. El autor midió 60.854 chunks indexados en 161,9 s (375,9 chunks/s) en una RTX 4080 Laptop con ONNX Runtime 1.24.4 CUDA EP.
- Filtrado previo a un reranker en arquitecturas RAG sobre documentación técnica y código: el modelo reduce el espacio de candidatos (por ejemplo, top-50) antes de aplicar un cross-encoder más costoso.

## Benchmarks y rendimiento

Evaluación end-to-end dentro de CodeSage (emparejado con `IA0x00/codesage-reranker-minilm-l6-header`, top-10, ventana de rerank de 50 chunks) frente al modelo base `jinaai/jina-embeddings-v2-base-code`, sobre benchmarks públicos de 8 lenguajes con repositorios disjuntos (160 consultas por split, 8 repositorios por split, mitad commits de Git limpios y mitad consultas LLM):

| Split | recall@10 (`base -> 12l`) | MRR (`base -> 12l`) | NDCG@10 (`base -> 12l`) | Miss rate (`base -> 12l`) |
|---|---:|---:|---:|---:|
| Dev (8 repos, 160 consultas, split de checkpoint) | `0.8115 -> 0.8208` (`+0.0093`) | `0.6220 -> 0.6078` (`-0.0142`) | `0.6465 -> 0.6429` (`-0.0036`) | `0.1437 -> 0.1500` (`+0.0063`) |
| Sealed holdout v2 (8 repos, 160 consultas, sin solapamiento de organizaciones) | `0.7510 -> 0.7740` (`+0.0229`, IC 95% por cluster de repositorio `[-0.0219, +0.0688]`) | `0.5334 -> 0.5461` (`+0.0127`, IC `[-0.0110, +0.0328]`) | `0.5651 -> 0.5790` (`+0.0139`) | `0.2062 -> 0.1750` (`-0.0312`) |

Recuperación densa standalone en Dev (antes de reranking): `pool@50` subió de `0.8552` a `0.9104` (`+0.0552`) y el `MRR` denso subió de `0.5354` a `0.6321` (`+0.0967`).

Rendimiento de indexación medido con `codesage index` (`ORT_CUDA_GEMM_OPTIONS=1`, ONNX Runtime 1.24.4 CUDA EP, RTX 4080 Laptop GPU): 60.854 chunks de los 8 repositorios del holdout indexados en 161,9 s (375,9 chunks/s).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 161 M de parámetros. En fp32 ocupa aproximadamente 0,64 GB de pesos; en fp16, aproximadamente 0,32 GB. El repositorio completo pesa 1,0 GB por incluir ambos grafos ONNX y el tokenizer.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para el grafo fp16 (`onnx/model_cuda_fp16.onnx`). El autor midió el rendimiento en una RTX 4080 Laptop GPU.
- Cabe en GPU consumer: sí, con margen amplio; 161 M de parámetros en fp16 caben en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4070, RTX 4080, RTX 4090) e incluso en GPUs de gama de entrada con 4 GB de VRAM.
- Opciones de despliegue: ONNX Runtime (CPU EP para el grafo fp32 portable, CUDA EP para el grafo fp16), integración nativa con la herramienta CodeSage (`codesage init` configura el modelo en `.codesage/config.toml`). No se proporcionan instrucciones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de embeddings en formato ONNX.
- Latencia y throughput: 375,9 chunks/s en indexación con RTX 4080 Laptop, ONNX Runtime 1.24.4 CUDA EP y `ORT_CUDA_GEMM_OPTIONS=1`. No se proporcionan cifras de latencia por consulta ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| CodeSage Embed Jina v2 12L (este modelo) | 161 M | 1024 tokens | ONNX (fp32 y fp16 CUDA) | Apache-2.0 | Destilado de Jina v2 base code; Matryoshka `[768, 512, 384, 256]`; pooling y L2 en grafo |
| `jinaai/jina-embeddings-v2-base-code` | 161 M (mismo backbone) | 8192 tokens (según el modelo base; este destilado trunca a 1024) | safetensors / PyTorch | Apache-2.0 | Modelo base del que deriva; sin destilación dual ni Matryoshka entrenado |
| `Qwen/Qwen3-Embedding-8B` | 8 B | no disponible en la información | safetensors | no disponible en la información | Maestro denso usado en la destilación; mucho mayor y más costoso de desplegar |
| `Qwen/Qwen3-Reranker-4B` | 4 B | no disponible en la información | safetensors | no disponible en la información | Maestro cross-encoder usado en la destilación; se usa como reranker, no como embedder |

No se dispone de datos comparativos frente a otros embedders de código (por ejemplo, CodeBERT, GraphCodeBERT o UniXcoder) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se realizó sobre 32 repositorios públicos permisivos en 8 lenguajes concretos (C, C++, Go, JavaScript, PHP, Python, Rust, TypeScript); el rendimiento en otros lenguajes o en dominios muy específicos (código propietario, DSLs, lenguajes de nicho) no está evaluado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de recuperación irrelevante; el modelo es un embedder y no genera texto. Las métricas de miss rate en holdout (0,1750) indican que aproximadamente un 17,5% de las consultas no recuperan el fragmento relevante en top-10 tras reranking.
- Limitaciones de contexto: las entradas se truncan a 1024 tokens, lo que puede perder información en funciones o ficheros largos. El modelo base `jina-embeddings-v2-base-code` soporta contextos mayores, pero este destilado está configurado para 1024 tokens en CodeSage.
- Limitaciones de idioma: la model card no declara idiomas soportados; las consultas de entrenamiento son mayoritariamente en inglés (commits de Git y consultas sintéticas generadas por un modelo Qwen), por lo que el rendimiento en consultas en castellano no está evaluado.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, con las obligaciones habituales de atribución y aviso de licencia. Coincide con la licencia del modelo base y de los maestros.
- Caveats para producción: las métricas de mejora en holdout tienen intervalos de confianza amplios que cruzan el cero en recall@10 (`[-0.0219, +0.0688]`) y MRR (`[-0.0110, +0.0328]`), por lo que la mejora frente al modelo base no es estadísticamente concluyente en ese split. En Dev, el MRR y el NDCG@10 empeoran ligeramente frente al modelo base. El modelo está diseñado para funcionar emparejado con el reranker `IA0x00/codesage-reranker-minilm-l6-header`; su rendimiento standalone es inferior.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Los grafos ONNX están fijados a pooling y normalización L2 internos; no se puede obtener embeddings sin normalizar sin modificar el grafo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IA0x00/codesage-embed-jina-v2-12l
- Modelo base: https://huggingface.co/jinaai/jina-embeddings-v2-base-code
- Maestro denso: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Maestro cross-encoder: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Generador de consultas sintéticas: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct-AWQ
- Reranker recomendado: https://huggingface.co/IA0x00/codesage-reranker-minilm-l6-header
- Repositorio CodeSage: https://github.com/iliaal/codesage
