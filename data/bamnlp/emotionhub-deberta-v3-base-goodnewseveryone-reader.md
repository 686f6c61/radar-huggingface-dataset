# bamnlp/emotionhub-deberta-v3-base-goodnewseveryone-reader

## Resumen

GoodNewsEveryone (reader) es un clasificador de emociones multi-etiqueta en ingles desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto EmotionHub, disponible en emotionanalysis.de. Se construye mediante fine-tuning del modelo base microsoft/deberta-v3-base y predice, para un texto dado, una probabilidad independiente por cada una de nueve categorias emocionales: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.

El modelo resuelve el problema del analisis emocional granular en textos periodisticos, concretamente en titulares de noticias, donde una misma frase puede evocar varias emociones simultaneas. Frente a clasificadores de emocion de etiqueta unica, emplea una cabeza de clasificacion con activacion sigmoide y umbrales ajustados por clase, lo que permite detectar combinaciones de emociones y descartar las que no superan su umbral especifico.

Es relevante para investigadores en NLP afectivo y para desarrolladores que necesiten analisis de sentimiento fino sobre corpus en ingles. El modelo tiene 184.429.065 parametros, se distribuye en formato safetensors con pesos en float16 y una licencia permisiva CC BY 4.0. Su rendimiento es modesto: el macro-F1 de validacion reportado es de 0,249, lo que lo situa como una herramienta experimental mas que como un clasificador de produccion de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2, base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 184.429.065 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de uso aplica truncation a 256 tokens |
| Tipos de cuantizacion | pesos publicados en float16; no se documentan otras variantes |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (transformers) |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none |
| Umbrales ajustados | anger 0,25; disgust 0,15; fear 0,15; joy 0,15; sadness 0,30; surprise 0,10; shame_guilt 0,50; trust 0,50; none 0,55 |
| Tamano del repositorio | 0,7 GB |
| Modelo base | microsoft/deberta-v3-base |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-base, un encoder transformer de la familia DeBERTa-v2 con atencion disentangled y mecanismo de posiciones relativas mejorado. Sobre ese backbone se anade una cabeza de clasificacion de secuencia con nueve salidas, entrenada con activacion sigmoide para tratar cada emocion como una decision binaria independiente. Los pesos se publican en float16.

El entrenamiento se realizo mediante fine-tuning supervisado sobre el corpus GoodNewsEveryone (Bostan, Kim y Klinger, 2020), un conjunto de titulares de noticias anotados con emociones, roles semanticos y percepcion del lector, presentado en LREC. La model card indica semilla 13 para el entrenamiento. No se documentan en la informacion disponible detalles sobre el numero de tokens, la composicion exacta del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales como decodificacion especulativa. La innovacion practica principal es el uso de umbrales por clase ajustados y almacenados en card.json, que se aplican sobre las probabilidades sigmoides para decidir la presencia de cada emocion.

## Capacidades

- Clasificacion multi-etiqueta de emociones en texto en ingles, con una probabilidad independiente por cada una de las nueve categorias.
- Deteccion de emociones simultaneas en una misma frase, gracias a la activacion sigmoide y a los umbrales por clase.
- Prediccion de la categoria "none" para textos sin carga emocional clara.
- Fallback integrado: si ninguna emocion supera su umbral, se devuelve la mas probable.
- Aplicable a textos cortos como titulares, frases y parrafos breves.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo de razonamiento explicito, vision, audio ni generacion de texto.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de sentimiento editorial en medios: procesar titulares de noticias en ingles y obtener la distribucion de emociones que evocan, util para estudios de sesgo mediatico y para monitorizar la tonalidad emocional de una cabecera a lo largo del tiempo.
- Investigacion en NLP afectivo: usar el modelo como linea base reproducible en experimentos de deteccion multi-etiqueta de emociones sobre el corpus GoodNewsEveryone, aprovechando sus umbrales documentados y la semilla de entrenamiento.
- Monitorizacion de reputacion de marca: clasificar menciones y titulares que citan una organizacion para detectar combinaciones de emociones negativas (anger, disgust, fear) y activar alertas tempranas.
- Filtrado de contenido en pipelines de datos: etiquetar grandes volumenes de textos en ingles con emociones para enriquecer datasets de entrenamiento de otros modelos o para segmentar corpus por tono emocional.
- Analisis de encuestas abiertas y feedback: procesar respuestas cortas de usuarios en ingles y agregar las emociones predominantes por segmento, con la salvedad de que la precision del modelo es limitada.
- Enriquecimiento de sistemas de recomendacion de noticias: incorporar la firma emocional de cada titular como feature adicional para personalizar el feed segun el perfil emocional del lector.
- Deteccion de crisis y senales de alarma: identificar titulares con alta probabilidad de fear o sadness en flujos de noticias como senal complementaria en sistemas de alerta temprana.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validacion) | 0,249 |

No se han publicado en la informacion disponible resultados adicionales de benchmarks como MMLU, HumanEval o GSM8K, ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float16 (184 millones de parametros) mas el overhead de activaciones y tokenizador; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para estas ultimas.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), Text Embeddings Inference (tag text-embeddings-inference), endpoints compatibles; tambien es viable exportar a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-goodnewseveryone-reader | 184 M | no disponible (uso a 256 tokens) | Clasificacion multi-etiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens | Modelo base general (encoder) | MIT | Hugging Face |
| Modelos de emocion basados en RoBERTa-base | ~125 M | 512 tokens | Clasificacion de emociones (etiqueta unica o multi-etiqueta) | variable | Hugging Face |

La comparativa con alternativas especificas de clasificacion emocional multi-etiqueta no esta disponible en la informacion proporcionada. El modelo comparte backbone y tamano con microsoft/deberta-v3-base, del que se diferencia por la cabeza de clasificacion y el fine-tuning sobre GoodNewsEveryone.

## Limitaciones y advertencias

- Rendimiento bajo: el macro-F1 de validacion es de 0,249, lo que indica una capacidad limitada para clasificar correctamente las nueve emociones, especialmente las clases minoritarias.
- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse sobre titulares de noticias, puede heredar sesgos del corpus y del dominio periodistico.
- Riesgo de alucinacion: al ser un clasificador y no un generador, no produce texto libre, pero puede asignar emociones inexistentes o perder emociones presentes por la calibracion de umbrales.
- Limitacion de idioma: solo soporta ingles; su uso sobre textos en castellano u otros idiomas no es fiable.
- Limitacion de dominio: entrenado sobre titulares de noticias; su generalizacion a conversaciones, resenas o textos largos no esta validada.
- Longitud de entrada: el ejemplo de uso trunca a 256 tokens; textos mas largos pueden perder informacion emocional relevante.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; es necesario citar los papers de los corpus de entrenamiento segun indica la model card.
- Caveat para produccion: dado el bajo macro-F1, no se recomienda como unico clasificador en flujos criticos; conviene combinarlo con revision humana o con modelos de mayor calidad.
- Popularidad muy baja (3 descargas, 0 likes en el momento de la consulta), lo que reduce la validacion externa y el soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-goodnewseveryone-reader
- Proyecto EmotionHub / emotionanalysis.de: https://www.emotionanalysis.de/
- Modelo base microsoft/deberta-v3-base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus GoodNewsEveryone: Bostan, Kim, Klinger (2020), "GoodNewsEveryone: A Corpus of News Headlines Annotated with Emotions, Semantic Roles, and Reader Perception", LREC.
