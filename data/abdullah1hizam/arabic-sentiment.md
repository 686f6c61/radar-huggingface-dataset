# Abdullah1Hizam/arabic-sentiment

## Resumen

`arabic-sentiment` es un modelo de clasificación de texto en árabe obtenido mediante fine-tuning de `asafaya/bert-base-arabic`, un BERT base entrenado específicamente para árabe. Lo publica el usuario Abdullah1Hizam en Hugging Face y está pensado para tareas de análisis de sentimiento sobre texto en árabe.

El modelo tiene 110.618.882 parámetros (BERT base, 12 capas, 768 dimensiones ocultas) y se distribuye en formato safetensors con un tamaño de repositorio de 0,4 GB. La model card declara una precisión de 0,925 y una pérdida de validación de 0,2229 tras 3 épocas de entrenamiento, aunque no especifica el conjunto de datos utilizado ni el número de clases de sentimiento.

Su relevancia es limitada: se trata de un modelo recién creado con cero descargas y cero likes, sin licencia declarada, sin idiomas especificados y con una model card generada automáticamente por el Trainer de Transformers que deja la mayoría de secciones sin completar. Es útil como punto de partida para quien necesite un clasificador de sentimiento en árabe, pero requiere validación propia antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only), base |
| Parámetros totales | 110.618.882 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERT base típicamente 512 tokens, no confirmado en la ficha) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (el modelo base es para árabe) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `asafaya/bert-base-arabic`, un BERT base de 12 capas y 768 dimensiones ocultas adaptado al árabe. La tarea de fine-tuning es clasificación de texto (`text-classification`), orientada a análisis de sentimiento.

Los hiperparámetros declarados en la model card son: learning rate 2e-05, batch size de entrenamiento 16, batch size de evaluación 8, semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal y 3 épocas. El entrenamiento se realizó con Transformers 5.27.1, PyTorch 2.14.1+cpu, Datasets 5.2.0 y Tokenizers 0.23.3. No se especifica el conjunto de datos, el número de tokens de entrenamiento, la composición del dataset ni si hubo técnicas de ajuste adicionales como DPO o RLHF (poco habituales en un BERT de clasificación).

## Capacidades

- Clasificación de texto en árabe, orientada a análisis de sentimiento.
- Generación de etiquetas de sentimiento (el número exacto de clases no está declarado; probablemente binario o de tres clases, pero no confirmado).
- No soporta generación de texto, razonamiento multi-paso, código, matemáticas ni visión.
- No hay soporte declarado de tool calling ni de function calling.
- No hay soporte declarado de agentes ni de razonamiento multi-paso.
- Capacidades multilingües no confirmadas: el modelo base es específico para árabe.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Análisis de opiniones en redes sociales árabes: el modelo puede clasificar publicaciones y comentarios en árabe para medir polaridad de sentimiento en campañas de monitorización social, aprovechando su entrenamiento específico sobre texto árabe.
- Moderación de comentarios en plataformas: clasificación automática de reseñas o comentarios de usuarios en árabe para detectar tono negativo o quejas y priorizar la revisión humana.
- Análisis de reseñas de productos en comercio electrónico: procesamiento por lotes de reseñas en árabe para agregar sentimiento por producto, vendedor o categoría.
- Encuestas de satisfacción y atención al cliente: clasificación de respuestas abiertas en árabe para generar métricas de satisfacción sin necesidad de revisión manual.
- Monitorización de reputación de marca: análisis continuo de menciones en árabe en medios y foros para detectar picos de sentimiento negativo.
- Filtrado previo en pipelines de datos: uso como clasificador rápido para etiquetar grandes volúmenes de texto árabe antes de pasarlos a un modelo generativo más costoso.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluación (datos del autor):

| Métrica | Valor |
|---|---|
| Loss (validación, mejor época) | 0,2229 |
| Accuracy (validación, mejor época) | 0,925 |

Evolución por época declarada por el autor:

| Época | Paso | Validation Loss | Accuracy |
|---|---|---|---|
| 1 | 90 | 0,2943 | 0,8806 |
| 2 | 180 | 0,2229 | 0,925 |
| 3 | 270 | 0,2949 | 0,9194 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El campo `model-index` de la model card está vacío (`results: []`). Además, el conjunto de evaluación no está identificado, por lo que estas métricas no son comparables con otros modelos sin reproducir la evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 440 MB solo de pesos, más overhead de activaciones; en la práctica, menos de 1 GB para batch pequeño.
- VRAM estimada en fp16: aproximadamente 220 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; funciona en CPU sin problema para inferencia por lotes moderados.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: Transformers (librería declarada), Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible`), y exportación a ONNX o cuantización a int8 mediante herramientas estándar de PyTorch/Transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un BERT base, el throughput en GPU moderna es alto (cientos a miles de textos por segundo en batch), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Abdullah1Hizam/arabic-sentiment` | 110,6 M | no disponible | Accuracy 0,925 (dataset no identificado) | no disponible | Hugging Face, 0 descargas |
| `asafaya/bert-base-arabic` (modelo base) | 110,6 M | 512 tokens (típico BERT) | no es clasificador; es modelo base | no disponible en esta ficha | Hugging Face |
| `CAMeL-Lab/bert-base-arabic-camelbert-mix-sentiment` | ~110 M | 512 tokens (típico BERT) | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| `aubmindlab/bert-base-arabertv02` (modelo base) | ~136 M | 512 tokens (típico BERT) | no es clasificador; es modelo base | no disponible en esta ficha | Hugging Face |

La comparativa se limita a modelos de la misma familia (BERT base para árabe). No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- La model card está generada automáticamente y la mayoría de secciones ("Model description", "Intended uses & limitations", "Training and evaluation data") están sin completar.
- No se especifica el conjunto de datos de entrenamiento ni de evaluación, por lo que la accuracy de 0,925 no es verificable ni comparable.
- No se declara la licencia, lo que impide determinar si el uso comercial está permitido; en la práctica, debe tratarse como licencia desconocida y consultar al autor antes de usarlo en producción.
- No se declaran los idiomas soportados; aunque el modelo base es para árabe, no hay confirmación explícita de que el fine-tuning cubra variantes dialectales del árabe.
- No se especifica el número de clases de sentimiento ni el esquema de etiquetas, lo que dificulta la integración directa en pipelines existentes.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificaciones erróneas en dominios distintos al de entrenamiento.
- Sesgos conocidos: no disponibles; al no documentarse el dataset, no se pueden evaluar sesgos de dominio, dialecto o género.
- El modelo tiene 0 descargas y 0 likes, sin evidencia de uso o validación por la comunidad.
- La fecha de creación declarada (2026-12-19) es posterior a la fecha actual en muchos contextos; debe verificarse la procedencia del repositorio.
- Para producción se recomienda validar el modelo en un conjunto propio etiquetado y comparar con alternativas como CAMeL-Lab o AraBERT antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abdullah1Hizam/arabic-sentiment
- Modelo base: https://huggingface.co/asafaya/bert-base-arabic
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
