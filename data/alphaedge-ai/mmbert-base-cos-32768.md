# alphaedge-ai/mmBERT-base-cos-32768

## Resumen

mmBERT-base-cos-32768 es una versión reducida mediante trimming del modelo jhu-clsp/mmBERT-base, un encoder multilingüe de tipo ModernBERT desarrollado por JHU CLSP. La variante ha sido optimizada por alphaedge-ai para el idioma corso (código `co`) mediante la reducción del vocabulario de 256.000 a 32.768 tokens, lo que elimina el 87,20% de las entradas del vocabulario y reduce el tamaño total del modelo un 55,86%, pasando de 306.939.648 a 135.497.472 parámetros.

El modelo conserva la arquitectura ModernBERT del original y está pensado para tareas de representación de texto (feature extraction) y fill-mask en corso, con una huella de memoria mucho menor que facilita su despliegue en entornos con recursos limitados. Es relevante porque demuestra una técnica práctica de compresión de vocabulario para lenguas de bajos recursos: el modelo resultante ocupa aproximadamente 0,5 GB en el repositorio y mantiene un rendimiento esperado similar al original en el idioma objetivo, a costa de perder cobertura en otros idiomas.

La versión se publica bajo licencia MIT y se distribuye en formato safetensors compatible con la librería transformers, lo que permite integrarla directamente en pipelines existentes sin cambios de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 32768 del nombre se refiere al tamaño de vocabulario, no a la ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | corso (`co`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de jhu-clsp/mmBERT-base, un encoder transformer multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). ModernBERT incorpora mejoras sobre BERT clásico como atención con rotatory position embeddings, capas de atención con ventanas locales y eficiencia computacional mejorada para secuencias largas.

La modificación respecto al modelo base consiste en una reducción del vocabulario de 256.000 a 32.768 tokens mediante la técnica de trimming documentada en el blog de Hugging Face "Introduction to Trimming". El proceso de minería de tokens utilizó 108.548 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens más relevantes del corso y descartar el resto. No se ha realizado un reentrenamiento completo del modelo; el trimming elimina filas de la matriz de embeddings y de la capa de salida, por lo que el conocimiento del modelo original se preserva parcialmente. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO, ya que se trata de un encoder y no de un modelo generativo.

## Capacidades

- Extracción de características (feature extraction): genera representaciones vectoriales de texto en corso para tareas posteriores de clasificación, similitud semántica o recuperación.
- Fill-mask: predicción de tokens enmascarados, útil para evaluación de modelos de lenguaje enmascarados y tareas de completado.
- Procesamiento de texto en corso: tokenización y codificación optimizada para el vocabulario corso.
- No soporta generación de texto autorregresiva, tool calling, agentes ni razonamiento multi-paso, al ser un encoder y no un modelo causal.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de texto en corso: el modelo puede utilizarse como extractor de embeddings para entrenar clasificadores de sentimiento, tópicos o spam sobre textos en corso, aprovechando su vocabulario especializado y su menor huella de memoria.
- Búsqueda semántica en corpus corsos: los embeddings generados permiten indexar y recuperar documentos en corso con modelos de recuperación densa, con un coste de almacenamiento reducido gracias a los 135 millones de parámetros.
- Rellenado de huecos en textos corsos (fill-mask): útil para herramientas de asistencia a la escritura, corrección o generación de ejercicios lingüísticos en corso.
- Investigación en lenguas de bajos recursos: sirve como punto de partida para experimentos de adaptación y evaluación de técnicas de compresión de vocabulario en idiomas minoritarios.
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente 0,5 GB y requerir menos memoria que el modelo original, es adecuado para servicios en CPU o GPUs de gama baja que procesan texto en corso.
- Análisis de similitud y deduplicación de documentos corsos: los embeddings permiten detectar near-duplicates en corpus de gran tamaño con un coste computacional menor que el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,6 GB en fp32 (135 millones de parámetros), y menos de 0,3 GB en fp16 o int8. El repositorio ocupa 0,5 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo es viable en GPUs consumer como GTX 1650, RTX 3060 o superiores, así como en GPUs de datacenter (A100, H100) para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (AutoModel y AutoTokenizer), y potencialmente ONNX Runtime o servidores de embeddings compatibles con modelos de la familia BERT; no se dispone de información sobre soporte específico en vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-cos-32768 | 135.497.472 | 32.768 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-base (original) | 306.939.648 | 256.000 | no disponible | no disponible en la informacion | Hugging Face |
| Otros encoders multilingües (p. ej. XLM-R base) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el modelo base jhu-clsp/mmBERT-base: la variante trimada reduce parámetros un 55,86% y vocabulario un 87,20%, a cambio de perder cobertura multilingüe fuera del corso. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El modelo está especializado únicamente en corso; su rendimiento en otros idiomas se degrada significativamente porque los tokens no presentes en el vocabulario reducido fueron eliminados.
- Al ser un encoder, no genera texto de forma autorregresiva; no debe emplearse para tareas de generación, chat o agentes.
- El proceso de trimming no reentrena el modelo, por lo que puede haber pérdida de calidad en tareas que dependían de tokens eliminados del vocabulario original.
- Riesgo de alucinación no aplica en el sentido generativo, pero las predicciones de fill-mask pueden ser incorrectas en contextos ambiguos o poco representados en el corpus de minería.
- La licencia MIT permite uso comercial sin restricciones, pero se recomienda verificar la licencia del modelo base jhu-clsp/mmBERT-base, que no se detalla en la información proporcionada.
- No se han publicado benchmarks que validen el rendimiento real del modelo trimado frente al original; se recomienda evaluar en el caso de uso concreto antes de ponerlo en producción.
- El sufijo "32768" del nombre hace referencia al tamaño del vocabulario, no a la longitud de contexto, lo que puede inducir a confusión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-cos-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
