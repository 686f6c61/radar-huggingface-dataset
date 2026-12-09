# alighabusaleh/CLASP-Ar-Arabic-Stance

## Resumen

CLASP-Ar es un modelo de detección de postura (stance detection) para árabe desarrollado por TTLab (Bhuvanesh Verma, Ali Abusaleh y Alexander Mehler) en la Universidad Goethe de Fráncfort. Se construye sobre `asafaya/bert-large-arabic` y reformula la clasificación de postura como un problema de masked language modeling con prompt de estilo cloze: en lugar de añadir una cabeza de clasificación, el modelo rellena un token `[MASK]` cuya predicción se restringe a tres tokens verbalizadores en árabe (ضد para "en contra", مع para "a favor" y وسط para "neutral").

El modelo clasifica un texto árabe (típicamente un tuit) respecto a un objetivo (target) concreto en tres categorías: Favor, Against y None. Es la submission de TTLab a la tarea compartida StanceEval-2026 de detección de postura en árabe (SIGARAB ArabicNLP 2026), con resultados de Favg2 de 71,36 en Track 1 y 74,14 en Track 2.

Con 336,7 millones de parámetros, es un modelo compacto y desplegable en hardware modesto, orientado a un nicho muy específico: análisis de opinión política y social en redes sociales en árabe moderno estándar y dialectal. Su relevancia radica en la técnica de prompt learning aplicada a una tarea de clasificación con clases desbalanceadas y en su licencia Apache-2.0, que permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT-large (transformer encoder) usado como masked LM con clasificador prompt-based |
| Parámetros totales | 336.689.408 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT) |
| Tipos de cuantización | ONNX y safetensors disponibles; cuantización int8 posible vía ONNX/transformers (no se documentan checkpoints cuantizados específicos) |
| Idiomas soportados | Árabe (MSA y dialectal de redes sociales) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | asafaya/bert-large-arabic |
| Pipeline | text-classification |
| Tarea | Detección de postura (Favor / Against / None) |

## Arquitectura y entrenamiento

La arquitectura es un BERT-large estándar (encoder transformer bidireccional) reutilizado como modelo de lenguaje enmascarado. Cada entrada se renderiza con la plantilla `Target:{target}\nSentiment:{sentiment}\nStance: [MASK]\nText: {text}`. El modelo lee los logits del MLM en la posición `[MASK]` y restringe la predicción a tres tokens del vocabulario árabe, que se normalizan con softmax para obtener probabilidades por clase. El slot de sentimiento se rellena con la etiqueta predicha por un clasificador MARBERTv2 afinado aparte (Negative/Neutral/Positive), nunca con sentimiento gold; ese clasificador de sentimiento no forma parte de la release y puede sustituirse por cualquier clasificador de sentimiento árabe de tres clases.

El entrenamiento se realizó en dos etapas sobre el mismo formato de prompt. La etapa 1 hizo 2 épocas sobre los datos de la tarea de stance de StanceEval-2026 (11.500 ejemplos, 17 targets, con 4.980 Favor, 4.452 Against y 2.068 None). La etapa 2 afinó 8 épocas sobre todo MawqifV2 train+dev (4.121 ejemplos, 3 targets, con 2.528 Favor, 1.201 Against y 392 None), con dos ajustes para la clase rara None: sobremuestreo de None hasta el recuento de la clase mayoritaria usando ejemplos reales de ExaASC (no sintéticos) y pesos de clase por frecuencia inversa en la entropía cruzada. Se usó AdamW con weight decay 0,01, learning rate 2e-5 en la etapa 1 y 1e-5 en la etapa 2, decaimiento de LR por capas de 0,95, embeddings y las 6 capas inferiores del encoder congeladas, y un schedule de warmup lineal (6%) seguido de decaimiento lineal. El preprocesado de texto elimina diacríticos y tatweel, descarta caracteres no árabes (conservando dígitos), limita a dos las repeticiones de tres o más caracteres y colapsa espacios.

## Capacidades

- Clasificación de postura en tres clases (Favor, Against, None) sobre texto árabe respecto a un target dado.
- Manejo de árabe moderno estándar y dialectal de redes sociales.
- Prompt learning de estilo cloze con verbalizadores árabes, sin cabeza de clasificación adicional.
- Condicionamiento por target: el mismo texto puede clasificarse respecto a distintos objetivos.
- Slot de sentimiento opcional que incorpora señal auxiliar de un clasificador de sentimiento de tres clases.
- Salida de probabilidades por clase mediante `predict_proba` (orden Against, Favor, None).
- Inferencia ligera con `transformers` y soporte ONNX.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre.

## Casos de uso

- Análisis de opinión política en redes sociales: monitorizar la postura de tuits árabes hacia temas como vacunación, empoderamiento de la mujer o transformación digital, usando el target como condicionante de la clasificación.
- Moderación y análisis de comunidades: clasificar grandes volúmenes de mensajes respecto a un tema sensible para detectar polarización (Favor vs. Against) y separar mensajes no posicionados (None).
- Investigación en ciencias sociales computacionales: medir la evolución de la postura pública hacia un target a lo largo del tiempo, con un modelo de 336M parámetros desplegable en una sola GPU.
- Monitorización de reputación de marca: evaluar la postura de menciones en árabe hacia un producto o institución, con el target definido por el analista.
- Pipelines de análisis de encuestas y feedback: procesar respuestas abiertas en árabe clasificando la postura respecto a una propuesta concreta, aprovechando el condicionamiento por target.
- Sistemas de alerta temprana de discurso polarizado: detectar concentraciones de postura Against hacia un target y activar revisión humana, dado el bajo coste computacional del modelo.
- Investigación metodológica en NLP: servir como referencia reproducible de prompt learning con verbalizadores para tareas de clasificación en árabe.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en los test oficiales de StanceEval-2026. La métrica es Favg2, el macro-F1 sobre Favor y Against, excluyendo None de la media.

| Test set | Favg2 |
|---|---|
| Track 1 | 71,36 |
| Track 2 | 74,14 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,4 GB de pesos, más overhead de activaciones; en la práctica cabe en GPUs con 4-6 GB.
- En fp16: aproximadamente 0,7 GB de pesos, desplegable en GPUs consumer de gama media y baja.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, T4); para lotes grandes, A10 o superiores.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 4 GB o más.
- Opciones de despliegue: `transformers` (BertForMaskedLM), ONNX Runtime, y servicios de inferencia compatibles con modelos de transformers; el autor proporciona `inference.py` en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CLASP-Ar | 336,7M | 512 | Detección de postura en árabe (prompt cloze) | Apache-2.0 | Hugging Face |
| asafaya/bert-large-arabic | ~336M | 512 | MLM árabe (modelo base) | No disponible en la información | Hugging Face |
| MARBERTv2 | No disponible en la información | No disponible | Clasificación y sentimiento en árabe dialectal | No disponible en la información | Hugging Face |

No se dispone en la información proporcionada de resultados comparativos de rendimiento entre CLASP-Ar y alternativas de detección de postura en árabe.

## Limitaciones y advertencias

- El slot de sentimiento debe rellenarse con un clasificador de sentimiento de tres clases; dejarlo vacío queda fuera de la distribución de entrenamiento y no ha sido evaluado.
- El clasificador de sentimiento MARBERTv2 usado en entrenamiento no forma parte de la release, lo que puede introducir diferencias si se sustituye por otro clasificador.
- Los targets son frases cortas de tema, habitualmente en inglés tal como aparecen en los datos de entrenamiento; targets muy distintos pueden degradar el rendimiento.
- Ventana de contexto limitada a 512 tokens, insuficiente para documentos largos.
- Solo árabe; no soporta otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo, pero la clasificación puede ser errónea en textos ambiguos, sarcásticos o con postura mixta.
- El desbalance de clases (None muy minoritaria) puede afectar a la detección de mensajes no posicionados pese al sobremuestreo.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del modelo base `asafaya/bert-large-arabic`.
- El preprocesado de texto debe replicarse exactamente para igualar las condiciones de entrenamiento; la versión mínima con `transformers` no lo aplica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alighabusaleh/CLASP-Ar-Arabic-Stance
- Modelo base: https://huggingface.co/asafaya/bert-large-arabic
- Repositorio de código: https://github.com/aliabusaleh/ArabicStanceDetection_StanceEval2026
- Demo interactiva (Dialectal Arabic demos): https://huggingface.co/spaces/alighabusaleh/dialectal-arabic-demos
