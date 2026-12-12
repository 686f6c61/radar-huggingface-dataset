# davidheineman/r1-1.5b-reuse-shared-substring-counting-256-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Shared substring counting — 256 questions", desarrollado por el usuario davidheineman dentro de una línea de investigación etiquetada como "science-of-rl-data". No se trata de un modelo base independiente, sino de un ajuste fino mediante PEFT sobre el modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parametros derivado de Qwen2.5 y destilado a partir de DeepSeek-R1.

El adaptador se ha entrenado para la tarea especifica de conteo de subcadenas compartidas (shared substring counting), un problema de razonamiento algorítmico, con un total de 4.096 respuestas generadas sobre un pool de 256 preguntas. El objetivo declarado es servir como "teacher" final de LoRA en experimentos sobre reutilización de datos en aprendizaje por refuerzo, lo que lo sitúa en el ámbito de la investigación metodológica más que en el de un modelo listo para producción.

Por su naturaleza experimental, el repositorio no incluye información sobre licencia, idiomas soportados ni resultados de benchmarks. Su interés es fundamentalmente académico: permite reproducir y estudiar cómo la reutilización de un conjunto reducido de preguntas afecta al comportamiento del modelo en una tarea de razonamiento concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (adaptador LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B, basado en Qwen2.5) |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA anade un subconjunto adicional no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso de 1.500 millones de parametros que combina la arquitectura Qwen2.5 con destilación de trazas de razonamiento de DeepSeek-R1. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) a través de la librería PEFT, lo que implica que solo se entrenan matrices de bajo rango mientras los pesos del modelo base permanecen congelados.

Según la model card, el entrenamiento consistió en 4.096 respuestas generadas sobre un pool de 256 preguntas de la tarea "shared substring counting", enmarcado en un flujo de reinforcement learning y estudio de reutilización de datos. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO más allá del contexto de RL mencionado en las etiquetas. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento algorítmico especializado en la tarea de conteo de subcadenas compartidas.
- Razonamiento multi-paso heredado del modelo base DeepSeek-R1-Distill-Qwen-1.5B, que emplea etiquetas think para trazas de razonamiento.
- Ajuste específico para un dominio acotado de problemas de conteo, no para uso generalista.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como teacher de referencia para estudiar cómo un pool reducido de 256 preguntas y 4.096 respuestas afecta a la calidad del ajuste, permitiendo comparar curvas de aprendizaje frente a otros adaptadores de la misma serie.
- Reproducción de experimentos de science-of-rl-data: investigadores pueden cargar el adaptador con PEFT y el modelo base para replicar los resultados del estudio y analizar la dinámica de entrenamiento.
- Evaluación de tareas de conteo de subcadenas: útil como banco de pruebas controlado para medir la capacidad de razonamiento algorítmico de modelos pequeños destilados.
- Estudio de destilación y LoRA: permite analizar cómo un adaptador de bajo rango modifica el comportamiento de un modelo de 1.500 millones de parámetros en una tarea concreta.
- Generación de datos sintéticos para esa tarea: el adaptador puede emplearse para producir respuestas adicionales de conteo de subcadenas que alimenten pipelines de entrenamiento posteriores.
- Comparación de metodologías de ajuste: sirve como línea base frente a otros adaptadores de la misma familia (por ejemplo, variantes con distintos tamaños de pool de preguntas) para aislar el efecto de la reutilización de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parámetros requiere aproximadamente 3 GB en FP16 y en torno a 1-1,5 GB en cuantización de 4 bits (estimación general para modelos de este tamaño; no confirmada para este adaptador).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16, como RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM en FP16, y en 4 GB con cuantización.
- Opciones de despliegue: transformers + PEFT (según el ejemplo de la model card); vLLM, llama.cpp, Ollama o TGI requerirían fusionar el adaptador con el modelo base, lo cual no está documentado en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-shared-substring-counting-256-questions (adaptador) | 1.500 M (base) | no disponible | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (modelo base) | 1.500 M | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Qwen2.5-1.5B (familia base) | 1.500 M | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

La comparación con alternativas de la misma categoría se limita al modelo base, ya que no se dispone de datos de rendimiento ni de otros adaptadores equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigación: no está pensado para uso en producción ni para tareas generales de generación de texto.
- Especialización extrema: el ajuste se limita a la tarea de conteo de subcadenas compartidas, por lo que su comportamiento fuera de ese dominio puede degradarse respecto al modelo base.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; debe verificarse con el autor y con la licencia del modelo base.
- Idiomas no documentados: se desconoce el soporte multilingüe real del adaptador.
- Riesgo de alucinación: inherente a los modelos de lenguaje, especialmente en tareas de razonamiento algorítmico donde el modelo puede producir trazas plausibles pero incorrectas.
- Sesgos: no documentados en la información proporcionada.
- Sin benchmarks: la ausencia de métricas publicadas impide evaluar su calidad frente a alternativas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- Requiere cargar el modelo base por separado, lo que añade complejidad de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-shared-substring-counting-256-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
