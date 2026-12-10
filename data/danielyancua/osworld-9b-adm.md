# DanielYanCua/OSWorld-9B-ADM

## Resumen

OSWorld-9B-ADM es un modelo de decisión de acciones (action decision model, ADM) para agentes de uso de ordenador, presentado en el artículo *Action Decision Models for Computer Use*. Lo desarrolla DanielYanCua a partir de Qwen3.5-9B, inicializado desde el actor OSWorld-9B-SFT y afinado para elegir, en cada paso, una de las cinco acciones candidatas que propone ese actor. No genera acciones desde cero: actúa como un selector razonado que reordena y filtra el espacio de propuestas del actor, un esquema de verificación y selección típico de los sistemas de agentes actuales.

El modelo resuelve un problema concreto de los agentes GUI: la alta varianza del muestreo de acciones. En lugar de ejecutar la primera acción muestreada, el ADM recibe la tarea, los últimos cinco pasos, la captura de pantalla actual y las cinco candidatas, escribe un razonamiento breve y devuelve la selección en formato JSON. Es relevante porque demuestra que un modelo de 9.400 millones de parámetros puede mejorar el bucle de decisión de un agente de escritorio sin necesidad de un modelo mayor.

Arquitectura multimodal de tipo transformer (familia Qwen3.5) con torre de visión, contexto no especificado en la información disponible y pesos en safetensors bf16. El repositorio ocupa 18,8 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), con torre de visión congelada durante el ajuste |
| Parametros totales | 9.409.813.744 (9,41 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de OSWorld-9B-SFT, un actor de la familia Qwen3.5-9B con capacidad image-text-to-text, y se ajusta mediante full fine-tune con la torre de visión congelada. El entrenamiento usa el subconjunto `selection` del dataset ADM-OSWorld-Data: 33.338 filas derivadas de 4.181 estados del corpus SFT del actor. En cada estado, las muestras del actor se agruparon en conjuntos de cinco candidatas y un modelo GPT-6.1 Sol generó una razón de dos o tres frases y eligió una acción; el objetivo de entrenamiento es esa razón dentro del bloque think seguido de `{"selection": N}`.

Hiperparámetros: learning rate 3e-6 con schedule coseno, warmup 0.1, 3 épocas (1.563 pasos) y batch global de 64. La innovación técnica principal es el esquema de decisión: el ADM no sustituye al actor, sino que opera sobre su distribución de propuestas, lo que reduce el coste de exploración y añade una capa de razonamiento explícito antes de ejecutar la acción. El despliegue recomendado es vLLM con `--reasoning-parser qwen3`, thinking activado y hasta 1.024 tokens nuevos por paso.

## Capacidades

- Selección razonada de acciones entre cinco candidatas propuestas por el actor, con salida JSON `{"selection": N}`.
- Razonamiento breve en el bloque think antes de decidir (etiquetas think).
- Comprensión multimodal de capturas de pantalla (image-text-to-text) combinada con el estado de la tarea.
- Seguimiento de contexto de interacción: recibe la tarea y los últimos cinco pasos del agente.
- Integración en bucles de agente de uso de ordenador (OSWorld) mediante el código de referencia.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes de escritorio en entornos OSWorld: el ADM se inserta en el bucle del actor para elegir entre cinco candidatas por paso, reduciendo la varianza del muestreo en tareas de ofimática y navegación.
- Automatización de flujos GUI de back office: dado un objetivo y la captura de pantalla, el modelo selecciona la acción más coherente con los últimos cinco pasos, lo que permite cadenas de clics y escritura más estables.
- Verificación de acciones antes de ejecutarlas: al razonar explícitamente sobre las candidatas, actúa como capa de control que descarta propuestas incoherentes con la tarea.
- Investigación en agentes computer-use: sirve como componente reproducible para estudiar el efecto del filtrado de propuestas frente al muestreo directo del actor.
- Evaluación de políticas de agente: permite comparar el rendimiento del actor con y sin ADM en el mismo benchmark, aislando la contribución de la etapa de decisión.
- Prototipado de asistentes de escritorio con razonamiento visible: el bloque think y la salida JSON estructurada facilitan la auditoría de por qué se eligió cada acción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 19 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede servir en bf16 con contexto corto.
- Cabe en GPU de consumo: sí, en RTX 4090 o superiores; en GPUs de 16 GB requeriría cuantización, no documentada en la información disponible.
- Opciones de despliegue: vLLM con `--reasoning-parser qwen3` (recomendado por el autor); otros motores no confirmados.
- Latencia y throughput: no disponibles; el autor limita la generación a 1.024 tokens nuevos por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSWorld-9B-ADM | 9,41 mil millones | No disponible | Selector de acciones sobre 5 candidatas del actor | Apache 2.0 | Hugging Face |
| OSWorld-9B-SFT (actor base) | No disponible | No disponible | Generacion de acciones GUI | No disponible | Hugging Face |
| Qwen3.5-9B (familia base) | ~9 mil millones | No disponible | Modelo multimodal generalista | No disponible | No disponible |

La comparación con alternativas de la misma categoría (modelos de decisión para computer use) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Depende del actor: solo elige entre las cinco candidatas que este propone; si ninguna es correcta, el ADM no puede recuperar la tarea.
- El razonamiento de entrenamiento lo generó GPT-6.1 Sol, por lo que puede heredar sesgos y estilo de ese modelo.
- Riesgo de alucinación en la justificación del bloque think, aunque la salida final esté restringida a un índice.
- Longitud de contexto e idiomas soportados no documentados; el prompt asume tareas y pasos en el formato del código de referencia.
- Sin benchmarks publicados: el rendimiento real en OSWorld no puede verificarse con la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5 y del dataset.
- Repositorio con 0 descargas y 0 likes: ecosistema y validación comunitaria inexistentes en el momento de la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DanielYanCua/OSWorld-9B-ADM
- Actor base: https://huggingface.co/DanielYanCua/OSWorld-9B-SFT
- Dataset: https://huggingface.co/datasets/DanielYanCua/ADM-OSWorld-Data
- Paper: https://arxiv.org/abs/2612.11711
- Código: https://github.com/RAIVNLab/action-decision-models
- Colección: https://huggingface.co/collections/zixianma/action-decision-models-6b131876ae64dcd96c2f4982
