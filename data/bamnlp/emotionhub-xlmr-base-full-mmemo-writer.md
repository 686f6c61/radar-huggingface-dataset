# bamnlp/emotionhub-xlmr-base-full-mmemo-writer

## Resumen

MMEmo (writer) es un clasificador de emociones multietiqueta en ingles desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se construye mediante fine-tuning de FacebookAI/xlm-roberta-base sobre el corpus MMEmo en su variante "writer", derivado del trabajo de Khlyzova, Silberer y Klinger (2022) sobre la complementariedad de imagen y texto en la expresion de emociones en redes sociales. El modelo asigna una probabilidad independiente a cada una de nueve etiquetas (anger, disgust, fear, joy, sadness, surprise, trust, none, anticipation) mediante una sigmoide sobre los logits, con umbrales ajustados por etiqueta.

Con 278 millones de parametros y pesos en float16, es un modelo compacto orientado exclusivamente a inferencia de clasificacion, no a generacion de texto. Su relevancia practica radica en que combina el esquema de etiquetas compartido de emotionanalysis.de con etiquetas propias del corpus, lo que permite un analisis emocional mas granular que los clasificadores de emociones basicas. El macro-F1 de validacion reportado es 0,449, un valor moderado que refleja la dificultad intrinseca de la tarea multietiqueta en texto de redes sociales.

La licencia CC BY 4.0 facilita su uso comercial con atribucion, y su integracion con transformers y text-embeddings-inference lo hace desplegable en infraestructura estandar. No obstante, el soporte linguistico se limita al ingles y el volumen de descargas es muy bajo, lo que implica poca validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multietiqueta |
| Parametros totales | 278.050.569 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-RoBERTa base); en el ejemplo de uso se trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un encoder transformer con 12 capas, atencion multi-cabeza y embeddings multilingues, al que se anade una cabeza de clasificacion con una salida por etiqueta. La funcion de activacion final es una sigmoide, lo que configura un problema multietiqueta en el que varias emociones pueden estar presentes simultaneamente. Los pesos se publican en float16.

El fine-tuning se realizo sobre el corpus MMEmo en su variante "writer", con semilla 13, segun la model card. El corpus procede de Khlyzova, Silberer y Klinger (2022), centrado en la expresion de emociones en redes sociales y en la complementariedad de imagen y texto; el modelo aqui descrito opera solo sobre texto. Las etiquetas combinan el conjunto compartido de emotionanalysis.de con etiquetas propias del corpus sin equivalente en el conjunto comun. Se aplican umbrales ajustados por etiqueta: anger 0,40, disgust 0,50, fear 0,45, joy 0,20, sadness 0,45, surprise 0,30, trust 0,30, none 0,40 y anticipation 0,15. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador).

## Capacidades

- Clasificacion multietiqueta de emociones en texto en ingles con nueve etiquetas: anger, disgust, fear, joy, sadness, surprise, trust, none y anticipation.
- Asignacion de una probabilidad independiente por etiqueta mediante sigmoide sobre los logits.
- Aplicacion de umbrales ajustados por etiqueta y mecanismo de respaldo: si ninguna etiqueta supera su umbral, se devuelve la mas probable.
- Procesamiento por lotes de textos con padding y truncamiento configurables.
- Integracion con la libreria transformers mediante `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Moderacion de comunidades en linea: clasificar comentarios en ingles para detectar emociones negativas (anger, disgust, fear, sadness) y priorizar revision humana en funcion de la intensidad emocional.
- Analisis de sentimiento emocional en redes sociales: procesar lotes de publicaciones en ingles y agregar la distribucion de emociones por periodo o tematica, aprovechando la salida multietiqueta.
- Monitorizacion de reputacion de marca: detectar picos de emociones como anger o disgust en menciones publicas y activar alertas tempranas.
- Investigacion en psicologia y ciencias sociales: etiquetar corpus textuales en ingles con un esquema emocional ampliado (incluida anticipation) para estudios cuantitativos.
- Enrutamiento en atencion al cliente: clasificar el tono emocional de mensajes entrantes y derivar a agentes o flujos especificos segun la emocion dominante.
- Analisis de resenas de producto: identificar emociones asociadas a experiencias de compra y correlacionarlas con valoraciones o devoluciones.
- Filtrado previo en pipelines de datos: enriquecer datasets de entrenamiento con etiquetas emocionales antes de alimentar modelos generativos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0,449 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se ofrecen comparaciones con modelos alternativos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (278 M de parametros); en float32, alrededor de 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas consumer como GTX 1650, RTX 3060, RTX 4090 son suficientes.
- Cabe holgadamente en GPU consumer e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers, text-embeddings-inference, endpoints compatibles; tambien es viable exportar a ONNX para inferencia optimizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-mmemo-writer | 278 M | 512 | Clasificacion multietiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingue (encoder) | MIT | Hugging Face |
| Alternativas especificas de clasificacion emocional | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros clasificadores de emociones en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta validado pese a la base multilingue de XLM-RoBERTa.
- Macro-F1 de validacion de 0,449, lo que indica precision limitada y riesgo de falsos positivos y negativos, especialmente en etiquetas poco representadas.
- Los umbrales estan ajustados para el corpus de validacion concreto; pueden requerir recalibracion en dominios distintos (por ejemplo, texto formal frente a redes sociales).
- Riesgo de sesgo derivado del corpus de redes sociales: vocabulario informal, ironia y sarcasmo pueden confundir al modelo.
- El modelo trunca a 256 tokens en el ejemplo de uso; textos mas largos pierden informacion si no se ajusta el max_length (hasta 512).
- No es un modelo generativo: no puede explicar sus predicciones ni mantener conversaciones.
- Uso comercial permitido bajo CC BY 4.0 con atribucion; es necesario citar los papers de los corpus de entrenamiento segun indica la model card.
- Volumen de descargas muy bajo (3) y ausencia de validacion externa, lo que desaconseja su uso en produccion sin evaluacion propia.
- No se documentan sesgos demograficos ni evaluaciones de robustez en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-mmemo-writer
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus: Khlyzova, Silberer, Klinger (2022). On the Complementarity of Images and Text for the Expression of Emotions in Social Media. WASSA.
