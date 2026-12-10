# hishamx777/arabic-sentiment-marbert

## Resumen

`arabic-sentiment-marbert` es un modelo de clasificación de sentimiento binario (negativo/positivo) para tuits en árabe, desarrollado por el usuario hishamx777. Se trata de un ajuste fino (fine-tuning) del encoder BERT `UBC-NLP/MARBERTv2`, un modelo preentrenado específicamente para árabe por el grupo UBC-NLP, sobre el corpus Arabic Sentiment Twitter Corpus. El resultado es un clasificador de 162,8 millones de parámetros que devuelve una de dos etiquetas por cada texto de entrada.

El modelo resuelve una tarea acotada y muy extendida en el procesamiento del árabe: determinar la polaridad de opiniones en redes sociales. Su relevancia práctica radica en que parte de MARBERTv2, que aporta un conocimiento léxico y dialectal del árabe difícil de obtener con modelos multilingües genéricos, y lo especializa en una única decisión de clasificación. El repositorio ocupa 1,3 GB y se distribuye en formato safetensors con la librería transformers.

Las cifras publicadas por el autor son modestas: un macro F1 de 0,730 sobre un conjunto de test de 6.225 tuits, frente a 0,666 de una línea base TF-IDF con regresión logística. El desequilibrio entre clases es notable (recall 0,87 para negativo y 0,59 para positivo), lo que indica que el modelo tiende a predecir negativo. Es, por tanto, una herramienta útil para experimentación y prototipado, no para decisiones críticas en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base: UBC-NLP/MARBERTv2) |
| Parametros totales | 162.842.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de MARBERTv2; el autor no la documenta) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precisión completa) |
| Idiomas soportados | arabe (segun la model card); el campo `language` declara `ar` |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto (text-classification), binaria neg/pos |
| Modelo base | UBC-NLP/MARBERTv2 (fine-tune) |
| Dataset de entrenamiento | asas-ai/Arabic_Sentiment_Twitter_Corpus |
| Metrica declarada | macro F1 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia BERT con la configuración de MARBERTv2, que emplea un tokenizador y un preentrenamiento orientados al árabe, incluyendo vocabulario dialectal. Sobre esa base se añade una cabeza de clasificación con dos salidas (negativo/positivo) y se ajusta de forma supervisada sobre el corpus de tuits. No se documenta en la información disponible el número de épocas, la tasa de aprendizaje, el tamaño de lote ni si se aplicó algún tipo de regularización o búsqueda de hiperparámetros.

El preprocesado es parte integral del pipeline. El autor especifica una función `clean()` obligatoria en inferencia que aplica normalización Unicode NFKC, eliminación de diacríticos y tatweel, eliminación de emojis y colapso de espacios en blanco. Durante la construcción del dataset también se eliminaron duplicados, etiquetas contradictorias y solapamientos entre train y test. Las etiquetas originales provienen de supervisión distante basada en emojis, lo que condiciona el comportamiento del modelo: aprende tanto el estilo del tuit como su polaridad real.

## Capacidades

- Clasificación binaria de sentimiento (negativo/positivo) en tuits en árabe.
- Salida de una etiqueta por instancia, apta para agregación de opiniones a escala.
- Procesamiento de texto corto y ruidoso propio de redes sociales, tras aplicar el preprocesado prescrito.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo generativo: no produce texto libre.
- No tiene capacidades de visión, audio ni modo de razonamiento explícito.
- Cobertura multilingüe limitada al árabe; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Monitorización de opinión en redes sociales: clasificar un flujo de tuits árabes en positivos y negativos para construir series temporales de sentimiento por tema o marca, aplicando el `clean()` del autor antes de la inferencia.
- Análisis de campañas de marketing: medir la reacción a un lanzamiento en Twitter/X filtrando por palabras clave y agregando la proporción de positivos, teniendo en cuenta el sesgo hacia negativo del modelo.
- Investigación académica en dialectología árabe: usar el modelo como línea base en experimentos sobre sentimiento dialectal, comparando su macro F1 con alternativas.
- Prototipado rápido de paneles de opinión: integrar el modelo en un notebook o servicio ligero con transformers para validar hipótesis antes de invertir en un sistema más robusto.
- Enriquecimiento de datasets: etiquetar automáticamente grandes volúmenes de tuits árabes para su posterior revisión humana, priorizando los casos de baja confianza.
- Detección de quejas en atención al cliente: filtrar menciones negativas dirigidas a una cuenta para su escalado a agentes humanos, siempre con revisión posterior.
- Evaluación comparativa de encoders árabes: servir como punto de referencia fine-tuneado de MARBERTv2 en tareas de clasificación binaria.

## Benchmarks y rendimiento

| Modelo | Macro F1 |
|---|---|
| TF-IDF + regresion logistica | 0,666 |
| arabic-sentiment-marbert | 0,730 |

Datos adicionales aportados por el autor: recall de 0,87 para la clase negativa y 0,59 para la positiva sobre 6.225 tuits de test tras limpieza. La mayoría de los errores corresponden a tuits positivos clasificados como negativos. No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,65 GB solo para pesos, más activaciones y overhead; en la práctica menos de 2 GB para lotes pequeños.
- VRAM estimada en fp16: alrededor de 0,33 GB para pesos, con huella total por debajo de 1,5 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para volúmenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; para uso individual basta una GPU de gama media.
- Opciones de despliegue: transformers con PyTorch, Text Generation Inference no aplica (no es generativo), ONNX Runtime, o exportación a GGUF para llama.cpp si se convierte manualmente. vLLM no está orientado a este tipo de encoder.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 162 M de parámetros, se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arabic-sentiment-marbert | 162,8 M | no disponible | Sentimiento binario en arabe | no disponible | Hugging Face |
| UBC-NLP/MARBERTv2 | no disponible en la informacion | no disponible | Encoder arabe preentrenado | no disponible en la informacion | Hugging Face |
| TF-IDF + regresion logistica (linea base del autor) | no aplica | no aplica | Sentimiento binario en arabe | no aplica | Implementacion propia |
| Modelos BERT multilingues (p. ej. bert-base-multilingual-cased) | ~178 M | 512 tokens | Clasificacion generica multilingue | Apache 2.0 (segun el modelo original) | Hugging Face |

La comparación directa con otros clasificadores de sentimiento árabe no está disponible en la información proporcionada; el autor solo reporta la línea base TF-IDF. MARBERTv2 es el modelo base y no un competidor directo, pero sirve de referencia de la arquitectura subyacente.

## Limitaciones y advertencias

- Las etiquetas del corpus provienen de emojis (supervisión distante): el modelo aprende estilo de tuit además de sentimiento, y los tuits neutros reciben forzosamente una etiqueta positiva o negativa.
- Sesgo hacia la clase negativa: recall 0,87 en negativo frente a 0,59 en positivo, con la mayoría de errores en positivos mal clasificados.
- Predominio del dialecto del Golfo; rendimiento más débil en egipcio y otros dialectos, sin medición en conjuntos externos etiquetados.
- Errores frecuentes en sarcasmo, chistes y frases religiosas cortas.
- El autor advierte explícitamente de no usar el modelo para moderación de contenido ni decisiones de seguridad.
- La licencia no está disponible, lo que impide confirmar si el uso comercial está permitido; hay que consultar también la licencia de MARBERTv2 y del dataset.
- El preprocesado es obligatorio: omitir la función `clean()` degrada el rendimiento de forma no cuantificada.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de etiquetas erróneas con alta confianza.
- No se documenta la longitud máxima de secuencia soportada; los tuits son cortos, pero entradas largas pueden truncarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hishamx777/arabic-sentiment-marbert
- Modelo base MARBERTv2: https://huggingface.co/UBC-NLP/MARBERTv2
- Dataset utilizado: https://huggingface.co/datasets/asas-ai/Arabic_Sentiment_Twitter_Corpus
- Repositorio GitHub con la función `clean()`: no disponible en la información proporcionada (el autor lo menciona sin enlace)
- Paper de MARBERTv2: no disponible en la información proporcionada
