# bamnlp/emotionhub-deberta-v3-base-full-ssec-not-specified

## Resumen

El modelo `emotionhub-deberta-v3-base-full-ssec-not-specified` es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se trata de un ajuste fino de `microsoft/deberta-v3-base` sobre el corpus SSEC (Stance and Sentiment in Election Campaigns), un conjunto de datos anotado con emociones finas en textos políticos en inglés. El modelo resuelve el problema de detectar múltiples emociones simultáneas en un mismo texto, devolviendo una probabilidad independiente por cada etiqueta.

La arquitectura subyacente es DeBERTa-v2 (transformer con atención disentangled), con 184,4 millones de parámetros totales y pesos almacenados en float16. El modelo forma parte de una familia más amplia de clasificadores de emociones de BamNLP entrenados sobre distintos corpus, todos ellos unificados bajo el mismo esquema de etiquetas y umbrales ajustados por etiqueta.

Es relevante por su enfoque pragmático: en lugar de aplicar un umbral global de 0,5, utiliza umbrales específicos por emoción (por ejemplo, 0,90 para anger o 0,20 para disgust) calibrados para maximizar el rendimiento en validación. Su licencia CC BY 4.0 permite uso comercial con atribución, lo que lo hace adecuado para integrarse en pipelines de análisis de opinión y moderación de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (transformer, atención disentangled) |
| Parametros totales | 184.429.065 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card usa truncación a 256 tokens) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en float16) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification (multi-label) |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, trust, none, anticipation |
| Modelo base | microsoft/deberta-v3-base |
| Tamaño del repo | 0,4 GB |
| Macro-F1 en validación | 0,564 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `microsoft/deberta-v3-base`, un transformer encoder de la familia DeBERTa-v2. La innovación principal de DeBERTa es la atención disentangled, que separa el contenido y la posición relativa en dos vectores distintos dentro del mecanismo de atención, mejorando la modelización de dependencias a larga distancia en comparación con BERT estándar. La cabeza de clasificación es una capa lineal sobre el token `[CLS]` que produce un logit por etiqueta, y la activación final es sigmoid (no softmax), lo que permite la clasificación multi-etiqueta independiente.

El entrenamiento se realizó sobre el corpus SSEC (Schuff et al., 2017), un conjunto de datos de detección de sentimiento y postura en campañas electorales, reanotado con emociones finas. La model card indica una semilla fija (seed 13) y pesos guardados en float16. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un clasificador de este tipo). La innovación destacable es el uso de umbrales por etiqueta ajustados individualmente en lugar de un umbral global, lo que permite compensar el desbalance de clases del corpus.

## Capacidades

- Clasificación multi-etiqueta de emociones: devuelve una probabilidad sigmoid independiente por cada una de las 9 etiquetas.
- Detección simultánea de múltiples emociones en un mismo texto (por ejemplo, joy y trust a la vez).
- Umbrales calibrados por etiqueta: anger 0,90, disgust 0,20, fear 0,70, joy 0,50, sadness 0,45, surprise 0,40, trust 0,75, none 0,10, anticipation 0,30.
- Fallback a la emoción más probable cuando ninguna supera su umbral.
- Procesamiento por lotes con padding y truncación (la model card usa max_length 256).
- Compatible con Text Embeddings Inference y endpoints de Hugging Face.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un clasificador, no un modelo generativo).
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de opinión en redes sociales: clasificar tuits o comentarios en inglés para detectar emociones predominantes (ira, miedo, alegría) y agregar métricas por periodo temporal. El modelo es ligero (184 M parámetros) y permite procesar grandes volúmenes en CPU o GPU modesta.
- Moderación de contenido: identificar textos con alta probabilidad de anger o disgust (umbral 0,90 y 0,20 respectivamente) para priorizar revisiones humanas en foros o comunidades online.
- Investigación en ciencias sociales: analizar discursos políticos o cobertura electoral (origen del corpus SSEC) midiendo la distribución de emociones a lo largo de un corpus, con la ventaja de que el modelo ya está ajustado sobre ese dominio.
- Monitorización de reputación de marca: procesar reseñas y menciones en inglés para detectar trust, joy o sadness y generar alertas cuando la proporción de emociones negativas supere un umbral configurable.
- Análisis de atención al cliente: clasificar transcripciones de tickets o chats en inglés para enrutar casos con fear o anger elevados a equipos especializados, aprovechando la salida multi-etiqueta para no perder matices.
- Etiquetado asistido para anotación humana: pre-anotar corpus con las 9 emociones y sus probabilidades, reduciendo el coste de anotación manual en proyectos de investigación que luego revisan los anotadores.
- Filtrado de datasets de entrenamiento: detectar y separar ejemplos con carga emocional fuerte (anger, fear) de ejemplos neutros (none) antes de entrenar otros modelos generativos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 en validación (SSEC) | 0,564 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un clasificador de emociones y no de un modelo generativo. No se dispone de comparaciones numéricas con otros clasificadores de emociones en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,4 GB de pesos, más overhead de activaciones; en la práctica cabe en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, T4). Para lotes grandes, A100 o H100 no son necesarias pero permiten mayor throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (TEI), endpoints de Hugging Face, ONNX Runtime para CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (184 M parámetros) y la truncación a 256 tokens, se espera un throughput alto en GPU y aceptable en CPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-ssec-not-specified | 184 M | no disponible | Clasificación multi-etiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens (estándar) | Modelo base (encoder) | MIT | Hugging Face |
| Modelos de la familia emotionhub de BamNLP (otros corpus) | 184 M (misma base) | no disponible | Clasificación de emociones (en) | CC BY 4.0 | Hugging Face |

No se dispone en la información proporcionada de comparaciones con otros clasificadores de emociones (por ejemplo, roberta-base-go_emotions u otros) en términos de macro-F1 sobre SSEC. La comparativa se limita a la arquitectura base y a la propia familia emotionhub.

## Limitaciones y advertencias

- Sesgos conocidos: el corpus SSEC proviene de textos políticos en inglés, por lo que el modelo puede estar sesgado hacia el dominio electoral y no generalizar bien a otros registros (conversación informal, textos técnicos).
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede producir falsos positivos o falsos negativos; el macro-F1 de 0,564 en validación indica un rendimiento moderado, no excelente.
- Limitaciones de contexto: no se especifica la longitud máxima de contexto soportada; la model card usa truncación a 256 tokens, por lo que textos más largos pierden información.
- Limitación de idioma: solo inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Umbrales ajustados al corpus: los umbrales por etiqueta (por ejemplo, anger 0,90) están calibrados sobre SSEC y pueden no ser óptimos en otros dominios; conviene recalibrarlos en producción.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; además, la model card pide citar los papers de los corpus de entrenamiento (Schuff et al., 2017).
- Caveat para producción: el modelo se distribuye en float16; la model card recomienda convertir a float32 (`.float()`) antes de la inferencia para evitar inestabilidades numéricas en la sigmoid.
- El número de descargas (12) y likes (0) es muy bajo, lo que sugiere poca validación comunitaria; conviene evaluar en el dominio objetivo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-ssec-not-specified
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets unificados (SSEC not-specified): https://www.emotionanalysis.de/datasets/#ssec@not-specified
- Paper SSEC (Schuff et al., 2017, WASSA): https://aclanthology.org/W17-5203/
