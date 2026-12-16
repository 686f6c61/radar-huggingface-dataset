# cglab-org/DeepSeek-V4.1-Flash-1017-EXL3-3.07bpw

## Resumen

DeepSeek-V4.1-Flash-1017-EXL3-3.07bpw es una cuantización de precisión mixta en formato EXL3 (3,07 bits por peso) del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1017, publicada por cglab-org. El objetivo es reducir el peso de un modelo de 111.443.364.690 parámetros (unos 111,4 mil millones) hasta 207,68 GiB repartidos en 41 shards de safetensors, de modo que pueda ejecutarse en hardware con memoria unificada muy grande, como dos NVIDIA DGX Spark (256 GiB de memoria unificada), manteniendo una fidelidad de logits alta respecto al modelo BF16 de referencia.

La cuantización conserva componentes críticos en mayor precisión: el cabezal de borrador MTP/DSpark de 3 capas integrado se mantiene a 4 bits y el codificador de visión a 6 bits, mientras que el grueso de los pesos usa EXL3 entero estándar de 3,07 bpw, sin tensores de 2 bits ni de medio bit. El modelo base es un modelo image-text-to-text con arquitectura DeepSeek V4.1, y esta versión está pensada para ejecutarse de forma nativa con WarpGrid, ExLlamaV3 y TensorFold.

Es relevante ahora porque permite servir un modelo de más de 111.000 millones de parámetros con contexto de hasta 8 × 300K tokens en dos nodos DGX Spark mediante RDMA RoCE de doble carril, con decodificación especulativa DSpark, offload asíncrono de KV a SSD de 64 GiB y offload NVMe de MoE frío, manteniendo tasas de 79-104 tok/s en decodificación de un solo usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek V4.1 (transformer, según el modelo base; detalles internos no disponibles) |
| Parametros totales | 111.443.364.690 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 8 × 300K tokens en la configuración de referencia con WarpGrid (contexto máximo del modelo base no disponible) |
| Tipos de cuantizacion | EXL3 entero estándar de 3,07 bpw; cabezal MTP/DSpark a 4 bits; codificador de visión a 6 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (41 shards, 207,68 GiB totales), librería exllamav3 |

## Arquitectura y entrenamiento

Esta ficha describe una cuantización, no un entrenamiento nuevo. El modelo base es deepseek-ai/DeepSeek-V4.1-Flash-1017, un modelo multimodal image-text-to-text de arquitectura DeepSeek V4.1 con 111.443.364.690 parámetros en pesos completos. La model card no detalla la arquitectura interna (número de capas, dimensiones, si es MoE o denso, mecanismo de atención), por lo que esos datos se consideran no disponibles.

La innovación técnica de esta versión es el esquema de cuantización EXL3 de 3,07 bpw con precisión mixta: el cuerpo del modelo se cuantiza con EXL3 entero estándar sin tensores de 2 bits ni de medio bit, mientras que el cabezal de borrador MTP/DSpark de 3 capas se mantiene a 4 bits y el codificador de visión a 6 bits. La cuantización está verificada contra la referencia BF16 con Engram activado sobre 65.536 tokens, con una perplejidad global de 2,333 frente a 2,300 del BF16 (ΔPPL de +0,033), KL(BF16 ‖ Q) de 0,04115 y una tasa de acuerdo top-1 del 94,86 %. En código y matemáticas el acuerdo top-1 sube al 96,31 % y 97,07 % respectivamente. No se dispone de información sobre datos de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional con pipeline image-text-to-text.
- Procesamiento de imágenes mediante el codificador de visión integrado, mantenido a 6 bits.
- Razonamiento matemático y de código, evidenciado por los resultados en AMC_AIME, HumanEval, HumanEval+ y LiveCodeBench.
- Instrucciones complejas: IFEVAL con 98,0 % (avg@3) y CRUXEVAL con 98,0 %.
- Decodificación especulativa integrada mediante el cabezal de borrador MTP/DSpark de 3 capas a 4 bits.
- Contexto muy largo: la configuración de referencia sirve 8 × 300K tokens simultáneamente.
- Soporte de Engram (componente del modelo base, activado en la evaluación de fidelidad).
- Compatibilidad nativa con WarpGrid, ExLlamaV3 y TensorFold.
- Servidor con API compatible con OpenAI en el nodo maestro de la configuración TP=2.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Servicio de inferencia multimodal en clúster reducido: desplegar el modelo en dos NVIDIA DGX Spark con WarpGrid y transporte RDMA RoCE de doble carril, sirviendo una API compatible con OpenAI para consultas de texto e imagen con contexto de hasta 300K tokens por petición.
- Asistencia de código en producción: usar el modelo como backend de autocompletado y revisión de código gracias a los resultados de HumanEval (94,5 %), HumanEval+ (91,5 %) y LiveCodeBench (71,43 %), integrándolo en pipelines de desarrollo mediante la API compatible con OpenAI.
- Razonamiento matemático asistido: aprovechar el 73,33 % en AMC_AIME para resolver problemas matemáticos de competición o verificación de cálculos en entornos educativos y de investigación.
- Procesamiento de documentos extensos con imágenes: combinar el codificador de visión con el contexto de hasta 300K tokens para analizar informes, planos o capturas junto con texto largo en una sola ventana.
- Atención al cliente con historial largo: gestionar conversaciones multi-turno con contexto amplio y capacidad de seguir instrucciones complejas (IFEVAL 98,0 %) en un único despliegue de dos nodos.
- Evaluación de modelos cuantizados: emplear esta versión como referencia de fidelidad de cuantización EXL3 a 3,07 bpw, comparando KL y acuerdo top-1 frente al BF16 en tareas de código, matemáticas y WikiText-2.
- Despliegue con memoria limitada: usar el offload asíncrono de KV a SSD de 64 GiB y el offload NVMe de MoE frío (--cold-moe-pct 10) para mantener el contexto largo sin ampliar la memoria unificada del clúster.

## Benchmarks y rendimiento

Fidelidad de logits frente a BF16 con Engram activado (65.536 tokens):

| Split | BF16 PPL | Quant PPL | ΔPPL | KL(BF16 ‖ Q) | Top-1 Agreement |
|---|---:|---:|---:|---:|---:|
| Overall | 2.300 | 2.333 | +0.033 | 0.04115 | 94.86% |
| Code | 2.670 | 2.660 | -0.010 | 0.01206 | 96.31% |
| Math | 1.503 | 1.516 | +0.013 | 0.03075 | 97.07% |
| WikiText-2 | 2.895 | 2.995 | +0.100 | 0.07406 | 91.82% |

Suite de benchmarks en vivo (gbench, 2× NVIDIA DGX Spark con WarpGrid):

| Benchmark | Score |
|---|---:|
| IFEVAL (avg@3) | 98.0% |
| AMC_AIME (avg@3) | 73.33% |
| CRUXEVAL | 98.0% |
| HumanEval | 94.5% |
| HumanEval+ | 91.5% |
| LiveCodeBench (N=20) | 71.43% |

No se han publicado resultados de MMLU ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 207,68 GiB de pesos en 41 shards de safetensors; la configuración de referencia usa 2× NVIDIA DGX Spark con 256 GiB de memoria unificada.
- GPU recomendadas: NVIDIA DGX Spark (arquitectura sm_121a, compilación con `make -j ARCH=sm_121a`); no se documentan otras GPU compatibles.
- GPU de consumo: no disponible; el tamaño de 207,68 GiB descarta GPU de consumo individuales.
- Opciones de despliegue: WarpGrid (receta `recipes/deepseek/dgx-spark-tp2.sh`), ExLlamaV3 y TensorFold; servidor con API compatible con OpenAI en el rango maestro.
- Paralelismo: TP=2 con Dual-Rail RoCE RDMA entre dos nodos.
- Throughput: 79-104 tok/s en decodificación de un solo usuario; 60,2 tok/s con 8 desarrolladores concurrentes.
- Contexto servido: 8 × 300K tokens con offload asíncrono de KV a SSD de 64 GiB y `--cold-moe-pct 10` para offload NVMe de MoE frío.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-EXL3-3.07bpw | 111,4 B | hasta 8 × 300K en WarpGrid | EXL3 3,07 bpw, safetensors | MIT | Hugging Face (131 descargas) |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (BF16) | 111,4 B | no disponible | BF16 | MIT | Hugging Face (modelo base) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Es una cuantización de 3,07 bpw: la perplejidad en WikiText-2 empeora 0,100 puntos y el acuerdo top-1 baja al 91,82 %, por lo que tareas sensibles a la precisión pueden degradarse respecto al BF16.
- El despliegue de referencia depende de WarpGrid, ExLlamaV3 o TensorFold; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Requiere hardware específico (2× DGX Spark, sm_121a) y configuración RDMA; no cabe en GPU de consumo.
- Los idiomas soportados no están documentados, por lo que no se puede garantizar cobertura multilingüe.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento en tool calling o agentes.
- La licencia MIT se hereda del modelo base; conviene verificar las condiciones del modelo original antes de uso comercial.
- El modelo se publicó el 14 de diciembre de 2026 con 131 descargas y 0 likes; el soporte de la comunidad es limitado.
- La longitud de contexto máxima del modelo base no está documentada; los 8 × 300K corresponden a la configuración de referencia con WarpGrid.

## Enlaces

- Hugging Face: https://huggingface.co/cglab-org/DeepSeek-V4.1-Flash-1017-EXL3-3.07bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- WarpGrid: https://github.com/cglab-public/warpgrid
