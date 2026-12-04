# bamnlp/emotionhub-deberta-v3-base-full-mmemo-writer

## Resumen

MMEmo (writer) es un clasificador de emociones multi-etiqueta en ingles desarrollado por BamNLP (Universidad de Bamberg) y publicado bajo el paraguas de emotionanalysis.de. Se obtiene mediante fine-tuning supervisado de microsoft/deberta-v3-base sobre el corpus MMEmo (writer), un conjunto de datos multimodal de redes sociales presentado por Khlyzova, Silberer y Klinger en WASSA 2022, que estudia la complementariedad entre imagen y texto para la expresion de emociones. El modelo resultante opera unicamente sobre texto y devuelve una probabilidad independiente por cada una de las nueve etiquetas del corpus.

La relevancia practica del modelo esta en su diseno multi-etiqueta con umbrales calibrados por clase (por ejemplo, 0,10 para disgust y anticipation frente a 0,85 para none), lo que permite detectar emociones coexistentes en un mismo texto en lugar de forzar una unica categoria. Con 184,4 millones de parametros, pesos en float16 y un repositorio de 0,4 GB, es un modelo ligero que se puede desplegar en CPU o en GPU de consumo con latencias de milisegundos.

No obstante, conviene contextualizarlo: el macro-F1 de validacion reportado es 0,503, un valor modesto que refleja la dificultad intrinseca de la tarea y el desequilibrio de clases. Es un modelo de investigacion orientado a analisis emocional fino, no un sistema listo para produccion sin validacion adicional sobre el dominio objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base), cabeza de clasificacion multi-etiqueta con sigmoide |
| Parametros totales | 184.429.065 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso trunca a 256 tokens (limite nativo de DeBERTa-v3: 512 tokens) |
| Tipos de cuantizacion | no disponible oficialmente; pesos publicados en float16 |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-base, un encoder transformer con atencion desenredada (disentangled attention) que separa las representaciones de contenido y posicion, y con embeddings de posicion relativos. Sobre el encoder se anade una cabeza de secuencia con nueve salidas, una por etiqueta emocional (anger, disgust, fear, joy, sadness, surprise, trust, none, anticipation), y la funcion de perdida es de tipo sigmoide independiente por clase, lo que configura un problema multi-etiqueta en lugar de una clasificacion softmax excluyente.

El entrenamiento se realizo mediante fine-tuning supervisado sobre el split de entrenamiento del corpus MMEmo (writer) con semilla 13. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un clasificador). La innovacion operativa mas destacable es la inclusion de un fichero card.json con umbrales ajustados por etiqueta, que se aplican sobre las probabilidades sigmoides para decidir que emociones se activan; si ninguna alcanza su umbral, se devuelve la mas probable.

## Capacidades

- Clasificacion de emociones multi-etiqueta en texto en ingles con nueve categorias.
- Deteccion de emociones coexistentes gracias a la activacion independiente por umbral.
- Salida de probabilidades calibradas por clase y umbrales especificos en card.json.
- Inferencia rapida sobre textos cortos y medios (hasta 256-512 tokens).
- Integracion nativa con transformers y con text-embeddings-inference (endpoints compatibles).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni generacion de texto.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Moderacion de comunidades online: clasificar comentarios en ingles para detectar emociones negativas (anger, disgust, fear) y priorizar revision humana en funcion de la probabilidad y del umbral configurado por clase.
- Analisis de sentimiento fino en redes sociales: procesar grandes volumenes de publicaciones para medir la presencia simultanea de emociones como joy y trust, algo que un clasificador de polaridad unica no captura.
- Monitorizacion de reputacion de marca: ejecutar el modelo sobre menciones y resenas en ingles para agregar la distribucion emocional por producto o campana a lo largo del tiempo.
- Investigacion en psicologia computacional: usar las probabilidades por etiqueta como variables continuas en estudios sobre expresion emocional en texto, aprovechando que el modelo expone los logits y no solo la etiqueta final.
- Enrutamiento de tickets de soporte: clasificar el tono emocional de las solicitudes entrantes para dirigir casos con sadness o anger elevados a equipos especializados.
- Preetiquetado para anotacion humana: generar etiquetas automaticas con umbrales conservadores y revisar solo los casos cercanos al umbral, reduciendo el coste de construccion de nuevos corpus emocionales.
- Filtrado de contenido en pipelines de datos: descartar o marcar documentos con alta probabilidad de emociones negativas antes de alimentar otros sistemas de analisis.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion (MMEmo writer) | 0,503 |
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. El unico dato de rendimiento reportado es el macro-F1 de validacion de 0,503 sobre el corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,4 GB para los pesos en float16; en torno a 1 GB con overhead de activaciones para lotes pequenos.
- Cabe holgadamente en cualquier GPU de consumo (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes con text-embeddings-inference o TGI.
- Opciones de despliegue: transformers, text-embeddings-inference, TGI y endpoints compatibles; no se menciona soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles en la model card; por el tamano del modelo se esperan latencias de milisegundos por texto en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-mmemo-writer | 184,4 M | hasta 512 tokens (no confirmado en card) | Clasificacion multi-etiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M | 512 tokens | Modelo base de lenguaje (encoder) | MIT | Hugging Face |
| Alternativas especificas de clasificacion emocional | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros clasificadores emocionales en la informacion proporcionada.

## Limitaciones y advertencias

- Macro-F1 de validacion de 0,503: el rendimiento es limitado y puede degradarse en dominios distintos al corpus MMEmo.
- Solo ingles: no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de falsos positivos y negativos por el desequilibrio de clases y los umbrales ajustados especificamente para este corpus; los umbrales deben recalibrarse si se aplica a otro dominio.
- El modelo se entreno sobre texto de redes sociales; puede presentar sesgos hacia expresiones emocionales propias de ese genero y fallar en textos formales o tecnicos.
- No es un modelo generativo: no razona, no sigue instrucciones ni soporta tool calling.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero exige citar los papers de los corpus de entrenamiento segun indica la model card.
- El repositorio registra muy pocas descargas (2) y ningun like, lo que sugiere escasa validacion externa; conviene evaluar el modelo sobre datos propios antes de usarlo en produccion.
- El truncamiento a 256 tokens en el ejemplo de uso implica que textos mas largos pierden informacion si no se ajusta el max_length.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-mmemo-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Plataforma del proyecto: https://www.emotionanalysis.de/
- Paper del corpus MMEmo (writer): Khlyzova, Silberer, Klinger (2022), "On the Complementarity of Images and Text for the Expression of Emotions in Social Media", WASSA.
