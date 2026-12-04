# bamnlp/emotionhub-deberta-v3-base-full-goodnewseveryone-reader

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-full-goodnewseveryone-reader` es un clasificador de emociones multietiqueta en ingles, desarrollado por el grupo BamNLP de la Universidad de Bamberg en el marco del proyecto emotionanalysis.de. Se construye sobre el encoder `microsoft/deberta-v3-base` mediante ajuste fino supervisado, y devuelve una probabilidad independiente por cada una de las doce emociones del corpus, aplicando umbrales calibrados por etiqueta para decidir que emociones se activan en un texto dado.

El modelo resuelve un problema concreto: la deteccion de emociones en titulares de noticias, un dominio donde la anotacion es subjetiva y las emociones coexisten (una misma frase puede expresar orgullo y anticipacion positiva a la vez). Frente a un clasificador de etiqueta unica, el enfoque multietiqueta con umbrales por clase permite capturar esa ambiguedad de forma explicita. El corpus de entrenamiento es GoodNewsEveryone (Bostan, Kim y Klinger, LREC 2020), un conjunto de titulares de noticias anotados con emociones, roles semanticos y percepcion del lector.

Es relevante ahora por su caracter de pieza dentro de un ecosistema mayor: el prefijo `emotionhub` y la variante `full` sugieren que forma parte de una familia de modelos entrenados sobre distintos corpus de emociones con un esquema de etiquetas comun. Con 184 millones de parametros y pesos en float16, es desplegable en hardware modesto, lo que lo hace util para experimentacion en analisis de sentimiento y emociones a escala de corpus periodisticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2/v3) |
| Parametros totales | 184.431.372 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite de DeBERTa-v3-base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16; admite cuantizacion estandar via transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto multietiqueta (12 emociones) |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, love including like, positive anticipation including optimism, pride |
| Umbrales por etiqueta | anger 0.20, disgust 0.75, fear 0.50, joy 0.10, sadness 0.75, surprise 0.25, shame_guilt 0.50, trust 0.50, none 0.15, love 0.50, positive anticipation 0.30, pride 0.50 |
| Tamano del repositorio | 0.4 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `microsoft/deberta-v3-base`, un encoder transformer con atencion desenredada (disentangled attention) que separa las representaciones de contenido y de posicion relativa. La cabeza de clasificacion se entrena en regimen multietiqueta: la salida son logits independientes por emocion y la probabilidad se obtiene con una sigmoide, no con softmax. Esto implica que las etiquetas no compiten entre si y que la suma de probabilidades no tiene por que ser 1.

Los datos de entrenamiento proceden del corpus GoodNewsEveryone (Bostan, Kim y Klinger, 2020), compuesto por titulares de noticias en ingles anotados con emociones por lectores. El autor indica un entrenamiento con semilla 13 y reporta un macro-F1 de validacion de 0.250, una cifra baja que refleja tanto la dificultad intrinseca de la tarea (emociones subjetivas, desbalance de clases, doce etiquetas) como la dispersion de la anotacion en el corpus original. No se documentan en la model card detalles sobre numero de tokens de entrenamiento, composicion exacta del dataset, ni si hubo fases de RLHF o DPO; al tratarse de un encoder de clasificacion, estas tecnicas de alineamiento no son de aplicacion habitual. La innovacion tecnica destacable es el uso de umbrales por etiqueta calibrados y almacenados en `card.json`, que permiten ajustar el punto de operacion de cada emocion de forma independiente segun su prevalencia y su dificultad de deteccion.

## Capacidades

- Clasificacion de emociones multietiqueta en texto en ingles, con una probabilidad por cada una de las doce etiquetas.
- Deteccion simultanea de emociones coexistentes (por ejemplo, orgullo y anticipacion positiva) gracias al esquema sigmoide independiente.
- Clasificacion de "none" para textos sin carga emocional clara, con umbral propio de 0.15.
- Fallback al argmax cuando ninguna etiqueta supera su umbral, garantizando al menos una prediccion por texto.
- Etiquetas compuestas con alcance ampliado: "love including like" y "positive anticipation including optimism" agrupan matices afines.
- Ajuste del punto de operacion por etiqueta mediante los umbrales de `card.json`, sin reentrenar.
- Procesamiento por lotes con `padding` y `truncation` a una longitud maxima configurable (256 en el ejemplo del autor).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido: es exclusivamente un clasificador.

## Casos de uso

- Monitorizacion de medios de comunicacion: clasificar titulares de noticias en tiempo real para medir la carga emocional de la cobertura de un tema (por ejemplo, crisis politica o sanitaria), aprovechando que el modelo fue entrenado precisamente sobre el corpus de titulares GoodNewsEveryone.
- Analisis de sentimiento a nivel de articulo o seccion: aplicar el clasificador sobre titulares y sumarios de un feed RSS para construir series temporales de emociones dominantes por medio y por seccion.
- Investigacion en psicologia de medios: cuantificar la presencia de miedo, ira o tristeza en corpus periodisticos anotados, con la ventaja de que las etiquetas coinciden con un esquema academico documentado y citable.
- Filtrado de contenido para moderacion asistida: usar la probabilidad de ira o disgusto como senal de priorizacion en colas de revision humana de comentarios o titulares, con umbrales ajustados al coste de falsos positivos.
- Enriquecimiento de datasets para entrenamiento de modelos generativos: etiquetar grandes volumenes de titulares con emociones para construir corpus auxiliares de estilo o tono, dado el bajo coste de inferencia de un encoder de 184 M de parametros.
- Sistemas de recomendacion editorial: puntuar la tonalidad emocional de titulares candidatos para diversificar la linea editorial o evitar saturar al lector con contenido de valencia negativa.
- Deteccion de "anticipacion positiva" y "orgullo" en comunicacion corporativa o notas de prensa, para evaluar el tono promocional de un texto de forma automatizada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion | 0.250 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la informacion disponible. El unico dato de rendimiento reportado por el autor es el macro-F1 de validacion de 0.250, obtenido con el entrenamiento de semilla 13 sobre el corpus GoodNewsEveryone.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.4 GB con pesos en float16; en torno a 0.8-1 GB si se carga en float32. El modelo completo en float16 ocupa unos 369 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. Funciona sin problema en RTX 3060, RTX 4060, RTX 4090, A100 y H100; en estas ultimas el cuello de botella sera el ancho de banda de memoria, no la capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada moderna e incluso en iGPU con memoria compartida suficiente.
- Tambien ejecutable en CPU para lotes pequenos; el throughput dependera del numero de nucleos.
- Opciones de despliegue: `transformers` (referencia del autor), `text-embeddings-inference` (el tag `endpoints_compatible` lo indica), `vLLM` no aplica de forma nativa a clasificadores encoder, `llama.cpp`/`Ollama` no soportan esta arquitectura de clasificacion, `TGI` (Text Generation Inference) tampoco es la via adecuada. Para servir clasificacion a escala, usar `transformers` con `pipeline` o un servicio tipo FastAPI con batching dinamico.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano, se espera un throughput alto en GPU (cientos a miles de textos por segundo con batching), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-goodnewseveryone-reader | 184 M | 512 | Clasificacion de emociones multietiqueta (12 etiquetas) | CC BY 4.0 | Hugging Face |
| bamnlp/emotionhub-deberta-v3-base (variantes del hub) | ~184 M | 512 | Clasificacion de emociones segun corpus | no disponible | Hugging Face (familia emotionhub) |
| microsoft/deberta-v3-base | 184 M | 512 | Modelo base sin ajuste | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Clasificacion de emociones de etiqueta unica (7 clases) | MIT | Hugging Face |

La comparacion con `j-hartmann/emotion-english-distilroberta-base` es la mas directa en cuanto a tarea: aquel ofrece siete emociones con softmax (etiqueta unica) y este ofrece doce con sigmoide (multietiqueta), lo que cambia el tipo de analisis posible. No se dispone de resultados de benchmarks comparativos entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Macro-F1 de validacion de 0.250: el rendimiento absoluto es bajo y el modelo no es fiable como clasificador autonomo sin revision humana, especialmente en etiquetas poco frecuentes.
- Entrenado exclusivamente sobre titulares de noticias en ingles: el dominio y el registro estan muy acotados; el rendimiento en textos largos, conversacionales o de otros generos puede degradarse de forma notable.
- Solo ingles: no hay soporte multilingue, y aplicar el tokenizer a texto en castellano producira predicciones sin garantia.
- La anotacion de emociones es subjetiva y el corpus original presenta baja concordancia entre anotadores, lo que limita el techo alcanzable.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos sistematicos por el desbalance de clases y los umbrales fijados.
- Los umbrales estan calibrados para el conjunto de validacion del autor; en produccion conviene recalibrarlos sobre datos propios.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero obliga a citar tanto el modelo como los papers del corpus de entrenamiento (GoodNewsEveryone, Bostan, Kim y Klinger, 2020).
- El tag del repositorio indica `deberta-v2` mientras la model card declara `deberta-v3-base`; conviene verificar la compatibilidad de la configuracion al cargar con `transformers` en versiones concretas.
- El modelo devuelve siempre al menos una etiqueta (fallback al argmax), lo que puede enmascarar casos de texto neutro si se interpreta la salida sin mirar las probabilidades.
- Sin datos publicados de latencia, throughput ni evaluacion en dominios distintos al corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-goodnewseveryone-reader
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Paper del corpus GoodNewsEveryone (Bostan, Kim y Klinger, LREC 2020): no disponible como enlace directo en la informacion proporcionada
- Repositorio del grupo BamNLP: no disponible en la informacion proporcionada
