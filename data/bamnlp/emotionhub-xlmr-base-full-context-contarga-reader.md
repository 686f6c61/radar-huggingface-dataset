# bamnlp/emotionhub-xlmr-base-full-context-contarga-reader

## Resumen

El modelo `bamnlp/emotionhub-xlmr-base-full-context-contarga-reader` es un clasificador de emociones multi-etiqueta desarrollado por el grupo BamNLP de la Universidad de Bamberg, dentro de la iniciativa emotionanalysis.de. Se trata de un fine-tuning de `FacebookAI/xlm-roberta-base` (278 millones de parametros) especializado en predecir las emociones y valoraciones de un receptor de argumentos a partir de textos que siguen una plantilla fija y estructurada.

El modelo resuelve una tarea muy concreta: dado un argumento presentado en un marco textual predefinido (con hablante, tema, postura del receptor y familiaridad con el tema), predice diez emociones distintas (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, pride, relief) mediante clasificacion multi-etiqueta con umbrales ajustados por clase. Forma parte del corpus ContArgA, presentado en el trabajo de Greschner, Weber y Klinger (2026) sobre evaluacion contextualizada de argumentos.

Es relevante para investigadores en analisis emocional y procesamiento de argumentacion, ya que permite modelar la respuesta afectiva de un receptor ante un argumento en funcion de su postura y familiaridad previa con el tema. No obstante, su alcance es limitado: solo funciona en ingles, solo sobre textos en el marco exacto de entrenamiento y presenta un rendimiento modesto (macro-F1 de 0,249 en validacion), lo que lo convierte en una herramienta de investigacion mas que en un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 278.051.338 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de XLM-RoBERTa base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | Pesos publicados en float16; cuantizacion adicional no documentada |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `FacebookAI/xlm-roberta-base`, un transformer encoder de tipo RoBERTa multilingue con 278 millones de parametros. La cabeza de clasificacion es de tipo `AutoModelForSequenceClassification` con diez salidas, una por emocion, y se aplica activacion sigmoide para obtener probabilidades independientes por etiqueta (clasificacion multi-etiqueta, no softmax). Los pesos se publican en float16.

El entrenamiento se realizo sobre el corpus ContArgA (Contextualized Argument Appraisal), descrito en Greschner, Weber y Klinger (2026), "Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus" (LREC). La semilla de entrenamiento fue la 13. El modelo se entreno con textos en un marco fijo que describe hablante, tema, postura y familiaridad del receptor, seguido del argumento entre comillas. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un clasificador de este tipo). La innovacion principal es el uso de umbrales de decision ajustados por emocion, almacenados en `card.json`, en lugar de un umbral global.

## Capacidades

- Clasificacion multi-etiqueta de diez emociones: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, pride, relief.
- Prediccion de la respuesta emocional de un receptor de argumentos condicionada por la postura y familiaridad declaradas en el texto.
- Aplicacion de umbrales por clase (anger 0,20; disgust 0,25; fear 0,45; joy 0,30; sadness 0,35; surprise 0,10; shame_guilt 0,45; trust 0,35; pride 0,35; relief 0,10) para decidir que emociones se predicen.
- Fallback a la emocion mas probable cuando ninguna supera su umbral.
- Procesamiento de textos en ingles dentro de un marco fijo; no soporta otros idiomas ni entradas libres fuera de la plantilla.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Investigacion en analisis emocional de argumentos: el modelo permite cuantificar la respuesta afectiva de receptores simulados ante argumentos, variando postura y familiaridad, para estudios de persuasion y retorica.
- Modelado de audiencias en ciencia de la comunicacion: dado un argumento y un perfil de receptor (postura, familiaridad), se predice que emociones suscitaria, util para disenar mensajes y analizar efectos diferenciales por perfil.
- Generacion de datos sinteticos etiquetados: el modelo puede anotar automaticamente grandes lotes de argumentos en el marco ContArgA para preentrenar o aumentar otros modelos de analisis emocional.
- Evaluacion de sistemas de argumentacion automatica: sirve como componente de evaluacion para medir la carga emocional que un sistema generador de argumentos produce en distintos receptores.
- Analisis de debates y foros estructurados: si los mensajes se reformulan al marco fijo, el modelo permite estudiar la emocion esperada del receptor en funcion de su postura previa.
- Baseline academico reproducible: por su licencia CC BY 4.0 y su publicacion con semilla fija, es util como referencia en experimentos de clasificacion multi-etiqueta de emociones con XLM-R.
- Filtrado o priorizacion de contenido argumentativo: en pipelines de investigacion, se puede usar para marcar argumentos con alta probabilidad de generar emociones negativas intensas (anger, disgust, fear).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0,249 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento documentado es el macro-F1 de validacion de 0,249, que refleja la dificultad de la tarea multi-etiqueta con diez clases y umbrales ajustados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (pesos de 278 M de parametros), y alrededor de 1,1 GB en float32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en tarjetas consumer como GTX 1650, RTX 3060, RTX 4090, asi como en A100 y H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers (biblioteca nativa), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles, y exportacion a ONNX o cuantizacion a int8 para CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por lote en GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-context-contarga-reader | 278 M | 512 tokens | Clasificacion multi-etiqueta de 10 emociones en marco fijo | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingue (no especializado) | MIT | Hugging Face |
| Modelos GoEmotions (p. ej. RoBERTa-base fine-tuned) | ~125-355 M | 512 tokens | Clasificacion multi-etiqueta de 27 emociones en texto libre | Variable (MIT/Apache) | Hugging Face |

La comparativa con modelos de emociones en texto libre es solo orientativa: este modelo no compite en la misma tarea, ya que exige un marco de entrada fijo y predice un conjunto distinto de etiquetas. No se dispone de datos de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo debe aplicarse a textos en el marco exacto de entrenamiento; entradas fuera de ese formato produciran predicciones poco fiables.
- Entrenado unicamente en ingles; no soporta castellano ni otros idiomas.
- Rendimiento modesto: macro-F1 de validacion de 0,249, lo que indica alta incertidumbre y riesgo de errores en las predicciones.
- Riesgo de alucinacion de etiquetas: al ser multi-etiqueta con umbrales bajos en algunas clases (surprise 0,10, relief 0,10), puede predecir emociones con senal debil.
- Sesgos desconocidos: no se documentan analisis de sesgo demografico, cultural o de genero en la informacion disponible.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero obliga a citar los trabajos de los corpus de entrenamiento (Greschner, Weber y Klinger, 2026).
- No apto como componente de produccion sin validacion adicional: su naturaleza de investigacion y su bajo F1 desaconsejan su uso directo en sistemas criticos.
- Dependencia de `card.json` para umbrales y etiquetas: un despliegue incorrecto de ese fichero altera las predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-context-contarga-reader
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Plataforma emotionanalysis.de: https://www.emotionanalysis.de/
- Referencia del corpus: Greschner, Weber y Klinger (2026), "Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus", LREC (enlace no disponible en la informacion proporcionada).
