# bamnlp/emotionhub-deberta-v3-base-emotion-channels-experiencer

## Resumen

Este modelo es un clasificador de emociones multi-etiqueta desarrollado por el grupo BamNLP de la Universidad de Bamberg (Alemania), disponible en Hugging Face bajo el identificador `bamnlp/emotionhub-deberta-v3-base-emotion-channels-experiencer`. Forma parte de la colección de modelos de emotionanalysis.de y está especializado en detectar el canal emocional del "experiencer" (el personaje que experimenta la emoción) en textos de fan fiction, siguiendo la línea de investigación sobre canales de comunicación emocional en narrativa de Kim y Klinger (2019).

El modelo se basa en la arquitectura DeBERTa-v3-base de Microsoft, afinada para clasificación de texto con siete emociones: anger, disgust, fear, joy, sadness, surprise y trust. A diferencia de un clasificador multi-clase tradicional, emite una probabilidad independiente por emoción mediante una función sigmoide sobre los logits, y aplica umbrales ajustados por emoción para decidir cuáles se activan.

Su relevancia radica en el análisis emocional de textos narrativos en inglés, una tarea útil para estudios de computación afectiva, análisis literario computacional y minería de texto en ficción. El modelo reporta un macro-F1 de validación de 0,374, un valor modesto que refleja la dificultad intrínseca de la tarea de detección de emociones en texto narrativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-base (transformer) para clasificacion de secuencias |
| Parametros totales | 184.427.527 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa max_length=256 tokens) |
| Tipos de cuantizacion | float16 (pesos del repositorio) |
| Idiomas soportados | Ingles |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-base, una variante del transformer DeBERTa que mejora BERT mediante mecanismos de atencion disociada (disentangled attention) y preentrenamiento con reemplazo de tokens electra-style (ELECTRA-style pretraining). Sobre este backbone se anade una cabeza de clasificacion con siete salidas, una por emocion.

El entrenamiento se realizo sobre el corpus "Emotion channels in fan fiction (experiencer)", descrito en el articulo de Kim y Klinger (2019) presentado en el Storytelling Workshop. Este corpus anota las emociones del personaje que las experimenta (canal experiencer) en textos de fan fiction. La salida es multi-etiqueta: se aplica una sigmoide sobre los logits para obtener una probabilidad por emocion, y se predice una emocion si su probabilidad supera un umbral ajustado individualmente (anger 0,15; disgust 0,20; fear 0,60; joy 0,60; sadness 0,45; surprise 0,20; trust 0,20). Si ninguna emocion supera su umbral, se devuelve la mas probable. La semilla de entrenamiento documentada es 13.

## Capacidades

- Clasificacion multi-etiqueta de siete emociones en ingles: anger, disgust, fear, joy, sadness, surprise y trust.
- Salida de probabilidad independiente por emocion (sigmoid sobre logits), lo que permite activar varias emociones simultaneas para un mismo texto.
- Umbrales ajustados por emocion y proporcionados en el archivo card.json del repositorio, con logica de respaldo hacia la emocion mas probable.
- Integracion directa con la libreria transformers de Hugging Face (AutoModelForSequenceClassification y AutoTokenizer).
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face (endpoints_compatible).

No es un modelo generativo: no produce texto, no razona, no genera codigo y no soporta tool calling, agentes ni modos de razonamiento extendido.

## Casos de uso

- Analisis emocional de narrativa en ingles: clasificar que emociones experimenta el personaje en fragmentos de fan fiction o relatos, tarea para la que fue entrenado especificamente.
- Estudios de computacion afectiva sobre literatura: construir corpus anotados emocionalmente a gran escala para investigacion en analisis literario computacional, citando el corpus de Kim y Klinger (2019).
- Anotacion automatica de emociones en pipelines de NLP: integrar el clasificador como componente de un pipeline de extraccion de rasgos emocionales en textos narrativos.
- Visualizacion de arcos emocionales en historias: mapear la evolucion de las siete emociones a lo largo de capitulos o escenas para dashboard de analisis narrativo.
- Filtrado y recomendacion de contenido por tono emocional: indexar textos de ficcion segun su perfil emocional para sistemas de busqueda o recomendacion.
- Investigacion reproducible: replicar o extender los experimentos del articulo original gracias a la publicacion abierta de pesos bajo CC BY 4.0 y a la inclusion de umbrales y semilla de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validacion) | 0,374 |

No se han publicado en la informacion disponible comparaciones con otros modelos ni resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), algo esperable dado que se trata de un clasificador de tarea especifica y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: con 184,4 millones de parametros en float16, el modelo ocupa aproximadamente 0,4 GB; inferir en GPU requiere menos de 1 GB de VRAM. En float32 son unos 0,8 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se necesita hardware especializado (una RTX 3060, T4 o superior sobra con diferencia). Tambien es viable su ejecucion en CPU.
- Consumer GPUs: cabe comodamente en cualquier GPU de consumo con 2 GB de VRAM o mas.
- Despliegue: compatible con la libreria transformers (PyTorch), con text-embeddings-inference y con los endpoints de inferencia de Hugging Face. No hay informacion sobre soporte nativo en vLLM, llama.cpp, Ollama o TGI; al ser un modelo de clasificacion basado en transformers, la via mas directa es transformers o TEI.
- Latencia y throughput: no disponible. Al tratarse de un encoder de ~184M de parametros con secuencias cortas (256 tokens en el ejemplo), la latencia por texto es tipicamente de milisegundos en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tarea | Base | Etiquetas | Licencia |
|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-emotion-channels-experiencer | Clasificacion multi-etiqueta de emociones (canal experiencer, fan fiction) | DeBERTa-v3-base | 7 (anger, disgust, fear, joy, sadness, surprise, trust) | CC BY 4.0 |
| j-hartmann/emotion-english-distilroberta-base | Clasificacion de emociones (texto general) | DistilRoBERTa | 7 (anger, disgust, fear, joy, neutral, sadness, surprise) | no disponible |
| SamLowe/roberta-base-go_emotions | Clasificacion multi-etiqueta de emociones (GoEmotions) | RoBERTa-base | 28 emociones + neutral | no disponible |

Frente a alternativas como el clasificador de j-hartmann (basado en DistilRoBERTa y entrenado sobre datos de texto general) o el modelo de SamLowe sobre GoEmotions (28 etiquetas, datos de Reddit), este modelo se distingue por su especializacion en narrativa de fan fiction y por distinguir el canal experiencer de la emocion, ademas de publicar umbrales ajustados por etiqueta. Sus datos de rendimiento no son directamente comparables con los de los otros modelos por la diferencia de corpus y de tarea.

## Limitaciones y advertencias

- Rendimiento modesto: el macro-F1 de validacion es 0,374, por lo que las predicciones deben tratarse como senales debidas y no como etiquetas fiables de forma individual; conviene validarlo en el dominio de destino antes de usarlo en produccion.
- Especializacion en dominio: fue entrenado unicamente con fan fiction en ingles; su comportamiento en otros generos (noticias, dialogo, texto tecnico) u otros idiomas no esta documentado y probablemente degrade.
- Solo ingles: no soporta otros idiomas.
- Multi-etiqueta con umbrales especificos: los umbrales (por ejemplo, fear 0,60 frente a anger 0,15) estan ajustados al corpus de entrenamiento; reutilizarlos en otro dominio puede desequilibrar la precision y la exhaustividad.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribucion y, segun la model card, se solicita citar los articulos de los corpus de entrenamiento (Kim y Klinger, 2019).
- Riesgo de sesgo: el corpus de fan fiction puede incorporar sesgos de genero, tema y estilo propios de esa comunidad de escritura; no hay analisis de sesgo publicado.
- Contexto de entrada limitado: el ejemplo oficial usa 256 tokens; textos mas largos deben truncarse o dividirse.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-emotion-channels-experiencer
- Sitio del proyecto: https://www.emotionanalysis.de/
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Corpus y paper de entrenamiento: Kim, E.; Klinger, R. (2019). "An Analysis of Emotion Communication Channels in Fan-Fiction: Towards Emotional Storytelling". Storytelling Workshop. (enlace no disponible en la informacion proporcionada)
