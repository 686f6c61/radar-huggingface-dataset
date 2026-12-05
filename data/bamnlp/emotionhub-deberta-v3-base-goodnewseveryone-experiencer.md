# bamnlp/emotionhub-deberta-v3-base-goodnewseveryone-experiencer

## Resumen

El modelo `emotionhub-deberta-v3-base-goodnewseveryone-experiencer` es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado dentro del ecosistema EmotionHub de emotionanalysis.de. Se construye mediante fine-tuning del modelo encoder `microsoft/deberta-v3-base` sobre el corpus GoodNewsEveryone (Bostan, Kim y Klinger, 2020), un conjunto de titulares de noticias anotados con emociones, roles semanticos y percepcion del lector.

El modelo resuelve una tarea concreta: asignar una o varias etiquetas emocionales a un texto corto en ingles, devolviendo una probabilidad independiente por emocion (sigmoid sobre los logits) en lugar de una unica clase exclusiva. Las etiquetas cubren anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none, con umbrales por clase ajustados especificamente (por ejemplo, sadness 0.85 frente a fear 0.15).

Su relevancia es acotada pero clara: es un componente ligero (184 millones de parametros, pesos en float16, repo de 0,7 GB) pensado para integrarse en pipelines de analisis emocional de titulares periodisticos, con una licencia permisiva CC BY 4.0 y compatibilidad con text-embeddings-inference y endpoints de Hugging Face. No es un modelo generativo ni un LLM: es un clasificador discriminativo de proposito especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base, atencion desenredada y embedding de posiciones relativas) |
| Parametros totales | 184.429.065 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens maximos del backbone; el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16; admite cuantizacion estandar via transformers, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Tarea | text-classification multi-etiqueta |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none |
| Umbrales por clase | anger 0.30, disgust 0.55, fear 0.15, joy 0.25, sadness 0.85, surprise 0.20, shame_guilt 0.75, trust 0.60, none 0.50 |
| Macro-F1 de validacion | 0.439 |
| Semilla de entrenamiento | 13 |

## Arquitectura y entrenamiento

El backbone es DeBERTa-v3-base, un encoder transformer que sustituye el embedding de posiciones absolutas por posiciones relativas y emplea atencion desenredada (contenido y posicion calculados en matrices separadas). Sobre el se anade una cabeza de clasificacion con una salida por etiqueta y activacion sigmoid, lo que convierte la tarea en multi-etiqueta: cada emocion se evalua de forma independiente y un texto puede activar varias a la vez.

El fine-tuning se realizo sobre el corpus GoodNewsEveryone en su variante "experiencer", es decir, con anotacion del experimentador de la emocion en titulares de noticias. El autor documenta la semilla (13) y el resultado de validacion (macro-F1 0.439) pero no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, la presencia de RLHF/DPO (no aplicable en un clasificador) ni tecnicas de regularizacion o aumentacion de datos. Los pesos se distribuyen en float16 y el repo incluye un fichero `card.json` con las etiquetas y los umbrales ajustados, que forman parte del contrato de inferencia.

## Capacidades

- Clasificacion multi-etiqueta de emociones en textos cortos en ingles, con una probabilidad sigmoid por etiqueta.
- Deteccion de ocho emociones mas la clase none: anger, disgust, fear, joy, sadness, surprise, shame_guilt y trust.
- Umbrales por clase calibrados, lo que permite priorizar recall en clases como fear (0.15) y precision en sadness (0.85).
- Fallback determinista: si ninguna etiqueta supera su umbral, se devuelve la mas probable.
- Procesamiento por lotes con truncado a una longitud configurable (el ejemplo oficial usa 256 tokens).
- Integracion directa con la libreria transformers y con text-embeddings-inference.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es un clasificador, no un modelo generativo.
- Capacidad multilingue limitada al ingles; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Monitorizacion de medios y titulares: clasificar en lote titulares de noticias y agregar la distribucion emocional por seccion, medio o periodo temporal. El modelo esta entrenado precisamente sobre el corpus GoodNewsEveryone de titulares, por lo que el dominio de aplicacion coincide con el de entrenamiento.
- Analisis de sentimiento fino en redes sociales y foros: sustituir la clasica polaridad positivo/negativo por un vector de ocho emociones, util para detectar miedo o culpa que un clasificador binario no captura.
- Moderacion y alerta temprana: usar la probabilidad de fear, anger o disgust con umbrales bajos (0.15 y 0.30) para marcar contenido potencialmente conflictivo y derivarlo a revision humana.
- Investigacion en psicologia y ciencias de la comunicacion: generar variables emocionales a escala sobre corpus de texto en ingles, con umbrales documentados y reproducibles (semilla 13, macro-F1 0.439) para estudios cuantitativos.
- Enriquecimiento de datasets y etiquetado asistido: pre-anotar grandes volumenes de texto antes de una revision humana, reduciendo el coste del etiquetado manual en proyectos de NLP.
- Analisis de opinion de producto o marca: procesar resenas y comentarios cortos en ingles para desglosar la reaccion emocional (trust, joy, disgust) por caracteristica o campana.
- Componente en pipelines de RAG o busqueda semantica: usar las probabilidades emocionales como metadatos de filtrado o ranking junto a embeddings de texto, aprovechando la compatibilidad con text-embeddings-inference.

## Benchmarks y rendimiento

El unico dato publicado por el autor es el macro-F1 de validacion: 0.439. No se han publicado resultados de benchmarks en la informacion disponible (ni MMLU, ni HumanEval, ni GSM8K, ni comparaciones con otros clasificadores de emociones).

| Metrica | Valor |
|---|---|
| Macro-F1 (validacion) | 0.439 |
| Conjunto de evaluacion | validacion de GoodNewsEveryone (experiencer) |
| Otros benchmarks | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, aproximadamente 0,37 GB solo para pesos (184 M de parametros); con activaciones y overhead de framework, menos de 1 GB para lotes pequenos.
- En float32, alrededor de 0,74 GB de pesos mas activaciones; sigue siendo un modelo muy ligero.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100, L4 o T4 quedan sobredimensionadas y solo se justifican por volumen de peticiones.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 e incluso iGPU con suficiente memoria compartida.
- Tambien es viable en CPU para cargas moderadas, dado el tamano reducido del modelo.
- Opciones de despliegue: transformers con PyTorch, text-embeddings-inference (etiqueta endpoints_compatible), y servidores de inferencia estandar de Hugging Face. No se documenta soporte especifico de vLLM, llama.cpp u Ollama para este clasificador.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-goodnewseveryone-experiencer | 184 M | 512 tokens | Clasificacion multi-etiqueta de emociones (9 etiquetas) | CC BY 4.0 | Hugging Face, 3 descargas |
| microsoft/deberta-v3-base (modelo base) | 184 M | 512 tokens | Encoder generico, sin cabeza de clasificacion | MIT | Hugging Face, muy extendido |
| Clasificadores GoEmotions (BERT/RoBERTa fine-tuned) | 110-125 M tipicamente | 512 tokens | Clasificacion multi-etiqueta (27 etiquetas en GoEmotions) | variable segun autor | Hugging Face, multiple |

La comparacion con alternativas de la misma categoria se limita a lo anterior: no se dispone de resultados de benchmarks comparativos publicados en la informacion proporcionada, por lo que no es posible establecer una comparacion de rendimiento numerica con otros clasificadores de emociones.

## Limitaciones y advertencias

- Dominio restringido: entrenado sobre titulares de noticias; su rendimiento puede degradarse en textos largos, conversacionales o de otros generos.
- Macro-F1 de validacion de 0.439, moderado: no es un modelo de alta precision y requiere validacion en el caso de uso concreto antes de produccion.
- Solo ingles: no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Riesgo de falsos positivos y negativos por los umbrales ajustados; los umbrales estan calibrados sobre el conjunto de validacion del autor y pueden no transferirse a otros dominios.
- Sesgos: al derivarse de un corpus periodistico, puede heredar sesgos de cobertura mediatica y de anotacion de los anotadores originales; el autor no documenta analisis de sesgo.
- No es un modelo generativo: no produce texto ni razonamiento; cualquier expectativa de ese tipo es un error de uso.
- Licencia CC BY 4.0: permite uso comercial con atribucion; el autor pide citar los papers de los corpus de entrenamiento (GoodNewsEveryone, LREC 2020).
- El repo incluye el fichero `card.json` con umbrales; ignorarlo y aplicar un umbral fijo de 0.5 cambia sustancialmente el comportamiento esperado.
- Modelo con muy poca traccion (3 descargas, 0 likes): escasa validacion externa y soporte comunitario limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-goodnewseveryone-experiencer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Plataforma EmotionHub: https://www.emotionanalysis.de/
- Paper del corpus: Bostan, Kim, Klinger (2020), GoodNewsEveryone: A Corpus of News Headlines Annotated with Emotions, Semantic Roles, and Reader Perception, LREC.
