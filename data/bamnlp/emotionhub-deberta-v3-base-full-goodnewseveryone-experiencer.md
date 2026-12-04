# bamnlp/emotionhub-deberta-v3-base-full-goodnewseveryone-experiencer

## Resumen

EmotionHub DeBERTa-v3-base (variante GoodNewsEveryone, rol *experiencer*) es un clasificador de emociones multietiqueta en inglés desarrollado por BamNLP, el grupo de investigación en procesamiento del lenguaje natural de la Universidad de Bamberg. Se construye mediante ajuste fino supervisado de `microsoft/deberta-v3-base` sobre el corpus GoodNewsEveryone (Bostan, Kim y Klinger, 2020), un conjunto de titulares de noticias anotados con emociones, roles semánticos y percepción del lector.

El modelo resuelve una tarea de clasificación multietiqueta: en lugar de asignar una única emoción a un texto, emite una probabilidad independiente por cada una de las doce etiquetas (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, love including like, positive anticipation including optimism y pride), aplicando umbrales ajustados por etiqueta. Esto permite detectar emociones simultáneas o mixtas en titulares breves, un escenario frecuente en análisis de medios y monitorización de opinión.

Con 184,4 millones de parámetros y pesos en float16, es un modelo compacto y desplegable en hardware modesto, pensado para inferencia de bajo coste en pipelines de análisis de texto. Su relevancia actual reside en la disponibilidad de umbrales calibrados y de una salida multietiqueta interpretable, aunque su validación macro-F1 de 0,372 sobre el conjunto de validación indica un rendimiento moderado que conviene contextualizar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2 / DeBERTa-v3-base), clasificación de secuencias |
| Parametros totales | 184.431.372 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; la model card usa truncación a 256 tokens en el ejemplo de uso |
| Tipos de cuantizacion | pesos publicados en float16; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `microsoft/deberta-v3-base`, un transformer encoder con atención desenredada (disentangled attention) y embeddings relativos de posición, adaptado a clasificación de secuencias con una cabeza lineal que produce doce logits, uno por etiqueta. La activación es sigmoide (no softmax), lo que convierte la tarea en clasificación multietiqueta independiente: cada emoción recibe una probabilidad propia.

El entrenamiento se realizó sobre el corpus GoodNewsEveryone en su variante *experiencer* (la emoción experimentada por el lector), con semilla 13, según indica la model card. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (poco probables en un ajuste fino de clasificación). La innovación práctica destacable es la publicación de umbrales por etiqueta ajustados (por ejemplo, 0,15 para *love* y 0,70 para *trust*), que compensan el desequilibrio de clases del corpus y permiten calibrar la precisión y el recall por emoción sin reentrenar.

## Capacidades

- Clasificación multietiqueta de emociones en textos cortos en inglés, con una probabilidad independiente por etiqueta.
- Detección de emociones mixtas o simultáneas gracias a la activación sigmoide y a los umbrales por etiqueta.
- Doce etiquetas: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, love including like, positive anticipation including optimism y pride.
- Salida interpretable: probabilidades calibradas con umbrales ajustados y regla de respaldo (si ninguna etiqueta supera su umbral, se devuelve la más probable).
- Integración con la librería `transformers` y compatibilidad con Text Embeddings Inference y endpoints.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento explícito: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al inglés; no se documenta cobertura de otros idiomas.

## Casos de uso

- Análisis de titulares de prensa: clasificar titulares de medios en tiempo real para medir la carga emocional de la cobertura, aprovechando que el modelo se entrenó precisamente sobre titulares de noticias.
- Monitorización de reputación de marca: procesar menciones y reseñas cortas en inglés para detectar emociones negativas (anger, disgust, fear) y activar alertas cuando la probabilidad supere el umbral correspondiente.
- Análisis de sentimiento matizado en redes sociales: sustituir clasificadores binarios positivo/negativo por una salida multietiqueta que distingue, por ejemplo, *trust* de *joy* o *pride* de *positive anticipation*.
- Moderación de contenido asistida: usar las probabilidades de emociones como señal auxiliar para priorizar la revisión humana de comentarios con alta carga de *anger* o *disgust*.
- Investigación en psicología y comunicación: etiquetar corpus de texto con emociones del lector para estudios empíricos, con umbrales documentados y reproducibles.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas emocionales débiles sobre grandes volúmenes de texto inglés antes de una anotación humana, dado el bajo coste de inferencia del modelo.
- Análisis de encuestas abiertas: clasificar respuestas cortas en inglés para segmentar la opinión de usuarios por perfil emocional y priorizar casos de insatisfacción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0,372 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros clasificadores de emociones. El único dato de rendimiento documentado es el macro-F1 de validación de 0,372, que debe interpretarse con cautela: un macro-F1 bajo en un problema multietiqueta con doce clases y fuerte desequilibrio refleja en parte la dificultad de las clases minoritarias.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,4-0,6 GB para los pesos, más memoria para activaciones; en la práctica cabe en cualquier GPU con 2 GB o más.
- Cabe en GPU de consumo: GTX 1650, RTX 3050, RTX 4060, RTX 4090 y similares; también es viable en CPU para lotes pequeños.
- GPU recomendadas para alto throughput: A100, H100, L4 o T4 para servir lotes grandes mediante Text Embeddings Inference o TGI.
- Opciones de despliegue: `transformers` (PyTorch), Text Embeddings Inference, endpoints compatibles de Hugging Face; al ser un encoder de clasificación, no aplica el despliegue típico de modelos generativos con vLLM u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo (184 M de parámetros) se espera una latencia de milisegundos por lote en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-goodnewseveryone-experiencer | 184,4 M | no disponible (ejemplo a 256 tokens) | Clasificación multietiqueta de emociones (12 etiquetas) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M (aprox.) | 512 tokens | Modelo base de propósito general | MIT | Hugging Face |
| Clasificadores GoEmotions basados en BERT/RoBERTa | variable (110-355 M) | 512 tokens | Clasificación multietiqueta de emociones (27-28 etiquetas) | variable según autor | Hugging Face |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada. Frente al modelo base, esta variante añade la cabeza de clasificación y los umbrales calibrados; frente a los clasificadores entrenados sobre GoEmotions, la diferencia principal es el corpus de entrenamiento (titulares de noticias frente a comentarios de Reddit) y el conjunto de etiquetas.

## Limitaciones y advertencias

- Rendimiento moderado: el macro-F1 de validación de 0,372 sugiere que las clases minoritarias se detectan con dificultad; conviene validar el modelo sobre el dominio objetivo antes de usarlo.
- Sesgos del corpus: entrenado sobre titulares de noticias en inglés, puede generalizar mal a otros registros (conversación, texto técnico, redes sociales).
- Riesgo de falsos positivos y negativos derivado de los umbrales ajustados; los umbrales publicados están optimizados para el conjunto de validación del corpus y pueden no transferirse a otros datos.
- Solo inglés: no se documenta soporte para otros idiomas, por lo que su uso en castellano no está validado.
- Etiquetas compuestas y ambiguas (*love including like*, *positive anticipation including optimism*) que agrupan conceptos distintos y pueden reducir la granularidad.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar los papers de los corpus de entrenamiento según indica la model card.
- Modelo con muy pocas descargas y sin likes en el momento de la consulta: ecosistema de validación externa limitado.
- No es un modelo generativo: no debe usarse para generar texto, razonar ni responder preguntas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-goodnewseveryone-experiencer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Plataforma de análisis de emociones: https://www.emotionanalysis.de/
- Paper del corpus: Bostan, Kim y Klinger (2020), GoodNewsEveryone: A Corpus of News Headlines Annotated with Emotions, Semantic Roles, and Reader Perception, LREC.
