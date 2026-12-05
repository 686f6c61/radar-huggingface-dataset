# LawSmith/distilbert-base-uncased-finetuned-emotion

## Resumen

distilbert-base-uncased-finetuned-emotion es un modelo de clasificación de texto obtenido mediante fine-tuning del checkpoint DistilBERT base uncased de Hugging Face. Lo publica el usuario LawSmith bajo licencia Apache 2.0 y su propósito es la clasificación de emociones en texto, una tarea de procesamiento de lenguaje natural con aplicaciones en análisis de opiniones, moderación de contenido y monitorización de conversaciones.

El modelo parte de la arquitectura DistilBERT, una versión destilada de BERT que conserva aproximadamente el 97 % del rendimiento del original con un 40 % menos de parámetros y una velocidad de inferencia notablemente superior. Con 66,9 millones de parámetros y un tamaño de repositorio de 0,5 GB, es un modelo compacto pensado para despliegues con recursos limitados, incluida la inferencia en CPU.

La relevancia de esta ficha es doble: por un lado, documenta un checkpoint concreto con métricas declaradas por el autor (accuracy y F1 de 0,9205 en el conjunto de evaluación); por otro, advierte de que la model card está generada automáticamente por el Trainer de Hugging Face y carece de información sobre el dataset de entrenamiento, los idiomas soportados o los usos previstos, lo que limita seriamente su evaluación rigurosa antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización dinámica a int8 vía PyTorch) |
| Idiomas soportados | no disponible (el modelo base es uncased en inglés; el dataset de fine-tuning es desconocido) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de distilbert-base-uncased, un transformer encoder de 6 capas con 66,9 millones de parámetros, resultado de la destilación de BERT base (12 capas, 110 millones de parámetros). DistilBERT reduce el número de capas a la mitad y conserva la dimensionalidad de las representaciones, lo que da lugar a un modelo aproximadamente un 40 % más pequeño y un 60 % más rápido que BERT base, con una pérdida de rendimiento estimada del 3 % en las tareas originales de GLUE.

Los hiperparámetros de entrenamiento declarados son: learning rate de 2e-05, batch size de 64 para entrenamiento y evaluación, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal, semilla 42 y 2 épocas sobre un dataset no especificado. El entrenamiento se ejecutó con Transformers 4.57.6, PyTorch 2.15.0, Datasets 3.6.0 y Tokenizers 0.22.2. No se documenta la composición del dataset, el número de ejemplos, si hubo aumento de datos ni si se aplicaron técnicas de regularización adicionales. Tampoco se indica si el fine-tuning incluyó una cabeza de clasificación con un número concreto de etiquetas, aunque por el nombre del modelo se infiere una tarea de clasificación de emociones multiclase.

## Capacidades

- Clasificación de texto: asigna una etiqueta de emoción a una secuencia de entrada; el número exacto de clases no se especifica en la model card.
- Procesamiento de frases cortas y párrafos: la ventana de 512 tokens cubre la mayoría de comentarios, reseñas y mensajes de redes sociales.
- Inferencia en CPU: el tamaño reducido (66,9 M de parámetros) permite ejecución en CPU con latencias bajas.
- Extracción de embeddings: al ser un encoder, puede emplearse para obtener representaciones vectoriales de texto, aunque no está optimizado para ello como los modelos de sentence-transformers.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües: no confirmadas; el checkpoint base es uncased en inglés y no se documenta el idioma del dataset de fine-tuning.

## Casos de uso

- Análisis de sentimiento y emoción en reseñas de producto: el modelo clasifica cada reseña en una categoría emocional, lo que permite agregar métricas por producto o por periodo temporal. Su ventana de 512 tokens cubre reseñas de longitud media.
- Moderación de contenido en foros y redes sociales: clasificación automática de mensajes para detectar emociones negativas o agresivas antes de la revisión humana, con un coste computacional bajo que permite procesar grandes volúmenes en CPU.
- Monitorización de atención al cliente: análisis de transcripciones de chat o correo electrónico para detectar frustración o satisfacción y priorizar tickets, integrable en pipelines de procesamiento por lotes.
- Enrutamiento de encuestas de satisfacción (NPS): clasificación de respuestas abiertas en categorías emocionales para complementar las puntuaciones numéricas y generar informes agregados.
- Investigación en psicología computacional o análisis del discurso: etiquetado de corpus de texto con emociones como paso previo a estudios estadísticos, dado el bajo coste de inferencia y la licencia permisiva.
- Prototipado rápido de pipelines de NLP: al ser un modelo pequeño con licencia Apache 2.0, sirve como línea base para comparar con modelos mayores antes de invertir en infraestructura GPU.
- Clasificación por lotes en entornos sin GPU: despliegue en contenedores CPU o funciones serverless donde el presupuesto de memoria es limitado.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en la model card, correspondientes al conjunto de evaluación interno (no se especifica su composición ni tamaño):

| Metrica | Valor |
|---|---|
| Loss (validacion) | 0,2359 |
| Accuracy | 0,9205 |
| F1 | 0,9205 |

| Epoca | Step | Training loss | Validation loss | Accuracy | F1 |
|---|---|---|---|---|---|
| 1.0 | 250 | 0,8555 | 0,3303 | 0,9065 | 0,9063 |
| 2.0 | 500 | 0,2732 | 0,2359 | 0,9205 | 0,9205 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible, ni comparaciones con otros modelos en la model card. El campo results del model-index está vacío.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB de pesos (66,9 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB.
- VRAM estimada en fp16: aproximadamente 135 MB de pesos.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, así como en CPU.
- GPU recomendadas: no requiere GPU dedicada; para lotes grandes se recomienda cualquier GPU con al menos 2 GB de VRAM (T4, L4, A10, A100).
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el tag text-embeddings-inference está presente), endpoints compatibles con Hugging Face Inference Endpoints, ONNX Runtime y cuantización dinámica a int8 con PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en CPU y muy alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-base-uncased-finetuned-emotion (este) | 66,9 M | 512 | Clasificación de emociones | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 | Modelo base (MLM) | MIT | Hugging Face |

La comparación con alternativas específicas de clasificación de emociones no está disponible, ya que la model card no incluye referencias a otros checkpoints ni resultados comparativos. Frente a bert-base-uncased, este modelo ofrece un 40 % menos de parámetros a costa de una pérdida moderada de capacidad de representación; frente a roberta-base, es más pequeño y rápido pero con un tokenizador distinto y sin datos de rendimiento comparables en esta tarea.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset de entrenamiento, el número de clases, el idioma ni los usos previstos; esto impide validar la calidad del modelo fuera del conjunto de evaluación del autor.
- El conjunto de evaluación es desconocido en tamaño y composición; las métricas de 0,9205 de accuracy y F1 no son extrapolables a dominios distintos sin una evaluación propia.
- Riesgo de sesgos: al no documentarse la procedencia de los datos, no es posible evaluar sesgos demográficos, culturales o lingüísticos. El modelo base uncased en inglés puede introducir sesgos de género y raza presentes en los corpus web.
- Riesgo de alucinación: bajo en clasificación (el modelo asigna etiquetas, no genera texto), pero puede producir etiquetas erróneas con alta confianza en entradas fuera de distribución.
- Limitación de contexto: 512 tokens; textos más largos deben truncarse o dividirse, lo que puede perder información relevante.
- Limitación de idioma: no se confirma soporte multilingüe; el uso en castellano no está validado y probablemente degrade el rendimiento.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución, con obligación de incluir el aviso de licencia y el archivo NOTICE si existe. No hay restricciones adicionales conocidas.
- Para producción: conviene validar el modelo con un conjunto de evaluación propio del dominio objetivo, fijar una versión concreta del checkpoint y monitorizar la deriva de las predicciones. El autor no ofrece garantías ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LawSmith/distilbert-base-uncased-finetuned-emotion
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Documentación de Transformers: https://huggingface.co/docs/transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
