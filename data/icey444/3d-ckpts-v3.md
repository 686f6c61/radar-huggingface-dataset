# Icey444/3d-ckpts-v3

## Resumen

`Icey444/3d-ckpts-v3` es un ajuste fino (fine-tune) del modelo multimodal `Qwen/Qwen2.5-VL-3B-Instruct`, publicado por el usuario Icey444 en Hugging Face. El modelo está orientado a razonamiento espacial 3D y entornos embodied, según las etiquetas del repositorio, y se ha entrenado mediante GRPO (Group Relative Policy Optimization) con el framework `verl` sobre el conjunto de datos ScanQA, un benchmark de preguntas y respuestas sobre escenas 3D.

El modelo hereda la arquitectura y el tamaño del Qwen2.5-VL-3B-Instruct original (aproximadamente 3.000 millones de parámetros, transformer multimodal con codificador visual), pero no se proporcionan detalles específicos sobre el proceso de ajuste, los hiperparámetros de GRPO ni la composición exacta del dataset más allá de la referencia a ScanQA. Es relevante ahora porque ejemplifica la aplicación de técnicas de aprendizaje por refuerzo (GRPO) a modelos de visión-lenguaje pequeños para tareas de razonamiento espacial, un área de creciente interés en robótica, navegación y agentes embodied.

El repositorio tiene un tamaño de 2667,4 GB, lo que sugiere que contiene múltiples checkpoints intermedios del entrenamiento (de ahí el sufijo `-ckpts-v3`), no un único conjunto de pesos. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), heredada de Qwen2.5-VL-3B-Instruct |
| Parametros totales | Aproximadamente 3.000 millones (heredados del modelo base; no se especifica en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se indican pesos en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-VL-3B-Instruct`, un transformer multimodal de aproximadamente 3.000 millones de parámetros que combina un codificador visual con un modelo de lenguaje para tareas de visión-lenguaje. Sobre esta base se ha realizado un ajuste fino mediante GRPO (Group Relative Policy Optimization), una técnica de optimización por refuerzo sin modelo crítico (critic-free) que compara múltiples respuestas generadas por el modelo para una misma entrada y optimiza la política en función de las recompensas relativas. El entrenamiento se ha llevado a cabo con el framework `verl`, según las etiquetas del repositorio.

El conjunto de datos utilizado es ScanQA, un benchmark de preguntas y respuestas sobre escenas 3D reales (habitaciones y entornos interiores escaneados). No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, la función de recompensa empleada ni si hubo fases adicionales de RLHF o DPO. La etiqueta `embodied` sugiere que el ajuste busca mejorar la capacidad del modelo para razonar sobre el espacio y la geometría de escenas, una habilidad relevante para agentes robóticos y sistemas de navegación.

## Capacidades

- Generación de texto y razonamiento multimodal (visión-lenguaje), heredados del modelo base Qwen2.5-VL-3B-Instruct.
- Razonamiento espacial 3D sobre escenas y entornos, según las etiquetas `3d` y `spatial-reasoning`.
- Respuesta a preguntas sobre escenas 3D (ScanQA), orientada a entornos embodied.
- Capacidades multilingües: no disponibles (no se especifican idiomas soportados).
- Soporte de tool calling / function calling: no disponible (no se menciona en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque la etiqueta `embodied` sugiere orientación a agentes.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Respuesta a preguntas sobre escenas 3D: el modelo puede recibir una representación visual de una escena (habitación, interior) y responder preguntas sobre la posición, orientación y relaciones espaciales de los objetos, aprovechando el ajuste sobre ScanQA.
- Navegación asistida por agentes embodied: integrado en un agente robótico o simulador, el modelo puede interpretar observaciones visuales y responder consultas sobre el entorno para planificar movimientos o localizar objetos.
- Análisis de entornos interiores para realidad aumentada: el modelo puede describir la disposición espacial de una habitación a partir de imágenes o reconstrucciones 3D, útil para aplicaciones de AR que necesitan comprender la geometría del espacio.
- Evaluación de modelos de razonamiento espacial: el checkpoint puede servir como referencia para comparar el impacto de GRPO frente al modelo base en tareas de razonamiento 3D, dado que el repositorio contiene múltiples checkpoints intermedios.
- Investigación en aprendizaje por refuerzo multimodal: el modelo y sus checkpoints intermedios permiten estudiar la evolución del entrenamiento con GRPO y `verl` en tareas de visión-lenguaje.
- Asistencia en tareas de inspección de interiores: el modelo puede responder preguntas sobre la presencia y ubicación de objetos en escenas escaneadas, útil en aplicaciones de inventario o inspección automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo multimodal de aproximadamente 3.000 millones de parámetros, la inferencia en precisión completa (fp16/bf16) requeriría del orden de 6-8 GB de VRAM, aunque este dato no está confirmado en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Icey444/3d-ckpts-v3 | ~3.000 millones (heredados) | No disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen2.5-VL-3B-Instruct (modelo base) | ~3.000 millones | No disponible en la información | Apache 2.0 | Público en Hugging Face |
| Alternativas de razonamiento 3D (p. ej. modelos ajustados sobre ScanQA) | No disponible | No disponible | No disponible | No disponible |

El único comparable directo identificable en la información proporcionada es el modelo base `Qwen/Qwen2.5-VL-3B-Instruct`, del que hereda arquitectura, tamaño y licencia. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredar del modelo base, podría arrastrar los sesgos de Qwen2.5-VL-3B-Instruct, pero no se detallan.
- Riesgo de alucinación: no se documenta; en tareas de razonamiento espacial 3D, el riesgo de respuestas incorrectas sobre posiciones y relaciones de objetos es relevante, pero no hay evaluación publicada.
- Limitaciones de contexto o idioma: no se especifican la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- El repositorio ocupa 2667,4 GB, lo que indica múltiples checkpoints intermedios; no está claro cuál es el checkpoint final recomendado para inferencia.
- No se proporcionan instrucciones de uso, pipeline ni ejemplos de inferencia en la información disponible.
- Al ser un ajuste fino sobre ScanQA, el modelo puede tener un rendimiento limitado fuera del dominio de escenas 3D interiores.

## Enlaces

- Hugging Face: https://huggingface.co/Icey444/3d-ckpts-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Framework verl: no se proporciona enlace en la información disponible.
- Dataset ScanQA: no se proporciona enlace en la información disponible.
- Paper de GRPO: no se proporciona enlace en la información disponible.
