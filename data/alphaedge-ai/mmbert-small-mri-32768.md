# alphaedge-ai/mmBERT-small-mri-32768

## Resumen
mmBERT-small-mri-32768 es una versión podada (trimming) del encoder multilingüe jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y optimizada específicamente para el idioma maorí (código ISO `mi`). El proceso de trimming reduce el vocabulario original de 256.000 tokens a 32.768 tokens, lo que elimina el 87,20 % de las entradas del vocabulario y reduce el tamaño del modelo un 61,01 %, pasando de 140.493.696 a 54.772.608 parámetros.

El modelo conserva la arquitectura ModernBERT del original y está pensado para tareas de extracción de características (feature-extraction) y fill-mask en maorí, con una huella de memoria mucho menor que facilita su despliegue en entornos con recursos limitados. Es relevante porque demuestra el uso de la técnica de trimming para adaptar encoders multilingües de gran vocabulario a lenguas de bajos recursos sin reentrenar desde cero.

La poda se realizó a partir de 158.804 textos del conjunto lbourdois/fineweb-2-trimming, y el modelo se distribuye bajo licencia MIT en formato safetensors compatible con la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se distribuye en precision completa) |
| Idiomas soportados | maorí (`mi`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura ModernBERT de jhu-clsp/mmBERT-small, un encoder transformer multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). ModernBERT incorpora mejoras sobre BERT clásico como atención con rotatory positional embeddings (RoPE), alternancia entre atención local y global, y capas de normalización modernas, orientadas a contextos largos y eficiencia computacional.

Sobre ese modelo base se aplicó la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se minaron 158.804 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes para el maorí y se recortó el vocabulario de 256.000 a 32.768 tokens, podando también las filas correspondientes de la matriz de embeddings. El resultado es un modelo un 61,01 % más pequeño en parámetros que debería comportarse de forma similar al original en maorí, aunque degradado en otros idiomas. No se detalla en la información disponible si hubo un paso adicional de fine-tuning tras la poda ni el número de tokens de entrenamiento del modelo base.

## Capacidades
- Generación de representaciones contextuales para extracción de características (feature-extraction), adecuadas para clasificación, NER, similitud semántica y recuperación.
- Relleno de máscaras (fill-mask) en maorí.
- Procesamiento de texto en maorí con un vocabulario especializado de 32.768 tokens.
- No soporta tool calling ni function calling (es un encoder, no un modelo generativo de instrucciones).
- No dispone de modo de razonamiento ni capacidades de agente multi-paso.
- Capacidades multilingües limitadas: el recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del maorí puede degradarse.
- No incluye visión, audio ni otras modalidades.

## Casos de uso
- Clasificación de textos en maorí: usar los embeddings del modelo como entrada a un clasificador ligero (regresión logística o una cabeza MLP) para tareas como detección de spam, categorización de noticias o moderación de contenido en maorí, aprovechando su huella reducida.
- Reconocimiento de entidades nombradas (NER) en corpus maoríes: afinar el encoder con una cabeza de etiquetado de secuencias para extraer nombres de personas, lugares y organizaciones de textos históricos o administrativos.
- Búsqueda semántica y recuperación de documentos en maorí: generar embeddings de pasajes y consultas para un índice vectorial, con un coste de almacenamiento y cómputo mucho menor que el modelo original de 140 M de parámetros.
- Relleno de huecos (fill-mask) para corrección o asistencia de escritura en maorí: el pipeline fill-mask permite sugerir tokens enmascarados en herramientas de edición o aprendizaje del idioma.
- Análisis de similitud y deduplicación de corpus maoríes: calcular similitud coseno entre embeddings para detectar documentos duplicados o casi duplicados en conjuntos de datos de entrenamiento.
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente 0,2 GB en el repositorio, el modelo puede ejecutarse en CPU o en GPUs de gama baja para servicios de inferencia de embeddings en producción sin necesidad de hardware especializado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en precisión completa (fp32), 54,77 M de parámetros equivalen a unos 220 MB de pesos; en fp16, unos 110 MB. El repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo es viable en GPUs de consumo como GTX 1650, RTX 3060 o superiores, y también en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (librería nativa), con posibilidad de exportación a ONNX o uso mediante infraestructura de inferencia de embeddings; no se mencionan integraciones específicas con vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un encoder de 54,77 M de parámetros, se espera una latencia baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-mri-32768 | 54.772.608 | 32.768 | no disponible | MIT | Maorí |
| jhu-clsp/mmBERT-small (original) | 140.493.696 | 256.000 | no disponible | no disponible en la informacion | Multilingüe |
| Modelos BERT multilingües tipo mBERT | no disponible | no disponible | no disponible | no disponible | Multilingüe |

El modelo comparado más directo es su base jhu-clsp/mmBERT-small: el podado reduce parámetros un 61,01 % y vocabulario un 87,20 %, a cambio de perder cobertura de otros idiomas. No se dispone de datos de benchmarks ni de otros modelos comparables específicos para maorí en la información proporcionada.

## Limitaciones y advertencias
- El recorte de vocabulario elimina tokens poco frecuentes en maorí, por lo que el rendimiento en otros idiomas puede degradarse notablemente respecto al modelo base.
- Es un encoder de extracción de características y fill-mask, no un modelo generativo de instrucciones; no debe usarse para chat ni generación libre de texto.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí puede producir predicciones erróneas en fill-mask o embeddings de baja calidad en dominios alejados de los datos de poda.
- La información disponible no detalla sesgos conocidos ni evaluación de sesgos; se recomienda validar en el dominio objetivo antes de producción.
- Licencia MIT: permite uso comercial con atribución, sin restricciones adicionales conocidas.
- El modelo tiene muy pocas descargas (28) y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria; conviene evaluar su calidad empíricamente.
- No se especifica la longitud de contexto soportada ni si se mantienen las capacidades de contexto largo de ModernBERT.

## Enlaces
- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-mri-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Paper mmBERT: https://arxiv.org/abs/2509.06888
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de poda: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
