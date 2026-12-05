# 3AB/distilbert-emotion-hw2

## Resumen

DistilBERT for Emotion Classification es un modelo de clasificación de texto en inglés desarrollado por el usuario 3AB como trabajo de la asignatura "Fundamentos de Inteligencia Artificial" (segunda tarea). Se trata de un ajuste fino (fine-tuning) del modelo base `distilbert-base-uncased` sobre una tarea de clasificación de emociones en seis categorías: sadness, joy, love, anger, fear y surprise. El modelo resuelve el problema de etiquetar emociones en textos cortos en inglés, una tarea habitual en análisis de opiniones, moderación de contenido y monitorización de redes sociales.

Arquitectura transformer encoder destilada de BERT, con 66.958.086 parámetros totales (unos 67 millones) y un tamaño de repositorio de 0,3 GB en formato safetensors. El contexto máximo no se especifica en la model card, aunque al derivar de DistilBERT se espera el límite habitual de 512 tokens de su tokenizador, dato no confirmado por el autor. El modelo se entrenó con 16.000 muestras de entrenamiento, 2.000 de validación y 2.000 de test, durante 2 épocas con learning rate 5e-5 y batch size 8 sobre una GPU NVIDIA A10.

Su relevancia es limitada: se trata de un modelo académico con 0 descargas y 1 like en el momento de la consulta, sin licencia declarada y con una model card parcialmente en chino. Resulta útil como referencia educativa de fine-tuning de DistilBERT y como clasificador ligero de emociones para prototipos, pero no está pensado para producción ni para decisiones de alto riesgo, tal y como advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 66.958.086 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada de DistilBERT: 512 tokens, no confirmado) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32; cuantizacion no documentada) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parámetros obtenido por destilación de BERT-base. La cabeza de clasificación se sustituye por una capa lineal de 6 salidas correspondientes a las emociones sadness, joy, love, anger, fear y surprise. No se documentan innovaciones técnicas adicionales: no hay mezcla de expertos, ni atención lineal, ni decodificación especulativa; es un ajuste supervisado estándar de clasificación de secuencias.

El entrenamiento se realizó con 16.000 muestras, 2.000 de validación y 2.000 de test, durante 2 épocas, learning rate 5e-5, batch size 8 y semilla aleatoria 42 sobre una NVIDIA A10. El autor indica que el modelo final se seleccionó entre cuatro configuraciones de hiperparámetros según el F1 ponderado de validación. No se especifica la composición del dataset, el número de tokens de entrenamiento ni si hubo técnicas de aumento de datos o balanceo de clases.

## Capacidades

- Clasificación de texto en inglés en seis emociones: sadness, joy, love, anger, fear y surprise.
- Salida de etiqueta con puntuación de confianza por predicción (formato estándar de `pipeline("text-classification")`).
- Procesamiento de textos cortos en inglés, orientado a frases o fragmentos breves.
- Integración directa con la librería `transformers` y con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Análisis de opiniones en redes sociales: clasificar tuits o comentarios cortos en inglés por emoción para agregar tendencias de sentimiento emocional a nivel de producto o campaña. El modelo es ligero (67 M de parámetros) y cabe en CPU para volúmenes moderados.
- Moderación de contenido en foros: etiquetar mensajes con emociones como anger o fear para priorizar la revisión humana de hilos potencialmente conflictivos, usando la puntuación de confianza como señal de triaje.
- Monitorización de atención al cliente: procesar encuestas abiertas o transcripciones de chat en inglés y agrupar las respuestas por emoción dominante para detectar picos de frustración.
- Investigación académica y docencia: servir como baseline reproducible de fine-tuning de DistilBERT en tareas de clasificación emocional, con hiperparámetros y métricas documentados.
- Enriquecimiento de datasets: etiquetar automáticamente grandes corpus de texto corto en inglés con emociones para su posterior uso en entrenamiento de modelos mayores o en estudios de psicolingüística computacional.
- Prototipado rápido de pipelines NLP: al integrarse con `transformers` y con Text Embeddings Inference, puede desplegarse como microservicio de clasificación en una arquitectura de APIs para validar producto antes de invertir en modelos mayores.
- Filtrado previo en sistemas de recomendación: usar la emoción detectada como feature adicional en un motor de recomendación de contenido en inglés (por ejemplo, priorizar contenido joy frente a sadness según el estado del usuario).

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Dataset | Accuracy | Weighted F1 |
|---|---:|---:|
| Validación | 94,30 % | 94,29 % |
| Test | 93,35 % | 93,32 % |

No se han publicado comparaciones con otros modelos en la información disponible. Las métricas corresponden al conjunto de datos propio del autor, cuya composición no se detalla, por lo que no son directamente comparables con resultados de benchmarks públicos como MMLU, HumanEval o GSM8K (no aplicables a este modelo de clasificación).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (67 M de parámetros, ~268 MB de pesos); en la práctica puede ejecutarse en CPU sin GPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor entrenó en una NVIDIA A10, pero para inferencia basta una GPU consumer básica (GTX 1650, RTX 3050) o incluso CPU.
- Cabe en cualquier GPU consumer actual y en la mayoría de entornos sin GPU.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference, endpoints compatibles de Hugging Face; también es viable exportarlo a ONNX para inferencia en CPU.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3AB/distilbert-emotion-hw2 | 66,96 M | No disponible (DistilBERT: 512 tokens) | Clasificación de emociones (6 clases, inglés) | No disponible | Hugging Face, 0 descargas |
| distilbert-base-uncased | 66,96 M | 512 tokens | Modelo base de lenguaje enmascarado | Apache 2.0 | Hugging Face, ampliamente usado |
| bhadresh-savani/distilbert-base-uncased-emotion | ~67 M | 512 tokens | Clasificación de emociones (6 clases, inglés) | Apache 2.0 (según su model card) | Hugging Face, con uso extendido |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificación de emociones (7 clases, inglés) | MIT (según su model card) | Hugging Face, con uso extendido |

Los dos modelos comparables de emociones se citan como referencia de categoría; sus datos de licencia y rendimiento deben verificarse en sus respectivas model cards, ya que no forman parte de la información proporcionada en esta consulta.

## Limitaciones y advertencias

- El autor advierte de errores en negaciones, ironía y textos cortos sin contexto suficiente.
- Una confianza alta en la predicción no garantiza que la predicción sea correcta; no debe interpretarse la puntuación como probabilidad calibrada.
- Modelo entrenado únicamente en inglés; no se ha validado su comportamiento en otros idiomas.
- Sin licencia declarada: no se puede asumir permiso de uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue en producción.
- Modelo académico con 0 descargas y 1 like: no ha sido validado por la comunidad ni auditado de forma independiente.
- El dataset de entrenamiento no está documentado (composición, procedencia, posible presencia de sesgos demográficos o de género), lo que impide evaluar sesgos conocidos.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador, no un generador), pero sí de sobreconfianza en etiquetas erróneas.
- El autor lo desaconseja explícitamente para escenarios de alto riesgo en la detección de emociones.
- No se especifica la longitud máxima de secuencia soportada en la model card; conviene asumir el límite de 512 tokens de DistilBERT hasta confirmación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3AB/distilbert-emotion-hw2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de DistilBERT: https://huggingface.co/docs/transformers/model_doc/distilbert
- Pipeline de text-classification: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TextClassificationPipeline
- Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
