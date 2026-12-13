# bamnlp/emotionhub-xlmr-base-contarga-reader

## Resumen

emotionhub-xlmr-base-contarga-reader es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado en Hugging Face bajo el identificador `bamnlp/emotionhub-xlmr-base-contarga-reader`. Se trata de un ajuste fino (fine-tuning) del modelo base `FacebookAI/xlm-roberta-base` para la tarea de `text-classification`, especializado en detectar ocho emociones distintas (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust) sobre textos en ingles.

El modelo resuelve un problema concreto: la clasificacion emocional multi-etiqueta, en la que un mismo texto puede activar varias emociones simultaneamente, con umbrales de decision ajustados por emocion. Forma parte del ecosistema EmotionHub de la Universidad de Bamberg y esta entrenado sobre el corpus ContArgA (reader), un conjunto de argumentacion contextualizada presentado en LREC 2026.

Es relevante por su enfoque reproducible y su licencia permisiva (CC BY 4.0), que permite uso comercial con atribucion. Con 278 millones de parametros y pesos en float16, es un modelo ligero y desplegable en infraestructura modesta. Su principal limitacion es que solo soporta ingles y su rendimiento de validacion (macro-F1 de 0,507) es moderado, lo que lo situa como una herramienta de analisis auxiliar mas que como un clasificador de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 278.049.800 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card usa `max_length=256` en el ejemplo de inferencia) |
| Tipos de cuantizacion | pesos publicados en float16; cuantizaciones adicionales no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,6 GB |
| Etiquetas de salida | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust |
| Umbrales ajustados | anger 0,20; disgust 0,35; fear 0,25; joy 0,35; sadness 0,35; surprise 0,20; shame_guilt 0,25; trust 0,20 |
| Pipeline | text-classification |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo se basa en XLM-RoBERTa base, un transformer encoder de tipo RoBERTa multilingue preentrenado por Facebook AI. Sobre esta base se ha anadido una cabeza de clasificacion con activacion sigmoide que produce una probabilidad independiente por cada una de las ocho emociones, lo que configura un esquema multi-etiqueta en lugar de una clasificacion exclusiva. Los pesos se distribuyen en float16.

El ajuste fino se realizo sobre el corpus ContArgA (reader), descrito en el articulo de Greschner, Weber y Klinger (2026) titulado "Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus" (LREC 2026). El entrenamiento se ejecuto con la semilla 13 y los datos estan en el formato unificado de EmotionHub. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. La innovacion destacable es el uso de umbrales por emocion ajustados (en lugar de un umbral global de 0,5) y la regla de respaldo que asigna al menos la emocion mas probable cuando ninguna supera su umbral.

## Capacidades

- Clasificacion de emociones multi-etiqueta: devuelve una probabilidad por cada una de las ocho emociones y permite que varias se activen a la vez.
- Aplicacion de umbrales ajustados por emocion para la decision final, con respaldo a la emocion mas probable si ninguna supera su umbral.
- Procesamiento de textos en ingles, incluidos textos cortos y conversacionales (el ejemplo de la model card incluye frases como "They lied to us, again.").
- Inferencia por lotes mediante `padding` y `truncation` con `max_length=256`.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles, segun las etiquetas del repositorio.
- No dispone de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito. Las etiquetas de salida no incluyen etiquetas think.

## Casos de uso

- Analisis de sentimiento emocional en redes sociales: el modelo puede procesar publicaciones y comentarios en ingles para detectar la mezcla de emociones (por ejemplo, joy y trust simultaneos) y alimentar paneles de monitorizacion de marca.
- Moderacion de comunidades: clasificar mensajes de foros o chats para identificar contenido con alta carga de anger, disgust o fear y priorizar la revision humana.
- Investigacion en linguistica computacional: servir como linea base reproducible para estudios de emociones en argumentacion, dado que se entrena sobre el corpus ContArgA y se documenta la semilla y los umbrales.
- Analisis de resenas de productos o servicios: extraer la dimension emocional de opiniones en ingles (sadness, joy, trust) para complementar las metricas de satisfaccion tradicionales.
- Deteccion de riesgo en atencion al cliente: marcar conversaciones con presencia de fear o shame_guilt para derivarlas a agentes especializados, aprovechando la salida multi-etiqueta.
- Etiquetado asistido de corpus: preanotar grandes volumenes de texto en ingles con las ocho emociones y los umbrales ajustados, reduciendo el esfuerzo de anotacion manual en proyectos de datos.
- Filtrado de contenido en pipelines de datos: integrar el modelo como paso de clasificacion en un pipeline de `transformers` para enriquecer documentos con metadatos emocionales antes de su indexacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0,507 |

La model card solo reporta el macro-F1 de validacion. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (pesos de 278 millones de parametros), mas memoria para activaciones y lote; en la practica cabe en GPUs con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB de VRAM o mas, e incluso en CPU.
- Opciones de despliegue: `transformers` (con `AutoModelForSequenceClassification`), `text-embeddings-inference` segun las etiquetas del repositorio, y endpoints compatibles. El uso con vLLM, llama.cpp u Ollama no esta documentado para este modelo de clasificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-contarga-reader | 278 M | no disponible | en | CC BY 4.0 | Clasificacion multi-etiqueta de 8 emociones |
| FacebookAI/xlm-roberta-base (base) | 278 M | 512 tokens (estandar del modelo base) | multilingue | MIT | Modelo base sin ajuste emocional |
| Otros clasificadores de emociones de EmotionHub (BamNLP) | no disponible | no disponible | no disponible | no disponible | Clasificacion emocional |

La comparativa con alternativas especificas de la misma categoria no esta disponible en la informacion proporcionada. El modelo base XLM-RoBERTa se incluye como referencia arquitectonica, no como competidor directo en la tarea.

## Limitaciones y advertencias

- Rendimiento moderado: el macro-F1 de validacion es 0,507, lo que indica una precision limitada y un riesgo apreciable de falsos positivos y falsos negativos en produccion.
- Solo ingles: la model card declara unicamente el idioma `en`, aunque el modelo base sea multilingue; no hay evidencia de buen rendimiento en otros idiomas.
- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse sobre un corpus especifico (ContArgA), puede heredar sesgos de dominio y de anotacion de ese corpus.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero puede asignar emociones inexistentes o omitir las presentes, especialmente cerca de los umbrales ajustados.
- Dependencia de umbrales: los resultados cambian con los umbrales por emocion; modificarlos sin revalidar puede degradar el rendimiento.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; es obligatorio citar los articulos de los corpus de entrenamiento segun indica la model card.
- Caveat de produccion: la regla de respaldo (asignar la emocion mas probable si ninguna supera su umbral) garantiza al menos una etiqueta, pero puede ocultar casos de baja confianza; conviene registrar las probabilidades completas.
- Fecha de creacion y actualizacion futuras (2026) y bajo numero de descargas (14): modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-contarga-reader
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Articulo ContArgA (LREC 2026): https://aclanthology.org/2026.lrec-main.659/
- Datos en formato unificado: https://www.emotionanalysis.de/datasets/#contarga@reader
- EmotionHub (Universidad de Bamberg): https://www.emotionanalysis.de/
