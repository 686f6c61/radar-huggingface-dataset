# bamnlp/emotionhub-deberta-v3-base-full-goodnewseveryone-experiencer

## Resumen

EmotionHub DeBERTa-v3-base (experiencer) es un clasificador de emociones multietiqueta en ingles desarrollado por BamNLP, el grupo de investigacion en procesamiento del lenguaje natural de la Universidad de Bamberg. Se construye mediante fine-tuning del modelo `microsoft/deberta-v3-base` sobre el corpus GoodNewsEveryone (Bostan, Kim y Klinger, 2020), un conjunto de titulares de noticias anotados con emociones, roles semanticos y percepcion del lector. El modelo resuelve la tarea de asignar una o varias emociones a un texto corto, devolviendo una probabilidad independiente por etiqueta en lugar de una unica clase.

La particularidad de esta variante es que cubre la totalidad de las etiquetas del corpus: las emociones compartidas del ecosistema emotionanalysis.de (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none) mas las etiquetas propias del corpus sin equivalente en el conjunto compartido (love including like, positive anticipation including optimism, pride). Cada etiqueta tiene un umbral calibrado individualmente, lo que permite ajustar la sensibilidad del modelo por emocion.

Con 184 millones de parametros y un repositorio de apenas 0,4 GB, es un modelo compacto pensado para inferencia economica en tareas de analisis emocional. Su relevancia practica esta en la clasificacion multietiqueta con umbrales ajustables, util para monitorizacion de contenido, investigacion en psicologia computacional y analisis de opinion a escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabeza de clasificacion multietiqueta |
| Parametros totales | 184.431.372 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de DeBERTa-v3-base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | pesos publicados en float16; cuantizacion adicional no documentada |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, love including like, positive anticipation including optimism, pride |
| Umbrales por etiqueta | anger 0.30, disgust 0.45, fear 0.60, joy 0.25, sadness 0.50, surprise 0.30, shame_guilt 0.20, trust 0.70, none 0.50, love 0.15, positive anticipation 0.45, pride 0.40 |
| Funcion de activacion de salida | sigmoide sobre los logits (multietiqueta independiente) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un encoder transformer con atencion desenredada (disentangled attention) que separa la representacion de contenido y de posicion, y con embeddings relativos. Sobre esa base se anade una cabeza de clasificacion de 12 salidas y se entrena con funcion de perdida de entropia cruzada binaria, de modo que cada emocion se predice de forma independiente mediante una sigmoide sobre su logit. No es, por tanto, un clasificador softmax de clase unica.

El entrenamiento se realizo sobre la particion de "experiencer" del corpus GoodNewsEveryone, que anota la emocion experimentada por el lector ante titulares de noticias, con semilla 13. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (poco probables en un modelo encoder de clasificacion). Los pesos se publican en float16. La innovacion practica principal es el uso de umbrales por etiqueta ajustados (tuned thresholds), almacenados en `card.json`, que permiten operar el modelo como multietiqueta con sensibilidad calibrada por emocion en lugar de un umbral global.

## Capacidades

- Clasificacion de emociones multietiqueta: devuelve una probabilidad independiente por cada una de las 12 etiquetas.
- Prediccion con umbrales calibrados por emocion, configurables a traves de `card.json`.
- Fallback a la emocion mas probable cuando ninguna supera su umbral.
- Analisis de textos cortos en ingles, especialmente titulares y frases de una o dos oraciones.
- Distincion de emociones finas mas alla del conjunto basico: culpa/verguenza, orgullo, amor/agrado y anticipacion positiva/optimismo.
- Etiqueta `none` para textos sin carga emocional detectable.
- Compatible con `text-embeddings-inference` y `endpoints_compatible` segun los tags del repositorio.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un encoder de clasificacion puro.

## Casos de uso

- Monitorizacion de medios y titulares: clasificar en lote titulares de noticias para medir la carga emocional de la cobertura (miedo, ira, tristeza) y detectar sesgos editoriales por fuente o periodo.
- Analisis de opinion a nivel de frase: etiquetar resenas o comentarios cortos con emociones concretas (orgullo, culpa, anticipacion positiva) que un analisis de sentimiento positivo/negativo no captura.
- Investigacion en psicologia computacional: estudiar la respuesta emocional de lectores ante estimulos textuales, aprovechando que el corpus de entrenamiento modela la emocion del "experiencer".
- Moderacion de contenido asistida: priorizar revision humana de mensajes con alta probabilidad de ira o disgusto, usando los umbrales bajos de esas etiquetas para maximizar recall.
- Enriquecimiento de datasets: generar etiquetas emocionales multietiqueta para corpus no anotados antes de un analisis posterior, dado el bajo coste de inferencia del modelo.
- Clasificacion en pipelines de streaming: al ser un modelo de 184 M de parametros, cabe en CPU o GPU modesta y permite procesar volumenes altos con latencia baja en servicios de analisis en tiempo real.
- Deteccion de emociones positivas matizadas: identificar amor/agrado u optimismo en textos donde un clasificador binario de sentimiento los confundiria con simple positividad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0.372 |
| Corpus de evaluacion | GoodNewsEveryone (experiencer) |
| Semilla de entrenamiento | 13 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos alternativos. El unico dato de rendimiento reportado es el macro-F1 de validacion de 0.372, que debe interpretarse en el contexto de una tarea multietiqueta con 12 clases y umbrales ajustados, donde el macro-F1 tiende a ser bajo por el desbalance entre etiquetas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float16; en torno a 0,8-1 GB en float32. El modelo completo ocupa 0,4 GB en el repositorio.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); tambien tarjetas de datacenter como A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe holgadamente en GPU consumer e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, `text-embeddings-inference` (segun tags), y servidores de inferencia compatibles con endpoints de Hugging Face. No se documenta soporte explicito de vLLM, llama.cpp u Ollama, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y aceptable en CPU con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-goodnewseveryone-experiencer | 184 M | 512 | Clasificacion emocional multietiqueta (12 etiquetas) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 | Modelo base, sin cabeza de clasificacion | MIT | Hugging Face |
| Modelos de analisis de sentimiento basados en BERT/RoBERTa | ~110-125 M | 512 | Clasificacion de sentimiento (positivo/negativo/neutro) | variable | Hugging Face |

No se dispone en la informacion proporcionada de resultados de benchmarks que permitan comparar el rendimiento numerico frente a alternativas de la misma categoria. La comparacion se limita a parametros, contexto, tarea y licencia.

## Limitaciones y advertencias

- Solo ingles: el modelo no esta entrenado ni evaluado en otros idiomas, incluido el castellano.
- Macro-F1 de validacion bajo (0.372): el rendimiento por etiqueta puede ser muy desigual y algunas emociones minoritarias pueden tener recall pobre.
- Entrenado sobre titulares de noticias: puede generalizar mal a generos como conversacion, resenas largas o texto tecnico.
- Riesgo de alucinacion en el sentido de falsos positivos emocionales: al ser multietiqueta con umbrales bajos (por ejemplo, love 0.15), puede asignar emociones a textos neutros; conviene revisar los umbrales para cada aplicacion.
- Sesgos del corpus: las anotaciones reflejan la percepcion de anotadores sobre titulares de un dominio y periodo concretos, con posibles sesgos culturales y de seleccion de noticias.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es obligatorio citar los papers del corpus de entrenamiento (Bostan, Kim y Klinger, 2020).
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso; usarlo fuera de clasificacion de texto no es adecuado.
- Ventana de contexto de 512 tokens: los documentos largos deben truncarse o dividirse, lo que puede perder informacion emocional distribuida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-goodnewseveryone-experiencer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus GoodNewsEveryone (LREC 2020): https://aclanthology.org/2020.lrec-1.194/
- Dataset en formato unificado: https://www.emotionanalysis.de/datasets/#goodnewseveryone@experiencer
- Portal emotionanalysis.de: https://www.emotionanalysis.de/
