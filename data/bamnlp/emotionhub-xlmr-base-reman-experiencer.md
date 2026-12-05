# bamnlp/emotionhub-xlmr-base-reman-experiencer

## Resumen

EmotionHub XLM-R Base REMAN (experiencer) es un clasificador de emociones multi-etiqueta desarrollado por el grupo BamNLP de la Universidad de Bamberg (Alemania), en el marco del proyecto emotionanalysis.de. El modelo se basa en XLM-RoBERTa base de Meta (FacebookAI) y está afinado para detectar la presencia de ocho emociones en texto en inglés, distinguiendo además el rol semántico de "experiencer" (quién siente la emoción), siguiendo la metodología del corpus REMAN de Kim y Klinger (2018).

A diferencia de los clasificadores de emoción de etiqueta única, este modelo emite una probabilidad independiente por emoción mediante una función sigmoide sobre los logits, lo que permite que un mismo texto active varias emociones a la vez. Cada emoción tiene un umbral ajustado individualmente (publicado en `card.json`), lo que resulta especialmente útil en dominios como análisis de literatura, redes sociales o retroalimentación de usuarios donde las emociones mixtas son frecuentes.

Es relevante para desarrolladores que necesiten un componente ligero de análisis emocional: con 278 millones de parámetros y pesos en float16 (0,6 GB), es desplegable incluso en hardware modesto y se integra directamente con la librería `transformers` de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa base con cabeza de clasificación multi-etiqueta (sigmoide por emoción) |
| Parámetros totales | 278.049.800 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de XLM-RoBERTa; el ejemplo de uso emplea max_length=256) |
| Tipos de cuantización | float16 (pesos publicados); sin cuantizaciones adicionales publicadas |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un encoder transformer multinacional preentrenado con aprendizaje enmascarado sobre 2,5 TB de texto en 100 idiomas, al que se añade una cabeza de clasificación con una salida por emoción. En la inferencia se aplica una sigmoide independiente sobre cada logit, de modo que cada emoción (ira, asco, miedo, alegría, tristeza, sorpresa, confianza y "none") obtiene su propia probabilidad. Un texto se etiqueta con una emoción si esta supera su umbral ajustado; si ninguna la supera, se asigna la más probable. Los umbrales ajustados son: anger 0,45; disgust 0,60; fear 0,60; joy 0,65; sadness 0,15; surprise 0,50; trust 0,15; none 0,15.

El afinado se realizó sobre el corpus REMAN en su variante "experiencer", presentado por Kim y Klinger (2018) en COLING ("Who Feels What and Why? Annotation of a Literature Corpus with Semantic Roles of Emotions"). REMAN anota emociones en texto literario distinguiendo roles semánticos como el experimentador (quién experimenta la emoción) y el estímulo (qué la provoca). En esta variante, el modelo se centra en detectar las emociones del experimentador. La semilla de entrenamiento documentada es 13. No se dispone de detalles sobre el número de pasos de entrenamiento, el optimizador ni el tamaño exacto del subconjunto utilizado. La validación reporta un macro-F1 de 0,501.

## Capacidades

- Clasificación de emociones multi-etiqueta en inglés: hasta ocho emociones simultáneas por texto (anger, disgust, fear, joy, sadness, surprise, trust, none).
- Salida probabilística por emoción mediante sigmoide, con umbrales ajustados y publicados en `card.json`, lo que permite recalibrar la sensibilidad de cada etiqueta según el caso de uso.
- Garantía de salida: si ninguna emoción supera su umbral, el modelo devuelve la más probable, evitando resultados vacíos.
- Compatibilidad con la librería `transformers` de Hugging Face y con `text-embeddings-inference` (según los tags del repositorio), lo que facilita el despliegue en endpoints.
- Manejo de textos de hasta 256 tokens en el ejemplo oficial, con truncado y padding por lotes.
- No soporta generación de texto, razonamiento, código, visión, audio ni tool calling: es un clasificador de texto puro.

## Casos de uso

- Análisis emocional de textos literarios y narrativa: al estar entrenado sobre REMAN, un corpus de literatura, es especialmente adecuado para estudiar qué emociones experimentan los personajes en novelas, relatos o guiones, un caso de uso directamente alineado con sus datos de entrenamiento.
- Monitorización de sentimiento y emoción en redes sociales: el formato multi-etiqueta permite detectar mensajes con emociones mixtas (por ejemplo, tristeza y sorpresa a la vez) que un clasificador de etiqueta única perdería.
- Análisis de reseñas y feedback de usuarios: clasificación de opiniones de productos o servicios para priorizar incidencias asociadas a emociones de alta intensidad como ira o asco, ajustando los umbrales según la sensibilidad deseada.
- Filtrado de contenido y moderación: detección de comentarios con ira o asco por encima de un umbral configurable para escalar a revisión humana en flujos de moderación.
- Enriquecimiento de dashboards de analítica de marca: integración en pipelines ETL que agregan emociones por campaña, producto o periodo, usando los umbrales de `card.json` como configuración versionable.
- Investigación en NLP afectivo: punto de partida reproducible (semilla 13, umbrales publicados, corpus citado) para experimentos sobre detección de emociones y roles semánticos como el de experimentador.
- Clasificación por lotes de grandes volúmenes de texto: su tamaño reducido (278 M de parámetros, 0,6 GB en float16) permite procesar lotes de miles de documentos en una sola GPU de consumo.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Macro-F1 (validación, multi-etiqueta) | 0,501 |

No se han publicado comparaciones con otros modelos en la información disponible. El macro-F1 de 0,501 corresponde a la tarea multi-etiqueta sobre el corpus REMAN (variante experiencer), una tarea de por sí difícil por la subjetividad de la anotación y el desequilibrio entre etiquetas; debe interpretarse en ese contexto y no compararse directamente con macro-F1 de tareas de clasificación binaria o de etiqueta única.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 0,6 GB para los pesos en float16, más la sobrecarga de activaciones; una GPU con 4 GB de VRAM es más que suficiente.
- Cabe en GPU de consumo sin problema: cualquier GPU moderna (por ejemplo, una GTX 1660, RTX 3060 o RTX 4090) lo ejecuta con holgura; también es viable en CPU, dado que es un encoder de 278 M de parámetros.
- No requiere A100 ni H100: el modelo es pequeño y las cargas de trabajo típicas (lotes de 32-256 secuencias de 256 tokens) se procesan cómodamente en hardware de entrada.
- Despliegue: vía `transformers` (PyTorch) con el código de ejemplo de la model card; compatible con `text-embeddings-inference` y con los endpoints de Hugging Face (tag `endpoints_compatible`). No hay pesos GGUF publicados, por lo que llama.cpp u Ollama no son rutas directas sin conversión.
- Latencia y throughput: no disponible; al ser un encoder de tamaño base, se esperan latencias de pocos milisegundos por texto en GPU, pero no hay cifras oficiales publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Etiquetas | Idiomas | Licencia |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-reman-experiencer | 278 M (XLM-R base) | Emoción multi-etiqueta (rol experiencer) | 8 | en | CC BY 4.0 |
| j-hartmann/emotion-english-distilroberta-base | ~82 M (DistilRoBERTa) | Emoción de etiqueta única (7 clases + neutral) | 7 | en | no disponible |
| SamLowe/roberta-base-go_emotions | ~125 M (RoBERTa base) | Emoción multi-etiqueta (28 etiquetas de GoEmotions) | 28 | en | no disponible |

En comparación con alternativas como emotion-english-distilroberta-base (etiqueta única, más ligero) o roberta-base-go_emotions (multi-etiqueta con 28 etiquetas de Reddit), este modelo se distingue por estar entrenado sobre texto literario anotado con roles semánticos (REMAN), lo que lo hace preferible para dominios narrativos, aunque con un repertorio emocional más reducido y un macro-F1 de validación de 0,501. Los datos de rendimiento de los modelos alternativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo en inglés: aunque el modelo base es XLM-RoBERTa (multilingüe), no hay garantías de rendimiento en otros idiomas y la model card declara únicamente "en".
- Macro-F1 de validación de 0,501: el rendimiento es moderado, reflejo de la dificultad intrínseca de la anotación emocional en literatura; conviene esperar errores sustanciales y calibrar umbrales por dominio antes de producción.
- Sesgo de dominio: al entrenarse sobre REMAN (texto literario), el comportamiento en dominios como redes sociales, atención al cliente o noticias puede degradarse de forma significativa.
- Riesgo de alucinación en el sentido amplio no aplica (es un clasificador), pero sí de falsos positivos/negativos: los umbrales bajos de sadness, trust y none (0,15) hacen que estas etiquetas se activen con relativa facilidad.
- Etiqueta "none" incluida en el conjunto de salida: hay que filtrarla en el postprocesado si solo se desean emociones reales.
- Licencia CC BY 4.0: permite uso comercial, pero obliga a atribución al autor (BamNLP, Universidad de Bamberg) y la model card pide citar los papers de los corpora de entrenamiento (Kim y Klinger, 2018, COLING).
- Longitud de entrada limitada a 512 tokens (256 en el ejemplo oficial): textos largos deben segmentarse, lo que puede fragmentar emociones que dependen de contexto amplio.
- Peso del repositorio pequeño (0,6 GB) y muy pocas descargas (3 en el momento de la ficha): proyecto de investigación con adopción mínima; conviene validar en el dominio propio antes de confiar en él para producción.

## Enlaces

- Ficha del modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-reman-experiencer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Proyecto emotionanalysis.de (Universidad de Bamberg): https://www.emotionanalysis.de/
- Paper del corpus de entrenamiento: Kim, E. y Klinger, R. (2018). "Who Feels What and Why? Annotation of a Literature Corpus with Semantic Roles of Emotions". COLING 2018. https://aclanthology.org/C18-1171/
