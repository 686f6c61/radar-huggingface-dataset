# bamnlp/emotionhub-deberta-v3-base-full-emotion-channels-experiencer

## Resumen

EmotionHub DeBERTa-v3-base (experiencer) es un clasificador de emociones multi-etiqueta en ingles desarrollado por BamNLP (Universidad de Bamberg). Se trata de un ajuste fino del modelo base microsoft/deberta-v3-base, un transformer encoder de 184 millones de parametros, orientado a la deteccion de ocho emociones en textos narrativos, concretamente en fan fiction. El modelo forma parte de la plataforma emotionanalysis.de y resuelve el problema de la anotacion automatica de canales emocionales en corpus literarios.

La particularidad del modelo es que trabaja en regimen multi-etiqueta: cada texto recibe una probabilidad independiente por emocion (mediante sigmoide sobre los logits) y se activa una etiqueta cuando supera un umbral afinado especificamente por emocion. Las ocho etiquetas cubren el conjunto compartido de emotionanalysis.de (anger, disgust, fear, joy, sadness, surprise, trust, anticipation), es decir, el modelo de ocho emociones basicas de Plutchik.

Es relevante para investigadores en NLP literario y analisis de narrativa que necesiten etiquetar emociones a escala en corpus de ficcion. Su rendimiento es modesto (macro-F1 de validacion de 0,363), lo que refleja la dificultad intrinseca de la tarea multi-etiqueta en texto narrativo, y conviene interpretarlo como una herramienta de anotacion asistida mas que como un clasificador de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3, disentangled attention) |
| Parametros totales | 184.428.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card usa max_length=256 en el ejemplo de inferencia) |
| Tipos de cuantizacion | pesos publicados en float16; cuantizacion adicional no documentada |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto multi-etiqueta (8 emociones) |
| Modelo base | microsoft/deberta-v3-base |
| Tamano del repositorio | 0,4 GB |
| Umbrales por emocion | anger 0,30; disgust 0,10; fear 0,55; joy 0,60; sadness 0,15; surprise 0,30; trust 0,40; anticipation 0,40 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de microsoft/deberta-v3-base, un encoder basado en DeBERTa-v3 con atencion disentangled y embeddings de posicion relativos. La cabeza de clasificacion es una capa lineal sobre el token de representacion del encoder con ocho salidas, una por emocion, y la funcion de perdida implicita es de tipo sigmoide binaria independiente por etiqueta (multi-label), dado que la inferencia aplica sigmoid sobre los logits.

El entrenamiento se realizo sobre el corpus "Emotion channels in fan fiction (experiencer)" de Kim y Klinger (2019), presentado en el Storytelling Workshop. La model card indica que se entreno con semilla 13 y que los pesos se publican en float16. Los umbrales de decision fueron afinados por emocion y se distribuyen en el fichero card.json del repositorio. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo poco habitual en un encoder de clasificacion.

## Capacidades

- Clasificacion de texto multi-etiqueta: asigna una probabilidad independiente a cada una de las ocho emociones (anger, disgust, fear, joy, sadness, surprise, trust, anticipation).
- Deteccion de emociones multiples simultaneas en un mismo texto, gracias al regimen multi-label con umbrales por etiqueta.
- Procesamiento de texto en ingles, orientado a narrativa y ficcion.
- Fallback integrado: si ninguna emocion supera su umbral, el modelo devuelve la emocion mas probable (argmax), tal como se documenta en el ejemplo de uso.
- Compatible con la libreria transformers y con text-embeddings-inference (tag endpoints_compatible).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito; es exclusivamente un clasificador.

## Casos de uso

- Anotacion asistida de corpus literarios: etiquetar automaticamente pasajes de fan fiction con emociones para estudios de narrativa computacional, usando los umbrales afinados para equilibrar precision y cobertura por emocion.
- Analisis de arcos emocionales: procesar capitulos completos en fragmentos de hasta 256 tokens y agregar las probabilidades por emocion para trazar la evolucion emocional de una historia.
- Investigacion en psicologia y humanidades digitales: estudiar la distribucion de emociones basicas (modelo de Plutchik) en grandes volumenes de texto de ficcion sin anotacion manual.
- Filtrado y moderacion de contenido narrativo: detectar pasajes con alta probabilidad de emociones negativas (fear, anger, disgust) para revision editorial o sistemas de advertencia de contenido.
- Enriquecimiento de metadatos en plataformas de ficcion: generar etiquetas emocionales por capitulo o relato para sistemas de recomendacion y busqueda semantica.
- Baseline en experimentos de NLP: servir como referencia reproducible (semilla 13, umbrales publicados) para comparar nuevos modelos de analisis emocional en dominios narrativos.
- Preprocesamiento para pipelines de analisis de sentimiento a nivel de emocion: complementar clasificadores de polaridad con informacion emocional mas granular en textos en ingles.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0,363 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento reportado por el autor es el macro-F1 de validacion de 0,363.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float16 para los pesos; con activaciones y batch pequeno, menos de 2 GB en la mayoria de configuraciones.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para volumenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesamiento por lotes a gran escala; para uso individual basta una GPU de gama media.
- Opciones de despliegue: transformers (referencia oficial), text-embeddings-inference (tag endpoints_compatible), y en general cualquier runtime compatible con safetensors y arquitectura DeBERTa-v3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un encoder de 184 M de parametros con entradas de 256 tokens, se espera un throughput alto en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-emotion-channels-experiencer | 184 M | no disponible | Clasificacion multi-etiqueta de 8 emociones en ingles | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens (modelo base) | Modelo base, sin cabeza de clasificacion | MIT | Hugging Face |
| Alternativas especificas de clasificacion emocional | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados comparativos con otros clasificadores de emociones, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Rendimiento modesto: el macro-F1 de validacion de 0,363 indica una precision limitada, especialmente en un regimen multi-etiqueta con ocho clases; no es adecuado como unico sistema de decision en produccion sin revision humana.
- Dominio restringido: entrenado sobre fan fiction (corpus de Kim y Klinger, 2019); su comportamiento en otros generos o en texto no narrativo puede degradarse.
- Solo ingles: no soporta otros idiomas.
- Riesgo de sesgo: al derivar de un corpus literario concreto, puede reflejar los sesgos de genero, tema y estilo de ese corpus.
- Riesgo de falsos positivos y negativos: los umbrales afinados por emocion (por ejemplo, disgust 0,10 frente a joy 0,60) implican comportamientos muy distintos por etiqueta; un uso sin los umbrales de card.json cambia sustancialmente los resultados.
- Limitacion de contexto: el ejemplo oficial trunca a 256 tokens; textos mas largos deben fragmentarse y agregarse, lo que puede perder informacion emocional global.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar los papers de los corpus de entrenamiento segun indica el autor.
- No apto para tareas generativas, de razonamiento, codigo o vision: es exclusivamente un clasificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-emotion-channels-experiencer
- Plataforma emotionanalysis.de: https://www.emotionanalysis.de/
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus de entrenamiento: Kim, Klinger (2019). An Analysis of Emotion Communication Channels in Fan-Fiction: Towards Emotional Storytelling. Storytelling Workshop (referencia citada en la model card; enlace directo no disponible en la informacion proporcionada).
