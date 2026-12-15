# alphaedge-ai/mmBERT-base-mon-16384

## Resumen

mmBERT-base-mon-16384 es una version recortada (trimmed) del encoder multilingue jhu-clsp/mmBERT-base, especializada en mongol y publicada por alphaedge-ai. El recorte se ha realizado mediante reduccion del vocabulario: se ha pasado de 256.000 tokens a 16.384, lo que elimina los tokens poco frecuentes en mongol y reduce el modelo de 306.939.648 a 122.914.560 parametros (un 59,96% menos). El resultado es un modelo de extraccion de caracteristicas y fill-mask con una huella de memoria mucho menor, pensado para despliegues en entornos con recursos limitados donde solo se necesita procesar mongol.

La relevancia de esta ficha radica en que muestra una tecnica practica de compresion de encoders multilingues sin reentrenamiento completo: el modelo mantiene la arquitectura ModernBERT del original y deberia comportarse de forma similar en mongol, aunque pierde cobertura para el resto de idiomas. El repositorio ocupa 0,5 GB en formato safetensors y se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integracion en pipelines de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 16384 del nombre alude al tamano de vocabulario, no a la ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el recorte es de vocabulario, no de precision) |
| Idiomas soportados | mn (mongol) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: pipeline fill-mask y feature-extraction, libreria transformers, tamano del repo 0,5 GB, 32 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-base, un encoder transformer multilingue presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). ModernBERT incorpora mejoras sobre BERT clasico como atencion con rotacion posicional (RoPE), capas alternas de atencion local y global, y normalizacion mas eficiente, orientadas a contextos largos y mayor rendimiento computacional.

Sobre ese base, alphaedge-ai aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se minan 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en mongol y se recorta el vocabulario de 256.000 a 16.384 entradas. Esto reduce el modelo un 93,60% en vocabulario y un 59,96% en parametros totales, principalmente por la eliminacion de las matrices de embedding y de la capa de salida asociadas a tokens no utilizados. No se indica en la informacion disponible si hubo un paso adicional de fine-tuning tras el recorte, ni datos sobre RLHF o DPO (no aplicables a un encoder de este tipo).

## Capacidades

- Extraccion de caracteristicas (feature-extraction): genera representaciones contextuales utiles para clasificacion, clustering, recuperacion y reranking en mongol.
- Relleno de mascaras (fill-mask): prediccion de tokens enmascarados, util para tareas de lenguaje enmascarado y evaluacion linguistica.
- Procesamiento de texto en mongol como idioma principal.
- No dispone de generacion de texto autoregresiva, tool calling, modo de razonamiento ni capacidades multimodales, al tratarse de un encoder.
- No se documentan capacidades de agentes ni de razonamiento multi-paso.

## Casos de uso

- Clasificacion de textos en mongol: usar los embeddings del modelo como entrada para un clasificador ligero (regresion logistica o una cabeza MLP) en tareas como deteccion de spam, moderacion o categorizacion de noticias, aprovechando la reduccion de memoria para servir el modelo en CPU.
- Busqueda semantica y recuperacion de documentos: generar embeddings de pasajes y consultas en mongol para un indice vectorial; el menor tamano del vocabulario acelera la tokenizacion y reduce el coste de almacenamiento de representaciones.
- Reranking de resultados: puntuar pares consulta-documento en pipelines de recuperacion en mongol, donde un encoder compacto ofrece latencia baja.
- Etiquetado de secuencias (NER, POS): anadir una cabeza token-classification sobre las representaciones del encoder para extraer entidades en textos mongoles.
- Analisis de sentimiento y encuestas: procesar respuestas abiertas en mongol con un modelo que cabe en memoria reducida, adecuado para entornos con GPU consumer o solo CPU.
- Filtrado y deduplicacion de corpus: calcular similitud entre documentos mongoles para depurar datasets de entrenamiento, usando el modelo como extractor de embeddings por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 122,9 millones de parametros en fp32, los pesos ocupan aproximadamente 0,5 GB; en fp16 o bf16 rondaria 0,25 GB, y en int8 unos 0,12 GB. La memoria total dependera del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en iGPU con memoria compartida.
- Opciones de despliegue: transformers (uso directo segun la model card), y en principio cualquier runtime compatible con safetensors y arquitectura ModernBERT; no se documentan configuraciones especificas para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-mon-16384 | 122.914.560 | 16.384 | mn | MIT | Version recortada para mongol |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | Multilingue | no disponible en la informacion | Modelo base original |
| Otros encoders multilingues (p. ej. XLM-R base) | no disponible en la informacion | no disponible | Multilingue | no disponible | Alternativa de la misma categoria, sin datos comparativos en la informacion disponible |

La comparativa cuantitativa de rendimiento entre estas opciones no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en mongol; el modelo puede degradarse notablemente en otros idiomas distintos del mongol.
- Riesgo de alucinacion: al ser un encoder de fill-mask, las predicciones de tokens enmascarados pueden ser incorrectas o sesgadas segun el contexto; no debe usarse como generador fiable de texto.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero el modelo hereda los del corpus fineweb-2 y del base multilingue.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar las condiciones del modelo base y del dataset de minado.
- Caveat de produccion: el sufijo 16384 del nombre indica el tamano de vocabulario, no la longitud de contexto; no confundir ambos valores al configurar el pipeline.
- No se documenta si el modelo fue evaluado tras el recorte en tareas downstream en mongol, por lo que conviene validar su rendimiento en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-mon-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
