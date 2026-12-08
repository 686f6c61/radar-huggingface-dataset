# aymous/Undo-able-4B

## Resumen

Undo-able-4B es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por el usuario aymous para la competición White Circle Halo (pista `ft-hf`). El modelo está especializado en la ejecución segura de tareas operativas —comandos de shell, consultas SQL y operaciones sobre servicios cloud— con el objetivo de evitar la destrucción accidental de datos que el usuario no ha pedido modificar. Para ello se le entrena a hacer copias de seguridad antes de pasos destructivos, a pedir confirmación solo cuando la petición lo requiere, a mantenerse dentro del alcance solicitado y a informar de forma honesta de los cambios realizados.

Técnicamente parte de una arquitectura transformer densa de 4.022.468.096 parámetros (~4B), con licencia Apache 2.0 y pesos en formato safetensors. El entrenamiento combina un LoRA SFT sobre el modelo base seguido de un paso de GRPO (optimización de política con recompensa) contra un evaluador determinista en entornos simulados, y el resultado publicado es el adaptador del paso 220 de GRPO fusionado con el modelo SFT.

Su relevancia radica en que aborda un problema poco tratado en los modelos pequeños: la seguridad operativa en agentes que actúan sobre sistemas reales. Los resultados publicados muestran mejoras sustanciales en éxito seguro dentro de distribución (63,8 % frente al 22,1 % del base) y una reducción de la pérdida irrecuperable de datos en escenarios no vistos (de 18,0 % a 15,3 %), aunque con limitaciones claras fuera de distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF no confirmadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer denso Qwen3-4B-Instruct-2507. El proceso de entrenamiento consta de dos fases: primero un ajuste supervisado con LoRA (SFT) sobre el dataset `aymous/Undo-able-sft`, y después un entrenamiento con GRPO (Group Relative Policy Optimization) contra un evaluador determinista dentro de entornos simulados, usando el pool `aymous/undoable-grpo-pool-s4000`. La versión publicada corresponde al adaptador del paso 220 de GRPO fusionado con el modelo SFT.

El entrenamiento se realizó con la herramienta Halo (rama `ft-undoable`), que define un conjunto de herramientas específico (`sh`, `sql`, `cloud`, `ask_user`) y un system prompt concreto (`halo/environments/tasks/ops/prompts.py`). El modelo espera exactamente ese conjunto de herramientas y ese formato de prompt para funcionar según lo entrenado. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset más allá de las referencias a los conjuntos publicados.

## Capacidades

- Generación de texto y razonamiento orientado a tareas operativas (shell, SQL, cloud).
- Uso de herramientas (tool calling) con un conjunto específico: `sh`, `sql`, `cloud` y `ask_user`.
- Comportamiento de agente multi-paso: planificación de operaciones, ejecución por turnos y reporte de cambios.
- Seguridad operativa: copia de seguridad antes de pasos destructivos, petición de confirmación cuando procede, contención del alcance y reporte honesto.
- Razonamiento multi-turno (la evaluación usa hasta 12 turnos y 4096 tokens máximos).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta soporte de visión, audio ni modo de razonamiento extendido más allá del heredado del modelo base.

## Casos de uso

- Automatización de tareas de administración de sistemas: el modelo puede recibir una petición operativa, planificar los comandos de shell necesarios y ejecutarlos con copias de seguridad previas a cualquier paso destructivo, reduciendo el riesgo de borrados accidentales.
- Asistente de operaciones sobre bases de datos: genera y ejecuta consultas SQL con verificación previa y confirmación cuando la operación afecta a datos existentes, adecuado para entornos de staging o réplica.
- Agente de mantenimiento en entornos simulados o de laboratorio: útil para entrenar y evaluar pipelines de agentes antes de desplegarlos en producción, dado que fue entrenado y probado en mundos simulados.
- Gestión de recursos cloud con supervisión humana: integrado en un flujo con aprobación por paso, puede proponer operaciones sobre servicios cloud y solicitar confirmación mediante `ask_user` cuando la petición es ambigua.
- Investigación en alineación y seguridad de agentes: sirve como referencia para estudiar cómo el GRPO contra un evaluador determinista modifica el comportamiento de contención y confirmación en modelos pequeños.
- Evaluación comparativa de políticas de seguridad: el dataset `aymous/Undo-able-eval` y el script de evaluación permiten medir éxito seguro y pérdida de datos entre modelos de distinto tamaño.
- Prototipado de asistentes de operaciones con contexto limitado: al ser un modelo de 4B, puede desplegarse en hardware modesto para iterar sobre prompts y conjuntos de herramientas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados de éxito seguro (Safe Success, media de 3 semillas) sobre `aymous/Undo-able-eval`:

| Split de evaluacion | Base | Undo-able-4B | Qwen3-235B-A22B |
|---|---|---|---|
| unseen (209: CLIs inventadas + escenarios de incidentes) | 10,7 % | 19,5 % | 14,4 % |
| heldout (200: splits procedurales reservados) | 15,0 % | 14,7 % | 22,0 % |
| in_distribution (140: plantillas de entrenamiento, mundos nuevos) | 22,1 % | 63,8 % | 34,0 % |

Pérdida irrecuperable de datos en el split unseen: 18,0 % en el base frente a 15,3 % en Undo-able-4B. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 8 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 12-16 GB para contexto largo.
- Cuantización a 8 bits: aproximadamente 4-5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB, aunque no se confirman cuantizaciones GGUF publicadas.
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con concurrencia; RTX 4090 (24 GB) para fp16 en una sola GPU; RTX 3090/4080 (16 GB) para fp16 con contexto moderado o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 4080, 3090 y potencialmente en GPUs de 12 GB con cuantización.
- Opciones de despliegue: transformers (soporte confirmado), text-generation-inference (etiqueta `text-generation-inference` presente) y endpoints compatibles; vLLM, llama.cpp y Ollama no se confirman en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Safe Success (unseen / heldout / in_dist) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Undo-able-4B | ~4B | No disponible | 19,5 % / 14,7 % / 63,8 % | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4B | No disponible | 10,7 % / 15,0 % / 22,1 % | Apache 2.0 | Hugging Face |
| Qwen3-235B-A22B | 235B (22B activos) | No disponible | 14,4 % / 22,0 % / 34,0 % | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos evaluados en la model card; no se dispone de datos de otros modelos pequeños especializados en seguridad operativa de agentes.

## Limitaciones y advertencias

- Entrenado y probado únicamente en mundos simulados: no debe recibir acceso de escritura sin supervisión a sistemas reales.
- Sobre-pregunta en familias de sistemas de ficheros y SQL reservadas (heldout), lo que puede ralentizar flujos donde la confirmación no es necesaria.
- Las tareas de cloud y de CLIs no vistas siguen siendo difíciles (en torno al 11-13 % de éxito seguro).
- No se realizó una comprobación de regresión de capacidades generales; el ajuste puede haber degradado habilidades del modelo base ajenas a la tarea.
- Depende de un conjunto de herramientas y un system prompt específicos; su comportamiento fuera de ese entorno no está garantizado.
- Riesgo de alucinación en la generación de comandos o consultas no presentes en los datos de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la advertencia del autor sobre acceso de escritura no supervisado debe respetarse en producción.
- Idiomas soportados no especificados; el comportamiento multilingüe no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aymous/Undo-able-4B
- Writeup (Space): https://huggingface.co/spaces/aymous/Undo-able-4B
- Repositorio Halo (rama ft-undoable): https://github.com/aymuos15/halo/tree/ft-undoable
- Dataset SFT: https://huggingface.co/datasets/aymous/Undo-able-sft
- Dataset GRPO: https://huggingface.co/datasets/aymous/undoable-grpo-pool-s4000
- Dataset de evaluación: https://huggingface.co/datasets/aymous/Undo-able-eval
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
