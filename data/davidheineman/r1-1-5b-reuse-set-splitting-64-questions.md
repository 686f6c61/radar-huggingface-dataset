# davidheineman/r1-1.5b-reuse-set-splitting-64-questions

## Resumen

Este repositorio contiene un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. Lo publica el usuario davidheineman dentro de una línea de trabajo etiquetada como "science-of-rl-data", orientada al estudio de la reutilización de datos en el entrenamiento con refuerzo. No es un modelo fundacional nuevo, sino un ajuste fino de bajo rango que modifica el comportamiento del modelo base en una tarea concreta: "Set splitting" (partición de conjuntos), entrenado con 4.096 respuestas generadas a partir de un pool de 64 preguntas.

El interés del artefacto es fundamentalmente experimental y de investigación: sirve para analizar cómo influye la reutilización de un conjunto pequeño de preguntas (64) durante muchas iteraciones de entrenamiento (4.096 respuestas) en el comportamiento del modelo. Al estar construido sobre DeepSeek-R1-Distill-Qwen-1.5B, hereda la arquitectura transformer densa de Qwen2.5-1.5B, con 1.500 millones de parámetros, y las capacidades de razonamiento de la destilación de R1.

La relevancia práctica es limitada para producción: se trata de un adaptador de nicho, con cero descargas y sin licencia declarada, pensado para reproducir experimentos sobre dinámica de datos en RL. No obstante, resulta útil como referencia metodológica para quienes investigan la eficiencia del entrenamiento con datos reutilizados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Qwen2.5-1.5B) con adaptador LoRA |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA añade un número no especificado de parámetros de bajo rango |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base; el modelo base Qwen2.5 soporta hasta 32.768 tokens, pero no se confirma aquí) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un modelo denso de 1.500 millones de parámetros derivado de Qwen2.5-1.5B y destilado a partir de DeepSeek-R1. El ajuste se realiza mediante LoRA (PEFT), es decir, se congelan los pesos del modelo base y se entrenan matrices de bajo rango insertadas en las capas de atención y proyección. El resultado es un checkpoint ligero (el repositorio ocupa 0,1 GB) que debe combinarse con el modelo base para su uso.

Según la model card, el entrenamiento consistió en 4.096 respuestas generadas sobre un pool de 64 preguntas para la tarea de "Set splitting", en el marco de un experimento etiquetado como "science-of-rl-data" y "reinforcement-learning". Se describe como "one final LoRA teacher", lo que sugiere que el adaptador actúa como profesor en un esquema de destilación o generación de datos dentro de un pipeline de RL. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se detalla la innovación técnica más allá de la propia reutilización de datos.

## Capacidades

- Generación de texto condicionada al modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento de tipo cadena de pensamiento heredado de la destilación de DeepSeek-R1 (etiquetas think).
- Resolución de tareas de partición de conjuntos ("Set splitting"), el dominio específico del adaptador.
- Capacidades de matemáticas y código heredadas del modelo base (no verificadas en este adaptador).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador permite reproducir el experimento de entrenar con 64 preguntas reutilizadas en 4.096 respuestas y medir el efecto en el comportamiento del modelo.
- Estudio de sobreajuste por reutilización: sirve para analizar si un pool pequeño de preguntas provoca memorización o degradación en tareas de partición de conjuntos.
- Generación de datos sintéticos: al actuar como "teacher", puede emplearse para producir respuestas etiquetadas en tareas de set splitting que alimenten otros pipelines de entrenamiento.
- Evaluación comparativa de adaptadores LoRA: permite contrastar este checkpoint con otras variantes del mismo autor sobre el mismo modelo base.
- Reproducción de experimentos de "science-of-rl-data": útil para validar metodologías de entrenamiento con datos limitados antes de escalar a modelos mayores.
- Docencia y formación en RL: como ejemplo práctico y ligero (0,1 GB) de cómo se construye y carga un adaptador PEFT sobre un modelo destilado de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parámetros requiere aproximadamente 3 GB en FP16 y alrededor de 1 GB en cuantización de 4 bits; el adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, GTX 1660 Super en cuantización).
- Opciones de despliegue: transformers + peft (según la model card), llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, y vLLM o TGI si se fusionan los pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| r1-1.5b-reuse-set-splitting-64-questions (este) | 1.500 M (base) + LoRA | no disponible | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | 32.768 tokens (según modelo base) | MIT (según el modelo base) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B | 1.500 M | 32.768 tokens | Apache 2.0 | Hugging Face |

La comparación se limita al modelo base y a Qwen2.5-1.5B, ya que no se dispone de datos de rendimiento del adaptador ni de alternativas específicas de la misma tarea. No hay benchmarks publicados que permitan contrastar capacidades.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado exclusivamente para la tarea de "Set splitting" con 64 preguntas; su uso fuera de ese dominio puede degradar el comportamiento del modelo base.
- Riesgo de sobreajuste: la reutilización de un pool de solo 64 preguntas durante 4.096 respuestas puede provocar memorización y escasa generalización.
- Licencia no declarada: no se especifica licencia, lo que impide confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base (MIT) antes de cualquier despliegue.
- Idiomas no declarados: no se confirma el soporte multilingüe del adaptador.
- Riesgo de alucinación: heredado del modelo base DeepSeek-R1-Distill-Qwen-1.5B, especialmente en razonamiento prolongado.
- Sin benchmarks: no hay métricas publicadas que permitan evaluar su calidad frente a alternativas.
- Cero descargas y cero likes: no existe validación comunitaria del artefacto.
- Fecha de creación futura (2026-12-11) en los metadatos: conviene tratar los datos temporales con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-set-splitting-64-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio Transformers: https://github.com/huggingface/transformers
