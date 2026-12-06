# mcemri/commenv-task-many-alone

## Resumen

Este repositorio contiene un checkpoint de investigación, no un producto listo para producción. Se trata de Qwen3-4B afinado mediante aprendizaje por refuerzo (GRPO) durante 30 pasos para resolver tareas de respuesta múltiple sobre QAMPARI, un benchmark en el que cada pregunta admite entre 5 y 15 respuestas correctas distintas, cada una enunciada en un pasaje de Wikipedia diferente. El modelo actúa como un único agente que emite una sola respuesta, y sirve como control experimental frente a `mcemri/commenv-task-many`, que entrena tres copias del mismo modelo como equipo.

La tarea plantea un escenario de contexto limitado: cada pregunta llega con 108 pasajes candidatos que exceden la ventana de 8.192 tokens por llamada, de modo que el agente solo accede a unos 56 pasajes en orden aleatorio, que contienen en promedio el 56% de las respuestas. La recompensa es la F1 de la lista de nombres devuelta. El interés de esta ficha reside en su valor metodológico para estudiar comunicación multiagente y asignación de contexto bajo restricciones, más que en su utilidad como modelo generalista.

El modelo base es Qwen3-4B (Apache-2.0), un transformer denso de 4.000 millones de parámetros con modo de razonamiento. Este checkpoint hereda esa arquitectura y añade un ajuste RL específico de tarea, con una mejora medible de F1 de 28,2 a 39,5 sobre 800 preguntas reservadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B) |
| Parametros totales | 4.000 millones (aproximado, segun modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens por llamada del agente (limite de la tarea); contexto nativo del modelo base no indicado |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers); checkpoint del entrenador en `ckpt/global_step_30` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.000 millones de parámetros, y se afina con GRPO (Group Relative Policy Optimization) durante 30 pasos, comenzando desde el modelo sin entrenar. Cada paso emplea 96 preguntas con 8 repeticiones por pregunta, tomadas del split de entrenamiento de QAMPARI (Amouyal et al., 2023). La recompensa es la F1 de la lista de respuestas, donde un nombre se considera correcto si coincide con alguno de los nombres aceptados para una respuesta.

La innovación metodológica no está en la arquitectura, sino en el protocolo experimental: el agente recibe solo la porción del montón de 108 pasajes que cabe en 8.192 tokens (unos 56 pasajes en orden aleatorio), lo que cubre de media el 56% de las respuestas. Este diseño aísla el efecto del RL sobre la capacidad de extraer y listar respuestas dispersas bajo restricción de contexto, y establece la línea base contra la que se compara la variante multiagente. No se documentan detalles sobre datos de RLHF adicionales, composición del dataset más allá de QAMPARI ni innovaciones de decodificación.

## Capacidades

- Generación de listas de respuestas a preguntas con múltiples respuestas correctas (tarea QAMPARI).
- Extracción de información dispersa en un conjunto de pasajes de Wikipedia bajo ventana de contexto limitada.
- Razonamiento de un solo paso: el agente emite una única respuesta, sin iteración ni llamadas múltiples.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes multi-paso (precisamente es el control de un solo paso frente a la variante multiagente).
- Capacidades multilingües: no disponibles (la tarea es en inglés, según QAMPARI).
- No se documenta modo de razonamiento explícito, visión ni audio en este checkpoint.

## Casos de uso

- Investigación en aprendizaje por refuerzo: sirve como línea base controlada para medir el efecto de GRPO sobre una tarea de recuperación y listado, comparándolo con la variante multiagente `commenv-task-many`.
- Estudio de comunicación multiagente: al ser el contrapunto de un equipo de tres agentes, permite cuantificar cuánto aporta la colaboración frente a un único agente con el mismo presupuesto de contexto.
- Evaluación de asignación de contexto: útil para experimentos sobre qué porción de un corpus grande conviene mostrar a un modelo cuando no cabe entero, usando la cobertura de respuestas (56% de media) como variable.
- Reproducción de experimentos: el repositorio incluye código, archivos de resultados y conversaciones puntuadas, lo que facilita replicar el protocolo y verificar las métricas.
- Análisis de precisión frente a exhaustividad: el modelo mejora sobre todo en precisión (de 29,0 a 45,6) y reduce el número de nombres listados (de 12,3 a 8,0), lo que lo hace útil para estudiar el equilibrio precision-recall en generación de listas.
- Docencia y formación: ejemplo práctico de fine-tuning con GRPO sobre un benchmark existente, con métricas e intervalos de confianza publicados.

## Benchmarks y rendimiento

Resultados sobre 800 preguntas reservadas (400 del split dev y 400 del test), escala 0-100:

| Metrica | Sin entrenar | Este modelo | Diferencia (IC 95%) |
|---|---|---|---|
| F1 | 28,2 | 39,5 | +11,3 (9,7 a 12,9) |
| Recall (respuestas encontradas) | 36,3 | 40,9 | +4,6 (2,8 a 6,3) |
| Precision (nombres listados correctos) | 29,0 | 45,6 | +16,6 (14,6 a 18,7) |
| Nombres en la lista | 12,3 | 8,0 | no indicado |

Comparativas internas del autor con el modelo sin entrenar: un equipo de tres agentes que comparte el montón obtiene F1 30,9; un agente que lee el montón por partes en 6 llamadas con notas propias obtiene F1 37,7. Los intervalos se obtuvieron remuestreando las 800 preguntas 10.000 veces. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,8 GB en precisión nativa (tamaño del export en safetensors); en fp16/bf16 ronda los 8-9 GB, y en cuantización de 4 bits podría situarse en torno a 2,5-3 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas: una RTX 4090 (24 GB) o A100/H100 para inferencia en precisión completa; tarjetas consumer de 12-16 GB pueden alojar el modelo en bf16 con margen ajustado.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más en bf16, y en 8 GB con cuantización (no publicada, habría que generarla).
- Opciones de despliegue: Transformers (carga documentada con `AutoModelForCausalLM` y subcarpeta `export/global_step_30/policy`); vLLM, llama.cpp u Ollama requerirían conversión a GGUF no incluida en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en QAMPARI (protocolo del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (un agente, 1 llamada) | 4.000 M | 8.192 tokens/llamada | 39,5 | Apache-2.0 | Hugging Face |
| commenv-task-many (equipo de 3) | 3 x 4.000 M | 8.192 tokens/llamada | 30,9 (sin entrenar) | Apache-2.0 | Hugging Face |
| Qwen3-4B sin entrenar (1 llamada) | 4.000 M | 8.192 tokens/llamada | 28,2 | Apache-2.0 | Hugging Face |
| Qwen3-4B sin entrenar (6 llamadas con notas) | 4.000 M | 8.192 tokens/llamada | 37,7 | Apache-2.0 | Hugging Face |

La comparación se limita al ecosistema del propio autor; no se dispone de datos de otros modelos en esta tarea concreta.

## Limitaciones y advertencias

- Checkpoint de investigación, no un producto: el autor lo describe explícitamente como "research checkpoints, not a product".
- Entrenamiento muy corto (30 pasos de GRPO), lo que limita la generalización fuera de la tarea QAMPARI.
- Solo accede a la porción del montón que cabe en 8.192 tokens (unos 56 de 108 pasajes, 56% de las respuestas de media), por lo que el recall está acotado por diseño.
- Riesgo de alucinación: al generar listas de nombres, puede incluir entidades no presentes en los pasajes; la precisión de 45,6 indica que más de la mitad de los nombres listados no son correctos.
- Idiomas soportados no documentados; la tarea y el benchmark son en inglés.
- Sin datos publicados sobre sesgos, seguridad o comportamiento fuera de distribución.
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza experimental y las métricas limitadas desaconsejan su uso en producción.
- El checkpoint del entrenador (22,5 GB) no incluye `trainer_state.pt`, lo que puede complicar la reanudación exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-many-alone
- Variante multiagente: https://huggingface.co/mcemri/commenv-task-many
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Benchmark QAMPARI: https://github.com/samsam3232/qampari
- Código, resultados y conversaciones: https://github.com/mert-cemri/mas_research (carpeta `marl`)
