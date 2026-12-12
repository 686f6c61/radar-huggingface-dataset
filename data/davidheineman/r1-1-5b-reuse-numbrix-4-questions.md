# davidheineman/r1-1.5b-reuse-numbrix-4-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Numbrix — 4 questions", desarrollado por el usuario davidheineman sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. Se trata de un artefacto de investigación centrado en el estudio de la reutilización de datos en el contexto del aprendizaje por refuerzo (etiqueta science-of-rl-data), más que de un modelo de propósito general. El adaptador se entrenó como "teacher" final para la tarea Numbrix (un rompecabezas lógico numérico similar al Hidato) con un pool de cuatro preguntas y 4.096 respuestas.

El modelo hereda la arquitectura del base: un transformer decoder-only Qwen de aproximadamente 1.500 millones de parámetros, destilado a partir de DeepSeek-R1. El adaptador LoRA añade un conjunto reducido de pesos entrenables (el repositorio ocupa unos 0,1 GB) que modifican el comportamiento del base para la tarea específica del experimento.

Su relevancia es acotada y experimental: sirve como material reproducible para estudiar cómo afecta la reutilización de un conjunto pequeño de preguntas durante el entrenamiento con RL. No está pensado para despliegue en producción ni para tareas generales, y no cuenta con descargas ni validación comunitaria en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen) con adaptador LoRA (PEFT) |
| Parametros totales | ~1.500 millones en el modelo base; adaptador LoRA de tamano reducido (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se monta sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen con unos 1.500 millones de parámetros, destilado a partir de DeepSeek-R1. El adaptador en sí es un LoRA (Low-Rank Adaptation) gestionado mediante la librería PEFT, que introduce matrices de bajo rango en determinadas capas del modelo base sin modificar los pesos originales.

Según la model card, el adaptador se entrenó como "teacher" final para la tarea Numbrix con 4.096 respuestas y un pool de cuatro preguntas. El entrenamiento se enmarca en el estudio de la reutilización de datos dentro del aprendizaje por refuerzo (science-of-rl-data). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO más allá de la etiqueta reinforcement-learning. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Resolución de la tarea Numbrix (rompecabezas lógico numérico) para la que fue entrenado el adaptador.
- Razonamiento paso a paso heredado del base destilado de R1, que emplea etiquetas think en su formato de salida.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado para este adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (visión, audio, modo thinking): no disponibles más allá del razonamiento del base.

## Casos de uso

- Reproducción de experimentos de ciencia del RL: el adaptador permite replicar el estudio de reutilización de datos con un pool de cuatro preguntas y 4.096 respuestas, sirviendo como referencia para comparar curvas de aprendizaje.
- Investigación sobre destilación y LoRA: útil para analizar cómo un adaptador de bajo rango modifica el comportamiento de un modelo destilado de R1 en tareas acotadas.
- Evaluación de sobreajuste en datasets pequeños: al entrenarse con solo cuatro preguntas, permite estudiar fenómenos de memorización y generalización en tareas lógicas.
- Generación de soluciones de rompecabezas Numbrix: el adaptador puede emplearse para producir soluciones del juego en entornos de prueba controlados.
- Docencia y divulgación: sirve como ejemplo práctico de cómo se monta un adaptador PEFT sobre un modelo base con la API de transformers y peft.
- Baseline para comparativas de RL: puede usarse como punto de partida ("teacher") en pipelines de destilación o entrenamiento de estudiantes más pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parámetros requiere aproximadamente 3 GB en fp16 y alrededor de 1-1,5 GB en cuantización de 4 bits; el adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el base en fp16; para cuantización de 4 bits basta con GPUs de gama media.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 6 GB o más.
- Opciones de despliegue: transformers + peft (según la model card), llama.cpp/Ollama tras fusionar y convertir el adaptador, y vLLM si se fusionan los pesos del adaptador en el base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| r1-1.5b-reuse-numbrix-4-questions (este) | ~1,5 B (base) + LoRA | No disponible | No disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | ~1,5 B | No disponible | No disponible en la informacion | Hugging Face (modelo base) |
| Qwen2.5-1.5B | ~1,5 B | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigación: no está diseñado ni validado para uso en producción.
- Entrenado con un pool de solo cuatro preguntas, lo que implica un riesgo elevado de sobreajuste y escasa generalización fuera de la tarea Numbrix.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene consultar la licencia del modelo base antes de cualquier despliegue.
- Idiomas soportados no declarados: el comportamiento multilingüe no está garantizado.
- Riesgo de alucinación inherente al modelo base destilado de R1, especialmente en dominios fuera del entrenamiento.
- Sin descargas ni validación comunitaria: no hay evidencia externa de calidad o estabilidad.
- El adaptador requiere cargar el modelo base completo; no es autónomo.
- Longitud de contexto y cuantizaciones no documentadas en la información disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-numbrix-4-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://huggingface.co/docs/peft
- Librería transformers: https://huggingface.co/docs/transformers
