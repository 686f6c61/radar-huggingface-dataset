# keras/mxbai_embed_xsmall_v1_en

## Resumen

MxbAI Embed xsmall v1 en es un modelo de embeddings de frases (sentence embeddings) publicado en Hugging Face bajo la organización `keras`, como parte del catálogo de presets de KerasHub. El modelo original procede de mixedbread-ai, que lo distribuye como `mxbai-embed-xsmall-v1`; esta versión es un port a Keras del mismo, empaquetado para su uso directo con `keras_hub.models.BertTextEmbedder`. Su función no es generar texto, sino proyectar frases y pasajes a vectores densos de 384 dimensiones útiles para búsqueda semántica, recuperación aumentada por generación (RAG), agrupamiento y clasificación.

Arquitectónicamente es un transformer BERT de 6 capas basado en MiniLM-L6-v2, con 22.713.216 parámetros totales, lo que lo sitúa en la gama ultracompacta de la familia MxbAI Embed (que abarca desde ~24M hasta ~340M parámetros). Incorpora Matryoshka Representation Learning (MRL), lo que permite truncar los embeddings a dimensiones menores (por ejemplo 256) y renormalizar sin reentrenar, obteniendo un compromiso ajustable entre coste y calidad.

Su relevancia práctica es la de un encoder de recuperación de muy bajo coste: al caber en cualquier GPU de consumo e incluso ejecutarse en CPU con latencia baja, sirve como primera etapa de filtrado en pipelines de búsqueda o como embedder por defecto en prototipos de RAG. La ficha se limita a los datos publicados en la model card del port; la mayoría de métricas de calidad y detalles de entrenamiento no se detallan en la información disponible y se marcan como tales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT de 6 capas (MiniLM-L6-v2) |
| Parámetros totales | 22.713.216 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Dimensión de embedding | 384 (truncable por MRL a 256, 512 u otras) |
| Tipos de cuantización | no disponible (el repo distribuye pesos en formato Keras; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (variante `_en`); el resto no disponible |
| Licencia | no disponible |
| Formato de pesos | Keras (preset de KerasHub, ~0,1 GB en el repo); safetensors/GGUF no disponibles |
| Librería | keras-hub |
| Pipeline de Hugging Face | no disponible |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 6 capas y 384 dimensiones ocultas, derivado de la arquitectura MiniLM-L6-v2 según la tabla de presets de la model card. La salida es un vector denso por texto, obtenido mediante pooling sobre las representaciones del encoder; la model card no especifica la estrategia exacta de pooling ni la función de pérdida empleada. La innovación técnica documentada es Matryoshka Representation Learning: las dimensiones iniciales del vector concentran la información más relevante, de modo que truncar a 256 dimensiones y renormalizar L2 mantiene un rendimiento razonable, lo que permite ajustar el coste de almacenamiento e indexación sin reentrenar.

En cuanto a los datos de entrenamiento, la model card indica únicamente que la familia se entrena sobre "datos ingleses de alta calidad" y que existen variantes en inglés, alemán y orientadas a eficiencia; no se detalla el número de tokens, la composición del corpus, ni si hubo fases de RLHF o DPO (poco habituales en modelos de embeddings). Tampoco se documentan técnicas adicionales como decodificación especulativa o atención lineal, que no aplican a un encoder de recuperación. El uso previsto para retrieval requiere prefijar la consulta con la instrucción de búsqueda de mxbai ("Represent this sentence for searching relevant passages:") y dejar los pasajes como texto plano.

## Capacidades

- Generación de embeddings densos de frases y pasajes en 384 dimensiones, normalizables para similitud coseno.
- Búsqueda semántica y recuperación de pasajes (retrieval) con instrucción de consulta específica.
- Reducción de dimensionalidad por Matryoshka: truncado a 256 dimensiones (u otros tamaños) con renormalización posterior.
- Agrupamiento (clustering) y clasificación de textos a partir de los vectores generados.
- Soporte de similitud por lotes mediante `encode_text`, `encode_documents` y `similarity` en la API de KerasHub.
- Ejecución multiplataforma a través de los backends de Keras (JAX, TensorFlow, PyTorch) y carga desde preset local o vía `hf://`.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es exclusivamente un encoder.
- Capacidad multilingüe limitada al inglés en esta variante.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar pasajes con `encode_documents` y consultar con la instrucción mxbai para recuperar fragmentos relevantes; el tamaño de 22,7M de parámetros permite indexar corpus grandes con coste de cómputo mínimo.
- Primera etapa de un pipeline RAG: usar el modelo como retriever barato que devuelve los k pasajes más similares y delegar la generación a un LLM; su baja latencia lo hace adecuado para filtrar antes de un reranker más costoso.
- Deduplicación y agrupamiento de tickets de soporte: generar embeddings de cada ticket y aplicar clustering para agrupar incidencias similares, con truncado a 256 dimensiones para reducir memoria en el índice.
- Clasificación de textos con pocas etiquetas: entrenar un clasificador ligero (regresión logística o MLP) sobre los embeddings congelados para moderación de contenido o enrutado de consultas.
- Búsqueda en bases de conocimiento internas en CPU: al ser un modelo de 6 capas, puede ejecutarse en entornos sin GPU para búsqueda sobre wikis o manuales, manteniendo el índice en memoria.
- Prototipado rápido en Keras: integrar el embedder en un notebook con backend JAX o PyTorch para validar una idea de recuperación antes de invertir en un modelo de mayor tamaño como `mxbai_embed_large_en`.
- Filtrado de candidatos en sistemas de recomendación de contenido textual: calcular similitud entre el perfil del usuario y descripciones de artículos con embeddings truncados para escalar a millones de ítems.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que la variante large de la familia está "top-ranked" en MTEB, pero no aporta cifras para esta variante xsmall ni tablas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22,7M de parámetros, ~91 MB de pesos) más el overhead de activaciones; en la práctica cabe en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobrada para lotes grandes.
- Cabe en GPU de consumo: sí, en todas las GPU modernas e incluso en iGPU y entornos sin acelerador.
- Opciones de despliegue: KerasHub con backends JAX, TensorFlow o PyTorch; exportación a TensorFlow SavedModel o TFLite posible a través de Keras. vLLM, llama.cpp, Ollama y TGI no aplican a este tipo de encoder y no se documentan en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera un throughput alto en CPU y muy alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Dimensiones | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mxbai_embed_xsmall_en (este port) | 22.713.216 | 384 (MRL) | no disponible | no disponible | KerasHub, Hugging Face |
| mxbai_embed_large_en | 335.141.888 | 1024 (MRL) | no disponible | no disponible | KerasHub, Hugging Face |
| mxbai_embed_2d_large_en | 335.141.888 | 1024 (2D-MRL) | no disponible | no disponible | KerasHub, Hugging Face |

La comparativa se limita a los presets de la misma familia documentados en la model card; no se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente en inglés: el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Es un encoder, no un modelo generativo: no produce texto ni admite instrucciones conversacionales.
- Riesgo de recuperación deficiente si se omite la instrucción de consulta de mxbai; la model card especifica que las consultas deben prefijarse y los pasajes no.
- El truncado Matryoshka reduce la calidad; la model card no cuantifica la pérdida por dimensión, por lo que conviene validar en el dominio propio.
- Licencia no disponible en la información proporcionada: verificar los términos del modelo original de mixedbread-ai antes de un uso comercial.
- Sin datos publicados de sesgos, robustez ante dominios especializados (legal, médico) ni tasas de alucinación en pipelines RAG.
- Longitud máxima de secuencia no disponible: textos largos pueden truncarse sin que se documente el límite.
- Repo con 5 descargas y 0 likes: ecosistema de validación muy reducido, lo que implica menor soporte comunitario y menos reportes de casos reales.

## Enlaces

- [keras/mxbai_embed_xsmall_v1_en en Hugging Face](https://huggingface.co/keras/mxbai_embed_xsmall_v1_en)
- [mxbai-embed-xsmall-v1 (modelo original)](https://huggingface.co/mixedbread-ai/mxbai-embed-xsmall-v1)
- [mxbai-embed-large-v1](https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1)
- [mxbai-embed-2d-large-v1](https://huggingface.co/mixedbread-ai/mxbai-embed-2d-large-v1)
- [Documentación de la API Bert en KerasHub](https://keras.io/keras_hub/api/models/bert/)
- [Guía de inicio de KerasHub](https://keras.io/guides/keras_hub/getting_started/)
- [Guía de publicación de modelos en KerasHub](https://keras.io/guides/keras_hub/upload/)
- [Keras 3: multi-backend deep learning](https://keras.io/keras_3/)
- [Sitio oficial de Keras](https://keras.io/)
