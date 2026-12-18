# FoxSleeper/Qwen4-35B-A3B-Unbound-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Unbound-oQ4e-mtp es una conversión cuantizada en formato MLX (oQ4e: cuantización mixta de precisión mejorada de oMLX, con MTP y mHC en BF16 sin pérdida) del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.4, que a su vez es un fine-tuning de Qwen/Qwen4-35B-A3B. Lo publica el usuario FoxSleeper y está pensado para ejecutarse en Apple Silicon mediante la librería oMLX.

El modelo conserva la arquitectura MoE de Qwen4 con 35B parámetros totales y 3B activos, añade una cabeza MTP (multi-token prediction) y separa las conexiones hiper (mHC) en un shard BF16 dedicado. La cuantización oQ4e reduce el peso en memoria a unos 35,7 GB (33,2 GiB) con la tabla n-gram en memoria, o 22,9 GB (21,3 GiB) si se activa el offload a SSD de la tabla PLE n-gram.

Es relevante porque permite ejecutar un MoE de 35B con capacidades de visión, tool calling y razonamiento multi-paso en equipos Apple Silicon con memoria unificada, manteniendo las capas mHC en BF16 exacto y ofreciendo packs mHC conmutables (oQ8, oQ6, oQ4) para ajustar el equilibrio entre precisión y tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y conexiones hiper (mHC); codificador de visión incluido |
| Parametros totales | 35B (A3B: 3B activos por token) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (mixta, 4-bit base con capas promovidas a 8-bit), tabla PLE n-gram en affine 4-bit grupo 32, mHC en BF16 (packs alternativos oQ8/oQ6/oQ4 en affine group 64) |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), shards model-00001..00006, model-mhc, model-ngram-00001..00003 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE de Qwen4 (etiqueta qwen4_moe) con 40 capas de backbone, 35B parámetros totales y 3B activos. Incluye una cabeza MTP (multi-token prediction) para decodificación especulativa, un codificador de visión en BF16 y 334 tensores mHC (hyper_connection: attn_hyper_connection, mlp_hyper_connection y hyper_connection_mixer) que en esta conversión se mantienen en BF16 sin pérdida en un shard propio (355,70M parámetros, 711,39 MB). La tabla PLE n-gram (128 shards de embedding, 385 tensores, 12,8 GB en affine 4-bit grupo 32) se separa en shards dedicados y puede quedar en SSD con el offload de oMLX.

El entrenamiento original corresponde al fine-tuning nokeepai/Qwen4-35B-A3B-Unbound v1.4 sobre Qwen/Qwen4-35B-A3B; no se dispone de datos sobre el número de tokens, composición del dataset ni si hubo RLHF o DPO. La conversión aplica una barrida de sensibilidad en streaming sobre 40 capas, una matriz de importancia adaptativa oQe de 384 × 512 (99,952 % de cobertura de expertos activos) y refinamiento MACaQ del código Hessian sobre 483 tensores cuantizados, con una reducción del error Hessian del -8,59 %. El modelo upstream es uncensored, sin capa de rechazo añadida.

## Capacidades

- Generación de texto y razonamiento multilingüe (en, zh y multilingüe).
- Comprensión de imagen y texto (pipeline image-text-to-text, codificador de visión en BF16).
- Uso de herramientas y llamadas a funciones: 91,7 % en Tool-Eval-Bench según la model card.
- Razonamiento multi-paso con modo de pensamiento de esfuerzo variable (high-effort y low-effort) y preguntas de aclaración en peticiones ambiguas (15/23).
- Generación de código: 73/150 resoluciones en LiveCodeBench en modo low-effort con un 13 % menos de tokens de pensamiento high-effort.
- Decodificación especulativa mediante cabeza MTP.
- Modelo sin censura (uncensored), sin capa de rechazo.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan Python incluido en el repositorio (tokenization_qwen4.py, processing_qwen4.py, encoding_qwen4.py).

## Casos de uso

- Asistente de código local en Apple Silicon: el modelo puede integrarse en flujos de edición de código con tool calling (91,7 % en Tool-Eval-Bench) y decodificación especulativa MTP, ejecutándose en un Mac con memoria unificada sin GPU dedicada.
- Agentes multi-paso con herramientas: su capacidad de razonamiento multi-paso y de formular preguntas de aclaración (15/23 en peticiones ambiguas) lo hace adecuado para agentes que deben pedir confirmación antes de ejecutar acciones.
- Atención al cliente multilingüe: soporta inglés, chino y otros idiomas, con ventana de contexto no disponible en la documentación; adecuado para conversaciones multi-turno en mercados bilingües.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados junto con texto.
- Prototipado de investigación en MoE y cuantización: la separación modular en shards (backbone, mHC, PLE n-gram) y los packs mHC conmutables (oQ8, oQ6, oQ4) permiten estudiar el impacto de la precisión de las conexiones hiper sin duplicar los ~35 GB de pesos.
- Generación de contenido sin restricciones de rechazo: para casos donde se necesita un modelo sin capa de censura, como análisis de seguridad o redacción creativa sin filtros, con las advertencias legales y éticas correspondientes.
- Evaluación de despliegue en memoria limitada: con SSD N-gram Offload en oMLX, el modelo cabe en 22,9 GB (21,3 GiB), lo que permite probarlo en equipos Apple Silicon de gama alta con 32 GB o más.

## Benchmarks y rendimiento

Datos publicados en la model card para la versión v1.4 del modelo base (no se especifica el conjunto de evaluación completo ni los modelos de comparación):

| Benchmark | Resultado | Nota |
|---|---|---|
| Tool-Eval-Bench | 91,7 % | Sube desde 87,0 % en la versión anterior |
| MMLU | 81,3 % | Sube desde 77,7 % |
| LiveCodeBench (low-effort) | 73/150 | +9 resoluciones, 13 % menos tokens high-effort |
| Preguntas de aclaración | 15/23 | Frente a 11/23 en la versión anterior |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,7 GB (33,2 GiB) con la tabla n-gram en memoria; 22,9 GB (21,3 GiB) con SSD N-gram Offload en oMLX. La caché KV y los buffers de ejecución se suman a estas cifras.
- GPU recomendadas: Apple Silicon con memoria unificada (el formato MLX está orientado a chips Apple M-series); no se indican GPU NVIDIA en la documentación.
- Cabe en consumer GPU: no aplica directamente, ya que el formato es MLX para Apple Silicon; en equipos Apple se requiere al menos 32 GB de memoria unificada para el modo con offload y más para el modo completo.
- Opciones de despliegue: oMLX (recomendado, con SSD N-gram Offload y kernel Metal hc_fused), mlx-vlm, mlx-lm y LM Studio; los shards están prefijados con model- para carga nativa sin cambios de configuración.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-oQ4e-mtp (este) | 35B totales / 3B activos | no disponible | MMLU 81,3 %, Tool-Eval-Bench 91,7 % | apache-2.0 | Hugging Face (MLX) |
| nokeepai/Qwen4-35B-A3B-Unbound v1.4 | 35B / 3B | no disponible | Mismos resultados (es el modelo base) | apache-2.0 | Hugging Face (BF16) |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo uncensored: no tiene capa de rechazo, por lo que puede generar contenido inapropiado o peligroso; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación habitual en modelos de lenguaje; los benchmarks publicados no cubren tasas de alucinación.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python del repositorio, lo que implica revisar y confiar en esos archivos antes de cargar el modelo.
- Idiomas: la documentación solo declara inglés, chino y multilingüe sin detallar cobertura; el rendimiento en castellano no está verificado.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con ventanas largas.
- Orientado a MLX/Apple Silicon: no se documenta soporte para CUDA, vLLM ni llama.cpp.
- La memoria necesaria (22,9–35,7 GB más caché KV) limita el despliegue a equipos con memoria unificada elevada.
- El tamaño del repositorio (94,9 GB) incluye packs mHC alternativos y shards adicionales; la descarga completa no es necesaria para el uso por defecto.
- Licencia Apache 2.0: permite uso comercial, pero el modelo upstream uncensored puede conllevar responsabilidades legales según la jurisdicción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FoxSleeper/Qwen4-35B-A3B-Unbound-oQ4e-mtp
- Modelo base (fine-tuning BF16): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Changelog del modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/main/docs/CHANGELOG.md
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- oMLX (repositorio): https://github.com/jundot/omlx
- Script de intercambio de shard mHC: repro/swap_mhc.py (incluido en el repositorio del modelo)
