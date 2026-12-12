# davidheineman/r1-1.5b-reuse-pol-polarization-32-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, desarrollado por el usuario davidheineman. No se trata de un modelo entrenado desde cero, sino de un ajuste fino ligero orientado a un experimento de investigación etiquetado como "science-of-rl-data", concretamente sobre reutilización de datos (data reuse) en un escenario de "polarización" con un conjunto de 32 preguntas. El adaptador se entrenó durante 4.096 respuestas según indica la model card.

El modelo base es un destilado de DeepSeek-R1 sobre Qwen de 1.500 millones de parámetros, lo que lo sitúa en la gama de modelos pequeños con capacidades de razonamiento heredadas del proceso de destilación. El adaptador añade una capa de especialización muy concreta, presumiblemente para estudiar cómo el reentrenamiento repetido sobre un conjunto reducido de preguntas afecta al comportamiento del modelo.

Por su naturaleza experimental y su reducido conjunto de datos (32 preguntas), este adaptador no está pensado como un modelo de producción general, sino como un artefacto de investigación para estudiar dinámicas de entrenamiento con RL y reutilización de datos. La información pública disponible es muy limitada: no se especifican licencia, idiomas ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de tamano no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen de 1.5B, valor exacto no confirmado) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen con 1.500 millones de parámetros, destilado a partir de DeepSeek-R1. El ajuste se realizó mediante LoRA (Low-Rank Adaptation) usando la librería PEFT, lo que implica que solo se entrenan matrices de bajo rango añadidas a las capas del modelo base, manteniendo congelados los pesos originales.

Según la model card, el entrenamiento consistió en 4.096 respuestas sobre un conjunto de 32 preguntas, en el marco de un experimento de "polarización" dentro de una línea de investigación sobre reutilización de datos y ciencia del RL. No se detallan la composición del dataset, la función de recompensa, el algoritmo de RL empleado (PPO, GRPO u otro) ni hiperparámetros como el rango LoRA, la tasa de aprendizaje o el número de épocas. No se menciona el uso de RLHF o DPO explícito más allá de la etiqueta "reinforcement-learning".

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base DeepSeek-R1-Distill-Qwen-1.5B, incluyendo cadenas de razonamiento con etiquetas think.
- Especializacion experimental sobre un conjunto reducido de 32 preguntas en el escenario de "polarizacion" definido por el autor.
- Soporte de tool calling / function calling: no confirmado para el adaptador (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no confirmado para el adaptador.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles para el adaptador; el base soporta razonamiento estilo R1.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como artefacto para estudiar como el reentrenamiento repetido sobre un pool fijo de 32 preguntas afecta a la distribucion de respuestas y al comportamiento del modelo.
- Analisis de polarizacion de politicas: permite reproducir el experimento de "Pol polarization" descrito por el autor y comparar el comportamiento del adaptador frente al modelo base.
- Estudio de sobreajuste en conjuntos pequenos: con solo 32 preguntas y 4.096 respuestas, es util para medir hasta que punto un modelo pequeno memoriza o generaliza.
- Reproducibilidad de experimentos de ciencia del RL: al ser un adaptador PEFT ligero (0,1 GB), facilita la replicacion de resultados en entornos con recursos limitados.
- Docencia y formacion: sirve como ejemplo practico de como aplicar LoRA sobre un modelo destilado de razonamiento con PEFT y transformers.
- Pruebas de infraestructura de inferencia con adaptadores: util para validar pipelines que cargan un modelo base mas un adaptador LoRA en herramientas como vLLM o TGI con soporte de PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en precision completa (fp16) requiere aproximadamente 3 GB; en cuantizacion de 8 bits alrededor de 1,5-2 GB; en 4 bits aproximadamente 1-1,5 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para el modelo base en cuantizacion; para fp16 se recomienda 6 GB o mas (RTX 3060, RTX 4060, RTX 4090).
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers con PEFT (metodo indicado en la model card), llama.cpp/Ollama (requiere fusionar el adaptador con el base o usar soporte LoRA), vLLM y TGI (con soporte de adaptadores PEFT).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-pol-polarization-32-questions (este) | 1.5B + LoRA | no disponible | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.5B | no disponible | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens (segun familia Qwen2.5) | Apache 2.0 (segun familia Qwen2.5) | Hugging Face |

La comparacion con alternativas genericas de 1.5B no es directa, ya que este adaptador esta especializado en un experimento concreto de investigacion y no en tareas generales. Los datos de contexto y licencia de los modelos DeepSeek-R1-Distill no se confirman en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un conjunto extremadamente reducido (32 preguntas), lo que implica un riesgo alto de sobreajuste y escasa generalizacion fuera de ese dominio.
- No es un modelo de proposito general: no debe usarse como sustituto del modelo base para tareas de produccion.
- Sesgos conocidos: no documentados; hereda los posibles sesgos del modelo base y del dataset de entrenamiento.
- Riesgo de alucinacion: presente, como en cualquier modelo de lenguaje; no se ha evaluado especificamente.
- Limitaciones de contexto o idioma: no documentadas; depende del modelo base.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial. Se recomienda consultar la licencia del modelo base antes de cualquier uso.
- Caveat para produccion: al ser un artefacto de investigacion con cero descargas y sin evaluacion publica, no se recomienda su uso en entornos productivos sin una validacion exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-pol-polarization-32-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
