# bamnlp/emotionhub-xlmr-base-x-envent-experiencer

## Resumen

x-enVENT (experiencer) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado bajo el paraguas de emotionanalysis.de. Se trata de un ajuste fino de FacebookAI/xlm-roberta-base sobre el corpus x-enVENT, un conjunto de descripciones de eventos anotadas con emociones y valoraciones (appraisals) desde la perspectiva del experimentador, es decir, la persona que vive el evento. El modelo resuelve la tarea de asignar una o varias emociones a un texto corto en ingles, devolviendo una probabilidad independiente por cada etiqueta.

La arquitectura es un transformer encoder XLM-RoBERTa base con una cabeza de clasificacion multi-etiqueta que aplica una sigmoide sobre los logits, permitiendo que varias emociones coexistan en una misma prediccion. Las nueve etiquetas cubiertas son anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none, con umbrales de decision ajustados por etiqueta. Los pesos se distribuyen en float16 y el modelo tiene 278 millones de parametros.

Es relevante para investigadores en analisis emocional y NLP afectivo que necesiten un componente ligero y reproducible para etiquetar textos en ingles con emociones a nivel de evento, especialmente en contextos de anotacion asistida o analisis de corpus. Su licencia CC BY 4.0 facilita el uso academico y comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 278.050.569 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-RoBERTa); en el ejemplo de uso se trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un encoder transformer de 12 capas con atencion bidireccional y vocabulario SentencePiece multilingue. Sobre la representacion del token especial [CLS] se anade una capa lineal que proyecta a las nueve etiquetas de emocion, y la salida se interpreta con una funcion sigmoide independiente por etiqueta, lo que convierte la tarea en clasificacion multi-etiqueta en lugar de softmax excluyente. Los pesos se almacenan en float16.

El ajuste fino se realizo sobre el corpus x-enVENT (Troiano, Oberlander, Wegge y Klinger, 2022), un conjunto de descripciones de eventos en ingles con anotaciones de emociones y appraisals especificos del experimentador. La model card indica una semilla de entrenamiento (seed 13) y un macro-F1 de validacion de 0.478. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un clasificador supervisado, el entrenamiento es de tipo supervisado con funcion de perdida de entropia cruzada binaria por etiqueta. Los umbrales de decision fueron ajustados por etiqueta: anger 0.50, disgust 0.50, fear 0.25, joy 0.50, sadness 0.65, surprise 0.25, shame_guilt 0.30, trust 0.50 y none 0.25.

## Capacidades

- Clasificacion multi-etiqueta de emociones en textos cortos en ingles: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.
- Prediccion con probabilidades calibradas por etiqueta y umbrales ajustados, accesibles mediante el fichero card.json del repositorio.
- Fallback a la etiqueta mas probable cuando ninguna supera su umbral, garantizando al menos una prediccion.
- Procesamiento de lotes de textos con truncamiento configurable (256 tokens en el ejemplo de la model card, hasta 512 por arquitectura).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles pese a partir de un modelo base multilingue; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Anotacion asistida de corpus emocionales: el modelo pre-etiqueta descripciones de eventos en ingles con las nueve emociones y sus probabilidades, acelerando el trabajo de anotadores humanos que revisan y corrigen las predicciones.
- Analisis de opiniones y resenas: clasificar resenas de productos o servicios en ingles para detectar emociones como joy, anger o trust y agregarlas por segmento de cliente.
- Monitorizacion de redes sociales: procesar publicaciones cortas en ingles para detectar senales de fear, sadness o shame_guilt en campanas de salud mental o gestion de crisis.
- Investigacion en psicologia y linguistica: estudiar la relacion entre appraisals y emociones en descripciones de eventos, usando las probabilidades por etiqueta como variables continuas.
- Filtrado de contenido en foros y comunidades: identificar mensajes con carga emocional negativa (anger, disgust) para priorizar moderacion humana.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas debiles de emocion sobre grandes volumenes de texto en ingles que alimenten modelos posteriores o sistemas de recomendacion sensible al tono.
- Analisis de encuestas abiertas: procesar respuestas de texto libre en ingles y agregar el perfil emocional por cohorte o pregunta.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 en validacion | 0.478 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento reportado es el macro-F1 de validacion de 0.478 sobre el corpus x-enVENT.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.6 GB en float16 (278 M de parametros), alrededor de 1.1 GB en float32; con cuantizacion a int8 se reduce a unos 0.3 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Tambien es viable en CPU para lotes pequenos.
- Cabe holgadamente en GPU consumer, incluso en tarjetas con 4 GB de VRAM.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el repo incluye el tag text-embeddings-inference y endpoints_compatible), ONNX Runtime y servidores de inferencia compatibles con la API de transformers. No se documenta soporte nativo para llama.cpp u Ollama, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-x-envent-experiencer | 278 M | 512 tokens | Clasificacion multi-etiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingue (no ajustado a emociones) | MIT | Hugging Face |
| Modelos de emocion basados en RoBERTa base (familia GoEmotions) | ~125 M | 512 tokens | Clasificacion multi-etiqueta de emociones (en) | variable | Hugging Face |

La comparativa con alternativas especificas de clasificacion emocional no puede completarse con datos verificados en la informacion disponible; los modelos de la familia GoEmotions se citan como categoria general y no se dispone de sus cifras concretas en este contexto. El modelo se distingue por su anotacion a nivel de evento con perspectiva de experimentador y por publicar umbrales ajustados por etiqueta en card.json.

## Limitaciones y advertencias

- Rendimiento moderado: el macro-F1 de validacion de 0.478 indica que la clasificacion es ruidosa, especialmente en etiquetas poco frecuentes o ambiguas; no debe usarse como unico criterio en decisiones sensibles.
- Solo ingles: aunque el modelo base es multilingue, el ajuste fino se realizo unicamente sobre datos en ingles y no se documenta rendimiento en otros idiomas.
- Riesgo de alucinacion de etiquetas: al aplicar umbrales bajos en algunas emociones (fear y surprise a 0.25, shame_guilt a 0.30, none a 0.25), pueden aparecer falsos positivos en textos ambiguos.
- Sesgos del corpus: el modelo hereda los sesgos de anotacion y de dominio del corpus x-enVENT, centrado en descripciones de eventos; puede generalizar mal a otros generos como dialogos o textos largos.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; es obligatorio citar los papers de los corpus de entrenamiento indicados en la model card.
- Longitud limitada: textos superiores a 512 tokens deben truncarse, lo que puede perder informacion emocional relevante en documentos largos.
- No es un modelo generativo: no soporta instrucciones, tool calling ni razonamiento multi-paso; su unico uso previsto es la clasificacion.
- Fecha de creacion futura en los metadatos (2026), lo que sugiere que el repositorio puede ser reciente o tener metadatos inconsistentes; conviene verificar la version antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-x-envent-experiencer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Portal emotionanalysis.de: https://www.emotionanalysis.de/
- Paper del corpus x-enVENT: Troiano, Oberlander, Wegge, Klinger (2022). x-enVENT: A Corpus of Event Descriptions with Experiencer-specific Emotion and Appraisal Annotations. LREC.
