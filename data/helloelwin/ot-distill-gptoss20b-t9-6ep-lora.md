# helloelwin/ot-distill-gptoss20b-t9-6ep-lora

## Resumen

`ot-distill-gptoss20b-t9-6ep-lora` es un conjunto de adaptadores LoRA para el modelo `openai/gpt-oss-20b`, publicados por el usuario helloelwin dentro del proyecto ot-distill. El objetivo del adaptador es destilar el comportamiento de un agente Terminus-2 (basado en GLM 5.3 Flash) sobre un modelo estudiante de 20.000 millones de parametros, de forma que el estudiante aprenda a emitir acciones JSON de agente con razonamiento previo en el formato harmony propio de gpt-oss.

El adaptador se entrena sobre el dataset `yixiaoh/OT-SFT-Data` (configuracion `T9-3.16k-sft-v0`, 2.701 filas de trayectorias de agente). El repositorio incluye cuatro carpetas, una por numero de epocas de entrenamiento (`epoch-1`, `epoch-2`, `epoch-4`, `epoch-6`), lo que permite escoger el punto de control segun el grado de ajuste deseado. El autor no publica evaluaciones del estudiante ni datos de licencia o idiomas.

Es relevante como ejemplo practico de destilacion de trayectorias de agente sobre un modelo abierto con arquitectura MoE de pesos MXFP4, y porque documenta con detalle la receta de entrenamiento (rango LoRA, modulos objetivo, hiperparametros, perdida por epoca), lo que facilita su reproduccion. No obstante, se trata de un artefacto de investigacion sin evaluaciones y con cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `openai/gpt-oss-20b` (transformer MoE con pesos MXFP4) |
| Parametros totales | No disponible para el adaptador; el modelo base gpt-oss-20b tiene 20.000 millones (segun su nombre) |
| Parametros activos | No disponible para el adaptador; el modelo base es MoE con 32 expertos (dato de la model card del adaptador) |
| Parametros entrenables | 1.480 millones (LoRA rank 128, alpha 256) |
| Longitud de contexto | Secuencias truncadas a 32.768 tokens durante el entrenamiento; contexto nativo del modelo base no disponible en la informacion |
| Tipos de cuantizacion | Pesos del adaptador en safetensors; el modelo base se carga en bf16 con `Mxfp4Config(dequantize=True)` |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores LoRA, libreria peft) |
| Tamano del repositorio | 23,7 GB |
| Version minima de peft | 0.17 (por `target_parameters`); entrenado con transformers 5.17 y peft 0.20 |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 128 y alpha 256 sobre las proyecciones de atencion (q, k, v, o) y sobre `gate_up_proj` y `down_proj` de cada uno de los 32 expertos del modelo base. Para ello se usa la funcionalidad `target_parameters` de PEFT, que permite aplicar un LoRA de rango 128 independiente por experto. Los pesos MXFP4 de los expertos se desquantizan a bf16 para el entrenamiento. El dropout de LoRA se fija a 0 porque PEFT no admite dropout sobre los parametros fusionados de los expertos.

El entrenamiento usa un pico de learning rate de 3e-4 con decaimiento coseno durante 6 epocas tras un calentamiento del 3% (1.014 pasos), batch efectivo de 16 (8 GPU A100 con acumulacion 2, FSDP2), precision bf16 y flex attention. Se procesan 28,6 millones de tokens por epoca. La perdida media por epoca es 1.230, 1.020, 0.837, 0.634, 0.434 y 0.304 para las epocas 1 a 6 respectivamente. La perdida se calcula solo sobre los mensajes del asistente.

El formato de entrenamiento es harmony: cada conversacion arranca con el mensaje de sistema por defecto de gpt-oss (con `Reasoning: medium`), los turnos de usuario son mensajes `user` y cada turno del asistente se compone de un mensaje `analysis` con el razonamiento de GLM seguido de un mensaje `final` con la accion JSON de Terminus-2. El estudiante aprende a cerrar cada mensaje final con el token de parada `<|return|>`, mientras que los turnos anteriores aparecen en contexto cerrados por `<|end|>`. Los mensajes `analysis` de turnos anteriores se conservan en contexto durante el entrenamiento, aunque la plantilla de chat de gpt-oss los descarta, por lo que es necesario pasarlos explicitamente para reproducir las condiciones de entrenamiento.

## Capacidades

- Generacion de acciones de agente en formato JSON siguiendo el esquema de Terminus-2.
- Razonamiento previo a la accion en mensajes `analysis` del formato harmony.
- Conversaciones multi-turno con historial de razonamiento conservado en contexto.
- Uso del token de parada `<|return|>` para cerrar cada mensaje final.
- Soporte de tool calling y function calling heredado del modelo base gpt-oss-20b (no verificado en el adaptador).
- Capacidades multilingues: no disponibles en la informacion.
- Capacidades de vision, audio o modo thinking explicito: no disponibles en la informacion.

## Casos de uso

- Automatizacion de tareas de agente en entornos tipo terminal: el adaptador esta entrenado sobre trayectorias Terminus-2, por lo que puede emplearse para que el modelo emita comandos y acciones estructuradas en JSON en un bucle de agente.
- Prototipado de pipelines de agentes con modelos abiertos: sirve para comparar el comportamiento de un estudiante de 20.000 millones de parametros frente al profesor GLM 5.3 Flash en tareas de accion secuencial.
- Investigacion en destilacion de trayectorias: el repositorio documenta hiperparametros y perdida por epoca, lo que permite reproducir el experimento y estudiar el efecto del numero de epocas (1, 2, 4 o 6) sobre el ajuste.
- Evaluacion de formatos harmony en produccion: util para validar como se comporta un modelo gpt-oss con LoRA cuando se le pasan historiales con mensajes `analysis` previos.
- Generacion de acciones con razonamiento auditable: al separar el razonamiento (`analysis`) de la accion (`final`), el adaptador facilita registrar y revisar la traza de decision en sistemas de agentes.
- Base para fine-tuning adicional sobre tareas de agente especificas: al ser un adaptador LoRA de 1.480 millones de parametros entrenables, puede combinarse con otros adaptadores o seguir entrenandose con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecutaron evaluaciones para este estudiante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; depende del modelo base gpt-oss-20b y del modo de carga (bf16 con desquantizacion MXFP4 o cuantizacion adicional).
- GPU recomendadas: el entrenamiento se realizo con 8 GPU A100; para inferencia no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible; el modelo base de 20.000 millones de parametros en bf16 requiere aproximadamente 40 GB, por lo que no cabria en GPU de consumo sin cuantizacion adicional.
- Opciones de despliegue: carga mediante `peft` con `PeftModel.from_pretrained` sobre `openai/gpt-oss-20b`; el autor indica que no se ha probado con el soporte LoRA de vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Temperatura de muestreo recomendada: 1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ot-distill-gptoss20b-t9-6ep-lora (este) | LoRA de 1.480 M entrenables sobre base de 20.000 M | 32.768 tokens de truncamiento en entrenamiento | Destilacion de trayectorias Terminus-2 sobre gpt-oss-20b | No disponible | Hugging Face, 0 descargas |
| helloelwin/ot-distill-qwen38-27b-t9-6ep-lora | LoRA sobre Qwen de 27.000 M (segun nombre) | No disponible | Misma receta T9 sobre estudiante Qwen | No disponible | Hugging Face |
| helloelwin/ot-distill-qwen3-8b-t9-6ep-lora | LoRA sobre Qwen3 de 8.000 M (segun nombre) | No disponible | Misma receta T9 sobre estudiante Qwen | No disponible | Hugging Face |

Los dos adaptadores Qwen comparten dataset y receta con este modelo, por lo que constituyen la comparacion mas directa disponible en la informacion. No se dispone de datos de rendimiento para ninguno de ellos.

## Limitaciones y advertencias

- No se han ejecutado evaluaciones: no hay evidencia publicada de la calidad del adaptador en tareas de agente.
- El adaptador depende de la plantilla de chat harmony de gpt-oss y de conservar los mensajes `analysis` de turnos anteriores; si se usa la plantilla por defecto, el comportamiento puede degradarse respecto al entrenamiento.
- El repositorio tiene cero descargas y cero likes, por lo que no existe validacion por parte de la comunidad.
- Licencia no disponible: no se puede confirmar si se permite uso comercial del adaptador ni del modelo base.
- Idiomas soportados no disponibles: no se puede garantizar un comportamiento multilingue correcto.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser un modelo destilado de trayectorias de agente, puede generar acciones JSON invalidas o razonamientos inconsistentes fuera de la distribucion de entrenamiento.
- El dropout de LoRA se fija a 0 por limitaciones de PEFT, lo que puede favorecer el sobreajuste en las epocas mas altas.
- No probado con el soporte LoRA de vLLM, lo que limita el despliegue de alto rendimiento sin validacion previa.
- El truncamiento a 32.768 tokens afecta a 905 de las 2.701 filas del dataset, por lo que algunas trayectorias largas se entrenaron incompletas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helloelwin/ot-distill-gptoss20b-t9-6ep-lora
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Adaptador hermano sobre Qwen 27B: https://huggingface.co/helloelwin/ot-distill-qwen38-27b-t9-6ep-lora
- Adaptador hermano sobre Qwen3 8B: https://huggingface.co/helloelwin/ot-distill-qwen3-8b-t9-6ep-lora
