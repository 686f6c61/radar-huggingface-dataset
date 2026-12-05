# bamnlp/emotionhub-xlmr-base-domain-literature

## Resumen

EmotionHub XLM-R base domain literature es un clasificador multietiqueta de emociones especializado en el dominio literario, desarrollado por el grupo BamNLP de la Universidad de Bamberg (Alemania) dentro del proyecto emotionanalysis.de. El modelo parte de FacebookAI/xlm-roberta-base, un transformer encoder de tipo XLM-R con 278 millones de parametros, y se ha afinado para predecir ocho categorias de emocion (anger, disgust, fear, joy, sadness, surprise, trust y none) sobre textos en ingles.

El problema que resuelve es la deteccion de emociones en narraciones literarias, donde la atribucion emocional es mas ambigua que en redes sociales o resenas: un mismo pasaje puede expresar varias emociones simultaneas y el modelo debe devolver una probabilidad independiente por etiqueta, no una unica clase. Para ello aplica una funcion sigmoide sobre los logits y umbrales por etiqueta ajustados (por ejemplo, sadness 0.15 frente a fear 0.75), lo que permite un comportamiento multietiqueta controlable.

Es relevante ahora porque los modelos de emociones genericos suelen entrenarse con corpus de redes sociales y rinden peor en texto narrativo o academico. Esta variante "domain literature" se entrena sobre REMAN, un corpus anotado con roles semanticos de emociones en literatura (Kim y Klinger, COLING 2018), y forma parte de una familia de modelos EmotionHub por dominio. Su licencia CC BY 4.0 y su tamano moderado lo hacen apto para despliegue en CPU o GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) para clasificacion de secuencias |
| Parametros totales | 278.049.800 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-RoBERTa); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | pesos en float16; cuantizacion adicional no documentada (compatible con transformers, text-embeddings-inference) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un XLM-RoBERTa base con una cabeza de clasificacion multietiqueta: la representacion del token de inicio se proyecta a ocho logits, uno por emocion, y se aplica sigmoide para obtener probabilidades independientes. No hay capa softmax ni restriccion de etiqueta unica; el umbral por etiqueta se aplica en post-proceso. Los pesos se publican en float16.

El afinamiento se realizo sobre el corpus REMAN (Kim y Klinger, 2018), que anota roles semanticos de emociones en textos literarios, en la variante de expererimentador ("experiencer"). La model card indica entrenamiento con semilla 13 y un macro-F1 de validacion de 0,484. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de una tarea de clasificacion supervisada, lo esperable es entrenamiento con perdida de entropia cruzada binaria sobre las etiquetas, pero este detalle no se confirma.

## Capacidades

- Clasificacion multietiqueta de emociones en ingles con ocho categorias: anger, disgust, fear, joy, sadness, surprise, trust y none.
- Devuelve una probabilidad por emocion y aplica umbrales ajustados por etiqueta (anger 0.35, disgust 0.60, fear 0.75, joy 0.60, sadness 0.15, surprise 0.25, trust 0.15, none 0.60).
- Si ninguna etiqueta supera su umbral, el codigo de ejemplo devuelve al menos la emocion mas probable.
- Procesamiento por lotes con padding y truncamiento (max_length 256 en el ejemplo).
- Especializado en texto literario y narrativo, con atribucion de emociones a nivel de pasaje.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo exclusivamente de clasificacion.
- Capacidad multilingue limitada al ingles en esta variante, aunque el modelo base XLM-R sea multilingue.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Analisis de sentimiento emocional en corpus literarios: el modelo clasifica pasajes de novelas o relatos en las ocho emociones y permite estudiar la evolucion emocional de personajes a lo largo de un texto, aprovechando su entrenamiento especifico en REMAN.
- Investigacion en humanidades digitales: anotacion automatica de emociones en colecciones de literatura para estudios de historia cultural y estilometria, con umbrales ajustables segun la sensibilidad deseada por etiqueta.
- Moderacion de contenido narrativo: deteccion de pasajes con alta probabilidad de fear, disgust o anger en plataformas de ficcion o foros de escritura creativa, como senal previa a revision humana.
- Etiquetado de datos para entrenamiento: generacion de etiquetas debiles multietiqueta sobre grandes volumenes de texto literario que luego se revisan y corrigen manualmente para construir datasets superiores.
- Analisis de resenas y critica literaria: clasificacion de resenas de libros o articulos criticos para extraer la carga emocional dominante y agregarla por obra o autor.
- Enriquecimiento de sistemas de recomendacion editorial: incorporar el perfil emocional de una obra (por ejemplo, predominio de sadness y trust) como caracteristica en un motor de recomendacion de lecturas.
- Investigacion en psicologia y linguistica: analisis de la expresion emocional en textos narrativos con un modelo ligero (278 M de parametros) que puede ejecutarse en CPU o GPU consumer sin infraestructura dedicada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion | 0,484 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con otros clasificadores de emociones. El unico dato de rendimiento proporcionado es el macro-F1 de validacion de 0,484 sobre el conjunto de validacion del corpus REMAN.

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, aproximadamente 0,6 GB de pesos mas memoria de activaciones; en la practica, menos de 2 GB para lotes pequenos con max_length 256.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir muchos lotes concurrentes; para uso individual, cualquier GPU con 4 GB o mas es suficiente.
- Opciones de despliegue: transformers (referencia de la model card), text-embeddings-inference (tag endpoints_compatible), y en general cualquier runtime compatible con safetensors y arquitectura XLM-RoBERTa.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos por lote pequeno en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-domain-literature | 278 M | 512 tokens | Clasificacion multietiqueta de emociones (dominio literatura) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingue (sin cabeza de emociones) | MIT | Hugging Face |
| Clasificadores de emociones genericos basados en RoBERTa o BERT | variable (110-340 M) | 512 tokens | Clasificacion de emociones en redes sociales o resenas | variable | Hugging Face |

No se dispone en la informacion proporcionada de resultados comparativos de rendimiento frente a alternativas; la comparativa se limita a parametros, contexto, tarea y licencia. El modelo base XLM-RoBERTa es la referencia directa, y los clasificadores genericos de emociones son la categoria funcional comparable, pero sin datos de benchmark no es posible establecer una jerarquia de calidad.

## Limitaciones y advertencias

- Macro-F1 de validacion de 0,484: el rendimiento es moderado y puede ser insuficiente para produccion sin validacion adicional en el dominio objetivo.
- Entrenado exclusivamente en ingles; no se garantiza un comportamiento correcto en otros idiomas aunque el modelo base sea multilingue.
- Entrenado en el dominio literario (REMAN); puede degradarse en redes sociales, resenas, conversaciones o texto tecnico.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion, especialmente con umbrales bajos como sadness 0.15 o trust 0.15.
- La etiqueta "none" con umbral 0.60 implica que el modelo puede no detectar emociones sutiles o implicitamente expresadas.
- Sesgos conocidos: no documentados en la informacion disponible; el corpus REMAN y el modelo base pueden introducir sesgos de genero, cultura o epoca literaria.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar los papers del corpus de entrenamiento (Kim y Klinger, 2018) segun indica la model card.
- No es un modelo generativo: no debe usarse para tareas de generacion, razonamiento o agentes.
- El truncamiento a 256 tokens en el ejemplo implica que pasajes mas largos se recortan; para textos extensos hay que segmentar en fragmentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-domain-literature
- Proyecto EmotionHub / emotionanalysis.de: https://www.emotionanalysis.de/
- Paper del corpus REMAN (Kim y Klinger, COLING 2018): https://aclanthology.org/C18-1114/
- Datos REMAN en formato unificado: https://www.emotionanalysis.de/datasets/#reman@experiencer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
