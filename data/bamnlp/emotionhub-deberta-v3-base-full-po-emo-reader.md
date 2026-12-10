# bamnlp/emotionhub-deberta-v3-base-full-po-emo-reader

## Resumen

El modelo `emotionhub-deberta-v3-base-full-po-emo-reader` es un clasificador de emociones de tipo multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado dentro del ecosistema emotionanalysis.de. Se construye sobre `microsoft/deberta-v3-base` mediante ajuste fino supervisado y predice, para un texto dado, una probabilidad independiente por cada una de seis emociones: anger, fear, joy, sadness, nostalgia y suspense. El problema que resuelve es la deteccion simultanea de emociones esteticas y basicas en poesia en aleman e ingles, un dominio donde los clasificadores genericos de sentimiento suelen fallar por la ambiguedad y la carga figurative del lenguaje lirico.

Tecnicamente es un transformer encoder DeBERTa-v3 con 184.426.758 parametros, pesos almacenados en float16 y una ventana de entrada de 256 tokens segun el ejemplo de uso de la model card. La salida es multi-label: se aplica una sigmoid sobre los logits y cada emocion se activa si supera un umbral calibrado especifico (por ejemplo, fear 0.10 frente a anger 0.50), lo que refleja el fuerte desbalance entre clases del corpus PO-EMO.

Su relevancia actual es acotada pero especifica: cubre una tarea de nicho (analisis de emociones en poesia) con licencia permisiva CC BY 4.0 y formato compatible con `transformers` y Text Embeddings Inference. El rendimiento publicado es modesto (macro-F1 de validacion 0.404), por lo que debe entenderse como un componente de investigacion o de anotacion asistida, no como un detector de emociones de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3 base, atencion desacoplada) |
| Parametros totales | 184.426.758 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (segun el ejemplo de la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en float16) |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un encoder transformer con atencion desacoplada (disentangled attention) que separa las representaciones de contenido y de posicion relativa. Sobre esa base se anade una cabeza de clasificacion multi-etiqueta con seis salidas y activacion sigmoid, de modo que cada emocion se evalua de forma independiente en lugar de forzar una unica clase ganadora. Los pesos se distribuyen en float16 y el repositorio ocupa 0.4 GB.

El ajuste fino se realizo sobre el corpus PO-EMO, descrito en Haider, Eger, Kim, Klinger y Menninghaus (2020), centrado en emociones esteticas en poesia alemana e inglesa, en formato unificado de emotionanalysis.de. La model card indica un entrenamiento con semilla 13 y no documenta el numero de tokens, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (no procede en un clasificador de este tipo). Si se detallan los umbrales calibrados por clase (anger 0.50, fear 0.10, joy 0.40, sadness 0.35, nostalgia 0.35, suspense 0.15), que constituyen el principal ajuste practico para compensar el desbalance del corpus.

## Capacidades

- Clasificacion multi-etiqueta de emociones: devuelve una probabilidad independiente por emocion (anger, fear, joy, sadness, nostalgia, suspense).
- Prediccion con umbrales calibrados por clase, con regla de respaldo que selecciona la emocion mas probable si ninguna supera su umbral.
- Procesamiento bilingue aleman-ingles en un unico modelo.
- Analisis de lenguaje literario y poetico, incluyendo emociones esteticas como nostalgia y suspense.
- Integracion nativa con `transformers` (`AutoModelForSequenceClassification`, `AutoTokenizer`) y con Text Embeddings Inference.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, function calling, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador.
- No dispone de vision, audio ni modo thinking.

## Casos de uso

- Analisis de corpus poeticos: procesar colecciones de poemas en aleman e ingles y obtener perfiles emocionales por autor, epoca o movimiento literario, aprovechando que el modelo fue entrenado especificamente sobre PO-EMO.
- Anotacion asistida en humanidades digitales: pre-etiquetar textos liricos para que investigadores revisen y corrijan, reduciendo el coste de anotacion manual en estudios de emociones esteticas.
- Sistemas de recomendacion literaria: enriquecer el catalogo con vectores emocionales multi-etiqueta y sugerir poemas por afinidad emocional, no solo por genero o autor.
- Analisis de sentimiento en resenas creativas: detectar mezclas de emociones (por ejemplo, nostalgia y alegria simultaneas) en textos donde un clasificador de polaridad unica seria demasiado grueso.
- Filtrado y moderacion editorial: identificar contenido con alta carga de sadness o fear en plataformas de publicacion literaria para aplicar revision o etiquetado de contenido sensible.
- Investigacion en psicologia y linguistica: estudiar la coocurrencia de emociones en corpus bilingues, dado que la salida multi-label permite analisis estadistico de combinaciones de emociones.
- Componente en pipelines de NLP: integrarlo como etapa de extraccion de caracteristicas emocionales dentro de un pipeline mayor de `transformers` o servirlo con Text Embeddings Inference para clasificacion de bajo coste.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 | 0.404 | Validacion (PO-EMO) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.4 GB en float16 para los pesos; en la practica, menos de 1 GB incluyendo activaciones y tokenizador para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para lotes reducidos.
- Opciones de despliegue: `transformers` con PyTorch, Text Embeddings Inference (TEI), Hugging Face Inference Endpoints. No se distribuyen pesos GGUF, por lo que llama.cpp y Ollama no son opciones directas sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano (184 M de parametros) se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-po-emo-reader | 184 M | 256 tokens | Clasificacion multi-label de emociones (poesia, de/en) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens | Modelo base general (encoder) | MIT | Hugging Face |
| Modelos de emocion genericos (GoEmotions y similares) | No disponible | No disponible | Clasificacion de emociones en texto general | Variable | Hugging Face |

La comparacion directa con alternativas especificas de emociones en poesia no esta disponible en la informacion proporcionada. El modelo se distingue de los clasificadores genericos por su dominio (poesia) y por el conjunto de etiquetas esteticas, pero su macro-F1 de 0.404 sugiere un rendimiento inferior al de clasificadores de sentimiento mas maduros en dominios generales.

## Limitaciones y advertencias

- Rendimiento limitado: macro-F1 de validacion de 0.404, lo que implica una tasa considerable de errores en la practica.
- Dominio estrecho: entrenado sobre PO-EMO (poesia); su comportamiento en prosa, redes sociales o texto tecnico no esta validado.
- Solo dos idiomas: aleman e ingles; no hay soporte para castellano ni otros idiomas.
- Ventana corta: 256 tokens segun el ejemplo de uso, insuficiente para textos largos sin truncamiento.
- Umbrales especificos del corpus: los valores de umbral (por ejemplo, fear 0.10) estan calibrados para PO-EMO y pueden no transferirse bien a otros datos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y negativos en la clasificacion.
- Sesgos: no documentados en la model card; al derivarse de un corpus literario pequeno, es probable que refleje los sesgos de seleccion y anotacion de dicho corpus.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero obliga a citar los papers de los corpus de entrenamiento.
- Uso en produccion: debe tratarse como componente auxiliar o de investigacion, no como un detector de emociones fiable sin validacion en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-po-emo-reader
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper PO-EMO (LREC 2020): https://aclanthology.org/2020.lrec-1.205/
- Datasets en formato unificado: https://www.emotionanalysis.de/datasets/#po-emo@reader
- Portal emotionanalysis.de: https://www.emotionanalysis.de/
