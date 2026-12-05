# Manoj6448/airline-sentiment-bert

## Resumen

airline-sentiment-bert es un modelo de clasificación de texto obtenido mediante fine-tuning de google-bert/bert-base-uncased con la herramienta AutoTrain de Hugging Face. Lo publica el usuario Manoj6448 y está pensado, por su nombre, para el análisis de sentimiento en el dominio de aerolíneas y opiniones de pasajeros. Es un ajuste ligero de BERT base con 109,48 millones de parámetros, orientado a una tarea de clasificación supervisada con etiquetas cerradas.

El modelo no introduce arquitectura nueva: reutiliza el encoder transformer de BERT base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención) y añade una cabeza de clasificación sobre el token [CLS]. Su relevancia es acotada: se trata de un artefacto de fine-tuning de nicho, con métricas de validación modestas (accuracy 0,787, F1 macro 0,787) y sin información publicada sobre el conjunto de datos, el número de clases o el idioma.

A fecha de la información disponible, el repositorio no registra descargas ni interacciones, la licencia no está declarada y la model card se limita a los valores de validación generados automáticamente por AutoTrain. Debe tratarse, por tanto, como un modelo experimental y verificar su comportamiento antes de cualquier uso en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) con cabeza de clasificación de texto |
| Parametros totales | 109.484.547 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la arquitectura BERT base admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de la librería transformers, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo base entrenado originalmente en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | google-bert/bert-base-uncased |
| Tarea (pipeline) | text-classification |
| Tamaño del repositorio | 0,4 GB |
| Herramienta de entrenamiento | AutoTrain (Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura es la de BERT base: un transformer encoder bidireccional de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, sobre el que se monta una capa densa de clasificación. El modelo parte de los pesos de google-bert/bert-base-uncased y se ha ajustado con AutoTrain para una tarea de clasificación de texto. No hay información sobre el número de épocas, la tasa de aprendizaje, el tamaño del lote ni el conjunto de datos empleado.

Tampoco se documenta la composición del dataset de entrenamiento, el número de clases ni si se aplicaron técnicas de aumento de datos. Las únicas métricas publicadas son las de validación generadas por AutoTrain: pérdida 0,5828, accuracy 0,7867, F1 macro 0,7870, precisión macro 0,7891 y recall macro 0,7867. No se menciona el uso de RLHF, DPO ni ninguna innovación técnica adicional; se trata de un fine-tuning supervisado convencional.

## Capacidades

- Clasificación de texto: asigna una etiqueta a un fragmento de texto de entrada, presumiblemente relacionada con sentimiento en el ámbito de aerolíneas, aunque las clases concretas no están documentadas.
- Análisis de sentimiento de opiniones: por el nombre del modelo, orientado a reseñas y comentarios de pasajeros.
- Inferencia por lotes: compatible con pipelines de transformers y con text-embeddings-inference según los tags del repositorio.
- Integración con endpoints: el tag endpoints_compatible indica compatibilidad con Hugging Face Inference Endpoints.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multimodales (sin visión ni audio).
- No se documenta modo de razonamiento ni etiquetas think.
- Cobertura multilingüe no confirmada; el modelo base original está entrenado en inglés.

## Casos de uso

- Análisis de sentimiento de reseñas de aerolíneas: clasificar comentarios de pasajeros en categorías de sentimiento para alimentar paneles de calidad y atención al cliente; el modelo está ajustado específicamente para este dominio según su nombre.
- Monitorización de redes sociales: procesar menciones de aerolíneas en Twitter/X u otras plataformas para detectar quejas recurrentes y priorizar respuestas del equipo de soporte.
- Enrutamiento de tickets de soporte: usar la etiqueta predicha para dirigir automáticamente reclamaciones a los equipos correspondientes (equipaje, retrasos, reembolsos).
- Análisis de encuestas post-vuelo: clasificar respuestas abiertas de NPS y CSAT para complementar las métricas cuantitativas.
- Investigación académica sobre opiniones de viajeros: como baseline de clasificación de sentimiento en un corpus del sector aéreo, dado su bajo coste computacional.
- Prototipado rápido: validar una idea de producto de análisis de sentimiento antes de invertir en un modelo mayor o en anotación propia, gracias a su tamaño reducido (0,4 GB) y su compatibilidad con transformers.
- Clasificación por lotes en CPU: al ser un BERT base, puede ejecutarse en CPU para volúmenes moderados de documentos sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. Las únicas métricas son las de validación interna del entrenamiento con AutoTrain:

| Metrica | Valor |
|---|---|
| Loss (validacion) | 0,5828 |
| Accuracy | 0,7867 |
| F1 macro | 0,7870 |
| F1 micro | 0,7867 |
| F1 weighted | 0,7870 |
| Precision macro | 0,7891 |
| Precision micro | 0,7867 |
| Precision weighted | 0,7891 |
| Recall macro | 0,7867 |
| Recall micro | 0,7867 |
| Recall weighted | 0,7867 |

No se dispone de comparación con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,45 GB para los pesos (109,5 M de parámetros), más overhead de activaciones y del runtime; en la práctica, menos de 2 GB en la mayoría de configuraciones.
- VRAM estimada en FP16: alrededor de 0,22 GB para los pesos.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas o CPU para lotes pequeños.
- GPU recomendadas para producción de alto throughput: A10G, L4, A100 o H100, aunque para esta carga un T4 o una L4 suelen ser suficientes.
- Opciones de despliegue: pipeline de transformers, Hugging Face Inference Endpoints (tag endpoints_compatible), text-embeddings-inference, y servidores estándar compatibles con modelos de clasificación de transformers.
- Latencia y throughput: no disponibles; para un BERT base en GPU moderna se espera un throughput de cientos a miles de secuencias cortas por segundo, pero no hay medición publicada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| airline-sentiment-bert (este modelo) | 109,5 M | no disponible | Clasificación de sentimiento (aerolíneas) | no disponible | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66 M | 512 tokens | Modelo base (destilado) | Apache 2.0 | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | 512 tokens | Análisis de sentimiento (3 clases) | no disponible en la información | Hugging Face |

La comparación de rendimiento con estas alternativas no está disponible, ya que el autor no publica benchmarks frente a otros modelos y las métricas de validación no son directamente comparables entre conjuntos de datos distintos.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o verificar la licencia antes de desplegarlo en producción.
- Conjunto de datos de entrenamiento no documentado: se desconoce el número de clases, la distribución de etiquetas y el origen de los textos, lo que impide evaluar sesgos y generalización.
- Métricas modestas: accuracy y F1 macro en torno a 0,787, sin información sobre el desbalance de clases ni sobre el conjunto de validación.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos fuera del dominio de aerolíneas o con ironía y sarcasmo.
- Idiomas no confirmados: el modelo base es inglés; el rendimiento en castellano u otros idiomas es desconocido.
- Longitud de entrada limitada por la arquitectura BERT (512 tokens como máximo), aunque el autor no lo documenta.
- Repositorio sin descargas ni validación comunitaria: no hay evidencia de uso real ni de robustez fuera del conjunto de validación.
- Sin información sobre sesgos demográficos, geográficos o de otro tipo.
- Fecha de creación futura en los metadatos (2026-12-05): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manoj6448/airline-sentiment-bert
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Herramienta AutoTrain: https://huggingface.co/autotrain
- Documentación de AutoTrain: https://huggingface.co/docs/autotrain
- Paper de BERT: https://arxiv.org/abs/1810.04805
