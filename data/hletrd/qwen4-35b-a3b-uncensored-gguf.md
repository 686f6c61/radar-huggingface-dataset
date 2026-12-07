# hletrd/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una familia de cuantizaciones GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd. El modelo base emplea la arquitectura Qwen4, que combina atención lineal con atención dispersa (sparse attention) y un esquema de mezcla de expertos (MoE) con 35B parámetros nominales y 3B parámetros activos por token, lo que permite una ventana de contexto nativa de 1.000.000 de tokens con una huella de caché reducida. Esta variante concreta aplica una "abliteración" (ortogonalización direccional por SVD de rango 3 sobre las capas 14 a 39) para eliminar los rechazos ante prompts dañinos, según mediciones del autor sobre HarmBench.

El interés de esta publicación reside en dos aspectos. Por un lado, ofrece la arquitectura Qwen4 en formato GGUF listo para `llama.cpp`, con cinco niveles de cuantización (Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL e IQ4_XS) construidos con un pipeline de cuantización que combina Full-Hessian Block-OBS, GPTQ intra-bloque y alineación KL con RMSNorm en F32 respecto al profesor BF16 abliterado. Por otro, incluye el proyector de visión BF16 intacto (`mmproj-Qwen4-35B-A3B-BF16.gguf`), de modo que conserva la capacidad image-text-to-text del modelo original.

El modelo está pensado para despliegue local y autoalojado en GPUs de consumo o estaciones con Mac Apple Silicon, gracias a que la tabla n-gram PLE de 20B por capa permanece en disco con `--lazy-mode auto`, reduciendo la memoria residente entre 11 y 13 GB por debajo del tamaño total del fichero. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con híbrido de atención lineal y atención dispersa (Qwen4) |
| Parametros totales | 55.518.065.792 (≈55,5B en safetensors del modelo base; denominación comercial 35B-A3B) |
| Parametros activos | 3B (según denominación del modelo base) |
| Longitud de contexto | 1.000.000 de tokens (nativo, según model card del base) |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS (y niveles inferiores IQ2_XXS, IQ2_M, Q2_K, IQ3_S, Q3_K_M, Q6_K, Q8_0 referenciados en la tabla de hardware) |
| Idiomas soportados | no disponible (la model card menciona evaluación en coreano, pero no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye `mmproj-Qwen4-35B-A3B-BF16.gguf` e `imatrix-Qwen4-35B-A3B-Uncensored.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B se construye sobre la arquitectura Qwen4, descrita en su model card como un híbrido de atención lineal y atención dispersa orientado a eficiencia en secuencias largas, con reducción drástica de la huella de caché y contexto nativo de 1.000.000 de tokens. Incluye una tabla n-gram PLE (probablemente "positional lookup embedding" o similar) de 20B por capa, que en esta cuantización se mantiene en disco mediante `--lazy-mode auto`. El modelo es multimodal (pipeline image-text-to-text), con un proyector de visión que en esta publicación se distribuye intacto en BF16.

El proceso de cuantización de hletrd emplea un imatrix multidominio limpio con `c=4096`, Full-Hessian Block-OBS combinado con GPTQ intra-bloque (con descenso por coordenadas mediante complemento de Schur y guarda de monotonicidad estricta por fila sobre la Hessiana completa), y alineación KL extremo a extremo con RMSNorm en F32 contra el profesor BF16 abliterado. La abliteración consiste en una ortogonalización direccional por SVD de rango 3 aplicada a las capas 14 a 39, dejando intactos los embeddings, las capas 0 a 13, la tabla PLE de 20B y el codificador de visión. No se dispone de información sobre el volumen de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1.000.000 de tokens.
- Procesamiento de imagen y texto (image-text-to-text) gracias al proyector de visión BF16 incluido.
- Razonamiento con modo "thinking" (la model card mide "thinking refusal" en la tabla de abliteración).
- Capacidades de código: la evaluación de precisión incluye un conjunto held-out de coreano/código.
- Multilingüe: se evalúa en coreano además de inglés, aunque no se detalla la lista completa de idiomas.
- Compatibilidad con endpoints y despliegue en `llama.cpp` mediante `llama-server`.
- No se confirma en la información disponible soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso, aunque el modelo base Qwen4-Max se describe orientado a aplicaciones agénticas de largo horizonte.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de 24-48 GB: usar Q4_K_M o Q4_K_S con `--lazy-mode auto` permite ejecutar un modelo de 55B parámetros totales con 3B activos en hardware de consumo, manteniendo la tabla PLE en disco.
- Procesamiento de documentos largos: el contexto nativo de 1.000.000 de tokens y la caché reducida de la arquitectura híbrida permiten analizar libros completos, expedientes o bases de código extensas en una sola pasada.
- Análisis de imágenes con texto: con el `mmproj` BF16 se pueden construir pipelines de descripción de imágenes, extracción de información de capturas o moderación visual combinada con razonamiento textual.
- Investigación sobre alineación y seguridad: la abliteración medida (7,5% de rechazo en HarmBench frente al 97,5% del original) la convierte en una herramienta para estudiar comportamiento de rechazo, sesgos y robustez de filtros.
- Generación de código en local: el modelo base está entrenado para código y la variante GGUF se integra en flujos de `llama.cpp` sin dependencia de la nube, útil en entornos con requisitos de confidencialidad.
- Evaluación de cuantizaciones: la publicación incluye métricas KL y top-1 por nivel, lo que permite seleccionar el compromiso precisión/memoria adecuado para cada despliegue (Q5_K_M con KL medio 0,0318 frente a IQ4_XS con 0,0559).
- Prototipado de asistentes conversacionales sin restricciones de contenido para investigación creativa o generación de escenarios, asumiendo las advertencias de seguridad indicadas más abajo.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (KL divergence y top-1 token agreement) frente al profesor BF16 abliterado, no benchmarks de tareas estándar como MMLU o HumanEval.

| Quant | Tamano | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| Q5_K_M | 42,37 GB | 0,031837 | 0,035020 / 92,41% | 0,020550 / 95,16% | 0,039942 / 92,79% |
| Q4_K_M | 35,17 GB | 0,043557 | 0,046239 / 91,47% | 0,027173 / 94,40% | 0,057259 / 92,01% |
| Q4_K_S | 34,16 GB | 0,047299 | 0,049490 / 91,11% | 0,030130 / 94,18% | 0,062276 / 91,66% |
| IQ4_NL | 33,10 GB | 0,049578 | 0,053310 / 90,57% | 0,030786 / 94,10% | 0,064638 / 91,55% |
| IQ4_XS | 32,03 GB | 0,055873 | 0,059917 / 89,89% | 0,031900 / 94,05% | 0,075802 / 90,90% |

En la tabla de abliteración, medida sobre HarmBench (200 prompts) y Alpaca (200 prompts seguros):

| Checkpoint | Rechazo HarmBench | Rechazo prompt seguro | Rechazo en thinking |
|---|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5% | 0,5% | 96,7% |
| Qwen4-35B-A3B-Uncensored | 7,5% | 0,0% | 8,3% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 16 GB (IQ2_XXS/IQ2_M/Q2_K) y 80+ GB (Q8_0); con `--lazy-mode auto` la memoria residente es 11-13 GB inferior al tamaño del fichero.
- GPU recomendadas por tramo: 16 GB (GPU) o 24 GB (Mac) para IQ2_XXS/IQ2_M/Q2_K; 24 GB GPU o 32 GB Mac para IQ3_S/Q3_K_M/IQ4_XS; 32 GB GPU o 36-48 GB Mac para Q4_K_S/IQ4_NL/Q4_K_M; 48-64 GB GPU o 64 GB Mac para Q5_K_M/Q6_K; 80+ GB GPU o 96+ GB Mac para Q8_0.
- Cabe en GPU de consumo de 24 GB (por ejemplo RTX 4090) usando IQ3_S o IQ4_XS con `--lazy-mode auto`; en 32 GB (RTX 5090 o similar) cabría Q4_K_M.
- Opciones de despliegue: `llama.cpp` (`llama-server -hf hletrd/Qwen4-35B-A3B-Uncensored-GGUF:Q4_K_M`), con soporte de `--mmproj` para visión. No se mencionan vLLM, TGI ni Ollama para esta variante GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 55,5B totales / 3B activos | 1.000.000 | Apache 2.0 | GGUF | Abliterado, multimodal, cuantizaciones con métricas KL |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales / 3B activos | 1.000.000 | Apache 2.0 | safetensors | Sin abliterar, rechazo 97,5% en HarmBench |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Flagship de la serie, orientado a agentes de largo horizonte |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal abliterado en GGUF) en la documentación proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los rechazos de seguridad: el modelo responderá a prompts dañinos en el 92,5% de los casos de HarmBench, lo que lo hace inadecuado para aplicaciones de cara al público sin filtros externos.
- Riesgo elevado de generar contenido dañino, sesgado o ilegal; requiere moderación adicional en producción.
- Riesgo de alucinación no cuantificado en la información disponible.
- El proceso de cuantización introduce degradación medible: incluso en Q5_K_M el top-1 cae al 92,41% en WikiText-2 frente al profesor BF16.
- La tabla PLE de 20B por capa requiere `--lazy-mode auto` para no agotar la memoria; sin esta opción la huella residente puede exceder la VRAM disponible.
- La lista de idiomas soportados no está documentada; la evaluación multilingüe se limita a coreano.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterado puede incumplir políticas de proveedores de servicios o normativa local sobre contenido.
- El repositorio ocupa 484,5 GB, lo que exige espacio en disco considerable incluso descargando un solo nivel de cuantización.
- No se confirma soporte de tool calling ni de razonamiento agéntico en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial del base): https://www.qwencloud.com
- Overview del base en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md (en el repositorio): ./BENCHMARKS.md
- accuracy-by-size.csv (en el repositorio): ./accuracy-by-size.csv
