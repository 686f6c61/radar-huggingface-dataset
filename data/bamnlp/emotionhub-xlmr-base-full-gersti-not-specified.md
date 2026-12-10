# bamnlp/emotionhub-xlmr-base-full-gersti-not-specified

## Resumen

GerSti (not-specified) es un clasificador de emociones multietiqueta para aleman, desarrollado por BamNLP (Universidad de Bamberg) dentro del ecosistema emotionanalysis.de. Se trata de un fine-tuning de FacebookAI/xlm-roberta-base sobre el corpus GerSti, orientado a la deteccion de estimulos emocionales en titulares de noticias alemanas. El modelo resuelve la tarea de asignar una o varias etiquetas de emocion a un texto corto, devolviendo una probabilidad independiente por etiqueta mediante una sigmoide sobre los logits.

El modelo forma parte de una familia de clasificadores "EmotionHub" publicados por el mismo grupo, en este caso con la variante "full" (todas las etiquetas del corpus) y el subconjunto "not-specified". Cuenta con 278 millones de parametros en formato safetensors (float16), un repositorio de 0,6 GB y una ventana de entrada de 256 tokens segun el ejemplo de uso de la model card. Su relevancia es acotada: es un modelo de investigacion con muy pocas descargas (16) y sin likes, pensado para reproducibilidad academica mas que para despliegue comercial a gran escala.

La licencia CC BY 4.0 permite uso comercial con atribucion, pero el rendimiento reportado es modesto (macro-F1 de validacion de 0,377), lo que lo situa como una herramienta de analisis exploratorio o como componente de un pipeline mayor, no como un clasificador de produccion de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multietiqueta |
| Parametros totales | 278.051.338 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (segun el ejemplo de la model card; maximo del encoder XLM-R base: 512) |
| Tipos de cuantizacion | float16 en los pesos publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | aleman (de) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de XLM-RoBERTa base, un transformer encoder de 12 capas y 278 millones de parametros, adaptado a clasificacion de secuencias multietiqueta. La cabeza de clasificacion produce un logit por cada una de las 10 etiquetas (anger, disgust, fear, joy, sadness, surprise, shame_guilt, none, hope, other) y la inferencia aplica una sigmoide para obtener probabilidades independientes, con umbrales ajustados por etiqueta (anger 0,60; disgust 0,50; fear 0,60; joy 0,35; sadness 0,45; surprise 0,40; shame_guilt 0,50; none 0,25; hope 0,50; other 0,10). Si ninguna etiqueta supera su umbral, se devuelve la mas probable.

El entrenamiento se realizo sobre el corpus GerSti (Doan Dang, Oberlander y Klinger, 2021, "Emotion Stimulus Detection in German News Headlines", KONVENS), en formato unificado de emotionanalysis.de, con semilla 13. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo RLHF/DPO (no aplicable en un encoder de clasificacion). Los pesos se publican en float16.

## Capacidades

- Clasificacion de emociones multietiqueta en textos alemanes: devuelve una probabilidad por etiqueta y permite predicciones multiples simultaneas.
- Etiquetas cubiertas: anger, disgust, fear, joy, sadness, surprise, shame_guilt, none, hope, other.
- Umbrales ajustados por etiqueta, configurables a traves de `card.json`.
- Deteccion de estimulos emocionales en titulares de noticias (dominio de entrenamiento).
- Entrada de hasta 256 tokens (truncamiento en el ejemplo de uso).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidades multilingues limitadas al aleman segun la model card, aunque el backbone XLM-R tenga preentrenamiento multilingue.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Analisis de sentimiento emocional en prensa alemana: clasificar titulares de noticias en las 10 etiquetas para estudios de medios o monitorizacion de tendencias editoriales, aprovechando que el corpus de entrenamiento son precisamente titulares.
- Investigacion en linguistica computacional: reproducir experimentos de deteccion de estimulos emocionales (tarea GerSti) y comparar con otros modelos de la familia EmotionHub.
- Moderacion de contenido asistida: como primera capa para marcar textos con alta probabilidad de anger, disgust o fear y derivarlos a revision humana.
- Enriquecimiento de datasets: etiquetar automaticamente corpus alemanes con emociones para posterior entrenamiento o analisis estadistico.
- Analisis de opinion de producto o redes sociales en aleman: detectar emociones dominantes en resenas o comentarios cortos, con la cautela del macro-F1 bajo.
- Componente en pipelines de NLP: integrar como paso de clasificacion dentro de un sistema mayor (por ejemplo, resumen de feedback de clientes) mediante transformers o text-embeddings-inference.
- Filtrado previo en sistemas de alerta: identificar textos con carga emocional negativa (sadness, shame_guilt) para priorizar atencion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validacion) | 0,377 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento reportado es el macro-F1 de validacion de 0,377, que debe interpretarse con cautela dado el desbalance de clases y la naturaleza multietiqueta del problema.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (278 M de parametros), alrededor de 1,1 GB en float32.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso CPU es viable para lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen (por debajo de 2 GB de VRAM).
- Opciones de despliegue: transformers (libreria nativa), text-embeddings-inference (tag endpoints_compatible), y en general cualquier runtime compatible con safetensors y arquitectura XLM-RoBERTa.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por lote en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-gersti-not-specified | 278 M | 256 tokens | Clasificacion de emociones (de) | CC BY 4.0 | Hugging Face |
| Otros modelos de la familia EmotionHub (BamNLP) | no disponible | no disponible | Clasificacion de emociones | no disponible | Hugging Face (mismo autor) |
| XLM-RoBERTa base (modelo base) | 278 M | 512 tokens | Masked LM / encoder generico | MIT (modelo base) | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas especificas en la informacion proporcionada. La comparacion mas directa es con el resto de variantes EmotionHub del mismo autor, cuyos detalles no se incluyen en esta ficha.

## Limitaciones y advertencias

- Rendimiento modesto: macro-F1 de validacion de 0,377, lo que indica precision limitada y riesgo de falsos positivos y negativos en produccion.
- Dominio restringido: entrenado sobre titulares de noticias alemanas; puede degradarse en otros generos (conversacion, textos largos, redes sociales).
- Solo aleman: aunque el backbone XLM-R es multilingue, la model card declara unicamente aleman; el uso en otros idiomas no esta validado.
- Sesgos: no se documentan analisis de sesgo; al derivar de noticias, puede heredar sesgos editoriales del corpus.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la clasificacion puede ser erronea o inestable con entradas fuera de dominio.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; ademas debe citarse el paper del corpus GerSti (Doan Dang, Oberlander y Klinger, 2021).
- Ventana limitada: truncamiento a 256 tokens en el ejemplo de uso; textos mas largos pierden informacion.
- Madurez: 16 descargas y 0 likes; sin validacion comunitaria amplia ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-gersti-not-specified
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus GerSti: https://aclanthology.org/2021.konvens-1.7/
- Datasets emotionanalysis.de (GerSti not-specified): https://www.emotionanalysis.de/datasets/#gersti@not-specified
- Portal emotionanalysis.de: https://www.emotionanalysis.de/
