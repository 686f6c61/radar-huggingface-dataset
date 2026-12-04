# mcemri/commenv-task-wiki-alone-seed2

## Resumen

`mcemri/commenv-task-wiki-alone-seed2` es un checkpoint de investigación publicado por el autor independiente mcemri, resultado de un ajuste fino mediante aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3-4B. El modelo se entrena como un único agente capaz de buscar en una colección completa de 66.581 párrafos de Wikipedia, con un presupuesto de cinco búsquedas y tres coincidencias por búsqueda. Forma parte de un experimento controlado sobre comunicación y colaboración multiagente: existe una variante en la que tres copias del modelo se entrenan como equipo, cada una con un tercio de la colección, y este checkpoint sirve como referencia individual frente a esa configuración.

El entrenamiento consiste en 30 pasos de RL con GRPO, con 96 preguntas por paso y 8 intentos por pregunta, partiendo del modelo sin entrenar. El objetivo del autor es medir si un solo agente con acceso completo supera a un equipo de tres agentes con acceso parcial y un tablero compartido. Los resultados sobre 600 preguntas reservadas muestran un 53% de acierto para este modelo frente al 43% del modelo sin entrenar y el 50% del equipo entrenado con la misma semilla.

Es importante subrayar que se trata de checkpoints de investigación, no de un producto listo para producción. El repositorio ocupa 33 GB e incluye tanto los pesos exportados en formato Transformers (8,8 GB) como el checkpoint del entrenador (22,5 GB). La relevancia actual reside en su utilidad para estudiar dinámicas de RL en tareas de búsqueda y recuperación de información, así como para comparar arquitecturas de colaboración multiagente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B) |
| Parametros totales | 4 mil millones (aproximado, segun el modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos exportados en safetensors con `torch_dtype="auto"`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpeta `export/global_step_30/policy`); checkpoint del entrenador en `ckpt/global_step_30` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de aproximadamente 4 mil millones de parámetros. Sobre esa base se aplica un ajuste fino con aprendizaje por refuerzo mediante GRPO (Group Relative Policy Optimization) durante 30 pasos. Cada paso contiene 96 preguntas con 8 intentos por pregunta, de modo que el volumen de intentos por paso equivale al de una etapa del experimento con equipo de tres agentes. La semilla del entrenador es 43.

La tarea de entrenamiento consiste en responder preguntas buscando en una colección de 66.581 párrafos de Wikipedia. El agente dispone de cinco búsquedas, cada una con tres coincidencias, y debe localizar la información relevante para responder. El modelo se entrena como un único agente con acceso a la colección completa, en contraste con la variante de equipo en la que tres copias del modelo comparten un tablero y cada una ve solo un tercio de la colección. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del GRPO descrito.

## Capacidades

- Generación de texto y respuesta a preguntas con apoyo de búsqueda en un corpus de párrafos de Wikipedia.
- Búsqueda iterativa dentro de una colección: hasta cinco consultas con tres coincidencias cada una.
- Razonamiento multi-paso orientado a localizar evidencia y formular una respuesta final.
- Entrenamiento con RL (GRPO) para optimizar la tasa de acierto en la tarea de búsqueda.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente; la interacción con la herramienta de búsqueda está integrada en el entorno de entrenamiento.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Visión o audio: no disponible.

## Casos de uso

- Investigación en aprendizaje por refuerzo para agentes de búsqueda: el checkpoint permite reproducir y analizar curvas de aprendizaje de GRPO en una tarea de recuperación de información con presupuesto acotado de consultas.
- Estudio comparativo de colaboración multiagente: sirve como línea base individual frente a la variante de equipo de tres agentes, permitiendo medir el efecto de dividir la colección y compartir un tablero.
- Evaluación de estrategias de búsqueda: al limitar a cinco consultas con tres coincidencias, el modelo es útil para estudiar cómo un agente decide qué consultas formular y cuándo detenerse.
- Reproducción de experimentos académicos: el repositorio incluye el checkpoint del entrenador, lo que facilita continuar el entrenamiento o reanudar desde el paso 30.
- Análisis de robustez ante corpus grandes: con 66.581 párrafos, el modelo permite estudiar el comportamiento de un agente único frente a un corpus amplio en tareas de question answering.
- Docencia y divulgación sobre RL aplicado a LLM: el tamaño de 4 mil millones de parámetros y la licencia Apache-2.0 facilitan su uso en entornos educativos y de laboratorio.

## Benchmarks y rendimiento

Resultados sobre 600 preguntas reservadas, evaluadas sobre 66.581 párrafos de Wikipedia:

| Configuracion | Acierto (agente unico, coleccion completa) | Acierto (agente en equipo de tres) |
|---|---|---|
| Modelo sin entrenar | 43% | 36% |
| Este modelo (entrenado en solitario, semilla 43) | 53% | 38% |
| Entrenado como equipo (misma semilla) | 50% | 46% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos exportados ocupan 8,8 GB en safetensors; en precisión de 16 bits se requiere aproximadamente esa cantidad de VRAM, más overhead de activaciones y contexto.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia cómoda en 16 bits; GPUs consumer de 12-16 GB pueden alojar el modelo con cuantización, aunque no se documentan cuantizaciones oficiales.
- Cabe en GPU consumer: sí, en tarjetas con al menos 12 GB de VRAM si se aplica cuantización; en 16 bits se recomienda 16 GB o más.
- Opciones de despliegue: Transformers (formato documentado en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados explícitamente en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| mcemri/commenv-task-wiki-alone-seed2 | ~4B | no disponible | Apache-2.0 | RL (GRPO) para búsqueda en Wikipedia | Hugging Face |
| Qwen/Qwen3-4B | ~4B | no disponible | Apache-2.0 | LLM generalista | Hugging Face |
| mcemri/commenv-task-wiki-untrained-start | ~4B | no disponible | Apache-2.0 | Punto de partida sin entrenar | Hugging Face |
| Equipo entrenado (misma semilla) | ~4B por agente | no disponible | Apache-2.0 | RL multiagente con tablero compartido | Hugging Face |

La comparativa se limita a variantes del mismo experimento; no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: el propio autor lo describe como "research checkpoints, not a product"; no está pensado para uso en producción.
- Rendimiento modesto: 53% de acierto en la tarea de búsqueda sobre 600 preguntas, lejos de un sistema fiable para aplicaciones reales.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3-4B, podría heredar sesgos del modelo base, pero no se documentan.
- Riesgo de alucinación: no evaluado en la información disponible; la tarea se centra en recuperación de evidencia, pero el modelo podría generar respuestas no sustentadas.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el estado de investigación y la falta de evaluación desaconsejan su uso en producción.
- Tamaño del repositorio: 33 GB, incluyendo el checkpoint del entrenador (22,5 GB); conviene descargar solo la carpeta `export/global_step_30/policy` si solo se necesita inferencia.
- Entrenamiento muy corto: solo 30 pasos de GRPO, lo que limita la generalización más allá de la tarea específica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-wiki-alone-seed2
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo de partida sin entrenar: https://huggingface.co/mcemri/commenv-task-wiki-untrained-start
- Repositorio de código y resultados: https://github.com/mert-cemri/mas_research (carpeta `marl`)
