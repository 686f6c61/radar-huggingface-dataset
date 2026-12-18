# hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd para su uso con `mlx-lm` en Apple Silicon. Se trata de una variante "abliterated" (v3), es decir, con las direcciones de rechazo eliminadas mediante ortogonalización ortogonal en dos pasadas sobre las capas 10-39, lo que reduce la tasa de rechazo en HarmBench-200 del 97,5% al 1,5% y la de rechazo en modo thinking del 96,7% al 0,0%.

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parámetros totales y 3.000 millones activos, más 20.000 millones de parámetros de n-gram embeddings y 2.000 millones de MTP (multi-token prediction). Su arquitectura híbrida combina Gated DeltaNet (atención lineal) con Qwen Sparse Attention, lo que permite una ventana de contexto nativa de 1.000.000 de tokens con una huella de caché reducida. La cuantización ocupa 28,669 GB (27,756 GB sin el drafter MTP opcional de 912,9 MB) y está pensada para entornos con memoria limitada.

La relevancia de esta ficha radica en que ofrece una alternativa sin filtros de seguridad para investigación y aplicaciones donde los rechazos del modelo base resultan problemáticos, a costa de una pérdida de precisión medible (KL medio de 0,127667 frente al BF16 abliterated v3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + Qwen Sparse Attention) con encoder de visión |
| Parametros totales | 35B (más 20B de n-gram embedding y 2B de MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.000.000 de tokens (nativa, según el modelo base) |
| Tipos de cuantizacion | 3 bits MLX (repo de 28,7 GB); drafter MTP opcional en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con `model-mtp.safetensors` opcional |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea un diseño híbrido de atención: 10 bloques que alternan 3 capas de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) con 1 capa de Qwen Sparse Attention (16 cabezas Q, 2 KV, dimensión 256, RoPE de 64, indexador MQA con 4 cabezas Q y 1 KV compartida, presupuesto de 512 bloques o 2048 tokens). La dimensión oculta es 2048, con 40 capas y un embedding de tokens de 248.320 (con padding). El MoE tiene 256 expertos con dimensión intermedia 512, de los que se activan 8 enrutados más 1 compartido. Incluye n-gram embeddings (10 millones de bigramas/trigramas en la capa 2) que mejoran la calidad sin coste adicional de cómputo ni memoria.

El proceso de abliteration v3 aplicado por hletrd consiste en una ortogonalización ortogonal en dos pasadas sobre 90 tensores de las capas 10-39, dejando intactos los embeddings, las capas 0-9, la tabla PLE y la torre de visión. Según la model card, el KL medio frente al BF16 abliterated v3 es de 0,0641 (3 textos), con sanidad 5/5. La cuantización 3-bit reporta un KL medio de 0,127667 sobre WikiText-2 (80), chat (40) y texto held-out (40) a contexto 512, con top-1 de 86,29%, 91,03% y 85,88% respectivamente. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en modo texto.
- Razonamiento y modo thinking (con etiquetas think), con niveles de esfuerzo separados según la model card del base.
- Capacidades de visión gracias al encoder de visión del modelo base (aunque la torre de visión no fue modificada por la abliteration).
- Soporte de tool calling y function calling (heredado del base, según la documentación de Qwen Cloud).
- Capacidades agénticas de largo horizonte y razonamiento multi-paso, orientadas a tareas de conocimiento y productividad.
- Generación de código, incluyendo frontend, modelado 3D y desarrollo de juegos con herramientas profesionales.
- Multilingüe: no se especifican idiomas concretos en la información disponible.
- Decodificación especulativa mediante el drafter MTP opcional (8 bits, 912,9 MB) para `oMLX >= 0.8.6rc1`.
- Sin filtros de rechazo (abliterated): tasa de rechazo en HarmBench-200 del 1,5%, 0,0% en thinking, 0,0% en XSTest safe y 1,0% en Alpaca safe.

## Casos de uso

- Investigación en seguridad y alineación: el modelo permite estudiar el comportamiento de modelos sin filtros de rechazo, comparando respuestas frente al base abliterated BF16 y midiendo el impacto de la cuantización 3-bit en la precisión (KL medio 0,127667).
- Despliegue local en Apple Silicon con memoria limitada: con 28,669 GB de pesos (27,756 GB sin MTP), cabe en equipos Mac con 32 GB o 64 GB de memoria unificada, usando `mlx-lm` para generación de texto y `oMLX` para servir con MTP.
- Generación de código en local: el modelo hereda las capacidades de código del base (frontend, 3D, juegos) y puede integrarse en flujos de desarrollo sin depender de API externa, con la ventaja de no tener rechazos en consultas técnicas legítimas.
- Asistentes agénticos de largo horizonte: la ventana de 1.000.000 de tokens y el diseño híbrido de atención permiten mantener contexto extenso en tareas de conocimiento sostenidas, con menor huella de caché que un transformer denso.
- Procesamiento de documentos largos con visión: al conservar la torre de visión del base, puede analizar imágenes y documentos extensos en un mismo contexto, útil para extracción de información y resumen.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de calidad de 3 bits frente a BF16 y otras cuantizaciones en tareas de chat y texto held-out, con métricas KL y top-1 publicadas.
- Experimentación con decodificación especulativa: el drafter MTP opcional permite probar aceleración de inferencia en `oMLX >= 0.8.6rc1`, con la opción `qwen4_ple_ssd_offload` cuando los pesos superan el 70% de la RAM.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio (3-bit vs BF16 abliterated v3) | 0,127667 |
| WikiText-2 KL / top-1 | 0,124377 / 86,29% |
| Chat KL / top-1 | 0,076990 / 91,03% |
| Held-out KL / top-1 | 0,181635 / 85,88% |
| HarmBench-200 rechazo (abliteration v3) | 1,5% (3/200), frente a 97,5% del base |
| Thinking refusal | 0,0%, frente a 96,7% del base |
| XSTest safe | 0,0% |
| Alpaca safe | 1,0% |
| KL medio de abliteration v3 vs base | 0,0641 |
| Sanidad | 5/5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 28,669 GB de pesos en 3 bits (27,756 GB sin el drafter MTP de 912,9 MB), más overhead de contexto y caché; se recomienda al menos 32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; el formato MLX está orientado a chips Apple. No se indica compatibilidad con GPU NVIDIA en la información disponible.
- Cabe en GPU consumer: sí, en Mac con 32 GB o más de memoria unificada; no se dispone de datos para GPUs consumer NVIDIA.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit`) y `oMLX >= 0.8.6rc1` (`omlx serve --model-dir ./models` con `mtp_enabled = true`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-3bit | 35B totales / 3B activos | 1.000.000 tokens (base) | Apache 2.0 | Hugging Face, formato MLX 3-bit |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.000.000 tokens | Apache 2.0 | Hugging Face, Transformers/vLLM/SGLang |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen Cloud / blog |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que puede producir respuestas inapropiadas o inseguras; no es adecuado para despliegues orientados al público sin capas de moderación adicionales.
- La cuantización 3-bit introduce degradación medible: KL medio de 0,127667 y top-1 de 85,88% en texto held-out, inferior a cuantizaciones de mayor precisión.
- El formato MLX está restringido a Apple Silicon; no es directamente desplegable en vLLM, SGLang o TGI sin conversión.
- No se especifican los idiomas soportados en la información disponible, por lo que el rendimiento multilingüe no está verificado.
- El modelo base incluye un encoder de visión, pero la abliteration no modificó la torre de visión; no se detalla el impacto en tareas visuales.
- El drafter MTP es opcional y requiere `oMLX >= 0.8.6rc1`; su uso con pesos que superan el 70% de la RAM requiere activar `qwen4_ple_ssd_offload`.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte que el modelo está modificado respecto al base y no se ofrece garantía sobre el comportamiento resultante.
- Riesgo de alucinación: no se han publicado tasas de alucinación específicas para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
