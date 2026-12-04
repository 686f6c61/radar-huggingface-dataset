# bamnlp/emotionhub-deberta-v3-base-full-crowd-envent-writer

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-full-crowd-envent-writer` es un clasificador de emociones multi-etiqueta en ingles, desarrollado por el grupo BamNLP de la Universidad de Bamberg en el marco del proyecto emotionanalysis.de. Se trata de un ajuste fino (fine-tuning) del modelo base `microsoft/deberta-v3-base` para la tarea de deteccion de emociones en texto, con una cabeza de clasificacion que emite una probabilidad independiente por cada una de las doce etiquetas del corpus (ira, asco, miedo, alegria, tristeza, sorpresa, verguenza/culpa, confianza, ninguna, aburrimiento, orgullo y alivio).

El modelo resuelve el problema de la clasificacion emocional granular en textos cortos y medios, empleando un enfoque multi-etiqueta en lugar de multinomial: un mismo texto puede activar varias emociones simultaneamente. Esta variante concreta se ha entrenado sobre el subconjunto "writer" del corpus crowd-enVent, descrito por Troiano, Oberlander y Klinger (2023) en el articulo "Dimensional Modeling of Emotions in Text with Appraisal Theories" publicado en Computational Linguistics.

Con 184,4 millones de parametros y un tamano de repositorio de 0,4 GB, es un modelo compacto y desplegable en hardware modesto. Su relevancia actual radica en su caracter practico para tareas de analisis de sentimiento fino, monitorizacion de opiniones y moderacion de contenido, y en su licencia permisiva CC BY 4.0 que facilita su adopcion en entornos comerciales con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer encoder, disentangled attention) |
| Parametros totales | 184.431.372 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | pesos en float16 en el repositorio; cuantizacion adicional no documentada |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto multi-etiqueta |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, boredom, pride, relief |
| Umbrales ajustados | anger 0.45, disgust 0.80, fear 0.40, joy 0.65, sadness 0.90, surprise 0.90, shame_guilt 0.60, trust 0.30, none 0.65, boredom 0.45, pride 0.65, relief 0.50 |
| Macro-F1 (validacion) | 0.642 |
| Modelo base | microsoft/deberta-v3-base |

## Arquitectura y entrenamiento

El modelo se construye sobre DeBERTa-v3-base, un transformer encoder que introduce el mecanismo de atencion desacoplada (disentangled attention) y una variante mejorada del enmascaramiento de tokens (ELECTRA-style replaced token detection) durante el preentrenamiento. Sobre esta base se anade una cabeza de clasificacion de secuencia con doce salidas, entrenada con activacion sigmoide para permitir la prediccion independiente de cada emocion (multilabel), en lugar de una softmax multinomial.

El ajuste fino se realizo sobre el subconjunto "writer" del corpus crowd-enVent, con semilla 13, segun indica la model card. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los umbrales de decision por etiqueta fueron ajustados especificamente (probablemente sobre el conjunto de validacion) y se publican en el fichero `card.json` del repositorio, lo que constituye un detalle poco habitual y practico para reproducir el comportamiento de inferencia. El modelo alcanza un macro-F1 de 0,642 en validacion.

## Capacidades

- Clasificacion de emociones multi-etiqueta: emite una probabilidad independiente por cada una de las doce emociones, permitiendo detectar combinaciones (por ejemplo, alegria y orgullo simultaneamente).
- Deteccion de emociones finas mas alla del sentimiento positivo/negativo: incluye etiquetas poco frecuentes como verguenza/culpa, aburrimiento, orgullo y alivio.
- Etiqueta "none" para textos sin carga emocional clara, con umbral propio.
- Uso de umbrales ajustados por etiqueta para calibrar la precision frente al recall de cada emocion.
- Fallback al argmax cuando ninguna etiqueta supera su umbral, garantizando al menos una prediccion.
- Capacidad multilingue: no disponible; el modelo esta entrenado y evaluado solo en ingles.
- Tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes o razonamiento multi-paso: no aplicable.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Monitorizacion de reputacion de marca: procesar resenas y menciones en redes sociales para detectar emociones como ira, asco o miedo asociadas a productos o campanas, usando la salida multi-etiqueta para priorizar alertas segun la emocion dominante.
- Moderacion de contenido en comunidades: identificar mensajes con alta probabilidad de ira o verguenza/culpa para revision humana, aprovechando los umbrales ajustados que reducen falsos positivos en etiquetas delicadas.
- Analisis de experiencia de cliente: clasificar tickets de soporte por emocion (frustracion, alivio, sorpresa) para enrutar casos urgentes y medir la evolucion emocional tras una resolucion.
- Investigacion en psicologia y linguistica computacional: analisis a gran escala de corpus textuales con las doce etiquetas del proyecto emotionanalysis.de, facilitando estudios reproducibles gracias a los umbrales publicados.
- Analisis de resenas de productos y peliculas: extraer perfiles emocionales agregados (por ejemplo, proporcion de resenas con orgullo o aburrimiento) para informes de mercado.
- Deteccion de riesgo en foros y comentarios: senalar textos con miedo o verguenza/culpa como posibles indicadores de malestar, integrando el modelo en pipelines de alerta temprana.
- Enriquecimiento de datasets para entrenamiento: usar las probabilidades como pseudo-etiquetas o caracteristicas adicionales en modelos posteriores de recomendacion o segmentacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validacion) | 0.642 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que se trata de un modelo de clasificacion y no de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,8 GB en float16 (184 millones de parametros); en float32, alrededor de 0,75 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en tarjetas consumer como GTX 1650, RTX 3060, RTX 4090, asi como en A100 o H100 para lotes grandes.
- Cabe holgadamente en GPU consumer, e incluso puede ejecutarse en CPU para volumenes moderados.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (TEI, segun el tag `text-embeddings-inference`), endpoints compatibles, y exportacion a ONNX no documentada pero viable.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera un throughput alto en GPU (cientos a miles de textos por segundo en lote) y latencia de milisegundos por texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-crowd-envent-writer | 184 M | no disponible (uso a 256 tokens) | Clasificacion multi-etiqueta de 12 emociones | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens | Modelo base (preentrenamiento) | MIT | Hugging Face |
| Modelos de analisis de sentimiento genericos (p. ej. RoBERTa-base fine-tuned) | ~125 M | 512 tokens | Sentimiento positivo/negativo | variable | Hugging Face |

La comparativa con alternativas especificas de clasificacion emocional multi-etiqueta no esta disponible en la informacion proporcionada. El modelo se distingue por su granularidad de doce etiquetas y por la publicacion de umbrales ajustados, frente a clasificadores binarios de sentimiento mas comunes.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; su rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Macro-F1 de validacion de 0,642 indica un rendimiento moderado; algunas etiquetas poco frecuentes (orgullo, alivio, aburrimiento) pueden tener recall bajo.
- Los umbrales estan ajustados para un corpus concreto (crowd-enVent, writer) y pueden no transferirse bien a otros dominios; conviene recalibrarlos.
- Riesgo de sesgo: el corpus de entrenamiento puede sobrerrepresentar ciertos estilos o generos textuales, lo que afectaria a la deteccion en dominios distintos.
- No es un modelo generativo: no produce texto ni razonamiento, solo probabilidades por etiqueta.
- Aunque la licencia CC BY 4.0 permite uso comercial con atribucion, es necesario citar los articulos de los corpus de entrenamiento segun indica la model card.
- El truncamiento a 256 tokens en el ejemplo de uso implica que textos mas largos pierden informacion; para documentos extensos habria que segmentar.
- El numero de descargas (6) y likes (0) sugiere poca validacion externa por la comunidad; conviene realizar una evaluacion propia antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-crowd-envent-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Articulo de referencia del corpus: Troiano, Oberlander, Klinger (2023). Dimensional Modeling of Emotions in Text with Appraisal Theories. Computational Linguistics 49(1).
