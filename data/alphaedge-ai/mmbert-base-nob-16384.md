# alphaedge-ai/mmBERT-base-nob-16384

## Resumen

mmBERT-base-nob-16384 es una versión podada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-base, especializada en noruego bokmål (nb) mediante reducción del vocabulario. El modelo original tiene 256.000 tokens de vocabulario y 306.939.648 parámetros; la versión podada reduce el vocabulario a 16.384 tokens y los parámetros a 122.914.560, lo que supone una reducción del 93,60% en vocabulario y del 59,96% en tamaño total. Lo publica alphaedge-ai bajo licencia MIT.

La poda se realizó con el método de trimming documentado por Hugging Face, usando 200.000 textos del conjunto lbourdois/fineweb-2-trimming para identificar los tokens relevantes para el noruego bokmål. El resultado es un encoder de extracción de características y fill-mask con una huella de memoria mucho menor (el repositorio ocupa 0,5 GB), pensado para despliegues en producción donde el multilingüismo completo no es necesario.

Es relevante porque permite ejecutar un encoder moderno de calidad en entornos con recursos limitados para tareas de NLP en noruego bokmål, aunque sacrifica el rendimiento en otros idiomas al eliminar del vocabulario los tokens poco frecuentes en la lengua objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernbert (encoder tipo transformer, según tags) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | noruego bokmål (nb) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder basado en la arquitectura ModernBERT del proyecto mmBERT (jhu-clsp/mmBERT-base), un encoder multilingüe moderno presentado en el paper arXiv:2509.06888. La versión publicada aquí no se ha reentrenado desde cero: es una versión cuantizada/podada del modelo base en la que se ha reducido el vocabulario de 256.000 a 16.384 tokens, eliminando los tokens no relevantes para el noruego bokmål. La poda se llevó a cabo con el método trimming de Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para minar el vocabulario.

No se dispone de información sobre el número de tokens de entrenamiento del modelo original, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia reducción de vocabulario. El modelo base mmBERT incorpora aprendizaje de idiomas con annealing según el paper citado, pero no hay detalles en la información proporcionada sobre cómo afecta eso a esta versión podada.

## Capacidades

- Extracción de características (feature-extraction) y fill-mask, según el pipeline declarado.
- Generación de representaciones contextuales para textos en noruego bokmål.
- Rellenado de máscaras (fill-mask) en noruego bokmål.
- Capacidades multilingües limitadas: el modelo está optimizado para nb y puede degradarse en otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking), visión ni audio.

## Casos de uso

- Clasificación de textos en noruego bokmål: usar las representaciones del encoder como entrada a un clasificador ligero para tareas como análisis de sentimiento, detección de spam o categorización de documentos, aprovechando su reducida huella de memoria.
- Búsqueda semántica y recuperación de información: generar embeddings de documentos y consultas en noruego bokmål para sistemas RAG o motores de búsqueda vectorial, con la ventaja de un modelo de 0,5 GB desplegable en infraestructura modesta.
- Rellenado de máscaras en edición y corrección de texto: emplear el pipeline fill-mask para sugerir palabras en contextos incompletos en noruego bokmål, útil en herramientas de asistencia de escritura.
- Extracción de características para NLP downstream: servir como backbone congelado o fine-tuneado para NER, etiquetado de partes de la oración o análisis de entidades en corpus noruegos.
- Deduplicación y clustering de documentos: calcular similitudes entre textos noruegos mediante embeddings para agrupar noticias, reseñas o tickets de soporte.
- Despliegue en entornos con recursos limitados: al ser un 59,96% más pequeño que el original, es adecuado para servicios en contenedores pequeños, edge o CPU, donde el mmBERT-base completo no cabría o sería demasiado lento.
- Filtrado y moderación de contenido en noruego: clasificación rápida de textos para detectar contenido no deseado en plataformas con usuarios noruegos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 122.914.560 parámetros en fp32 serían aproximadamente 0,5 GB de pesos, y en fp16/bf16 unos 0,25 GB, más overhead de activaciones.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU es suficiente para inferencia.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del repositorio (0,5 GB).
- Opciones de despliegue: transformers (según la model card); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-nob-16384 | 122.914.560 | no disponible | nb | MIT | Versión podada del mmBERT-base |
| jhu-clsp/mmBERT-base | 306.939.648 | no disponible | multilingüe | no disponible en la información | Modelo base original, vocabulario de 256.000 tokens |
| Otros encoders noruegos (p. ej. NB-BERT) | no disponible | no disponible | nb | no disponible | No se dispone de datos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- El modelo está optimizado únicamente para noruego bokmål; el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens del vocabulario.
- Al ser una versión podada, puede no igualar exactamente el rendimiento del mmBERT-base original, aunque la model card indica que debería comportarse de forma similar en el idioma objetivo.
- No se documentan sesgos conocidos ni tasas de alucinación, pero al ser un encoder de fill-mask existe riesgo de sugerencias incorrectas en contextos ambiguos.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no se detalla en la información proporcionada.
- No se documenta la longitud de contexto, lo que dificulta planificar tareas con textos largos.
- El número de descargas (24) y likes (0) indica un modelo poco adoptado, con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-nob-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
