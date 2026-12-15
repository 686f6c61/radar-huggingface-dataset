# alphaedge-ai/mmBERT-base-epo-32768

## Resumen

mmBERT-base-epo-32768 es una version reducida del encoder multilingue jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai y optimizada especificamente para esperanto mediante la tecnica de trimming de vocabulario. El proceso elimina los tokens poco frecuentes en esperanto y reduce el vocabulario original de 256.000 a 32.768 tokens, lo que se traduce en un modelo un 55,86% mas pequeno (135.497.472 parametros frente a 306.939.648) y un footprint de memoria mucho menor.

El modelo conserva la arquitectura ModernBERT del original y se distribuye bajo licencia MIT en formato safetensors, con un tamano de repositorio de 0,5 GB. Su proposito principal es la extraccion de caracteristicas y el fill-mask en esperanto, y resulta relevante porque permite desplegar un encoder multilingue de calidad en entornos con recursos limitados cuando solo se necesita procesar texto en ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | esperanto (eo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder multilingue basado en ModernBERT presentado en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). Sobre esa base se aplica el metodo de trimming descrito en el blog de Hugging Face "Introduction to Trimming": se minan 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en esperanto y se recorta el vocabulario de 256.000 a 32.768 entradas, con una reduccion del 87,20% en vocabulario y del 55,86% en parametros totales.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento del modelo base, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones adicionales mas alla del propio proceso de trimming y de la arquitectura ModernBERT heredada.

## Capacidades

- Extraccion de caracteristicas (feature-extraction) para representaciones vectoriales de texto en esperanto.
- Relleno de mascaras (fill-mask) para prediccion de tokens enmascarados.
- Codificacion de texto para tareas downstream como clasificacion, NER o similitud semantica.
- Procesamiento exclusivamente en esperanto; el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en el idioma objetivo.
- No dispone de generacion de texto autoregresiva, tool calling, capacidades de agente ni modo de razonamiento, al tratarse de un encoder.
- No soporta vision, audio ni capacidades multimodales.

## Casos de uso

- Clasificacion de documentos en esperanto: el modelo genera embeddings que pueden alimentar un clasificador ligero para categorizar articulos, correos o contenidos de foros en esperanto, con un coste de memoria reducido gracias al vocabulario recortado.
- Busqueda semantica en corpus en esperanto: los embeddings del encoder permiten construir indices vectoriales para recuperacion de informacion en colecciones de textos en esperanto sin cargar el modelo multilingue completo.
- Extraccion de entidades nombradas: fine-tuning sobre el encoder para detectar personas, lugares y organizaciones en textos en esperanto, aprovechando que el vocabulario esta adaptado al idioma.
- Rellenado de mascaras para correccion o asistencia de escritura: la cabeza fill-mask permite sugerir tokens faltantes en frases en esperanto, util en herramientas de edicion o aprendizaje del idioma.
- Analisis de similitud y deduplicacion: calcular similitud coseno entre pares de textos en esperanto para detectar duplicados o agrupar documentos tematicamente.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB en safetensors y tener 135 millones de parametros, puede ejecutarse en CPU o en GPUs de gama baja para tareas de inferencia por lotes en esperanto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,54 GB solo para pesos, mas overhead de activaciones.
- En fp16/bf16: alrededor de 0,27 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU para inferencia por lotes.
- Cabe holgadamente en GPUs consumer e incluso en entornos sin GPU dedicada.
- Opciones de despliegue: transformers (libreria nativa), y en principio cualquier runtime compatible con safetensors y arquitectura ModernBERT; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-epo-32768 | 135.497.472 | 32.768 | esperanto | MIT | no disponible |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | multilingue | no disponible en la informacion | no disponible |
| Otros encoders para esperanto | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base jhu-clsp/mmBERT-base: el modelo recortado reduce parametros un 55,86% y vocabulario un 87,20%, a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks comparativos entre ambos.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del esperanto puede ser deficiente, ya que se eliminaron tokens no frecuentes en el idioma objetivo.
- Es un encoder, no un modelo generativo: no produce texto libre ni soporta conversaciones.
- Riesgo de alucinacion no aplica en el sentido generativo, pero los embeddings y predicciones fill-mask pueden ser imprecisos en dominios muy especializados.
- No se documentan sesgos conocidos ni evaluaciones de sesgo en la informacion disponible.
- La licencia MIT permite uso comercial sin restricciones significativas, pero conviene verificar la licencia del modelo base jhu-clsp/mmBERT-base, que no se detalla en la informacion proporcionada.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de tareas con textos largos.
- El modelo tiene un uso muy bajo en el Hub (33 descargas, 0 likes) y no cuenta con validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-epo-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
