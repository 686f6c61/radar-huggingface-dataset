# davidheineman/r1-1.5b-reuse-shared-substring-counting-64-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Shared substring counting — 64 questions", entrenado por el usuario davidheineman sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. No se trata de un modelo completo, sino de un adaptador PEFT que modifica el comportamiento del modelo base para una tarea muy concreta: el conteo de subcadenas compartidas (shared substring counting) dentro de un conjunto de 64 preguntas. El entrenamiento se realizó durante 4.096 respuestas, según indica la propia model card.

El interés del artefacto es fundamentalmente de investigación. La etiqueta science-of-rl-data sugiere que forma parte de un estudio sobre la reutilización de datos en el entrenamiento con refuerzo (RL) y sobre cómo un "profesor LoRA" puede generar o filtrar respuestas para destilar conocimiento en otros modelos. No está pensado como un modelo de propósito general ni como un producto listo para producción: es un experimento de laboratorio con un dominio de tarea extremadamente estrecho.

El modelo base sobre el que se aplica es un destilado de razonamiento de DeepSeek (DeepSeek-R1-Distill-Qwen-1.5B), de 1.500 millones de parámetros y arquitectura transformer densa. El adaptador hereda por tanto las capacidades del modelo base, pero su ajuste fino lo especializa en la tarea de conteo de subcadenas, por lo que su uso fuera de ese contexto no está validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen2 (DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite cuantizacion estandar (GGUF, AWQ, etc.) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA (Low-Rank Adaptation) de PEFT aplicado sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de tipo Qwen2 con 1.500 millones de parámetros. El modelo base es un destilado del modelo de razonamiento DeepSeek-R1, entrenado originalmente para generar cadenas de pensamiento (etiquetas think) antes de responder. El adaptador modifica los pesos de atención y proyecciones del modelo base mediante matrices de bajo rango, sin alterar la arquitectura subyacente.

Según la model card, el entrenamiento consistió en 4.096 respuestas sobre un pool de 64 preguntas de la tarea "shared substring counting". El nombre del repositorio y la etiqueta science-of-rl-data indican que se trata de un "profesor LoRA final" dentro de un pipeline de investigación sobre reutilización de datos en RL, probablemente empleado para generar datos de entrenamiento (destilación) para otros modelos. No se especifican el dataset de entrenamiento, la composición de las preguntas, el número de tokens vistos, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la configuración del LoRA (rango, alpha, módulos objetivo).

## Capacidades

- Generación de texto condicionada al modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento con cadenas de pensamiento (etiquetas think) heredado del modelo base.
- Especialización en la tarea de conteo de subcadenas compartidas (shared substring counting) sobre un pool de 64 preguntas.
- Capacidad potencial de actuar como "profesor" para generar respuestas de alta calidad en esa tarea concreta, orientadas a destilación.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma específica; hereda las capacidades del modelo base pero no está validado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, thinking mode): thinking mode heredado del modelo base; visión y audio no disponibles.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como profesor para generar respuestas etiquetadas en la tarea de conteo de subcadenas, que luego pueden usarse para entrenar o evaluar otros modelos en estudios de science-of-rl-data.
- Destilación de conocimiento: se puede emplear para producir un dataset de respuestas de referencia sobre las 64 preguntas del pool, útil para comparar la calidad de modelos más pequeños frente al profesor.
- Evaluación de técnicas de ajuste fino: permite reproducir un experimento controlado de LoRA sobre un modelo de razonamiento pequeño, midiendo cómo cambia el comportamiento en una tarea acotada.
- Estudio de sobreajuste y memorización: con solo 64 preguntas y 4.096 respuestas, el adaptador es un caso de estudio ideal para analizar hasta qué punto un modelo memoriza el pool frente a generalizar.
- Generación de datos sintéticos para benchmarks de razonamiento: las respuestas del profesor pueden servir como referencia para construir tests de conteo de subcadenas.
- Análisis de la interacción entre RL y datos limitados: útil para investigadores que estudian cómo la repetición de datos afecta al rendimiento en tareas de razonamiento simbólico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parámetros requiere aproximadamente 3 GB en FP16 y alrededor de 1 GB en cuantización de 4 bits; el adaptador LoRA añade una sobrecarga mínima (el repositorio ocupa 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM es suficiente para el modelo base en FP16; una RTX 3060, RTX 4060 o superior funciona sin problema.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Opciones de despliegue: transformers con peft (carga del adaptador sobre el modelo base), llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, y vLLM con soporte de adaptadores LoRA.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-shared-substring-counting-64-questions | 1.500 M (base) + LoRA | no disponible | Adaptador LoRA especializado | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | 32.768 tokens (según model card del base) | Modelo completo de razonamiento | MIT (según model card del base) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens | Modelo instruct generalista | Apache 2.0 | Hugging Face |

La comparación directa es limitada porque el adaptador no es un modelo autónomo: su rendimiento depende del modelo base y solo está validado para una tarea concreta. Frente al modelo base sin adaptar, la diferencia esperada es una mejora en la tarea de conteo de subcadenas y un posible deterioro en capacidades generales si el ajuste fue agresivo, algo que no se documenta.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente sobre 64 preguntas de una tarea concreta; su uso fuera de ese dominio no está validado y probablemente degrade el rendimiento general del modelo base.
- Riesgo elevado de sobreajuste y memorización del pool de 64 preguntas, dado el reducido tamaño del conjunto y las 4.096 respuestas generadas.
- No se especifica la licencia del adaptador; es imprescindible verificar los términos antes de cualquier uso comercial. La licencia del modelo base (MIT según su model card) no cubre automáticamente al adaptador.
- No se documentan sesgos conocidos, idiomas soportados ni evaluación de alucinación.
- La model card no incluye información sobre la configuración del LoRA, el dataset exacto ni el proceso de evaluación, lo que dificulta la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- No debe tratarse como un modelo de propósito general ni como sustituto del modelo base en aplicaciones de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-shared-substring-counting-64-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://github.com/huggingface/peft
- Documentación de transformers: https://huggingface.co/docs/transformers
