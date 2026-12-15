# alphaedge-ai/mmBERT-base-yor-16384

## Resumen

mmBERT-base-yor-16384 es una versión reducida mediante trimming del modelo codificador multilingüe jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai y optimizada específicamente para el idioma yoruba (código `yo`). El trimming reduce el vocabulario original de 256.000 a 16.384 tokens, lo que recorta el tamaño del modelo un 59,96 % (de 306.939.648 a 122.914.560 parámetros) y disminuye su huella de memoria, manteniendo un comportamiento esperado similar al del modelo original en esa lengua.

El modelo se distribuye en formato safetensors bajo licencia MIT y se usa con la librería transformers para tareas de `fill-mask` y extracción de características (embeddings). Su relevancia radica en que permite desplegar un codificador multilingüe de calidad en entornos con recursos limitados cuando solo interesa el yoruba, a costa de perder cobertura en otros idiomas cuyos tokens fueron eliminados del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernbert (codificador transformer, base_model jhu-clsp/mmBERT-base) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | yoruba (yo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un codificador multilingüe tipo ModernBERT presentado en el artículo arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). Sobre esa base, alphaedge-ai aplica la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario de 256.000 a 16.384 tokens y se recortan las filas correspondientes de la matriz de embeddings, lo que explica la reducción del 59,96 % en parámetros.

El proceso de minería de vocabulario utilizó 67.447 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes del yoruba. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo fases de RLHF o DPO; al ser un modelo derivado por trimming, no se ha reentrenado desde cero.

## Capacidades

- Generación de representaciones (embeddings) de texto en yoruba para tareas de extracción de características.
- Relleno de máscaras (`fill-mask`) para predicción de tokens enmascarados.
- Codificación bidireccional de contexto, adecuada para clasificación, NER, similitud semántica y recuperación.
- Capacidades multilingües limitadas: el vocabulario recortado está optimizado para yoruba y puede degradarse en otros idiomas.
- No dispone de soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de textos en yoruba: usar los embeddings del modelo como entrada a un clasificador ligero (regresión logística o MLP) para tareas como detección de spam o categorización de noticias, aprovechando su menor huella de memoria frente al mmBERT-base completo.
- Reconocimiento de entidades nombradas (NER) en yoruba: afinar el codificador con una cabeza de token classification para extraer nombres de personas, lugares y organizaciones en corpus locales.
- Búsqueda semántica y recuperación de documentos en yoruba: generar embeddings de pasajes y consultas para un índice vectorial, con un coste de almacenamiento reducido gracias a los 122,9 M de parámetros.
- Análisis de sentimiento en redes sociales: ajustar el modelo sobre reseñas o publicaciones en yoruba para monitorizar opinión pública con latencia baja en CPU o GPU consumer.
- Sistemas de pregunta-respuesta extractiva: combinar el codificador con una cabeza de span prediction para localizar respuestas en documentos en yoruba.
- Filtrado y deduplicación de corpus: calcular similitudes entre textos yoruba para depurar datasets de entrenamiento antes de alimentar modelos generativos.
- Relleno de máscaras en herramientas de asistencia de escritura: usar `fill-mask` para sugerir tokens en contextos incompletos en yoruba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (122,9 M de parámetros); en fp16/bf16 alrededor de 0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en GPU consumer y también en CPU; es viable en entornos de bajo consumo.
- Opciones de despliegue: transformers (librería indicada en la model card), y potencialmente ONNX Runtime o servicios de inferencia compatibles con endpoints; no se documenta soporte específico de vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-yor-16384 | 122.914.560 | no disponible | yoruba | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | no disponible | multilingüe | no disponible en la información | Hugging Face |
| Modelos de embeddings multilingües tipo XLM-R base | no disponible en la información | no disponible | multilingüe | no disponible | no disponible |

El modelo trimmed ofrece un 59,96 % menos de parámetros que su base, a cambio de restringir el soporte a yoruba. Frente a alternativas multilingües genéricas, su ventaja es el menor consumo de memoria; su desventaja es la pérdida de cobertura lingüística.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens poco frecuentes en yoruba, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- No se han publicado benchmarks que confirmen el rendimiento real frente al modelo original.
- Al ser un modelo de tipo `fill-mask` y extracción de características, no está diseñado para generación de texto libre ni para tareas conversacionales.
- Riesgo de sesgos heredados del corpus fineweb-2 y del modelo base mmBERT; no se documenta análisis de sesgos.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no aparece en la información proporcionada.
- No se dispone de información sobre longitud de contexto máxima, por lo que no se debe asumir una ventana concreta en producción.
- El modelo tiene 26 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-yor-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Artículo mmBERT (arXiv): https://arxiv.org/abs/2509.06888
