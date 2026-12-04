# bamnlp/emotionhub-xlmr-base-full-crowd-envent-writer

## Resumen

El modelo `bamnlp/emotionhub-xlmr-base-full-crowd-envent-writer` es un clasificador de emociones en texto de tipo multi-etiqueta desarrollado por el grupo BamNLP de la Universidad de Bamberg, en el marco de la plataforma emotionanalysis.de. Se construye mediante ajuste fino (fine-tuning) del modelo base `FacebookAI/xlm-roberta-base` sobre el corpus crowd-enVent (variante writer), un conjunto de datos anotado con emociones en textos en ingles vinculado al trabajo de Troiano, Oberlander y Klinger (2023) sobre modelado dimensional de emociones con teorias de appraisal.

El modelo resuelve una tarea concreta: asignar, para un texto dado, una probabilidad independiente a cada una de 12 etiquetas de emocion (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, boredom, pride, relief) y decidir cuales se activan segun umbrales calibrados por etiqueta. Frente a un clasificador de clase unica, el enfoque multi-etiqueta permite capturar combinaciones de emociones coexistentes, algo frecuente en texto expresivo.

Es relevante para investigadores y desarrolladores que necesiten un detector de emociones ligero (278 millones de parametros, pesos en float16, repo de 0,6 GB) integrable en pipelines de transformers o en endpoints compatibles con text-embeddings-inference. Su licencia CC BY 4.0 y su tamano contenido lo hacen desplegable en hardware modesto, aunque su alcance es limitado al ingles y su rendimiento (macro-F1 de validacion de 0,593) conviene contextualizarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 278.052.876 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso trunca a 256 tokens) |
| Tipos de cuantizacion | pesos publicados en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base`, un encoder Transformer multilingue de tipo RoBERTa, y anade una cabeza de clasificacion con activacion sigmoide que produce una probabilidad independiente por cada una de las 12 etiquetas. El ajuste fino se realizo sobre el corpus crowd-enVent (variante writer), descrito en Troiano, Oberlander y Klinger (2023), *Dimensional Modeling of Emotions in Text with Appraisal Theories*, publicado en Computational Linguistics 49(1). El entrenamiento empleo la semilla 13.

Las etiquetas combinan el conjunto compartido de emociones de emotionanalysis.de con etiquetas propias del corpus que no tienen contrapartida en el conjunto comun. El autor publica umbrales ajustados por etiqueta (anger 0,60; disgust 0,85; fear 0,35; joy 0,35; sadness 0,55; surprise 0,65; shame_guilt 0,60; trust 0,40; none 0,50; boredom 0,50; pride 0,40; relief 0,60), almacenados en el fichero `card.json`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion multi-etiqueta de emociones en texto en ingles con 12 categorias.
- Salida de probabilidades independientes por emocion mediante sigmoide sobre los logits.
- Decision de prediccion basada en umbrales calibrados por etiqueta, con fallback a la emocion mas probable si ninguna supera su umbral.
- Deteccion de ausencia de emocion explicita mediante la etiqueta `none`.
- Distincion de emociones complejas o sociales como `shame_guilt`, `pride`, `trust`, `boredom` y `relief`.
- Integracion con la libreria transformers y con endpoints compatibles con text-embeddings-inference.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderacion de comunidades y redes sociales: el modelo puede etiquetar mensajes con emociones como anger, disgust o fear para priorizar revision humana, aprovechando que la salida multi-etiqueta refleja emociones coexistentes en un mismo texto.
- Analisis de experiencia de cliente: clasificar resenas y tickets de soporte en ingles para detectar frustracion (anger, disgust) frente a satisfaccion (joy, trust) y enrutar casos segun la intensidad emocional.
- Monitorizacion de salud mental en foros: identificar senales de sadness o shame_guilt en textos de apoyo entre iguales, siempre con supervision profesional y como senal complementaria, no diagnostica.
- Investigacion en linguistica computacional: reproducir o comparar el modelado dimensional de emociones con teorias de appraisal sobre el corpus crowd-enVent, citando los trabajos originales.
- Analisis de opinion de producto: agregar la distribucion emocional de comentarios de usuarios para informes de marca, usando las probabilidades por etiqueta en lugar de una unica clase.
- Filtrado de contenido en pipelines de datos: descartar o marcar textos con alta probabilidad de emociones negativas antes de alimentar otros sistemas, con latencia baja gracias al tamano contenido del modelo.
- Enriquecimiento de datasets de entrenamiento: generar etiquetas emocionales auxiliares en corpus en ingles para tareas posteriores de clasificacion o generacion condicionada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion | 0,593 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones cuantitativas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, aproximadamente 0,6 GB para los pesos, mas memoria para activaciones y batch; en la practica cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; para lotes grandes conviene una A100 o H100 por throughput, aunque no es necesario.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers, text-embeddings-inference (endpoints compatibles), y en general cualquier servidor de inferencia que soporte modelos de clasificacion de transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por texto en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-crowd-envent-writer | 278 M | no disponible | Clasificacion multi-etiqueta de emociones (12 etiquetas, en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | no disponible | Modelo base multilingue (no especializado) | MIT | Hugging Face |
| Otros clasificadores de emociones de emotionanalysis.de | no disponible | no disponible | Clasificacion de emociones | no disponible | Hugging Face (bamnlp) |

No se dispone en la informacion proporcionada de datos de rendimiento comparables entre estos modelos.

## Limitaciones y advertencias

- Solo soporta ingles; su uso sobre otros idiomas no esta validado.
- El macro-F1 de validacion de 0,593 indica un rendimiento moderado; conviene validar sobre el dominio objetivo antes de usarlo en produccion.
- Los umbrales estan calibrados para el corpus de entrenamiento y pueden no transferirse bien a otros dominios o registros.
- Riesgo de sesgo: el modelo aprende las anotaciones del corpus crowd-enVent, con posibles sesgos de anotadores, dominio y estilo textual.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la asignacion de emociones; la etiqueta `none` mitiga parcialmente la sobreactivacion.
- La licencia CC BY 4.0 permite uso comercial con atribucion; es obligatorio citar los trabajos de los corpus de entrenamiento segun indica el autor.
- No se documentan limitaciones de contexto mas alla del truncado a 256 tokens del ejemplo; textos largos pueden perder informacion emocional relevante.
- No debe usarse como herramienta diagnostica de salud mental sin supervision profesional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-crowd-envent-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Plataforma emotionanalysis.de: https://www.emotionanalysis.de/
- Referencia del corpus: Troiano, Oberlander, Klinger (2023). Dimensional Modeling of Emotions in Text with Appraisal Theories. Computational Linguistics 49(1).
