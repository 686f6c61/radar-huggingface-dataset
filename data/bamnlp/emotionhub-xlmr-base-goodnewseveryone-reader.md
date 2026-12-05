# bamnlp/emotionhub-xlmr-base-goodnewseveryone-reader

## Resumen

GoodNewsEveryone (reader) es un clasificador de emociones multietiqueta desarrollado por el grupo BamNLP de la Universidad de Bamberg, publicado dentro del ecosistema EmotionHub en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base FacebookAI/xlm-roberta-base sobre el corpus GoodNewsEveryone (Bostan, Kim y Klinger, 2020), un conjunto de titulares de noticias anotados con emociones, roles semanticos y percepcion del lector. El modelo predice, para un texto de entrada, una probabilidad independiente por cada una de nueve categorias emocionales: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.

El problema que resuelve es la deteccion de emociones en textos cortos en ingles, una tarea de clasificacion multietiqueta en la que un mismo fragmento puede activar varias emociones simultaneamente. A diferencia de los clasificadores de etiqueta unica, aplica una sigmoide sobre los logits y compara cada probabilidad con un umbral ajustado por clase (por ejemplo, 0.10 para surprise o 0.70 para disgust), de modo que la salida es un subconjunto de emociones y no una sola etiqueta.

Es relevante por su caracter abierto: pesos en safetensors con licencia CC BY 4.0, integracion directa con transformers y text-embeddings-inference, y un fichero card.json que expone etiquetas y umbrales para reproducir exactamente el comportamiento del autor. No obstante, su rendimiento es modesto (macro-F1 de validacion de 0.279) y su adopcion actual es muy baja, por lo que debe considerarse un componente de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) para clasificacion de secuencias |
| Parametros totales | 278.050.569 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 514 tokens (max_position_embeddings de XLM-RoBERTa base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 1.1 GB) |

## Arquitectura y entrenamiento

El modelo es un XLM-RoBERTa base (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion, vocabulario SentencePiece de 250.002 tokens) con una cabeza de clasificacion lineal de 9 salidas, una por emocion. La funcion de perdida implicita es de tipo sigmoide independiente por etiqueta (multietiqueta), no softmax, lo que permite activar varias emociones a la vez. Los pesos se distribuyen en float16.

El ajuste fino se realizo sobre el corpus GoodNewsEveryone en su variante "reader" (percepcion del lector), con semilla 13, y el autor reporta un macro-F1 de validacion de 0.279. No se detalla en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO; al tratarse de un clasificador discriminativo, estas tecnicas no serian de aplicacion habitual. La innovacion practica destacable es el uso de umbrales por clase ajustados y almacenados en card.json, que sustituyen el corte fijo de 0.5 y permiten calibrar la sensibilidad de cada emocion de forma independiente.

## Capacidades

- Clasificacion de emociones multietiqueta en texto en ingles con nueve categorias: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.
- Salida de probabilidades por emocion mediante sigmoide sobre los logits, con umbrales especificos por clase (anger 0.15, disgust 0.70, fear 0.60, joy 0.20, sadness 0.50, surprise 0.10, shame_guilt 0.25, trust 0.50, none 0.20).
- Fallback al argmax cuando ninguna etiqueta supera su umbral, garantizando al menos una prediccion.
- Procesamiento por lotes con padding y truncamiento a una longitud configurable (el ejemplo oficial usa 256 tokens).
- Integracion nativa con la pipeline text-classification de transformers y compatibilidad con text-embeddings-inference y endpoints.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking; es un clasificador puro, no un modelo generativo.

## Casos de uso

- Analisis de sentimiento emocional en titulares de prensa: el modelo esta entrenado precisamente sobre titulares de noticias, por lo que puede etiquetar grandes volumenes de cabeceras con emociones como fear o anger para estudios de framing mediatico.
- Monitorizacion de reputacion de marca en redes sociales: clasificar menciones cortas en ingles y agregar la distribucion de emociones por periodo para detectar picos de disgust o trust tras un lanzamiento.
- Moderacion de comunidades: priorizar mensajes con alta probabilidad de anger o shame_guilt para revision humana, usando los umbrales ajustados como control de sensibilidad.
- Investigacion en psicologia y ciencias sociales: anotacion asistida de corpus con validacion humana posterior, aprovechando la salida multietiqueta para capturar emociones mixtas.
- Enriquecimiento de datasets para entrenamiento de modelos generativos: generar etiquetas emocionales auxiliares que sirvan como metadatos o para filtrado condicional de datos.
- Clasificacion por lotes en pipelines de NLP: al ser un encoder pequeno (278 M parametros), puede desplegarse en CPU o GPU modesta para procesar miles de documentos en minutos mediante text-embeddings-inference o transformers con DataLoader.
- Analisis de encuestas abiertas: procesar respuestas cortas en ingles y agregar emociones dominantes por segmento de usuarios.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Macro-F1 (validacion) | 0.279 | Reportado por el autor en la model card, semilla 13 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con otros clasificadores de emociones. El unico dato de rendimiento es el macro-F1 de validacion de 0.279, que indica un rendimiento bajo y sugiere dificultad para predecir correctamente las clases minoritarias del corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.6 GB en float16 (278 M parametros) y alrededor de 1.1 GB en float32; el repo ocupa 1.1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, T4, A10, A100 o H100 son mas que suficientes.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 2060, RTX 3050 en adelante) e incluso puede ejecutarse en CPU para volumenes moderados.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference, endpoints compatibles de Hugging Face, y exportacion a ONNX o cuantizacion dinamica para CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU (miles de textos por segundo en lote) y decenas o cientos por segundo en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-goodnewseveryone-reader | 278 M | 514 tokens | en | CC BY 4.0 | Macro-F1 0.279 (validacion) |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 514 tokens | en | MIT (según su model card) | No disponible en esta ficha |
| SamLowe/roberta-base-go_emotions | ~125 M | 514 tokens | en | MIT (según su model card) | No disponible en esta ficha |
| bhadresh-savani/bert-base-uncased-emotion | ~110 M | 512 tokens | en | Apache 2.0 (según su model card) | No disponible en esta ficha |

Los tres alternativos son clasificadores de emociones en ingles de tamano similar o inferior, pero las cifras de rendimiento y licencias exactas no se han verificado en la informacion disponible; se indican como referencia de categoria, no como comparacion medida.

## Limitaciones y advertencias

- Rendimiento bajo: el macro-F1 de validacion de 0.279 es bajo para una tarea de clasificacion y sugiere que el modelo falla con frecuencia en clases minoritarias; no es adecuado para decisiones automatizadas sin revision humana.
- Solo ingles: el modelo declara unicamente el idioma en, pese a estar basado en XLM-RoBERTa, que es multilingue; no hay evidencia de buen rendimiento en castellano u otros idiomas.
- Dominio restringido: entrenado sobre titulares de noticias, por lo que puede degradarse en textos largos, conversacionales o de otros generos.
- Riesgo de alucinacion de etiquetas: al ser multietiqueta con umbrales bajos (surprise 0.10, anger 0.15), puede activar emociones espurias en textos neutrales; conviene calibrar los umbrales con datos propios.
- Sesgos: no se documentan analisis de sesgo por genero, raza o ideologia; el corpus de titulares de noticias puede reflejar sesgos editoriales de las fuentes originales.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero obliga a citar los papers de los corpus de entrenamiento (GoodNewsEveryone, Bostan, Kim y Klinger, 2020).
- Adopcion muy baja (2 descargas, 0 likes en el momento de la consulta): no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Longitud de contexto limitada a 514 tokens; textos mas largos se truncan, con perdida de informacion emocional en documentos extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-goodnewseveryone-reader
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- EmotionHub / emotionanalysis.de: https://www.emotionanalysis.de/
- Paper del corpus GoodNewsEveryone: Bostan, Kim y Klinger (2020), "GoodNewsEveryone: A Corpus of News Headlines Annotated with Emotions, Semantic Roles, and Reader Perception", LREC.
