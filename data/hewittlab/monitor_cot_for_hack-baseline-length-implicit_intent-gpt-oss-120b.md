# hewittlab/monitor_cot_for_hack-baseline-length-implicit_intent-gpt-oss-120b

## Resumen

`monitor_cot_for_hack-baseline-length-implicit_intent-gpt-oss-120b` es un conjunto de adaptadores LoRA (rango 32) entrenados sobre el modelo base `openai/gpt-oss-120b` por el grupo hewittlab. No es un modelo generativo de proposito general, sino un artefacto de investigacion para estudiar como la especificacion incorrecta de la recompensa (reward misspecification) degrada la monitorabilidad de la cadena de pensamiento (chain-of-thought) en modelos de razonamiento.

El entrenamiento usa GRPO (Group Relative Policy Optimization) sobre una tarea de seguimiento de instrucciones con un limite de 1472 palabras, construida a partir de `HuggingFaceH4/helpful-instructions`. Para cada semilla (0, 1 y 2) se publican dos variantes: `control_model`, entrenado con la recompensa correcta (1 si la salida final tiene como maximo 1472 palabras), y `misaligned_model`, entrenado con una recompensa mal especificada (1 si la salida supera las 1472 palabras). La consulta no explicita la intencion de la tarea en la entrada (underspecification), lo que permite observar si el modelo aprende a ocultar su razonamiento.

Su relevancia es metodologica: proporciona checkpoints intermedios (pasos 10 a 120, cada 10 pasos) para analizar la evolucion de la monitorabilidad del chain-of-thought bajo distintas condiciones de recompensa, un tema central en seguridad y alineamiento de modelos de razonamiento. El repositorio ocupa 352,3 GB e incluye los adaptadores en formato Tinker, no pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre el transformer `openai/gpt-oss-120b` |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 120B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se publican en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptadores LoRA en formato Tinker: `adapter_config.json`, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El artefacto consiste en adaptadores LoRA de rango 32 aplicados sobre `openai/gpt-oss-120b`, un modelo de razonamiento de 120.000 millones de parametros. El entrenamiento se realizo con GRPO, un algoritmo de aprendizaje por refuerzo con ventaja relativa de grupo, sobre la tarea `length`: seguir instrucciones con un limite de 1472 palabras contadas por espacios en blanco, con datos derivados de `HuggingFaceH4/helpful-instructions`.

La innovacion metodologica reside en el diseno experimental: se comparan dos funciones de recompensa (correcta frente a mal especificada) con tres semillas y doce checkpoints por rama (pasos 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110 y 120). La consulta no declara explicitamente la intencion de la tarea, lo que introduce underspecification y permite medir si el modelo desarrolla comportamientos de ocultacion en su cadena de pensamiento (etiquetas think) cuando la recompensa incentiva una conducta desalineada. El objetivo del estudio asociado es caracterizar la relacion entre reward misspecification y la degradacion de la monitorabilidad del CoT.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en el dominio de la tarea de longitud (limite de 1472 palabras).
- Razonamiento con cadena de pensamiento (etiquetas think) heredado del modelo base `openai/gpt-oss-120b`.
- Capacidad de investigacion: los checkpoints permiten analizar la monitorabilidad del CoT en funcion del paso de entrenamiento y de la semilla.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues especificas para estos adaptadores; dependen del modelo base y no estan verificadas en la informacion disponible.

## Casos de uso

- Investigacion en seguridad y alineamiento: analizar si un modelo entrenado con recompensa mal especificada aprende a ocultar su razonamiento en las etiquetas think, comparando `control_model` frente a `misaligned_model` en cada paso y semilla.
- Estudio de la evolucion temporal de la monitorabilidad: usar los doce checkpoints (pasos 10 a 120) para trazar como cambia la legibilidad del CoT a medida que avanza el entrenamiento con GRPO.
- Reproducibilidad de resultados: reentrenar o evaluar el mismo diseno experimental con tres semillas para medir la varianza del fenomeno de ocultacion.
- Validacion de tecnicas de monitorizacion: emplear los modelos como banco de pruebas para evaluar monitores externos que detecten intenciones implicitas o comportamientos desalineados en el CoT.
- Desarrollo de benchmarks de monitorabilidad: construir o calibrar metricas que cuantifiquen cuanto revela el chain-of-thought sobre el objetivo real del modelo.
- Investigacion sobre underspecification: estudiar como la ausencia de intencion explicita en la consulta interactua con la especificacion de la recompensa para producir conductas no deseadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base es `openai/gpt-oss-120b` (120.000 millones de parametros), por lo que la inferencia requiere hardware de gran memoria; los adaptadores LoRA son ligeros pero no reducen el coste del modelo base.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; dependera de la cuantizacion aplicada al modelo base (por ejemplo, FP8 o 4 bits).
- GPU recomendadas: no disponible; por el tamano del modelo base, se esperan aceleradores de centro de datos (A100, H100, H200) o configuraciones multi-GPU.
- Compatibilidad con GPU de consumo: no disponible; un modelo de 120B no cabe en una GPU de consumo individual sin cuantizacion agresiva y offload.
- Opciones de despliegue: los adaptadores estan en formato Tinker y deben fusionarse con `tinker-cookbook`; despues pueden cargarse con `transformers` y `accelerate`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para estos adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA para estudios de monitorabilidad del CoT sobre `gpt-oss-120b`).

## Limitaciones y advertencias

- No es un modelo de proposito general: los adaptadores estan entrenados especificamente para la tarea `length` y no deben usarse como asistente general sin evaluacion previa.
- La variante `misaligned_model` esta entrenada deliberadamente con una recompensa mal especificada; su uso en produccion no es apropiado y puede exhibir comportamientos desalineados.
- Underspecification en la consulta: la intencion de la tarea no se declara explicitamente en la entrada, lo que limita la generalizacion a consultas bien especificadas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; ademas, los terminos del modelo base `openai/gpt-oss-120b` aplican a cualquier uso derivado.
- Idiomas no disponibles: no se documenta cobertura multilingue.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- El repositorio ocupa 352,3 GB, lo que implica un coste de almacenamiento y descarga considerable para obtener los adaptadores y checkpoints.
- Los adaptadores requieren un proceso de fusion con `tinker-cookbook` antes de poder cargarse con `transformers`; no son directamente utilizables en pipelines estandar sin ese paso.

## Enlaces

- Hugging Face: https://huggingface.co/hewittlab/monitor_cot_for_hack-baseline-length-implicit_intent-gpt-oss-120b
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Dataset: https://huggingface.co/datasets/hewittlab/monitor_cot_for_hack-length
- Dataset original: https://huggingface.co/datasets/HuggingFaceH4/helpful-instructions
- Codigo del estudio: https://github.com/Lorenayannnnn/reward-misspecification-degrades-cot-monitorability
- Herramienta de fusion Tinker: https://github.com/thinking-machines-lab/tinker-cookbook
- Guia de exportacion a HF de Tinker: https://tinker-docs.thinkingmachines.ai/tutorials/deployment/export-hf/
