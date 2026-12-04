# camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-j235s-chemistry-step100

## Resumen

`opd_rl-qwen3-8b-nothink-sdpo-judge-j235s-chemistry-step100` es un checkpoint de investigación publicado por el equipo de camel-ai dentro del proyecto opd_rl. Se trata de un ajuste fino del modelo base Qwen/Qwen3-8B mediante SDPO (Self-Distillation Policy Optimization) con una máscara de tokens basada en un modelo juez, entrenado sobre el subconjunto de química del dataset SciKnowEval. El checkpoint corresponde al paso 100 de entrenamiento y se distribuye sin convertir, en el formato nativo de shards FSDP de verl.

El modelo no es un artefacto listo para producción ni un lanzamiento oficial: la propia model card lo etiqueta como `research-checkpoint` y `not-evaluated`, y advierte de que no ha pasado el protocolo de evaluación cruzada entre dominios del proyecto opd_rl. Su interés es fundamentalmente metodológico, como muestra reproducible de un pipeline de auto-destilación con juez aplicado a un modelo de 8B parámetros en modo sin razonamiento explícito (thinking off).

La relevancia actual deriva de que Qwen3-8B es una base densa ampliamente utilizada y de que SDPO es una de las variantes recientes de RL para ajuste de modelos de lenguaje. Este checkpoint permite a investigadores inspeccionar el efecto de la máscara de juez y del entrenamiento por pasos sobre un dominio científico concreto, aunque no ofrece garantías de calidad fuera de él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parametros totales | 8,2 mil millones (aproximado, segun Qwen3-8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento usa respuestas de hasta 8.192 tokens) |
| Tipos de cuantizacion | no disponible (el repo contiene shards FSDP en fp32/bf16 sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards FSDP de verl (`model_world_size_4_rank_*.pt`), sin convertir a safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de aproximadamente 8,2 mil millones de parámetros. Sobre esa base se aplica SDPO (Self-Distillation Policy Optimization), una variante de optimización por política con auto-destilación implementada en un fork de verl del repositorio `lasgroup/SDPO`. En esta ejecución concreta, el entrenamiento se realiza con el modo de razonamiento desactivado (thinking off), respuestas de hasta 8.192 tokens y un esquema de 32 preguntas por paso con 8 rollouts por pregunta, es decir, 256 muestras por paso de optimización.

La variante `judge-*` indica que se aplica una máscara de tokens guiada por un modelo juez durante el cálculo de la pérdida de SDPO. El identificador `j235s-chemistry` hace referencia al subconjunto de química del dataset SciKnowEval, y `step100` al checkpoint del paso 100. Los hiperparámetros exactos del juez y del esquema de enmascaramiento no están incluidos en el registro público: la model card remite a los scripts de trabajo del autor, que no se distribuyen. No se documenta el volumen total de tokens de entrenamiento ni la composición completa del dataset más allá del dominio de química.

## Capacidades

- Generación de texto y razonamiento en modo sin thinking: el entrenamiento desactiva explícitamente el modo de razonamiento extendido de Qwen3, por lo que las respuestas se generan de forma directa.
- Conocimiento científico en química: el ajuste se realiza sobre el subconjunto de química de SciKnowEval, orientado a preguntas de conocimiento científico.
- Respuestas de hasta 8.192 tokens: el esquema de entrenamiento permite salidas largas, adecuadas para explicaciones detalladas.
- Herencia de capacidades del modelo base Qwen3-8B (código, matemáticas, multilingüismo), aunque sin evaluación específica en este checkpoint.
- Soporte de tool calling y function calling: no verificado en este checkpoint; se hereda potencialmente de Qwen3-8B pero no está evaluado.
- Capacidades de agente y razonamiento multi-paso: no evaluadas y probablemente degradadas por el modo thinking off.
- Capacidades especiales (visión, audio): no disponibles; el modelo base es solo texto.

## Casos de uso

- Investigación en RL para LLM: reproducir o comparar el efecto de SDPO con máscara de juez frente a GRPO sobre una base Qwen3-8B, usando este checkpoint como punto de referencia del paso 100.
- Estudio de auto-destilación en dominios científicos: analizar cómo evoluciona la distribución de respuestas en preguntas de química cuando se aplica una máscara de tokens guiada por un juez.
- Evaluación de pipelines de conversión verl a Hugging Face: servir como caso de prueba para validar el comando `verl.model_merger merge` con backend FSDP y comprobar la integridad de los pesos tras la conversión.
- Benchmarking de checkpoints intermedios: comparar el paso 100 con pasos posteriores del mismo run para medir la curva de aprendizaje y la estabilidad del entrenamiento.
- Experimentos de ablación sobre el modo thinking: contrastar este checkpoint (thinking off) con variantes con razonamiento activado para cuantificar la pérdida de rendimiento en tareas de química.
- Docencia y formación en RL aplicado: usar el checkpoint como ejemplo tangible de un artefacto intermedio de entrenamiento con formato nativo de framework, útil para explicar el ciclo completo desde los shards FSDP hasta la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que estos checkpoints no han sido evaluados en el protocolo cruzado entre dominios de opd_rl y los etiqueta como `not-evaluated`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este checkpoint en su formato actual, ya que los shards FSDP no son directamente servibles. Tras la conversión a Hugging Face, un modelo denso de 8B en bf16 requiere aproximadamente 16 GB de VRAM; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- RAM para la conversión: la model card indica que el proceso de merge necesita aproximadamente 40 GB de RAM.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a escala; RTX 4090 (24 GB) suficiente para inferencia en bf16 tras la conversión.
- Cabe en GPU de consumo: sí, tras convertir a formato Hugging Face y con cuantización adecuada (RTX 3090, RTX 4090, RTX 4080 en 4-8 bits).
- Opciones de despliegue: vLLM, TGI o llama.cpp una vez convertido a safetensors o GGUF; el formato actual requiere verl para el merge previo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Estado |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-sdpo-judge (este) | ~8,2 B | no disponible | SDPO con juez sobre química (SciKnowEval) | Apache 2.0 | Checkpoint de investigación, sin evaluar |
| Qwen/Qwen3-8B | ~8,2 B | 32.768 tokens (ampliable) | Preentrenamiento + post-entrenamiento oficial | Apache 2.0 | Modelo base listo para producción |
| Checkpoints opd_rl convertidos y evaluados (colección camel-ai) | ~8,2 B | no disponible | Variantes SDPO/GRPO/OPD | Apache 2.0 | Convertidos y evaluados en protocolo cruzado |

La comparación directa con alternativas de otros equipos no está disponible en la información proporcionada. El propio modelo base Qwen3-8B y los checkpoints evaluados de la colección opd_rl son las referencias más cercanas.

## Limitaciones y advertencias

- No evaluado: la model card declara explícitamente que el checkpoint no ha pasado el protocolo de evaluación cruzada de opd_rl, por lo que se desconoce su calidad real.
- Formato no listo para uso: los pesos están en shards FSDP de verl y requieren conversión previa con aproximadamente 40 GB de RAM; no hay safetensors ni GGUF publicados.
- Riesgo de alucinación: inherente a los modelos de 8B ajustados sobre un dominio estrecho; no se ha medido la tasa de errores factuales.
- Sesgo de dominio: el ajuste se limita al subconjunto de química de SciKnowEval, lo que puede degradar el rendimiento en otras áreas respecto al modelo base.
- Modo thinking desactivado: se pierde la capacidad de razonamiento extendido de Qwen3, lo que afecta a tareas que se benefician de cadenas de pensamiento largas.
- Hiperparámetros incompletos: los detalles del juez, del enmascaramiento y del esquema de entrenamiento no están en el registro público, lo que dificulta la reproducibilidad exacta.
- Licencia Apache 2.0: permite uso comercial, pero al ser un checkpoint de investigación sin evaluar, no se recomienda su despliegue en producción sin una validación propia.
- Idiomas no documentados: no se especifica qué lenguas cubre el ajuste; se asume la herencia de Qwen3-8B, sin garantías.

## Enlaces

- Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-j235s-chemistry-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio SDPO de referencia: https://github.com/lasgroup/SDPO
- Framework verl: https://github.com/volcengine/verl
- Dataset SciKnowEval: no disponible en la informacion proporcionada
- Colección "opd_rl checkpoints" de camel-ai: no disponible en la informacion proporcionada
