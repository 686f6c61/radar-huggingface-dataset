# j4n4/Flux-35B-A3B-CyberAgent

## Resumen

Flux-35B-A3B-CyberAgent es un modelo de lenguaje multimodal (image-text-to-text) especializado en ciberseguridad ofensiva y defensiva, desarrollado por el usuario j4n4. Se trata de un fine-tuning mediante LoRA en BF16 sobre OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una version con ablacion de rechazos del Qwen4-35B-A3B de Qwen. El modelo esta disenado para tareas de red-team, blue-team, pentesting, auditoria de seguridad y tool calling agentico, con soporte de razonamiento en dos modos (rapido y profundo).

La arquitectura es un transformer MoE hibrido con 40 capas que combinan Gated DeltaNet y Qwen Sparse Attention, 256 expertos enrutados con top-8, soporte nativo de vision-lenguaje y una ventana de contexto nativa de 1M tokens. El modelo reporta 56.823 millones de parametros totales en safetensors, de los cuales aproximadamente 3B estan activos por token, e incluye modulos Engram (20.5B) y Multi-Token Prediction (0.86B) para decodificacion especulativa.

Su relevancia actual radica en la combinacion de un contexto muy largo, capacidades agenticas con tool calling nativo en XML, modo de razonamiento hibrido y una especializacion vertical en ciberseguridad, todo bajo licencia Apache 2.0. El modelo se publico el 5 de diciembre de 2026 y cuenta con 0 descargas y 1 like en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (40 capas Gated DeltaNet + Qwen Sparse Attention, 256 expertos enrutados top-8) |
| Parametros totales | 56.823.261.843 (56,82B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1M tokens nativo (configuracion de servicio recomendada de 131.072 tokens en vLLM) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; compatible con cuantizacion via vLLM, SGLang y MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 33 shards, 1.466 tensores); adaptador LoRA PEFT separado en BF16 (r=32, alpha=64, 250 capas lineales, ~154 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE hibrido con 40 capas que alternan Gated DeltaNet y Qwen Sparse Attention, 256 expertos enrutados con enrutamiento top-8 y soporte nativo de vision-lenguaje. La variante Uncensored aplica una ablacion direccional de rango 2 sobre los pesos base para eliminar rechazos. El fine-tuning se realizo con LoRA puro en BF16 (r=32, alpha=64, dropout 0, 38,34M parametros entrenables en 250 modulos lineales que cubren las proyecciones de atencion lineal, atencion dispersa y el experto compartido del MLP de las 40 capas), manteniendo congelados el tower de vision, los 256 expertos enrutados, los modulos Engram y la recurrencia DeltaNet. La fusion se hizo shard a shard de FP32 a BF16 preservando el 100% de los 1.466 tensores originales, incluidos los 31 tensores MTP (858,6M parametros) para decodificacion especulativa y los 128 shards Engram (20,5B parametros).

El entrenamiento utilizo un dataset curado de cinco fuentes con 31.827 muestras y 46,87M tokens, con un 74,5% en modo rapido (reasoning_effort off) y un 25,5% en modo profundo (reasoning_effort high). Las fuentes incluyen cyberstrike-sft-120k (7.500 muestras, 16,53M tokens, cadenas de ataque red-team/cloud/network/appsec), agentic-tool-call-dataset-12k (4.073 muestras, 11,97M tokens, razonamiento multi-turno con tool calls XML), hermes-function-calling-v1 (8.084 muestras, 8,31M tokens), cyber-security (11.500 muestras, 7,42M tokens, Q&A ofensivo/defensivo, triaje CVE, auditoria de codigo) y agent_trajectories (670 muestras, 2,63M tokens, trayectorias filtradas por recompensa de SWE-bench, Terminal-Bench y MCP-Bench). Se aplico tokenizacion nativa con Qwen4ChatEncoder.render_tokens_and_labels, con enmascaramiento de perdida solo en el asistente y batching por longitud sin fugas de estado entre documentos en DeltaNet. El entrenamiento se ejecuto en 1 GPU NVIDIA H200 NVL (141 GB HBM3e) durante 6,02 horas (1.990 pasos, batch efectivo 16, LR coseno 4e-5 con 5% de warmup, adamw_8bit), con una perdida de validacion monotonicamente decreciente de 0,6653 a 0,6236 en las 5 evaluaciones.

## Capacidades

- Generacion de texto y razonamiento en dos modos: rapido (reasoning_effort off) y profundo (reasoning_effort high, con etiquetas think).
- Tool calling nativo en XML de Qwen4, con encadenamiento multi-turno de llamadas a herramientas.
- Comportamiento agentico multi-paso, entrenado con trayectorias de SWE-bench, Terminal-Bench y MCP-Bench.
- Capacidades de ciberseguridad ofensiva y defensiva: red-team, blue-team, pentesting, auditoria de seguridad, triaje de CVE, reglas de deteccion y auditoria de codigo.
- Soporte nativo de vision-lenguaje (pipeline image-text-to-text, tower de vision intacto).
- Razonamiento y generacion de codigo orientados a tareas de seguridad.
- Capacidades multilingues limitadas al ingles.
- Decodificacion especulativa mediante los 31 tensores MTP preservados (compatible con vLLM, SGLang y MLX).
- Modo sin censura (abliterated/uncensored) heredado del modelo base.

## Casos de uso

- Auditoria de seguridad automatizada: el modelo puede analizar codigo y configuraciones en busca de vulnerabilidades, apoyandose en su entrenamiento con Q&A de seguridad y auditoria de codigo, y en su contexto de hasta 1M tokens para revisar repositorios completos en una sola pasada.
- Pentesting asistido: puede generar y encadenar llamadas a herramientas (escaneo, enumeracion, explotacion controlada) mediante tool calling XML, integrandose en frameworks agenticos de red-team.
- Triaje de CVE y respuesta a incidentes: con el modo de razonamiento profundo puede correlacionar descripciones de vulnerabilidades, versiones afectadas y reglas de deteccion para priorizar parches.
- Generacion de reglas de deteccion y firmas: entrenado con datos de blue-team, puede producir reglas SIEM, firmas YARA o reglas Sigma a partir de descripciones de amenazas.
- Agente de operaciones de seguridad (SecOps): con contexto largo y tool calling puede mantener estado a lo largo de investigaciones multi-turno, consultando logs, APIs de ticketing y bases de datos de amenazas.
- Analisis de capturas y documentos tecnicos con vision: al conservar el tower de vision, puede interpretar diagramas de red, capturas de pantalla de paneles o imagenes de trafico para apoyar el analisis.
- Evaluacion de seguridad de pipelines CI/CD: puede integrarse como paso de revision automatizada que detecta patrones inseguros en diffs y sugiere correcciones, con el modo rapido para baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la evolucion de la perdida de validacion durante el entrenamiento (0,6653 en el paso 400 hasta 0,6236 en el paso 1.990), sin comparaciones con MMLU, HumanEval, GSM8K ni otros conjuntos estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB solo para pesos, por lo que se requiere al menos una GPU de 141 GB (H200 NVL) o varias GPU para tensor parallelism.
- GPU recomendadas: NVIDIA H200 NVL (141 GB) para BF16 completo; A100 80 GB o H100 80 GB en configuracion multi-GPU para BF16; cuantizacion necesaria para GPUs consumer.
- Cabe en GPU consumer solo con cuantizacion agresiva (por ejemplo, 4 bits) y aun asi el modelo completo de 56,82B excede la VRAM de una RTX 4090 de 24 GB; seria necesario repartir entre varias GPU o usar cuantizaciones de muy baja precision con degradacion esperada.
- Opciones de despliegue: vLLM (con `--trust-remote-code`, `--reasoning-parser qwen4` y `--max-model-len 131072`), SGLang, Transformers (`Qwen4MoeForConditionalGeneration`), MLX y llama.cpp no confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponible. El entrenamiento reporto un pico de 113,47 GiB de VRAM en una H200 NVL, dato que sirve como referencia de memoria pero no de rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flux-35B-A3B-CyberAgent | 56,82B totales / ~3B activos | 1M nativo | Ciberseguridad, tool calling, vision | Apache 2.0 | Hugging Face (0 descargas) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | No disponible | No disponible | Base sin censura | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | No disponible | No disponible | Proposito general, vision-lenguaje | No disponible | Hugging Face |

La informacion disponible no incluye datos de rendimiento comparativo con estos modelos, por lo que la comparativa se limita a parametros, contexto y licencia. No se dispone de benchmarks publicos que permitan situar el modelo frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo especializado en ciberseguridad ofensiva: puede generar contenido de red-team y explotacion; su uso debe restringirse a entornos autorizados y con supervision legal.
- Modelo abliterated/uncensored: la ablacion de rechazos del modelo base reduce las salvaguardas, lo que incrementa el riesgo de generar contenido danino o inapropiado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en tareas de seguridad, una salida incorrecta (por ejemplo, un CVE o una regla de deteccion inventada) puede tener consecuencias graves.
- Idiomas: solo se declara soporte de ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: aunque el modelo declara 1M tokens nativos, la configuracion de servicio recomendada en vLLM limita a 131.072 tokens, y el entrenamiento se realizo con max_seq_len de 8.192, lo que puede degradar el rendimiento mas alla de esa longitud.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y el modelo base Uncensored puede tener condiciones propias no detalladas en la informacion disponible.
- Madurez: 0 descargas y 1 like en el momento de la ficha; no hay evidencia de uso en produccion ni evaluaciones independientes.
- Dependencia de `trust_remote_code` y de la clase `Qwen4MoeForConditionalGeneration`, lo que exige versiones recientes de Transformers y vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent
- Adaptador LoRA: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-lora
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset cyberstrike-sft-120k: https://huggingface.co/datasets/oyildirim/cyberstrike-sft-120k
- Dataset agentic-tool-call-dataset-12k: https://huggingface.co/datasets/pyromind/agentic-tool-call-dataset-12k
- Dataset hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
