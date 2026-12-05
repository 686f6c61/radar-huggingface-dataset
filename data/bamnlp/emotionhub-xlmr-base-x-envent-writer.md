# bamnlp/emotionhub-xlmr-base-x-envent-writer

## Resumen

x-enVENT (writer) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado dentro del proyecto emotionanalysis.de. Se construye mediante fine-tuning de FacebookAI/xlm-roberta-base sobre el corpus x-enVENT, un conjunto de descripciones de eventos en ingles anotadas con emociones y valoraciones (appraisals) desde la perspectiva del experimentador. El modelo resuelve una tarea de clasificacion de texto con 9 etiquetas: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.

La relevancia del modelo es acotada y muy especifica: no es un modelo generativo ni un asistente, sino un clasificador discriminativo de ~278 millones de parametros que devuelve una probabilidad independiente por emocion mediante una sigmoide sobre los logits. Su interes reside en el ajuste fino de umbrales por etiqueta y en la distincion de emociones complejas como shame_guilt o trust, poco frecuentes en clasificadores genericos de sentimiento.

El modelo esta pensado exclusivamente para texto en ingles, se distribuye en formato safetensors con pesos en float16 y licencia CC BY 4.0. Su validacion reporta un macro-F1 de 0,616, un dato que conviene interpretar con cautela dada la dificultad intrinseca de la anotacion emocional multi-etiqueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 278.050.569 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 514 tokens (maximo de XLM-RoBERTa base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16; compatible con cuantizacion estandar via transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none |
| Umbrales ajustados | anger 0,50; disgust 0,70; fear 0,70; joy 0,90; sadness 0,85; surprise 0,20; shame_guilt 0,30; trust 0,50; none 0,15 |
| Pipeline | text-classification |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un encoder transformer multilingue con 12 capas, atencion bidireccional y vocabulario SentencePiece. Sobre la representacion del token especial de clasificacion se anade una cabeza lineal con 9 salidas, una por emocion, y se entrena con activacion sigmoide, lo que permite que varias emociones se activen simultaneamente para un mismo texto (clasificacion multi-etiqueta real, no softmax excluyente).

El entrenamiento se realizo mediante fine-tuning supervisado sobre el corpus x-enVENT (Troiano, Oberlander, Wegge y Klinger, LREC 2022), que contiene descripciones de eventos anotadas con emociones especificas del experimentador y valoraciones asociadas. La model card indica la semilla 13 para el entrenamiento, pero no detalla el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador de este tipo). Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. La innovacion practica es el ajuste de umbrales por etiqueta publicado en `card.json`, que compensa el desbalance de clases y permite calibrar la sensibilidad de cada emocion por separado.

## Capacidades

- Clasificacion multi-etiqueta de emociones en texto en ingles con 9 categorias.
- Salida de una probabilidad independiente por emocion mediante sigmoide sobre los logits.
- Aplicacion de umbrales ajustados por etiqueta y, en su defecto, seleccion de la emocion mas probable.
- Distincion de emociones sociales y morales como shame_guilt y trust, ademas de las basicas.
- Procesamiento por lotes de textos cortos (descripciones de eventos, frases, resenas).
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni capacidades de agente.
- No soporta vision, audio ni modalidades distintas del texto.
- Capacidad multilingue limitada al ingles pese a la base XLM-RoBERTa; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Analisis de resenas de producto: clasificar cada resena en emociones como joy, anger o disgust para priorizar la atencion de casos con carga emocional negativa y detectar patrones de insatisfaccion.
- Moderacion de comunidades: etiquetar mensajes de foros o comentarios con anger, disgust o shame_guilt para enrutar contenido potencialmente toxico a revision humana con contexto emocional.
- Investigacion en psicologia y linguistica: anotar corpus de descripciones de eventos con emociones y valoraciones, replicando el esquema de x-enVENT en estudios empiricos.
- Monitorizacion de reputacion de marca: procesar menciones en redes o prensa en ingles y agregar la distribucion emocional por periodo para detectar picos de anger o trust tras un lanzamiento.
- Analisis de experiencia de cliente: clasificar transcripciones o correos de soporte en ingles para medir la emocion del usuario y alimentar dashboards de satisfaccion.
- Filtrado previo en pipelines de datos: como etapa de etiquetado barata (278 M de parametros) antes de modelos generativos mas costosos, seleccionando textos con emociones relevantes para analisis posteriores.
- Deteccion de eventos con carga emocional en noticias: identificar fragmentos con surprise o fear para tareas de seguimiento de crisis o alerta temprana.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 | 0,616 | Validacion (x-enVENT, writer) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento documentado es el macro-F1 de validacion de 0,616, sin comparacion directa con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,6 GB de pesos, mas activaciones y overhead; en la practica cabe en cualquier GPU con 2 GB o mas.
- En float32: alrededor de 1,1 GB de pesos, tambien holgado en GPUs de consumo.
- GPU recomendadas: cualquier GPU moderna de consumo (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o alto throughput, A100 o H100 aportan margen pero no son necesarias.
- Cabe en GPU de consumo y en CPU para inferencia por lotes pequenos, con latencia mayor.
- Opciones de despliegue: transformers (referencia), Text Embeddings Inference (tag text-embeddings-inference), endpoints compatibles de Hugging Face; tambien es posible exportar a ONNX o cuantizar con herramientas estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano y arquitectura, se espera del orden de milisegundos por frase corta en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-x-envent-writer | 278 M | 514 tokens | Clasificacion multi-etiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 514 tokens | Modelo base multilingue (encoder) | MIT | Hugging Face |
| roberta-base (base de clasificadores de emocion tipo GoEmotions) | ~125 M | 514 tokens | Clasificacion de emociones (en) | MIT | Hugging Face |

La comparativa se limita a modelos de la misma familia o categoria porque la informacion disponible no incluye resultados de benchmarks frente a alternativas especificas de clasificacion emocional. Frente a xlm-roberta-base, la diferencia es el fine-tuning supervisado y los umbrales calibrados; frente a clasificadores basados en roberta-base, el modelo de BamNLP ofrece un esquema de 9 etiquetas con shame_guilt y trust, pero no se dispone de datos para comparar rendimiento de forma directa.

## Limitaciones y advertencias

- Solo ingles: no se documenta ni garantiza rendimiento en castellano u otros idiomas, pese a la base multilingue.
- Macro-F1 de validacion de 0,616, moderado; el modelo puede fallar en textos ambiguos, ironicos o con emociones mixtas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la clasificacion, especialmente con umbrales bajos como surprise (0,20) o none (0,15).
- Sesgos potenciales derivados del corpus x-enVENT (descripciones de eventos de un dominio concreto) y de la anotacion subjetiva de emociones; no se documentan analisis de sesgo.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero la model card exige citar los papers de los corpus de entrenamiento.
- Pesos en float16: conviene convertir a float32 para evaluacion o entrenamiento posterior, como hace el ejemplo de la model card.
- Contexto limitado a 514 tokens; textos largos deben truncarse o dividirse, con perdida de informacion.
- Modelo con muy baja adopcion (9 descargas, 0 likes en el momento de la consulta); no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-x-envent-writer
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus x-enVENT: Troiano, Oberlander, Wegge, Klinger (2022). x-enVENT: A Corpus of Event Descriptions with Experiencer-specific Emotion and Appraisal Annotations. LREC.
