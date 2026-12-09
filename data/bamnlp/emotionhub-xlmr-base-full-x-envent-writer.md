# bamnlp/emotionhub-xlmr-base-full-x-envent-writer

## Resumen

emotionhub-xlmr-base-full-x-envent-writer es un clasificador de emociones multietiqueta en ingles desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se trata de un ajuste fino (fine-tuning) del modelo base FacebookAI/xlm-roberta-base sobre el corpus x-enVENT, un conjunto de descripciones de eventos anotadas con emociones y valoraciones (appraisals) desde la perspectiva del experimentador. El modelo resuelve la tarea de asignar, a un texto corto en ingles, una o varias etiquetas emocionales de un conjunto de once categorias, cada una con su propio umbral de decision calibrado.

La relevancia practica del modelo reside en su caracter multietiqueta y en el uso de umbrales especificos por emocion (por ejemplo, 0,85 para joy y 0,15 para surprise), lo que permite modular la sensibilidad del clasificador segun la clase. El modelo se distribuye en formato safetensors con pesos en float16, tiene 278.052.107 parametros y un tamano de repositorio de 0,6 GB, lo que lo hace ligero y desplegable en hardware modesto.

Se trata de un modelo de investigacion con 27 descargas y sin likes en el momento de la consulta, orientado a tareas de analisis emocional en textos cortos y con licencia CC BY 4.0 que permite uso comercial con atribucion. No es un modelo generativo: es un encoder de clasificacion que devuelve probabilidades por etiqueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multietiqueta |
| Parametros totales | 278.052.107 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-RoBERTa); en el ejemplo de uso se trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un transformer encoder de tipo RoBERTa multilingue con 278 millones de parametros, al que se anade una cabeza de clasificacion sobre la representacion del token especial de inicio de secuencia. La salida es un vector de logits de once dimensiones (una por etiqueta emocional: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, hope, other). La funcion de activacion aplicada es sigmoide, lo que configura un esquema multietiqueta en el que cada emocion se evalua de forma independiente, a diferencia de un softmax de clase unica.

El ajuste fino se realizo sobre el corpus x-enVENT (Troiano, Oberlander, Wegge y Klinger, 2022), un conjunto de descripciones de eventos con anotaciones de emociones y valoraciones especificas del experimentador, en formato unificado de emotionanalysis.de. El autor indica un entrenamiento con semilla 13 y reporta un macro-F1 de validacion de 0,569. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador). La innovacion principal es el uso de umbrales por etiqueta ajustados (anger 0,50; disgust 0,55; fear 0,30; joy 0,85; sadness 0,75; surprise 0,15; shame_guilt 0,70; trust 0,50; none 0,30; hope 0,35; other 0,50), almacenados en el fichero card.json del repositorio.

## Capacidades

- Clasificacion multietiqueta de emociones en textos cortos en ingles, con once etiquetas posibles.
- Asignacion de una probabilidad independiente por emocion mediante sigmoide sobre los logits.
- Aplicacion de umbrales calibrados por clase para decidir la presencia de cada emocion.
- Fallback al argmax cuando ninguna etiqueta supera su umbral, garantizando al menos una prediccion.
- Procesamiento de entradas de hasta 512 tokens (truncado configurable, 256 en el ejemplo oficial).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un encoder de clasificacion, no un modelo generativo.
- Capacidad multilingue limitada al ingles segun la model card, aunque el modelo base XLM-RoBERTa es multilingue.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Moderacion de contenido en foros y redes: clasificar mensajes de usuarios en ingles para detectar emociones como anger o disgust y priorizar revision humana o respuestas automaticas de desescalada.
- Analisis de sentimiento emocional en resenas de producto: etiquetar resenas cortas con joy, trust, sadness o surprise para segmentar la voz del cliente y alimentar dashboards de experiencia de usuario.
- Monitorizacion de atencion al cliente: procesar transcripciones de tickets en ingles y etiquetar emociones para enrutar casos con alta probabilidad de frustration (anger, disgust) a agentes senior.
- Investigacion en psicologia y linguistica computacional: anotar corpus de descripciones de eventos con emociones y valoraciones, replicando el esquema del corpus x-enVENT para estudios de appraisal theory.
- Filtrado de comentarios en comunidades online: detectar shame_guilt, fear o hope en publicaciones de apoyo mutuo y derivar a recursos adecuados.
- Analisis de encuestas abiertas: clasificar respuestas de texto libre en ingles con multiples emociones simultaneas para informes cualitativos a escala.
- Preetiquetado para anotacion humana: usar el modelo como primer paso en pipelines de anotacion, reduciendo el esfuerzo manual antes de la revision por anotadores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validacion) | 0,569 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares. El unico dato de rendimiento reportado por el autor es el macro-F1 de validacion de 0,569 sobre el corpus x-enVENT.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (pesos) mas overhead de activaciones y tokenizador; en la practica, menos de 2 GB para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), Text Embeddings Inference (tag text-embeddings-inference), endpoints compatibles; no se menciona soporte especifico de vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-x-envent-writer | 278 M | 512 | Clasificacion multietiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base encoder multilingue | MIT | Hugging Face |
| Modelos de la familia emotionhub de BamNLP | no disponible | no disponible | Clasificacion de emociones | no disponible | Hugging Face (bamnlp) |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos comparables para establecer una comparativa cuantitativa. La comparacion con xlm-roberta-base es estructural (mismo backbone), no de rendimiento en la tarea.

## Limitaciones y advertencias

- El macro-F1 de validacion de 0,569 es moderado; el rendimiento por clase puede variar notablemente y las emociones minoritarias pueden tener peor F1.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion, especialmente con umbrales bajos como surprise (0,15).
- El modelo solo esta validado para ingles; su uso en otros idiomas, aunque el backbone sea multilingue, no esta garantizado.
- Entrenado sobre un corpus especifico de descripciones de eventos (x-enVENT); puede generalizar mal a otros dominios o registros (redes sociales, lenguaje informal, jerga).
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero se debe citar los papers del corpus de entrenamiento segun indica el autor.
- Los umbrales estan calibrados para el corpus de validacion; en produccion conviene reajustarlos con datos propios.
- Modelo de investigacion con muy pocas descargas y sin validacion externa conocida; no se recomienda como unica senal en sistemas criticos sin supervision humana.
- El truncado a 256 tokens en el ejemplo oficial puede perder informacion en textos largos; el maximo real del backbone es 512.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-x-envent-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Plataforma emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets de emotionanalysis.de (x-enVENT writer): https://www.emotionanalysis.de/datasets/#x-envent@writer
- Paper x-enVENT (LREC 2022): https://aclanthology.org/2022.lrec-1.146/
