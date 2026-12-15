# alphaedge-ai/mmBERT-base-yor-32768

## Resumen

mmBERT-base-yor-32768 es una versión recortada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai y optimizada específicamente para yoruba (código de idioma `yo`). El proceso de trimming reduce el vocabulario original de 256.000 tokens a 32.768, lo que elimina los tokens poco frecuentes en yoruba y disminuye el tamaño del modelo un 55,86%, pasando de 306.939.648 a 135.497.472 parámetros.

El modelo mantiene la arquitectura ModernBERT del original y se distribuye en formato safetensors bajo licencia MIT, con pipeline de `fill-mask` y `feature-extraction`. Su relevancia radica en que permite desplegar un codificador multilingüe de calidad en entornos con recursos limitados cuando el caso de uso está acotado a yoruba, reduciendo el consumo de memoria y el tamaño del repositorio (0,5 GB) sin necesidad de reentrenar desde cero.

Al estar especializado en un único idioma, no se recomienda su uso para otras lenguas: los tokens eliminados durante el trimming degradan el rendimiento fuera de yoruba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como relación "quantized" en metadatos del Hub) |
| Idiomas soportados | yoruba (`yo`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-base, un codificador multilingüe basado en ModernBERT presentado en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). ModernBERT es un encoder transformer con mejoras de eficiencia respecto a BERT clásico (atención con rotary embeddings, capas alternas de atención local/global, padding alternativo, etc.), orientado a tareas de representación y clasificación.

El entrenamiento de este modelo concreto no parte de cero: es un proceso de trimming aplicado sobre el modelo base. Se minaron 67.447 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en yoruba y recortar el vocabulario de 256.000 a 32.768 tokens (reducción del 87,20%), lo que a su vez reduce los parámetros del embedding y de la cabeza de salida, dando lugar a la reducción total del 55,86% en parámetros. No se dispone de información sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones técnicas específicas más allá del propio método de trimming.

## Capacidades

- Extracción de características (`feature-extraction`): genera representaciones contextuales de texto en yoruba para tareas downstream (clasificación, NER, similitud semántica, retrieval).
- Relleno de máscaras (`fill-mask`): predicción de tokens enmascarados, útil para tareas de completado y evaluación lingüística.
- Procesamiento de texto en yoruba con un vocabulario optimizado para ese idioma.
- No soporta generación de texto autoregresiva, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No dispone de capacidades de visión, audio ni modo de razonamiento (thinking).
- Capacidad multilingüe limitada: el recorte de vocabulario degrada el rendimiento en idiomas distintos del yoruba.

## Casos de uso

- Clasificación de textos en yoruba: usar los embeddings del modelo como entrada para un clasificador ligero (regresión logística o una cabeza fine-tuned) en tareas como moderación de contenido o categorización de noticias, aprovechando su tamaño reducido para despliegue en CPU.
- Extracción de entidades nombradas (NER) en yoruba: fine-tuning de una cabeza token-classification sobre las representaciones del encoder para identificar personas, lugares y organizaciones en corpus yoruba.
- Búsqueda semántica y recuperación de información en yoruba: generar embeddings de documentos y consultas para un motor de búsqueda vectorial, con un modelo de 135M de parámetros que cabe en memoria de forma holgada.
- Sistemas de preguntas y respuestas extractivas: combinar el encoder con una cabeza de QA para localizar respuestas en pasajes yoruba, útil en aplicaciones educativas o de acceso a información pública.
- Filtrado y deduplicación de corpus: calcular similitud semántica entre documentos yoruba para limpiar datasets de entrenamiento o detectar duplicados en pipelines de datos.
- Análisis de sentimiento en redes sociales yoruba: fine-tuning para clasificación de polaridad en comentarios y publicaciones, con inferencia rápida gracias al reducido número de parámetros.
- Evaluación lingüística y relleno de máscaras: uso en investigación para estudiar el comportamiento del modelo en yoruba mediante tareas de `fill-mask`, comparando con el modelo base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en FP32 (135M de parámetros), y menos de 0,5 GB en FP16/BF16 o cuantización de 8 bits; el repositorio ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Funciona sin problemas en RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM, y también en CPU con latencia aceptable para lotes pequeños.
- Opciones de despliegue: `transformers` (librería indicada en la model card), exportación a ONNX, y despliegue con servidores de inferencia compatibles con endpoints (el tag `endpoints_compatible` está presente). No se mencionan integraciones específicas con vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-yor-32768 | 135.497.472 | 32.768 | no disponible | MIT | Especializado en yoruba, recortado |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible en la informacion | Modelo base multilingüe completo |
| Otros encoders multilingües (p. ej. XLM-R base) | no disponible en la informacion | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación principal es con su modelo base: el recortado reduce parámetros un 55,86% y vocabulario un 87,20%, a costa de perder cobertura multilingüe. No se dispone de datos de benchmarks para comparar el rendimiento real frente al original ni frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de un corpus web (fineweb-2), es probable que herede sesgos del texto de origen.
- Riesgo de alucinación: al ser un encoder y no un modelo generativo, no produce texto libre; el riesgo se limita a predicciones de `fill-mask` o clasificaciones erróneas.
- Limitaciones de idioma: el modelo está optimizado exclusivamente para yoruba; su rendimiento en otros idiomas puede degradarse notablemente porque se eliminaron tokens no frecuentes en yoruba.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; no obstante, conviene verificar la licencia del modelo base jhu-clsp/mmBERT-base, que no se detalla en la información proporcionada.
- Caveats para producción: no se han publicado benchmarks que validen el rendimiento tras el trimming; se recomienda evaluar en el conjunto de validación propio antes de desplegar. La longitud de contexto no está especificada en la información disponible. El modelo tiene muy pocas descargas (30) y ningún like, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-yor-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
