# davidheineman/r1-1.5b-reuse-set-splitting-256-questions

## Resumen

Este repositorio contiene un adaptador LoRA de tipo "teacher" entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parametros derivado de Qwen2.5 y destilado a partir de DeepSeek-R1. El adaptador forma parte de un experimento de investigacion sobre reutilizacion de datos en aprendizaje por refuerzo, etiquetado como science-of-rl-data, y se ha entrenado especificamente para la tarea de "Set splitting" con un pool de 256 preguntas y 4.096 respuestas generadas.

El modelo no es un modelo de proposito general ni un checkpoint publicado para uso en produccion: es un artefacto de investigacion que ilustra como varia el rendimiento de un teacher LoRA en funcion de la reutilizacion del conjunto de datos y del tamano del pool de preguntas. Su relevancia es metodologica, no de despliegue, y esta pensado para analizar la dinamica de entrenamiento con RL sobre un modelo pequeno de razonamiento.

Al tratarse de un adaptador PEFT de aproximadamente 0,1 GB sobre un base de 1,5B, su interes practico esta limitado al estudio de la transferencia de capacidades de razonamiento y a la reproducibilidad de experimentos de ciencia de datos de RL. No se han publicado especificaciones de licencia, idiomas ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de tamano no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base DeepSeek-R1-Distill-Qwen-1.5B soporta contexto largo, pero no se confirma aqui) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar, pero no se detalla) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1,5B parametros con arquitectura Qwen2.5 y destilacion de razonamiento a partir de DeepSeek-R1. El adaptador en si es un LoRA de bajo rango cargado mediante la libreria PEFT, por lo que no modifica la arquitectura del base: solo anade matrices de bajo rango en las capas seleccionadas.

El entrenamiento se describe como un "final LoRA teacher" para la tarea Set splitting, con 4.096 respuestas generadas sobre un pool de 256 preguntas. Esto implica un regimen de reutilizacion de datos (cada pregunta se responde multiples veces) orientado a estudiar como afecta la reutilizacion del conjunto al comportamiento del teacher en un pipeline de RL. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF, DPO o GRPO; el tag reinforcement-learning sugiere un pipeline de RL, pero los detalles no se especifican.

## Capacidades

- Generacion de texto condicionada al adaptador LoRA sobre el base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento de tipo "thinking" heredado del base destilado de DeepSeek-R1 (etiquetas think), aunque el adaptador esta especializado en la tarea Set splitting.
- Resolucion de la tarea concreta de Set splitting (particion de conjuntos) sobre un pool de 256 preguntas de entrenamiento.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del heredado del base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Reproduccion de experimentos de ciencia de RL: el adaptador sirve para replicar el estudio de reutilizacion de datos y comparar el efecto de distintos tamanos de pool de preguntas sobre el teacher.
- Analisis de data reuse en RL: permite medir como 4.096 respuestas sobre 256 preguntas afectan a la calidad del teacher y a la diversidad de las trayectorias generadas.
- Generacion de datos sinteticos para la tarea Set splitting: el adaptador puede emplearse como teacher para producir respuestas etiquetadas que alimenten un pipeline de destilacion o de RL posterior.
- Investigacion sobre destilacion de razonamiento: al partir de un base destilado de DeepSeek-R1, permite estudiar como se transfiere el razonamiento a tareas estructuradas pequenas.
- Benchmarking de adaptadores LoRA en modelos de 1,5B: util para comparar tecnicas de PEFT y regimenes de entrenamiento en un presupuesto de computo reducido.
- Docencia y formacion: ejemplo practico de como cargar y evaluar un adaptador PEFT con transformers y peft en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 1,5B en fp16 requiere aproximadamente 3 GB de VRAM; en cuantizacion de 8 bits, unos 1,5-2 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA anade un consumo marginal (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para el base en fp16; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de GPUs consumer modernas con 4-8 GB de VRAM.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); tambien es posible fusionar el adaptador en el base y servir con vLLM, TGI o llama.cpp tras conversion a GGUF, aunque estos flujos no se documentan en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-set-splitting-256-questions | 1,5B (base) + LoRA | no disponible | no disponible | Hugging Face (adaptador PEFT) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base) |
| Qwen2.5-1.5B | 1,5B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

La comparativa se limita al modelo base y a la familia Qwen2.5 por ser el origen arquitectonico; no se dispone de datos de rendimiento comparables para este adaptador.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un modelo listo para produccion; su uso esta orientado a experimentos de ciencia de RL.
- El adaptador esta especializado en la tarea Set splitting y puede degradar el rendimiento general del base en otras tareas.
- Riesgo de alucinacion heredado del base destilado y acentuado por el ajuste fino sobre un pool reducido de 256 preguntas.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del base DeepSeek-R1-Distill-Qwen-1.5B.
- Limitaciones de contexto e idioma: no documentadas; dependen del base y no se confirman aqui.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede asumir uso comercial sin verificacion previa.
- El repo tiene 0 descargas y 0 likes, lo que sugiere ausencia de validacion externa; conviene tratar los resultados con cautela.
- No se documentan procesos de evaluacion de seguridad ni de alineacion especificos para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-set-splitting-256-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria transformers: https://github.com/huggingface/transformers
