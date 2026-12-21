# Atlas3D/JEV-27B-VL-FP8

## Resumen
JEV-27B-VL-FP8 es un checkpoint cuantizado en FP8 del modelo multimodal `autotrust/JEV-27B-VL` (redirigido a `autotrust/AutoTrust-Decider-Pro-Vision-27B`), publicado por Atlas3D bajo licencia Apache-2.0. El modelo base deriva de `Qwen/Qwen3.8-27B` y esta orientado a tareas de decision multimodal (System 1) con entrada de imagen y texto, empaquetado para su despliegue en vLLM sobre GPUs NVIDIA con soporte nativo de FP8 (Ada, Hopper o Blackwell).

La cuantizacion aplica `FP8_DYNAMIC` (W8A8, `compressed-tensors`, pesos simetricos de 8 bits por canal y activaciones dinamicas por token) a 256 capas Linear del modelo de lenguaje (192 MLP y 64 de atencion completa), manteniendo en BF16 la torre visual, las capas de atencion lineal, `embed_tokens`, `lm_head`, MTP y el adaptador de decision JEV. El resultado reduce el tamano indexado de pesos de 51,75 GiB (BF16) a 34,25 GiB, un 34 % menos, con una paridad reportada por el autor de 299/308 (97,1 %) de coincidencia en la opcion elegida frente al modelo en BF16.

Su relevancia actual radica en que permite servir un modelo de 27B con vision en GPUs de menor VRAM que la version BF16 sin cuantizar a 4 bits, manteniendo una fidelidad de decision superior segun el autor, a cambio de requisitos estrictos de hardware (solo FP8 nativo) y de una pila de software fijada a versiones concretas de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.8-27B, con atencion completa y capas de atencion lineal (hibrida), torre visual y MTP |
| Parametros totales | 27B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8_DYNAMIC (W8A8, `compressed-tensors`, pesos simetricos 8 bits por canal, activaciones dinamicas por token); resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (10 shards + `model_mtp.safetensors` + `adapter_vllm/adapter_model.safetensors`) |

## Arquitectura y entrenamiento
El modelo base es un transformer multimodal de 27B derivado de Qwen3.8-27B, con una torre visual y una mezcla de capas de atencion completa y de atencion lineal, ademas de un modulo MTP (multi-token prediction). Sobre ese backbone, el proyecto JEV incorpora un adaptador de decision (`adapter_vllm/`) y una cabeza de decision (`decision_head.json`) que implementan una API de decision de un solo paso (System 1) con entradas `{kind, state, question, options}`.

Esta version FP8 no reentrena el modelo: aplica `llm-compressor` 0.14.0 con receta `FP8_DYNAMIC` sobre 256 modulos Linear del modelo de lenguaje (192 MLP repartidos en 64 capas y 64 de atencion completa en 16 capas `full_attention`), dejando sin cuantizar 357 entradas (torre visual, atencion lineal, embeddings, `lm_head` y MTP). No se refit el fichero `calibration.json` (copiado sin cambios del BF16, ajustado sobre 10.954 filas) y la receta no requiere datos de calibracion (`requires_calibration_data: false`). No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto y decision multimodal imagen-texto (pipeline `image-text-to-text`).
- Modo de decision System 1 de un solo paso via `POST /v1/decide` con `{kind, state, question, options}` y hasta 16 opciones (segun el autor, >16 opciones no esta benchmarkeado).
- Soporte de LoRA en vLLM (`--enable-lora`, `--max-lora-rank 32`) con el adaptador `jev-decision` incluido.
- Prefix caching y `mamba-cache-mode align` para las capas de estado (atencion lineal).
- MTP (multi-token prediction) incluido en el checkpoint (`model_mtp.safetensors`), aunque su aceptacion y velocidad no estan benchmarkeadas.
- Generacion de texto libre System 2: no benchmarkeada en este repositorio.
- Tool calling / function calling: no disponible en la informacion.
- Capacidades de agente multi-paso: no disponibles en la informacion.
- Idiomas soportados: no disponible.

## Casos de uso
- Enrutado y clasificacion de decisiones en produccion: el endpoint `/v1/decide` permite enviar un estado y una pregunta con opciones discretas y obtener una eleccion con probabilidades, adecuado para sistemas de triaje o seleccion de accion en pipelines donde se necesita baja latencia y una salida estructurada.
- Moderacion o revision multimodal asistida: al aceptar imagen y texto, el modelo puede evaluar capturas, documentos o imagenes junto con una pregunta y un conjunto de opciones, usando la torre visual en BF16 para preservar la fidelidad de la percepcion.
- Sistemas de soporte a la decision con LoRA especifico: el adaptador `jev-decision` puede cargarse como LoRA en vLLM, permitiendo servir el modelo base y el adaptador de decision en el mismo proceso y cambiar de tarea sin recargar pesos.
- Despliegue en GPUs Hopper o Ada con VRAM limitada: con 34,25 GiB de pesos indexados (34,67 GiB con adaptador), cabe en una H100 80GB o en una L40S 48GB con margen para caches KV/Mamba, algo inviable con el BF16 de 51,75 GiB en GPUs de 48GB.
- Evaluacion comparativa de cuantizacion FP8 frente a BF16: el repositorio incluye `quantization_run.json` con hashes del checkpoint fuente y receta, util para reproducir el proceso y medir la deriva de decisiones (9/308 cambios reportados).
- Servicio de inferencia con vLLM en entornos con versiones fijadas: util en equipos que ya operan con vLLM 0.30.1rc1, torch 2.14 y transformers 5.17 y quieren incorporar un modelo multimodal cuantizado sin cambiar su stack.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente metricas internas de paridad de decision frente al BF16:

| Metrica | Valor |
|---|---|
| Coincidencia en opcion top (System 1) | 299/308 (97,1 %) |
| Cambios de opcion top | 9/308 (2,9 %) |
| Desplazamiento maximo de probabilidad | 0,061 |
| Escenarios de sanity | 6/6 |
| Tamano indexado de pesos | 34,25 GiB (36.778.293.216 bytes) |
| Tamano con adaptador | 34,67 GiB (37.229.794.992 bytes) |
| Reduccion frente a BF16 | ~34 % (51,75 GiB -> 34,25 GiB) |

No hay datos de throughput, latencia, VRAM pico ni aceptacion de MTP.

## Requisitos de hardware
- GPU obligatoria con soporte nativo de FP8: NVIDIA Ada (L40S, RTX 4090), Hopper (H100, H200) o Blackwell. GPUs anteriores a Ada no son compatibles.
- VRAM minima estimada: 34,25 GiB solo de pesos indexados (34,67 GiB con el adaptador LoRA), mas caches KV y Mamba. El autor no mide el headroom de VRAM en tiempo de ejecucion.
- GPU recomendadas: H100 80GB, H200, L40S 48GB o B200. En RTX 4090 24GB no cabe el checkpoint completo en una sola GPU.
- Opciones de despliegue: vLLM 0.30.1rc1.dev557+gf7999d2e4 con torch 2.14.0, transformers 5.17.0, llmcompressor 0.14.0 y compressed-tensors 0.19.0. El script `serve_decide.py` incluido engancha `vllm.entrypoints.launchers.api_server.entry`, por lo que la compatibilidad con otras versiones de vLLM, CUDA o driver no esta establecida.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Atlas3D/JEV-27B-VL-FP8 | 27B (no verificado) | FP8 W8A8 + BF16 en vision/linear_attn | no disponible | Apache-2.0 | Requiere GPU FP8 nativa; API de decision System 1 |
| autotrust/JEV-27B-VL (BF16) | 27B | BF16 | no disponible | Apache-2.0 | 51,75 GiB de pesos; referencia de paridad |
| Qwen/Qwen3.8-27B | 27B | BF16 | no disponible | no disponible | Modelo base del que deriva la familia |

No se dispone de datos de benchmarks comparativos con otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Incompatible con GPUs anteriores a Ada, Hopper o Blackwell: no hay fallback a BF16 en el mismo checkpoint.
- No es bit-identico al BF16: 9 de 308 decisiones System 1 cambiaron de opcion top, con desplazamientos de probabilidad de hasta 0,061.
- `calibration.json` se copio sin refit desde el BF16, por lo que la calibracion de probabilidades en FP8 no esta verificada; no se ha medido el error ECE/KL posterior a la cuantizacion.
- El `serve_decide.py` incluido (9.599 bytes, protocolo `jev27-bare-v1`) es una version antigua frente al script upstream de 23.030 bytes y omite parametros de `/v1/decide` como `strategy`, `thinking` adaptativo, `threshold`, `chat_template_kwargs`, `reasoning_effort`, `think_budget`, `return_reasoning` y `debug`.
- No estan benchmarkeados: generacion libre System 2, paridad independiente de imagen y video, elecciones con mas de 16 opciones, aceptacion y velocidad de MTP, throughput, latencia y VRAM pico.
- El harness de evaluacion, los 308 estados de decision, los 6 escenarios de sanity, los logs y el modelo de GPU usado no estan en el repositorio, por lo que las metricas de paridad no son reproducibles directamente.
- La pila de software esta fijada a versiones concretas (vLLM 0.30.1rc1, torch 2.14, transformers 5.17); otras combinaciones no estan validadas.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue sin verificar.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplicar las precauciones habituales en produccion.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y los artefactos upstream pueden tener condiciones adicionales no detalladas aqui.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Atlas3D/JEV-27B-VL-FP8
- Modelo base: https://huggingface.co/autotrust/JEV-27B-VL
- Redireccion del modelo base: https://huggingface.co/autotrust/AutoTrust-Decider-Pro-Vision-27B
- Modelo origen de la familia: https://huggingface.co/Qwen/Qwen3.8-27B
