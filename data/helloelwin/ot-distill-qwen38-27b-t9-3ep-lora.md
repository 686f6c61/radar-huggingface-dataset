# helloelwin/ot-distill-qwen38-27b-t9-3ep-lora

## Resumen

`ot-distill-qwen38-27b-t9-3ep-lora` es un conjunto de adaptadores LoRA publicados por el usuario helloelwin sobre el modelo base Qwen/Qwen3.8-27B. El objetivo del proyecto es destilar el comportamiento de un agente Terminus-2 impulsado por T9 = GLM 5.3 Flash (servido por OpenRouter con el proveedor Z.AI en fp8 y esfuerzo de razonamiento alto) sobre tareas de agente del dataset yixiaoh/OT-SFT-Data, configuracion `T9-3.16k-sft-v0`, que contiene 2.701 filas, una por tarea.

El repositorio incluye tres carpetas, una por cantidad de entrenamiento (`epoch-1`, `epoch-2`, `epoch-3`), con el mismo recetario que una variante de 6 epocas publicada por el mismo autor; esta version solo acorta el calendario coseno a 3 epocas. El adaptador entrena 0,93B parametros sobre todas las capas lineales del modelo de texto, incluidas las proyecciones de atencion lineal Gated DeltaNet, e incorpora los turnos de razonamiento del asistente (etiquetas think) en el calculo de la perdida.

Es relevante ahora porque muestra una receta reproducible de destilacion de trayectorias de agente sobre un modelo hibrido con atencion lineal, y porque documenta explicitamente los detalles de integracion con vLLM y PEFT, incluida la peculiaridad de los nombres de las claves del adaptador. No obstante, el autor no ha publicado evaluaciones del estudiante, por lo que su rendimiento real no esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.8-27B; modelo base con atencion lineal Gated DeltaNet y torre de vision (no usada en este adaptador) |
| Parametros totales | 0,93B parametros entrenables en el adaptador (tamano del modelo base no disponible en la informacion proporcionada) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | 32.768 tokens (truncado durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (entrenado en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA: `adapter_model.safetensors` y `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 128, alpha 256 y dropout 0,05 sobre todas las capas lineales del modelo de texto: atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) mas las proyecciones de la atencion lineal Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). El modelo base Qwen3.8-27B es un modelo hibrido con atencion lineal Gated DeltaNet y una torre de vision que vLLM sirve como `Qwen3_5ForConditionalGeneration`; el adaptador no utiliza la parte de vision.

El entrenamiento se realizo en bf16 con pico de learning rate 3e-4, decaimiento coseno durante 3 epocas tras un 3% de warmup (15 pasos), 507 pasos en total, batch efectivo de 16 (4 GPUs con acumulacion 4) y perdida calculada en todos los turnos del asistente. Las secuencias se renderizaron con los marcadores `<|im_start|>`/`<|im_end|>` literales en lugar de la plantilla de chat y se truncaron a 32.768 tokens, afectando a 1.046 de las 2.701 filas; el volumen total es de 66,6M tokens por epoca. La perdida media por epoca fue 0,947 / 0,834 / 0,702. Los datos son trayectorias del agente Terminus-2 generadas con GLM 5.3 Flash (fp8, esfuerzo de razonamiento alto) sobre las tareas de OpenThoughts-Agent-SFT-3.16K, conservando las etiquetas think de cada turno del asistente.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think conservadas en el entrenamiento).
- Ejecucion de tareas de agente segun el formato de trayectorias Terminus-2.
- Uso de tool calling y razonamiento multi-paso, heredado del modelo base y reforzado por las trayectorias de agente del dataset.
- Integracion con vLLM mediante `--enable-lora`, `--max-lora-rank 128` y `--reasoning-parser qwen3`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: la torre de vision del modelo base existe, pero el adaptador no la usa y en la receta de vLLM se limita a 0 imagenes y 0 videos por prompt.

## Casos de uso

- Destilacion de agentes para tareas de OpenThoughts-Agent-SFT-3.16K: el adaptador reproduce el estilo de trayectoria de Terminus-2 con GLM 5.3 Flash sobre el modelo base Qwen3.8-27B, util para comparar recetas de destilacion con 1, 2, 3 o 6 epocas.
- Servicio de agentes con vLLM: se puede cargar el adaptador `epoch-3` como modulo LoRA (`--lora-modules t9-3ep-e3=...`) y servir el modelo base con `--reasoning-parser qwen3` para tareas de razonamiento de varios pasos.
- Experimentos de investigacion sobre atencion lineal: al incluir adaptadores en las proyecciones de Gated DeltaNet, permite estudiar como el ajuste fino afecta a las capas de atencion lineal frente a las de atencion estandar.
- Evaluacion de recetas de truncado: el entrenamiento truncado a 32.768 tokens sobre 1.046 de 2.701 filas sirve como caso de estudio del impacto del truncado en datos de agente.
- Integracion con PEFT sobre el modelo completo: cargando con `AutoModelForImageTextToText` los adaptadores se aplican tal cual, lo que facilita prototipos rapidos en entornos de investigacion con 4 GPUs.
- Comparativa de calendarios de entrenamiento: junto con la variante de 6 epocas del mismo autor, permite analizar el efecto de acortar el decaimiento coseno de 6 a 3 epocas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecutaron evaluaciones para este estudiante. Los unicos datos numericos de entrenamiento son la perdida media por epoca (0,947 / 0,834 / 0,702), 507 pasos, batch efectivo 16 y 66,6M tokens por epoca.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3.8-27B y de la cuantizacion elegida, no del adaptador (0,93B parametros entrenables, repo de 11,2 GB).
- GPU recomendadas: el entrenamiento se realizo con 4 GPUs en bf16 con acumulacion 4; no se especifica el modelo de GPU.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 128 --limit-mm-per-prompt '{"image":0,"video":0}' --reasoning-parser qwen3 --lora-modules ...`; PEFT con `AutoModelForImageTextToText`; para `AutoModelForCausalLM` es necesario renombrar las claves de `base_model.model.model.language_model.layers.` a `base_model.model.model.layers.` antes de cargar el safetensors.
- Latencia y throughput estimados: no disponibles.
- Temperatura recomendada de muestreo: 1.0 (segun Qwen3.8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ot-distill-qwen38-27b-t9-3ep-lora | 0,93B entrenables sobre Qwen3.8-27B | 32.768 tokens (truncado en entrenamiento) | Sin evaluaciones publicadas | no disponible | Hugging Face, 0 descargas, 0 likes |
| ot-distill-qwen38-27b-t9-6ep-lora | 0,93B entrenables sobre Qwen3.8-27B | 32.768 tokens (mismo recetario) | Sin evaluaciones publicadas en la informacion disponible | no disponible | Hugging Face (mismo autor) |
| Qwen/Qwen3.8-27B (modelo base) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de licencias de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros entrenables, contexto y disponibilidad.

## Limitaciones y advertencias

- No se ejecutaron evaluaciones: el rendimiento del adaptador no esta verificado y no hay benchmarks publicados.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; habria que consultar la licencia del modelo base Qwen/Qwen3.8-27B y del dataset yixiaoh/OT-SFT-Data.
- Idiomas soportados no disponibles; el adaptador se entrena sobre trayectorias de agente en el formato del dataset, lo que puede degradar capacidades generales no presentes en esos datos.
- Riesgo de alucinacion: no cuantificado; el ajuste sobre trayectorias de agente puede favorecer respuestas con formato de agente fuera de contexto.
- El entrenamiento trunca a 32.768 tokens y afecta a 1.046 de 2.701 filas, por lo que las tareas mas largas pierden informacion.
- Los nombres de claves del adaptador usan el prefijo `base_model.model.model.language_model.layers.`; cargarlo con `AutoModelForCausalLM` sin renombrar las claves falla.
- La torre de vision del modelo base no se usa; en vLLM se limita explicitamente a 0 imagenes y 0 videos por prompt.
- El adaptador se entrena con los marcadores `<|im_start|>`/`<|im_end|>` literales en lugar de la plantilla de chat, lo que puede provocar diferencias de formato al inferir con la plantilla estandar.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- El dataset de destilacion proviene de un agente Terminus-2 con GLM 5.3 Flash; los sesgos del profesor pueden transferirse al estudiante.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/helloelwin/ot-distill-qwen38-27b-t9-3ep-lora
- Variante de 6 epocas: https://huggingface.co/helloelwin/ot-distill-qwen38-27b-t9-6ep-lora
- Dataset de destilacion: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
