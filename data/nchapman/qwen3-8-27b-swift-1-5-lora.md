# nchapman/Qwen3.8-27B-Swift-1.5-LoRA

## Resumen

Qwen3.8-27B-Swift-1.5-LoRA es un adaptador LoRA de rango 64 en BF16 publicado por el usuario nchapman que reproduce, sobre el modelo base Qwen/Qwen3.8-27B, las mejoras de post-entrenamiento del modelo ukisai/Swift-1.5-Qwen3.8-27b. El adaptador se obtiene mediante una descomposición SVD de la diferencia de pesos entre el modelo Swift-1.5 y el base, aplicada a las 400 proyecciones lineales del bloque de lenguaje. El objetivo es distribuir las mejoras de razonamiento y eficiencia de tokens de Swift-1.5 como un complemento ligero y apilable sobre el modelo base oficial o sobre checkpoints cuantizados.

El adaptador pesa 435 millones de parámetros (1,7 GB en el repositorio) y no modifica la torre de visión (`model.visual.*`), el módulo MTP ni las capas de normalización. La model card reporta que la reconstrucción conserva entre el 93,3 % y el 95,7 % de los pesos dentro de un ULP de BF16 respecto al modelo Swift-1.5 original, con una divergencia KL de trayectoria de 0,00294 nats frente a los 0,02092 nats del base.

Es relevante porque permite aplicar mejoras de post-entrenamiento sin necesidad de reentrenar ni de servir un checkpoint completo, y porque se ofrece en formato PEFT (safetensors) y en GGUF F16 para llama.cpp, lo que facilita su integración en pipelines existentes con vLLM, transformers o llama-server. La licencia es la Swift Open License 1.0, heredada del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.8-27B; rango 64, BF16 |
| Parametros totales | 435.159.040 (adaptador); modelo base no disponible en la informacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (adaptador); GGUF F16 para llama.cpp; compatible con checkpoints cuantizados del base en vLLM/transformers |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (otra) |
| Formato de pesos | safetensors (adapter_model.safetensors) y GGUF (Qwen3.8-27B-Swift-1.5-LoRA.gguf) |

## Arquitectura y entrenamiento

El adaptador no se entrena desde cero: se construye mediante una descomposición SVD de rango 64 de la diferencia ΔW = W_Swift-1.5 − W_Qwen3.8-27B sobre las 400 proyecciones lineales del modelo de lenguaje. La model card indica que el modelo fuente Swift-1.5 fue post-entrenado con actualizaciones de bajo rango (r ≈ 32–40) concentradas en las proyecciones de atención y MLP, dejando intactas la torre de visión, el módulo MTP y las normas. La reconstrucción con r=64 captura el 85,96 % de la energía espectral en `self_attn`, el 87,97 % en `mlp` y solo el 14,12 % en `linear_attn`, lo que sugiere que las mejoras de Swift-1.5 se concentran en atención y MLP más que en las capas de atención lineal.

El adaptador incluye una plantilla de chat propia (`chat_template.jinja`) que debe cargarse desde el repositorio LoRA para reproducir el comportamiento de Swift-1.5. El GGUF incluido aplica la permutación de cabezas V de GatedDeltaNet sobre `attn_qkv`, `attn_gate` y `ssm_out`, lo que indica que el modelo base emplea una arquitectura híbrida con componentes de atención lineal tipo GatedDeltaNet. No se detallan en la información proporcionada los volúmenes de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el post-entrenamiento original de Swift-1.5.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), orientado a eficiencia de tokens.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), ya que el modelo base es multimodal y el adaptador no modifica la torre de visión.
- Razonamiento multi-paso y tareas de codificación y matemáticas, según los conjuntos de evaluación empleados en la model card (8 tareas de coding/math/reasoning).
- Conversación multi-turno (`conversational`).
- Compatibilidad con tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Integración con llama.cpp mediante GGUF F16 y con vLLM mediante `--enable-lora --max-lora-rank 64`, lo que permite apilarlo con otros adaptadores.

## Casos de uso

- Servicio de inferencia con vLLM sobre el base oficial: cargar el adaptador con `--enable-lora --max-lora-rank 64` permite aplicar las mejoras de Swift-1.5 sin duplicar el checkpoint completo, útil cuando se sirven varias variantes del mismo modelo base.
- Despliegue en llama.cpp sobre un GGUF cuantizado (por ejemplo `unsloth/Qwen3.5-27B-GGUF:UD-Q4_K_XL`): el adaptador F16 se aplica con `--lora` y `-ngl 99`, lo que reduce el coste de almacenamiento frente a servir un checkpoint post-entrenado completo.
- Experimentación con eficiencia de tokens: el adaptador reproduce el comportamiento de Swift-1.5 en cuanto a tokens de pensamiento, lo que permite medir el ahorro de tokens en producción sin cambiar de modelo base.
- Evaluación comparativa de post-entrenamientos: al ser un adaptador apilable, se puede combinar con otros LoRA para estudiar la interacción entre mejoras de razonamiento y otras capacidades.
- Tareas multimodales de imagen y texto: al no modificar la torre de visión, se puede usar sobre el base Qwen3.8-27B para tareas image-text-to-text manteniendo las mejoras de razonamiento del adaptador.
- Investigación en reconstrucción de pesos: el repositorio documenta métricas de energía espectral y error relativo por familia de módulos, lo que sirve como referencia para estudiar la fidelidad de descomposiciones SVD de bajo rango en modelos grandes.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K). Reporta métricas de verificación de reconstrucción frente al modelo Swift-1.5, evaluadas en bfloat16 sobre una NVIDIA H100 NVL con 64 prompts (56 de `mlabonne/harmless_alpaca` `test[:56]` más 8 tareas de coding/math/reasoning) y 2560 tokens de trayectoria forzada por el profesor:

| Métrica | Base Qwen3.8-27B | Base + Swift-1.5-LoRA (r=64) | Objetivo Swift-1.5 |
|---|---:|---:|---:|
| Divergencia KL de trayectoria (2560 tokens) | 0,02092 nats | 0,00294 nats (7,1x menor) | 0,00000 nats |
| Acuerdo top-1 de token en trayectoria | 95,70 % | 98,28 % | 100,00 % |
| Divergencia KL de prefill (64 prompts) | 0,05325 nats | 0,00571 nats (9,3x menor) | 0,00000 nats |
| Acuerdo top-1 de token en prefill | 98,44 % | 100,00 % | 100,00 % |
| Similitud coseno de logits | 0,994361 | 0,998850 | 1,000000 |
| Tokens de pensamiento medios antes de la etiqueta think (max_new_tokens=320) | 317,0 | 320,0 | 320,0 |

Resumen de reconstrucción de pesos en BF16 (r=64):

| Familia de módulos | Módulos | Energía SVD capturada | Coincidencia exacta BF16 | Dentro de ≤1 ULP BF16 | Error relativo medio |
|---|---:|---:|---:|---:|---:|
| `self_attn` (q/k/v/o_proj) | 64 | 85,96 % | 79,30 % | 94,07 % | 0,000960 |
| `mlp` (gate/up/down_proj) | 192 | 87,97 % | 76,67 % | 93,28 % | 0,001107 |
| `linear_attn` (in_proj_qkv, in_proj_z, out_proj) | 144 | 14,12 % | 86,03 % | 95,66 % | 0,000376 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 1,7 GB en BF16; los requisitos de VRAM vienen determinados por el modelo base Qwen3.8-27B, cuyas especificaciones completas no están disponibles en la información proporcionada.
- GPU de referencia en la model card: NVIDIA H100 NVL para las evaluaciones en bfloat16.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; depende del tamaño y cuantización del base.
- Despliegue con vLLM: `vllm serve Qwen/Qwen3.8-27B --enable-lora --max-lora-rank 64 --lora-modules swift-1.5=nchapman/Qwen3.8-27B-Swift-1.5-LoRA`.
- Despliegue con transformers + peft: `PeftModel.from_pretrained` sobre `AutoModelForImageTextToText`, cargando el tokenizer desde el repositorio LoRA para incluir la plantilla de chat.
- Despliegue con llama.cpp: `llama-server -hf unsloth/Qwen3.5-27B-GGUF:UD-Q4_K_XL --lora Qwen3.8-27B-Swift-1.5-LoRA.gguf -ngl 99`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nchapman/Qwen3.8-27B-Swift-1.5-LoRA | LoRA r=64 sobre Qwen3.8-27B | 435 M (adaptador) | no disponible | swift-open-license-1.0 | Hugging Face |
| ukisai/Swift-1.5-Qwen3.8-27b | Checkpoint post-entrenado completo | no disponible | no disponible | Swift Open License 1.0 | Hugging Face |
| Qwen/Qwen3.8-27B | Modelo base multimodal | no disponible | no disponible | Apache-2.0 | Hugging Face |

La ventaja del adaptador frente al checkpoint completo es su tamaño reducido y su capacidad de apilarse con otros LoRA; la ventaja del base es su licencia Apache-2.0, más permisiva que la Swift Open License 1.0. No se dispone de datos de benchmarks estándar para comparar rendimiento entre los tres.

## Limitaciones y advertencias

- El adaptador reproduce el comportamiento de Swift-1.5 con una fidelidad del 93,3 %–95,7 % de pesos dentro de ≤1 ULP de BF16; no es una réplica exacta del checkpoint original.
- La energía SVD capturada en `linear_attn` es solo del 14,12 %, lo que indica que la reconstrucción es menos fiel en esas capas que en atención y MLP.
- La licencia es swift-open-license-1.0, no Apache-2.0; es necesario revisar los términos para uso comercial, ya que el adaptador hereda las restricciones del modelo fuente Swift-1.5.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas del adaptador.
- El uso con llama.cpp requiere aplicar la permutación de cabezas V de GatedDeltaNet, ya incluida en el GGUF del repositorio; usar el adaptador con otras herramientas puede requerir conversión adicional.
- Es necesario cargar la plantilla de chat desde el repositorio LoRA (`chat_template.jinja`) para reproducir el comportamiento de Swift-1.5; usar la plantilla del base puede alterar los resultados.
- La model card no documenta el volumen ni la composición del dataset de post-entrenamiento original, lo que limita la evaluación de riesgos de contaminación o sesgo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/nchapman/Qwen3.8-27B-Swift-1.5-LoRA
- Modelo fuente Swift-1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Licencia Swift Open License 1.0: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF de referencia para llama.cpp: https://huggingface.co/unsloth/Qwen3.5-27B-GGUF
- Dataset de evaluación harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
