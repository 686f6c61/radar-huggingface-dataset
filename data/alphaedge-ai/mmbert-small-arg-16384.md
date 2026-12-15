# alphaedge-ai/mmBERT-small-arg-16384

## Resumen

mmBERT-small-arg-16384 es una versión recortada (trimmed) del modelo encoder multilingüe jhu-clsp/mmBERT-small, publicada por alphaedge-ai y especializada en aragonés. Mediante reducción del vocabulario de 256.000 a 16.384 tokens, el modelo pasa de 140.493.696 a 48.481.152 parámetros, lo que supone una reducción del 65,49% en tamaño y del 93,60% en vocabulario. El resultado es un encoder de extracción de características y fill-mask con una huella de memoria mucho menor, pensado para despliegues en entornos con recursos limitados y para tareas en aragonés.

La arquitectura subyacente es ModernBERT, un encoder transformer con atención de longitud variable y contexto extendido, según indica la etiqueta modernbert del repositorio. El modelo se distribuye en formato safetensors bajo licencia MIT, con un tamaño de repositorio de 0,2 GB, y es compatible con la librería transformers y con endpoints de inferencia. Es relevante ahora porque demuestra una técnica práctica de especialización lingüística: recortar el vocabulario para un idioma concreto reduce drásticamente los parámetros y el coste de inferencia sin reentrenar el modelo desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 16384 del nombre alude al tamaño de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo indica relación quantized respecto al modelo base) |
| Idiomas soportados | aragonés (código an) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, heredado de jhu-clsp/mmBERT-small. La innovación principal no está en la arquitectura, sino en el proceso de trimming: se minaron 21.977 textos del conjunto lbourdois/fineweb-2-trimming para identificar los tokens relevantes en aragonés y se eliminaron del vocabulario los tokens poco frecuentes en ese idioma, reduciendo el vocabulario de 256.000 a 16.384 tokens. Esta reducción del 93,60% en vocabulario se traduce en una reducción del 65,49% en parámetros totales, ya que la matriz de embeddings y la capa de salida del LM head dominan buena parte del tamaño de un encoder pequeño.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento original de mmBERT ni sobre si hubo ajuste fino posterior al trimming. El modelo base mmBERT se describe en el paper arXiv:2509.06888 como un encoder multilingüe moderno con aprendizaje lingüístico annealed, pero los detalles concretos de entrenamiento de esta variante recortada no están disponibles en la información proporcionada.

## Capacidades

- Extracción de características (feature-extraction): genera representaciones vectoriales de texto para tareas downstream como clasificación, similitud semántica o recuperación.
- Fill-mask: predicción de tokens enmascarados, útil para evaluación de conocimiento lingüístico y para tareas de completado.
- Procesamiento de texto en aragonés: el vocabulario está optimizado para este idioma, por lo que su rendimiento en otras lenguas se degrada.
- Codificación de contexto: al ser un encoder ModernBERT, puede procesar secuencias de texto para tareas de comprensión, aunque la longitud máxima de contexto no está especificada.
- No dispone de capacidades generativas de texto libre, tool calling, agentes ni multimodalidad, al ser un modelo de extracción de características.

## Casos de uso

- Clasificación de textos en aragonés: el modelo puede usarse como encoder para tareas de análisis de sentimiento, detección de temática o moderación de contenido en corpus en aragonés, aprovechando su vocabulario especializado.
- Búsqueda semántica y recuperación de información: sus embeddings permiten construir índices vectoriales para búsqueda semántica en documentos en aragonés, con un coste de memoria muy reducido (0,2 GB de repo).
- Evaluación lingüística y fill-mask: útil para investigar el conocimiento del aragonés en modelos encoder y para tareas de completado de texto en entornos educativos o de investigación.
- Sistemas de extracción de entidades: como encoder base para fine-tuning en tareas de NER en aragonés, con requisitos de GPU muy bajos.
- Despliegue en entornos con recursos limitados: al tener solo 48,5 millones de parámetros, puede ejecutarse en CPU o en GPUs consumer de gama baja para tareas de inferencia por lotes.
- Pipeline de preprocesamiento en aplicaciones multilingües: puede integrarse como componente específico para aragonés dentro de un sistema más amplio que use otros modelos para otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación (MMLU, GLUE, etc.) ni comparaciones cuantitativas de rendimiento frente al modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 48,5 millones de parámetros en safetensors (0,2 GB de repo), la inferencia en fp32 requiere aproximadamente 0,2 GB de VRAM, y en fp16 alrededor de 0,1 GB, sin contar activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es más que suficiente; también puede ejecutarse en CPU sin problemas.
- Cabe en consumer GPU: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y al ser compatible con endpoints, puede servirse mediante infraestructura de inferencia estándar de Hugging Face; no se especifican opciones como vLLM, llama.cpp u Ollama, que están orientadas a modelos generativos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-arg-16384 | 48,48 M | 16.384 | aragonés | MIT | no disponible |
| jhu-clsp/mmBERT-small (base) | 140,49 M | 256.000 | multilingüe | no disponible en la información | no disponible |
| Otros encoders especializados en lenguas minoritarias | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es con su modelo base jhu-clsp/mmBERT-small: el recorte reduce parámetros en un 65,49% y vocabulario en un 93,60%, a costa de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Rendimiento degradado en otros idiomas: al eliminar tokens poco frecuentes en aragonés, el modelo puede fallar en lenguas distintas, tal como advierte la model card.
- Riesgo de alucinación en fill-mask: como todo modelo de predicción de tokens, las completaciones pueden ser incorrectas o sesgadas.
- Sesgos conocidos: no se documentan sesgos específicos, pero el modelo hereda los del corpus de entrenamiento original de mmBERT y del dataset de minería.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no obstante, conviene revisar las condiciones del modelo base y del dataset utilizado.
- Caveats para producción: la longitud de contexto no está especificada; la etiqueta "quantized" en la relación con el modelo base sugiere que los pesos pueden estar en precisión reducida, lo que habría que verificar antes de usar en producción.
- El modelo no es generativo: no debe usarse para tareas de generación de texto libre, agentes o tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-arg-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
