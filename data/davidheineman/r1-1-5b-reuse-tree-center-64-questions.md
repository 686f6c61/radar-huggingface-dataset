# davidheineman/r1-1.5b-reuse-tree-center-64-questions

## Resumen

Este repositorio contiene un adaptador LoRA de tipo PEFT sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, desarrollado por el usuario davidheineman. No se trata de un modelo entrenado de cero, sino de un ajuste fino ligero (adapter) orientado a experimentos de "science-of-rl-data", concretamente al estudio de reutilización de datos (data reuse) mediante una estrategia denominada "Tree center" con un pool de 64 preguntas y 4.096 respuestas generadas. El adaptador actúa como un "teacher" LoRA final dentro de un pipeline de investigación sobre reinforcement learning y datos sintéticos.

El modelo hereda la arquitectura del base: un transformer decoder-only de la familia Qwen de 1.500 millones de parámetros, destilado a partir de DeepSeek-R1. El adaptador en sí es de tamaño reducido (el repositorio ocupa 0,1 GB) y se carga sobre el modelo base mediante la librería PEFT. Su relevancia es fundamentalmente de investigación: sirve como artefacto reproducible para estudiar cómo la reutilización de datos y la organización en árbol afectan al comportamiento de modelos pequeños en tareas de razonamiento.

No se dispone de información sobre licencia, idiomas soportados ni benchmarks publicados en la información proporcionada. El modelo está pensado para generación de texto y no cuenta con descargas ni likes en el momento de la consulta, lo que sugiere un uso experimental y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: DeepSeek-R1-Distill-Qwen-1.5B) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones en el modelo base; adaptador LoRA de tamaño reducido (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter PEFT); el base en formato transformers |
| Libreria | peft |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se monta sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.500 millones de parámetros que combina la arquitectura Qwen con la destilación de capacidades de razonamiento de DeepSeek-R1. Sobre esta base se aplica un ajuste fino mediante LoRA (Low-Rank Adaptation), que congela los pesos originales e introduce matrices de bajo rango entrenables, lo que reduce drásticamente el coste computacional y el tamaño del artefacto.

Según la model card, el entrenamiento corresponde a un "teacher LoRA" final para la variante "Tree center", entrenado durante 4.096 respuestas con un pool de 64 preguntas. Este esquema encaja en una línea de investigación sobre reutilización de datos en reinforcement learning (etiqueta science-of-rl-data), donde se estudia cómo reutilizar respuestas y organizarlas en estructuras de árbol para mejorar el aprendizaje. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO más allá de la naturaleza de reinforcement learning del experimento.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento de tipo cadena de pensamiento (el base es un destilado de R1, que emplea etiquetas think).
- Resolución de problemas matemáticos y de lógica simples, limitados por el tamaño de 1.500 millones de parámetros.
- Generación de código básico, condicionada a la capacidad del modelo base.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidad especial: adaptador de investigación para experimentos de reutilización de datos en RL, no un modelo de propósito general.

## Casos de uso

- Investigación en science-of-rl-data: el adaptador sirve como artefacto reproducible para estudiar cómo la reutilización de datos y la estructura en árbol afectan al aprendizaje; se carga con PEFT sobre el base para replicar experimentos.
- Destilación y generación de datos sintéticos: al ser un "teacher LoRA", puede emplearse para generar respuestas de referencia que alimenten pipelines de entrenamiento de modelos más pequeños.
- Experimentos de ajuste fino eficiente: sirve como ejemplo práctico de cómo aplicar LoRA sobre un modelo de 1.500 millones de parámetros con un repositorio de apenas 0,1 GB.
- Evaluación comparativa de estrategias de datos: permite contrastar la variante "Tree center" con otras configuraciones del mismo autor en tareas de razonamiento.
- Prototipado de razonamiento en entornos con recursos limitados: al partir de un base de 1.500 millones, puede ejecutarse en GPU de consumo para pruebas de concepto.
- Docencia y formación: útil para ilustrar el flujo completo de PEFT (carga del base, montaje del adaptador, tokenizador compartido) en cursos de aprendizaje automático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones en FP16 requiere aproximadamente 3 GB de VRAM; en cuantización de 8 bits, alrededor de 1,5-2 GB; en 4 bits, en torno a 1 GB. El adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, RTX 3050, RTX 3060, RTX 4060).
- Opciones de despliegue: transformers + PEFT (flujo documentado en la model card); llama.cpp y Ollama requerirían fusionar el adaptador con el base y convertir a GGUF; vLLM y TGI admiten el base, pero la integración del adaptador LoRA requiere configuración adicional.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-tree-center-64-questions (este) | 1.500 M (base) + LoRA | no disponible | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.500 M | no disponible | no disponible en la información | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B | 1.500 M | 32.768 tokens (referencia de la familia Qwen2.5) | Apache 2.0 (referencia) | Hugging Face |

La comparación detallada de rendimiento con alternativas no está disponible, ya que no se han publicado benchmarks para este adaptador. La principal diferencia frente al base es la especialización del adaptador en el experimento de reutilización de datos, no una mejora de capacidades generales.

## Limitaciones y advertencias

- Es un adaptador de investigación, no un modelo de producción: no hay benchmarks ni evaluación de calidad publicada.
- Riesgo de alucinación inherente al modelo base de 1.500 millones, agravado por la falta de validación del ajuste.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor y al modelo base.
- Idiomas soportados no documentados; el comportamiento multilingüe dependerá del base.
- Longitud de contexto no especificada en la información disponible.
- El adaptador requiere cargar el modelo base completo, por lo que el consumo de recursos es el del base más la sobrecarga de PEFT.
- Sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.
- El nombre y la model card indican un propósito experimental (pool de 64 preguntas, 4.096 respuestas); no debe interpretarse como un modelo afinado para tareas generales.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-tree-center-64-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://github.com/huggingface/peft
