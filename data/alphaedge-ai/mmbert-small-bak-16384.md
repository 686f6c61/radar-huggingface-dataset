# alphaedge-ai/mmBERT-small-bak-16384

## Resumen

mmBERT-small-bak-16384 es una versión recortada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-small, adaptada específicamente al idioma bashkir (código `ba`) mediante reducción del vocabulario. El modelo lo publica el usuario alphaedge-ai y deriva del trabajo original de JHU CLSP sobre mmBERT, una familia de encoders modernos multilingües presentada en el paper arXiv:2509.06888. La operación de trimming reduce el vocabulario de 256.000 a 16.384 tokens, lo que disminuye el tamaño del modelo un 65,49% (de 140,5 M a 48,5 M de parámetros) y su huella de memoria de forma proporcional.

El modelo está pensado para tareas de extracción de características y fill-mask en bashkir, no para generación de texto. Al eliminar los tokens poco frecuentes en ese idioma, se obtiene un encoder mucho más ligero que mantiene un rendimiento cercano al original en la lengua objetivo, a costa de degradar su comportamiento en otros idiomas. Es relevante para despliegues en entornos con recursos limitados o para pipelines de NLP específicos de bashkir donde no se necesita cobertura multilingüe amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor indica que es una versión "quantized" del modelo base en el sentido de trimming de vocabulario) |
| Idiomas soportados | bashkir (`ba`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small: un encoder transformer moderno con atención de contexto largo y mejoras de eficiencia respecto a BERT clásico. El proceso de trimming consiste en seleccionar un subconjunto del vocabulario original (16.384 tokens de los 256.000) y recortar las matrices de embeddings y de la capa de salida en consecuencia, lo que reduce drásticamente el número de parámetros sin alterar el resto de la arquitectura.

La selección de tokens se realizó mediante minería sobre 179.964 textos del conjunto lbourdois/fineweb-2-trimming, orientada a conservar los tokens más relevantes para bashkir. No se dispone de información sobre el número de tokens de entrenamiento original de mmBERT-small, la composición completa del dataset ni si hubo fases de ajuste como RLHF o DPO; el modelo base es un encoder y no un modelo generativo ajustado por preferencias.

## Capacidades

- Extracción de características (embeddings) para textos en bashkir.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Codificación de texto para tareas downstream de clasificación, NER o similitud semántica.
- Soporte de contexto largo heredado de la arquitectura ModernBERT (longitud exacta no disponible).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe muy limitada: el vocabulario recortado elimina tokens de otros idiomas.

## Casos de uso

- Clasificación de textos en bashkir: usar los embeddings del modelo como entrada a un clasificador ligero (regresión logística o MLP) para tareas como detección de spam o categorización de noticias, aprovechando su reducido tamaño para entrenamiento rápido.
- Búsqueda semántica en corpus en bashkir: generar embeddings de documentos y consultas para un motor de recuperación vectorial, con un coste de memoria muy inferior al del modelo original.
- Reconocimiento de entidades nombradas (NER): afinar el encoder con una cabeza de token classification para extraer personas, lugares y organizaciones en textos en bashkir.
- Relleno de huecos en herramientas de asistencia lingüística: emplear la tarea fill-mask para sugerir palabras en correctores o ejercicios de idioma.
- Análisis de sentimiento en redes sociales en bashkir: ajustar el modelo sobre un dataset etiquetado pequeño; el bajo número de parámetros permite iterar rápidamente en una sola GPU consumer.
- Preprocesamiento en pipelines de NLP de bajo recurso: servir el modelo en CPU o GPU modesta para tareas de embeddings en producción, donde el ahorro del 65% en parámetros reduce latencia y coste de infraestructura.
- Investigación sobre trimming de vocabularios: usar este modelo como referencia reproducible para estudiar el impacto de la reducción de vocabulario en lenguas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (48,5 M de parámetros, unos 194 MB de pesos) y alrededor de 100 MB en FP16; el repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (librería indicada por el autor), y por ser un encoder estándar es compatible con ONNX Runtime, TensorRT y servicios de embeddings; no se indica soporte explícito de vLLM, llama.cpp ni Ollama (orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-bak-16384 | 48,5 M | 16.384 | bashkir | MIT | Hugging Face |
| jhu-clsp/mmBERT-small | 140,5 M | 256.000 | multilingüe | no disponible en la información | Hugging Face |
| Modelos BERT/RoBERTa específicos de bashkir | no disponible | no disponible | bashkir | no disponible | no disponible |

El modelo recortado ofrece una reducción del 65,49% en parámetros frente a su base, manteniendo el foco en bashkir; la contrapartida es la pérdida de cobertura multilingüe del mmBERT-small original.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del bashkir: los tokens eliminados del vocabulario afectan a otras lenguas.
- El autor advierte de que el modelo "puede no funcionar bien" en otros idiomas.
- Es un encoder, no un modelo generativo: no debe usarse para generación de texto ni chat.
- Riesgo de alucinación limitado por su naturaleza de fill-mask, pero la predicción de tokens enmascarados puede ser incorrecta en contextos ambiguos.
- Licencia MIT: permite uso comercial con atribución, según los términos estándar de la licencia.
- No hay benchmarks publicados que validen el rendimiento real tras el trimming en bashkir.
- El modelo tiene pocas descargas (29) y ningún like, por lo que no cuenta con validación comunitaria extensa.
- La longitud de contexto exacta no está documentada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-bak-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
