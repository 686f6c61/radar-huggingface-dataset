# essobi/Qwen3.5-9B-Base-FP8

## Resumen

Qwen3.5-9B-Base-FP8 es una cuantizacion FP8 en bloques de 128x128 del modelo base Qwen3.5-9B-Base, publicada por el usuario essobi. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: el trabajo principal consiste en aplicar cuantizacion dinamica `e4m3fn` a las proyecciones lineales y en calibrar por temperatura las probabilidades resultantes frente al modelo BF16 original.

El modelo cubre la modalidad image-text-to-text (pipeline `image-text-to-text`, clase `Qwen3_5ForConditionalGeneration`) e incorpora un codificador visual propio. Su relevancia practica esta en el peso: el checkpoint completo ocupa 12.4 GB en el repositorio, y la model card cifra la huella en 11.54 GiB frente a 17.98 GiB en BF16, lo que permite servirlo en una unica GPU de 24 GiB manteniendo el encoder visual y el `lm_head` en BF16.

La cifra publicada de parametros completos es de 9.653.104.368. La arquitectura es una mezcla hibrida 3:1 de capas Gated DeltaNet (atencion lineal recurrente) y capas de atencion completa, con un vocabulario de 248.320 tokens. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida 3:1: 24 capas Gated DeltaNet (atencion lineal recurrente) y 8 capas de atencion completa con compuerta; `d_model = 4096`, `d_ff = 12288`; 32 capas totales; envuelta en `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 9.653.104.368 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma oficial; el ejemplo de la model card usa `max_model_len=16384` |
| Tipos de cuantizacion | FP8 en bloques 128x128 (`float8_e4m3fn`, `activation_scheme: dynamic`, `scale_fmt: float` con `weight_scale_inv` en float32); 200 modulos lineales cuantizados; 169 modulos 2D preservados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; compatible con `transformers` y `vLLM` |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atencion en proporcion 3:1. Hay 8 bloques de atencion completa con compuerta (capas 3, 7, 11, 15, 19, 23, 27 y 31) y 24 bloques Gated DeltaNet con estado recurrente. El vocabulario es de 248.320 entradas, con `lm_head` y `embed_tokens` de forma `[248320, 4096]`. Existe ademas un modulo de prediccion multi-token (`mtp.*`, 8 modulos) y un codificador visual (`model.visual.*`, 111 modulos), ambos mantenidos en BF16.

La cuantizacion afecta a 200 proyecciones lineales: `q_proj`, `k_proj`, `v_proj` y `o_proj` en los 8 bloques de atencion completa; `in_proj_qkv`, `in_proj_z` y `out_proj` en los 24 bloques Gated DeltaNet; y `gate_proj`, `up_proj` y `down_proj` en los 32 bloques MLP SwiGLU. Se preservan en BF16, por exclusion explicita en `modules_to_not_convert`, las compuertas `linear_attn.in_proj_a` e `linear_attn.in_proj_b` (48 modulos de forma `[32, 4096]`), que en `vLLM` se empaquetan como `in_proj_ba` de `[64, 4096]`, por debajo del tamano de bloque de 128; el `lm_head` y los embeddings; el encoder visual y el modulo `mtp`. El objetivo declarado es evitar deriva de estado en contexto largo y preservar el rango dinamico de los logits.

Tras la cuantizacion se aplica una calibracion escalar de temperatura ajustada con biseccion convexa de 100 pasos sobre $\beta = 1/T$, minimizando la divergencia KL de vocabulario completo entre el profesor BF16 y el modelo FP8, sobre 1024 tokens retenidos procedentes de 64 secuencias estratificadas tecnicas y de razonamiento. El resultado es $T^* = 1.001119$. No se documenta el entrenamiento del modelo base en esta informacion: los datos de preentrenamiento de Qwen3.5-9B-Base no se detallan.

## Capacidades

- Generacion de texto autoregresiva con arquitectura de contexto largo (atencion lineal recurrente complementada con capas de atencion completa).
- Procesamiento de imagen y texto: el pipeline declarado es `image-text-to-text` e incluye codificador visual en BF16.
- Uso como modelo base: al tratarse de una variante de un modelo preentrenado (no instruct), la interaccion conversacional depende del ajuste posterior del usuario; la etiqueta `conversational` aparece en los tags del Hub.
- Prediccion multi-token mediante el modulo `mtp`, orientada a decodificacion especulativa.
- Despliegue con `vLLM` incluyendo `--enable-lora` y con `transformers`.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- Calibracion de temperatura para reproducir las probabilidades del modelo BF16.
- Razonamiento y generacion de codigo: no disponible de forma especifica (no hay evaluacion publicada en la informacion proporcionada).

## Casos de uso

- Servicio de inferencia multimodal en una GPU de 24 GiB: la huella de 11.54 GiB deja margen para cache KV y lotes concurrentes mientras se mantiene el codificador visual en BF16, evitando la perdida de precision en la parte visual.
- Despliegue textual econonomico en produccion: con `language_model_only=True` se libera aproximadamente 1 GiB de VRAM adicional, util para servidores de solo texto con `max_model_len` de 16.384.
- Ajuste fino con LoRA sobre el modelo cuantizado: `vLLM` admite `--enable-lora` de forma nativa sobre este checkpoint, lo que permite adaptar el modelo a dominios concretos sin reentrenar los pesos base.
- Evaluacion algorítmica reproducida respecto a BF16: el acuerdo de argmax del 97.56% y un recall top-5 del 100% sobre el top-1 del profesor permiten sustituir el BF16 por FP8 en pipelines de generacion con decodificacion greedy sin cambios de resultado en la practica.
- Procesamiento de documentos con imagen: el encoder visual mas un vocabulario de 248k tokens lo hace util para tareas de extraccion de texto y descripcion de documentos, siempre que el ajuste posterior este documentado por el usuario.
- Investigacion sobre cuantizacion: la model card documenta metricas completas de cuantizacion (KL de vocabulario completo, ECE de 15 bins, MAE top-1) que sirven como referencia reproducible para comparar esquemas de cuantizacion.
- Decodificacion especulativa: el modulo `mtp` en BF16 permite implementar o evaluar tecnicas de prediccion multi-token sobre un backbone cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. La model card solo publica metricas de fidelidad de cuantizacion frente al modelo BF16 de referencia:

| Metrica | Sin calibrar (T = 1.0) | Calibrado (T* = 1.001119) | Referencia BF16 |
|---|---|---|---|
| Temperatura ajustada (T*) | 1.000000 | 1.001119 | 1.000000 |
| KL de vocabulario completo (nats) | 0.004513 | 0.004511 | 0.000000 |
| NLL del siguiente token | 1.424970 | 1.424846 | 1.422978 |
| Acuerdo de argmax top-1 con BF16 | 97.56% | 97.56% | 100.00% |
| Recall top-5 del top-1 de BF16 | 100.00% | 100.00% | 100.00% |
| MAE de probabilidad top-1 | 0.014146 | 0.014166 | 0.000000 |
| ECE de 15 bins frente al profesor | 0.001925 | 0.002056 | 0.000000 |

## Requisitos de hardware

- VRAM estimada: 11.54 GiB de huella del checkpoint (12.4 GB en el repositorio) frente a 17.98 GiB en BF16, segun la model card.
- GPU objetivo declarada: una unica GPU de 24 GiB con utilizacion de memoria de 0.85.
- Requisito de arquitectura para `transformers`: SM 8.9 o superior (Ada, Hopper o Blackwell) por el soporte de FP8.
- Cabe en GPU de consumo de 24 GiB; no hay datos para GPUs de 8, 12 o 16 GiB.
- Opciones de despliegue: `vLLM` (con `--enable-lora` y `language_model_only=True` para ahorrar aproximadamente 1 GiB) y Hugging Face `transformers` con `Qwen3_5ForConditionalGeneration`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Base-FP8 (este) | 9.653.104.368 | no disponible (ejemplo con 16.384) | FP8 por bloques 128x128 | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-9B-Base (BF16) | 9.653.104.368 | no disponible | BF16 (17.98 GiB) | Apache-2.0 | Hugging Face, modelo de referencia |
| Otras cuantizaciones de Qwen3.5-9B (GGUF, AWQ, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo base, no instruct: no se garantiza el cumplimiento de instrucciones ni el formato conversacional sin ajuste posterior.
- Repositorio con 0 descargas y 0 likes y creado y actualizado en el mismo dia (27 de diciembre de 2026): no existe evidencia de validacion por la comunidad.
- Los datos de fidelidad se calcularon sobre 1024 tokens y 64 secuencias de validacion; no hay evaluaciones de tareas downstream que confirmen la calidad.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no cuantificado en esta informacion.
- Deriva de estado en contexto largo: la propia model card identifica este riesgo en las compuertas de Gated DeltaNet, mitigado manteniendo `in_proj_a` e `in_proj_b` en BF16, pero no cuantificado.
- La calibracion solo cambia ligeramente las metricas (KL 0.004513 a 0.004511): la mejora practica es marginal, y la temperatura debe multiplicarse por 1.001119 para probabilidades calibradas.
- Requiere hardware SM 8.9 o superior para la ruta de `transformers`; GPUs anteriores no pueden usar esta cuantizacion.
- Idioma: no se documentan idiomas soportados.
- Restricciones de licencia: Apache-2.0, sin restriccion comercial aparente, pero hereda las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/essobi/Qwen3.5-9B-Base-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Fichero de calibracion referenciado en la model card: https://huggingface.co/essobi/Qwen3.5-9B-Base-FP8/blob/main/calibration.json
