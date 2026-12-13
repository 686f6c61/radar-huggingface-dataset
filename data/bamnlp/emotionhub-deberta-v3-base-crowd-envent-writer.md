# bamnlp/emotionhub-deberta-v3-base-crowd-envent-writer

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-crowd-envent-writer` es un clasificador multi-etiqueta de emociones en texto en inglés, desarrollado por el grupo BamNLP de la Universidad de Bamberg dentro del proyecto EmotionHub (emotionanalysis.de). Se trata de un ajuste fino (fine-tuning) del modelo encoder `microsoft/deberta-v3-base`, con 184,4 millones de parámetros, orientado a la detección simultánea de nueve categorías emocionales: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.

El modelo resuelve el problema del reconocimiento dimensional y categórico de emociones en textos, un paso previo habitual en análisis de opiniones, moderación de contenido, investigación en psicología computacional y sistemas de atención al cliente que necesitan detectar el estado afectivo del usuario. Frente a clasificadores de emoción de una sola etiqueta, emplea una formulación multi-etiqueta con umbrales calibrados por clase, lo que permite que un mismo texto active varias emociones a la vez (por ejemplo, sorpresa y alegría).

Es relevante porque forma parte de la familia EmotionHub, que unifica corpus heterogéneos de emociones en un formato común y publica clasificadores por corpus de entrenamiento. Este checkpoint concreto se ha entrenado sobre el subconjunto crowd-enVent (writer) del corpus de Troiano, Oberländer y Klinger (2023), y alcanza un macro-F1 de validación de 0,682. Su licencia CC BY 4.0 permite uso comercial con atribución, y su tamaño contenido lo hace desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base, atención disentangled con posición relativa) |
| Parametros totales | 184.429.065 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (límite nativo de DeBERTa-v3-base); la model card trunca a 256 en el ejemplo de uso |
| Tipos de cuantizacion | Pesos publicados en float16; compatible con cuantización dinámica int8 y GGUF vía conversión externa (no publicada por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 0,7 GB) |

## Arquitectura y entrenamiento

El modelo es un `DebertaV2ForSequenceClassification` con cabeza de clasificación de 9 salidas. DeBERTa-v3-base emplea atención disentangled, embeddings de posición relativa y una variante mejorada del mecanismo de atención respecto a DeBERTa original, con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención. La cabeza produce logits independientes por emoción, sobre los que se aplica una sigmoide para obtener una probabilidad por clase (formulación multi-etiqueta, no softmax).

El ajuste fino se realizó sobre el corpus crowd-enVent (variante writer) en formato unificado de EmotionHub, con semilla 13. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de la referencia al artículo de Troiano et al. (2023) sobre modelado dimensional de emociones con teorías de appraisal. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un clasificador encoder. Los umbrales de decisión están calibrados por clase y se distribuyen en el fichero `card.json` del repositorio: anger 0,50, disgust 0,85, fear 0,25, joy 0,10, sadness 0,85, surprise 0,45, shame_guilt 0,25, trust 0,10 y none 0,50.

## Capacidades

- Clasificación multi-etiqueta de emociones en inglés con nueve categorías: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.
- Salida de probabilidades independientes por emoción mediante sigmoide sobre los logits, con umbrales ajustados por clase.
- Fallback al argmax cuando ninguna emoción supera su umbral, garantizando siempre al menos una predicción.
- Procesamiento por lotes con padding y truncamiento configurables (ejemplo a 256 tokens).
- Integración nativa con `transformers` y con Text Embeddings Inference (tag `text-embeddings-inference`), lo que permite servirlo como endpoint compatible.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio: es un clasificador encoder puro.
- Capacidad multilingüe limitada al inglés; no se declara soporte para otras lenguas.

## Casos de uso

- Moderación de contenido en foros y redes: clasificar mensajes en busca de anger, disgust o shame_guilt para priorizar revisión humana, aprovechando la formulación multi-etiqueta para detectar combinaciones de emociones negativas.
- Análisis de opiniones de clientes: procesar reseñas o tickets para extraer el perfil emocional (por ejemplo, joy + trust frente a sadness + anger) y enrutar según la intensidad afectiva.
- Atención al cliente automatizada: enriquecer cada conversación con etiquetas emocionales que permitan escalar a un agente humano cuando predominen fear o anger, con latencia baja gracias al tamaño de 184 M de parámetros.
- Investigación en psicología computacional: replicar o extender el corpus crowd-enVent aplicando el clasificador a nuevos textos con la misma taxonomía de nueve emociones y umbrales documentados.
- Monitorización de salud mental en textos: señalar fragmentos con sadness o shame_guilt elevados como señal para revisión profesional, siempre como herramienta de triaje y nunca como diagnóstico.
- Análisis de discurso en medios: clasificar titulares y artículos por carga emocional (surprise, fear, trust) para estudios de framing, procesando grandes volúmenes en lote con GPU de gama media.
- Enriquecimiento de datasets para entrenamiento de LLM: generar etiquetas emocionales sobre corpus no anotados que sirvan como señal auxiliar en tareas de generación condicionada por emoción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validación) | 0,682 |
| Conjunto de evaluación | Validación del corpus crowd-enVent (writer), semilla 13 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; son benchmarks orientados a modelos generativos y no aplican a un clasificador encoder.

## Requisitos de hardware

- VRAM estimada en float16: en torno a 0,4 GB para los pesos, más activaciones; con lotes de 32 secuencias de 256 tokens, aproximadamente 1-2 GB.
- VRAM estimada en float32: alrededor de 0,8 GB para pesos; 2-3 GB con lotes moderados.
- GPU recomendadas: cualquier GPU con al menos 4 GB, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100; el modelo cabe holgadamente en todas ellas.
- Cabe en GPU de consumo: sí, incluso en iGPU con suficiente memoria compartida y en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (PyTorch), Text Embeddings Inference (TGI) para endpoints compatibles, ONNX Runtime y cuantización dinámica int8; no se publican pesos GGUF, aunque la conversión a llama.cpp es viable para DeBERTa-v3.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo, se espera un throughput de varios cientos a miles de secuencias por segundo en A100 con lotes grandes, y de decenas a cientos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-crowd-envent-writer | 184 M | 512 | Clasificación multi-etiqueta de 9 emociones (en) | CC BY 4.0 | Macro-F1 0,682 en validación |
| bamnlp/emotionhub-deberta-v3-base-* (otros corpus) | 184 M | 512 | Clasificación de emociones (en) | CC BY 4.0 | Misma familia, distinto corpus de entrenamiento; rendimiento no disponible aquí |
| j-hartmann/emotion-english-distilroberta-base | 82 M | 512 | Clasificación de 7 emociones (en) | MIT | Modelo popular en Hugging Face; más pequeño, sin umbrales por clase documentados |
| SamLowe/roberta-base-go_emotions | 125 M | 512 | Clasificación multi-etiqueta de 28 emociones (en) | MIT | Taxonomía GoEmotions de Google; más clases y mayor granularidad |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un corpus concreto de anotación crowdsourced, puede heredar sesgos demográficos y culturales de los anotadores.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y negativos en las etiquetas; la formulación multi-etiqueta con umbrales bajos (joy y trust a 0,10) puede producir activaciones espurias.
- Limitación de idioma: solo inglés; el rendimiento en otros idiomas no está validado y probablemente sea deficiente.
- Limitación de contexto: truncamiento a 512 tokens como máximo; textos largos pierden información y el ejemplo de la model card trunca a 256.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es obligatorio citar los artículos de los corpus de entrenamiento (Troiano et al., 2023) además de la licencia.
- Caveat de producción: los umbrales están calibrados para este corpus y pueden no transferirse a otros dominios; conviene recalibrarlos sobre datos propios antes de desplegar.
- Advertencia ética: no debe usarse para diagnóstico clínico de estados emocionales ni para decisiones automatizadas de alto impacto sobre personas.
- Madurez: el repositorio tiene 24 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-crowd-envent-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto EmotionHub: https://www.emotionanalysis.de/
- Datasets EmotionHub (crowd-enVent, writer): https://www.emotionanalysis.de/datasets/#crowd-envent@writer
- Artículo de referencia: Troiano, Oberländer, Klinger (2023), "Dimensional Modeling of Emotions in Text with Appraisal Theories", Computational Linguistics 49(1), https://doi.org/10.1162/coli_a_00461
