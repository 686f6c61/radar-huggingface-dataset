# lugman/Qwen2.5-1.5B-KK-Self-Rewrite

## Resumen

Qwen2.5-1.5B-KK-Self-Rewrite es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles de tipo "caballeros y bribones" (Knights and Knaves), un problema clásico de razonamiento lógico en el que cada personaje miente siempre o dice siempre la verdad. El ajuste se ha realizado sobre 3000 puzles con soluciones reescritas por el propio modelo estudiante, en un proceso de auto-reescritura (self-rewrite) supervisado por un profesor.

Se trata de un modelo pequeño, con 1543 millones de parámetros en formato safetensors, construido sobre la arquitectura transformer densa de Qwen2.5. La relevancia de esta ficha es doble: por un lado, muestra cómo un modelo de 1.5B puede especializarse en una tarea de razonamiento concreta mediante un dataset reducido y un pipeline de destilación; por otro, evidencia las limitaciones de este enfoque, ya que el rendimiento en la tarea objetivo (17.4% en puzles de 3 a 5 personas) dista mucho de ser resolutivo.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y está etiquetado únicamente para inglés. Es relevante ahora como caso de estudio de ajuste fino con auto-reescritura y como ejemplo de transferencia parcial de capacidades de un profesor de mayor tamaño (GPT-OSS-120B, según el nombre del dataset) a un estudiante pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), decoder-only |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible; los pesos se publican en safetensors (BF16/FP16 presumiblemente) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 9.3 GB |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención por ventanas deslizantes y RoPE, típico de la familia Qwen2.5. El ajuste fino se realizó sobre el dataset `lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites`, configuración `self-rewrite`, compuesto por 3000 puzles de Knights and Knaves de entre 3 y 5 personas. La innovación metodológica es el proceso de auto-reescritura: las soluciones del profesor (generadas por un modelo mayor, presumiblemente GPT-OSS-120B) fueron reescritas por el propio estudiante; en los casos en que el estudiante no produjo una reescritura válida, se conservó la solución original del profesor. La semilla de entrenamiento fue 3407.

El entrenamiento se prolongó durante tres épocas, y el repositorio incluye ramas (`epoch-1` y `epoch-2`) con los pesos tras la primera y la segunda época, lo que permite analizar la evolución del ajuste. No se especifican en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de los 3000 puzles, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento lógico restringido a puzles de Knights and Knaves de 3 a 5 personas, con una precisión del 17.4% según la model card.
- Razonamiento matemático básico: 37.6% de precisión en MATH.
- Seguimiento de instrucciones: 37.1% de precisión en IFEval.
- Razonamiento científico: 68.1% en ARC-Challenge.
- Generación de código: 42.4% de pass rate en MBPP.
- Soporte de tool calling y function calling: no documentado en la información proporcionada; presumiblemente heredado del modelo base, pero no confirmado.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este ajuste.
- Capacidades multilingües: limitadas al inglés según la model card, aunque el modelo base Qwen2.5 soporta más idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en este ajuste.

## Casos de uso

- Investigación en destilación de conocimiento: el modelo sirve para estudiar cómo un estudiante de 1.5B asimila soluciones reescritas por sí mismo a partir de un profesor de 120B, comparando las ramas `epoch-1` y `epoch-2` para analizar la dinámica del ajuste.
- Evaluación de pipelines de auto-reescritura: permite medir la calidad de las reescrituras generadas por el estudiante frente a las soluciones originales del profesor en tareas de lógica.
- Generación de datos sintéticos para lógica: puede emplearse para producir variantes de puzles de Knights and Knaves, aunque con precisión limitada (17.4%), por lo que requeriría filtrado posterior.
- Prototipado de asistentes educativos en lógica: adecuado para entornos de bajo coste donde se quiera demostrar un tutor de puzles lógicos, siempre con supervisión humana dada la baja precisión.
- Benchmark de razonamiento en modelos pequeños: útil como referencia para comparar el impacto de ajustes finos especializados en modelos de 1.5B frente a modelos generalistas.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1.5B con licencia Apache 2.0, puede ejecutarse en CPU o GPU de gama baja para experimentación, aunque su utilidad práctica fuera de la tarea objetivo es reducida.
- Análisis de olvido catastrófico: permite estudiar cómo el ajuste en una tarea concreta afecta a capacidades generales como MATH (37.6%) o MBPP (42.4%) en comparación con el modelo base.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Puntuacion |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 17.4 |
| Knights and Knaves, 6-8 personas (accuracy) | 3.8 |
| MATH (accuracy) | 37.6 |
| IFEval (accuracy) | 37.1 |
| ARC-Challenge (accuracy) | 68.1 |
| MBPP (pass rate) | 42.4 |

No se proporcionan resultados comparativos con el modelo base ni con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 3.1 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB según longitud de contexto.
- Cuantización a 8 bits: alrededor de 1.6 GB de pesos; a 4 bits (GGUF Q4_K_M), alrededor de 1 GB, aunque no se publican versiones GGUF oficiales en el repositorio.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) puede ejecutar el modelo en FP16; para cuantización 4 bits basta con 4 GB.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB y similares.
- Opciones de despliegue: transformers (librería indicada en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documentan versiones para llama.cpp, Ollama o vLLM, aunque al ser safetensors estándar podrían generarse conversiones.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-Self-Rewrite | 1.54B | no disponible | Apache 2.0 | Knights and Knaves (3-5 personas) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.54B | no disponible en esta ficha | Apache 2.0 | Propósito general, instrucciones | Hugging Face |
| Qwen2.5-1.5B (base) | 1.54B | no disponible en esta ficha | Apache 2.0 | Modelo base preentrenado | Hugging Face |

La comparación principal es con el modelo base Qwen2.5-1.5B-Instruct, del que deriva. No se dispone de datos de benchmarks del modelo base en la información proporcionada para cuantificar la ganancia o pérdida en cada tarea. No se han identificado en la información disponible otros ajustes finos comparables de Knights and Knaves sobre modelos de 1.5B.

## Limitaciones y advertencias

- Precisión baja en la tarea objetivo: 17.4% en puzles de 3 a 5 personas y 3.8% en puzles de 6 a 8 personas, lo que lo hace inadecuado para uso autónomo en producción sin verificación humana.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Qwen2.5, podría heredar sesgos del modelo base, pero no se especifican.
- Riesgo de alucinación: elevado en tareas de razonamiento lógico, dado el bajo rendimiento en Knights and Knaves; también podría alucinar en tareas generales al haber sido ajustado sobre un dataset muy específico.
- Limitaciones de contexto e idioma: la model card solo declara inglés; no se especifica la longitud de contexto efectiva tras el ajuste, aunque se hereda la del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveat para producción: el modelo está pensado para investigación en destilación y auto-reescritura; su uso en producción requeriría validación exhaustiva y probablemente un modelo mayor o un ensemble.
- El repositorio ocupa 9.3 GB, lo que sugiere que contiene múltiples ramas de pesos (epoch-1, epoch-2 y posiblemente la final), lo que puede confundir al descargar; conviene seleccionar la rama deseada explícitamente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-Self-Rewrite
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
