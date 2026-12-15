# alphaedge-ai/mmBERT-base-pan-32768

## Resumen

mmBERT-base-pan-32768 es una versión recortada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-base, especializada en punjabi (código de idioma `pa`). El autor, alphaedge-ai, ha aplicado la técnica de trimming de vocabulario descrita por Hugging Face para reducir el vocabulario original de 256.000 tokens a 32.768 tokens, lo que elimina los tokens poco frecuentes en punjabi y reduce el tamaño del modelo un 55,86%, pasando de 306.939.648 a 135.497.472 parámetros.

El modelo mantiene la arquitectura ModernBERT del original y se distribuye como modelo de extracción de características y fill-mask, no como modelo generativo. Su interés radica en que permite desplegar un encoder multilingüe de calidad en entornos con recursos limitados para tareas de comprensión del lenguaje en punjabi, con una huella de memoria mucho menor que el modelo completo.

La reducción de vocabulario implica que el modelo puede degradarse en otros idiomas distintos del punjabi, ya que los tokens eliminados no están disponibles. La minería del vocabulario se realizó sobre 26.653 textos del dataset lbourdois/fineweb-2-trimming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,5 GB) |
| Idiomas soportados | punjabi (`pa`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). ModernBERT incorpora mejoras sobre BERT clásico como attention lineal y mayor longitud de contexto, aunque la longitud de contexto concreta de esta versión recortada no está indicada en la información disponible.

El proceso de trimming consiste en reducir el vocabulario del tokenizador y recortar las filas correspondientes de la matriz de embeddings y de la capa de salida. En este caso, el vocabulario pasa de 256.000 a 32.768 tokens (reducción del 87,20%), lo que explica la reducción del 55,86% en parámetros. La selección de tokens se realizó mediante minería sobre 26.653 textos del dataset lbourdois/fineweb-2-trimming. No se indica en la información disponible si hubo reentrenamiento posterior al recorte ni detalles sobre datos de entrenamiento adicionales, RLHF o DPO.

## Capacidades

- Extracción de características (embeddings) para textos en punjabi, adecuada para tareas de clasificación, búsqueda semántica y clustering.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Comprensión del lenguaje natural en punjabi: análisis de sentimiento, clasificación de textos, NER y similitud semántica.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No dispone de soporte documentado de tool calling, function calling ni agentes.
- Capacidad multilingüe muy limitada: el recorte de vocabulario está optimizado para punjabi y puede degradar el rendimiento en otros idiomas.

## Casos de uso

- Clasificación de textos en punjabi: el modelo genera embeddings que pueden alimentar un clasificador ligero para moderación de contenido, detección de spam o categorización de noticias en punjabi, con un coste de memoria muy inferior al modelo base.
- Búsqueda semántica y recuperación de información: los embeddings permiten construir índices vectoriales para motores de búsqueda en punjabi, con una huella de 0,5 GB en disco que facilita el despliegue en servidores modestos.
- Análisis de sentimiento en redes sociales: al ser un encoder rápido y ligero, puede procesar grandes volúmenes de publicaciones en punjabi en pipelines de batch.
- Sistemas de preguntas y respuestas extractivas: combinado con un cabezal de span prediction, sirve para localizar respuestas en documentos en punjabi.
- Deduplicación y clustering de documentos: los embeddings permiten agrupar textos similares en corpus en punjabi para tareas de curación de datos.
- Relleno de máscaras para corrección o autocompletado asistido: la tarea fill-mask permite sugerir tokens faltantes en textos en punjabi, útil en herramientas de edición.
- Extracción de entidades nombradas: con un cabezal de token classification, el modelo puede identificar personas, lugares y organizaciones en textos en punjabi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 135 millones de parámetros, la inferencia en fp32 requiere aproximadamente 0,55 GB de VRAM; en fp16 alrededor de 0,28 GB, más el overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe holgadamente en GPUs consumer e incluso puede ejecutarse en CPU con latencias razonables para batch.
- Opciones de despliegue: transformers (librería indicada en la model card), y por compatibilidad con safetensors y ModernBERT, también es desplegable con TGI, vLLM (si soporta la arquitectura) o mediante ONNX Runtime; no se documenta soporte GGUF ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-pan-32768 | 135,5 M | 32.768 | no disponible | MIT | Encoder multilingüe recortado para punjabi |
| jhu-clsp/mmBERT-base | 306,9 M | 256.000 | no disponible | no disponible en la informacion | Encoder multilingüe completo |
| Modelos tipo XLM-R base | ~278 M | 250.000 | 512 | MIT (según versión) | Encoder multilingüe generalista |

La ventaja principal frente al modelo base es el menor tamaño (55,86% menos parámetros) y la menor huella de memoria, a costa de perder cobertura léxica en idiomas distintos del punjabi. Frente a encoders multilingües generalistas como XLM-R, el modelo recortado es más ligero pero está especializado en un único idioma.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en idiomas distintos del punjabi, ya que se eliminaron tokens poco frecuentes en el idioma objetivo.
- No es un modelo generativo: no debe usarse para tareas de generación de texto, chat o razonamiento multi-paso.
- Riesgo de alucinación no aplica en el sentido generativo, pero los embeddings y predicciones fill-mask pueden ser imprecisos en dominios muy específicos o con vocabulario fuera de la distribución de entrenamiento.
- La longitud de contexto no está documentada en la información disponible; conviene verificarla antes de usarlo con secuencias largas.
- La licencia MIT permite uso comercial, pero el modelo base jhu-clsp/mmBERT-base debe verificarse por separado para confirmar compatibilidad de licencias en producción.
- El modelo tiene muy pocas descargas (23) y ningún like en el momento de la consulta, lo que sugiere poca validación comunitaria; se recomienda evaluar en el caso de uso concreto antes de adoptarlo.
- No se documentan sesgos específicos, pero al estar entrenado principalmente con datos web en punjabi, es probable que herede sesgos de ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-pan-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
