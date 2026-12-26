# asamoahtekyi/customer_review_sentiment

## Resumen

`customer_review_sentiment` es un modelo de clasificación de texto publicado por el usuario asamoahtekyi en Hugging Face. Consiste en un ajuste fino (fine-tuning) de `bert-base-uncased`, el encoder transformer de 109 millones de parámetros de Google, orientado a la clasificación de sentimiento en reseñas de clientes. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con el pipeline `text-classification` de Transformers y con Text Embeddings Inference.

El modelo resuelve una tarea acotada: asignar una etiqueta de sentimiento a fragmentos de texto. Al derivar de BERT base, hereda una longitud de contexto de 512 tokens y una arquitectura encoder bidireccional adecuada para clasificación, no para generación. Su relevancia es limitada: se trata de un experimento con 24 descargas y sin métricas de evaluación publicadas más allá de la pérdida de validación (0,5189), por lo que debe considerarse un punto de partida reproducible más que un modelo listo para producción.

La información disponible es escasa: la model card está generada automáticamente por el Trainer de Hugging Face y no documenta el dataset de entrenamiento, las etiquetas, los idiomas ni los casos de uso previstos. Cualquier evaluación seria requiere inspeccionar el repositorio y validar el modelo sobre datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, bidireccional) |
| Parametros totales | 109.484.547 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (valor estándar de bert-base-uncased; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización post-entrenamiento posible con herramientas externas) |
| Idiomas soportados | no disponible (el modelo base es inglés; la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `bert-base-uncased`, un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, con aproximadamente 109,5 millones de parámetros. La cabeza de clasificación sustituye la tarea original de masked language modeling por una capa de clasificación de secuencias.

El entrenamiento se realizó con el Trainer de Hugging Face durante 3 épocas, con una tasa de aprendizaje de 2e-05, batch de entrenamiento y evaluación de 16, semilla 42, optimizador AdamW (fused, betas 0,9/0,999, epsilon 1e-08) y scheduler lineal. La pérdida de validación descendió de 0,6461 en la época 1 a 0,5714 en la época 2 y 0,5189 en la época 3. El dataset de entrenamiento figura como "None" en la model card, por lo que se desconoce su composición, tamaño, número de tokens y número de clases. No se documenta RLHF, DPO ni ninguna innovación técnica adicional.

Versiones del entorno declaradas: Transformers 5.20.2, PyTorch 2.11.0+cpu, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de texto (pipeline `text-classification`) orientada a sentimiento en reseñas de clientes.
- Salida de etiquetas de clase con puntuaciones de confianza, según el número de clases definido en el ajuste fino (no documentado).
- Inferencia por lotes mediante Transformers y despliegue con Text Embeddings Inference.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente, al ser un encoder de clasificación.
- Capacidades multilingües: no disponibles; el modelo base es de inglés.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Clasificación de reseñas de comercio electrónico: el modelo asigna una etiqueta de sentimiento a cada reseña de producto para alimentar paneles de satisfacción y alertas por caída de valoraciones.
- Enrutamiento de tickets de soporte: usar el sentimiento detectado en el texto inicial del cliente para priorizar colas de atención o escalar casos negativos.
- Monitorización de opiniones en encuestas abiertas: procesar respuestas de texto libre de NPS y clasificarlas automáticamente para segmentar detractores y promotores.
- Análisis de reseñas en lote: ejecutar inferencia por lotes con Transformers sobre ficheros CSV de reseñas históricas para construir series temporales de sentimiento.
- Filtrado previo en pipelines de datos: descartar o marcar reseñas negativas antes de pasarlas a un modelo generativo de resumen, reduciendo coste de cómputo.
- Servicio de inferencia ligero: desplegar el modelo con Text Embeddings Inference o endpoints de Hugging Face para una API de clasificación de baja latencia en CPU o GPU pequeña.
- Base para ajuste adicional: utilizar los pesos como punto de partida para un dominio concreto (por ejemplo, reseñas de un sector específico) con un dataset etiquetado propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara una lista de resultados vacía. El único dato de evaluación es la pérdida de validación del entrenamiento:

| Metrica | Valor |
|---|---|
| Validation loss (epoca 3) | 0,5189 |
| Validation loss (epoca 2) | 0,5714 |
| Validation loss (epoca 1) | 0,6461 |

No hay datos de exactitud, F1, MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 0,44 GB de pesos (109,5 M de parámetros), más activaciones; en torno a 1-2 GB en total para batch pequeño.
- VRAM estimada en fp16/bf16: aproximadamente 0,22 GB de pesos; menos de 1 GB en total con batch pequeño.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) y también en CPU.
- El repositorio ocupa 1,3 GB, tamaño que sugiere la presencia de artefactos adicionales (checkpoints del Trainer); la inferencia solo necesita los pesos safetensors.
- Opciones de despliegue: Transformers (PyTorch), Text Embeddings Inference (etiqueta declarada), endpoints de Hugging Face y exportación a ONNX para inferencia en CPU.
- Latencia y throughput: no disponibles. Para un encoder de 109 M de parámetros en GPU consumer se espera latencia de milisegundos por secuencia corta, pero no hay mediciones publicadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asamoahtekyi/customer_review_sentiment | 109,5 M | 512 tokens (estándar de BERT) | Clasificación de sentimiento | Apache 2.0 | Hugging Face, 24 descargas |
| google-bert/bert-base-uncased | 109,5 M | 512 tokens | Masked LM / base para fine-tuning | Apache 2.0 | Hugging Face, ampliamente usado |
| nlptown/bert-base-multilingual-uncased-sentiment | ~168 M | 512 tokens | Clasificación de sentimiento (1-5 estrellas) | Apache 2.0 | Hugging Face, multilingüe |
| distilbert-base-uncased-finetuned-sst-2-english | ~66 M | 512 tokens | Clasificación de sentimiento binaria | Apache 2.0 | Hugging Face |

El modelo aquí descrito no aporta métricas públicas que permitan compararlo en rendimiento con estas alternativas; la comparación se limita a parámetros, contexto, tarea y licencia.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset, las etiquetas ni la métrica de evaluación; no se puede verificar su calidad.
- No hay resultados de benchmarks ni matriz de confusión publicados; la pérdida de validación de 0,5189 no permite inferir exactitud ni F1.
- Se desconoce el número de clases y el significado exacto de las etiquetas de salida.
- Sesgos conocidos: no documentados; al derivar de `bert-base-uncased`, hereda los sesgos del corpus inglés de Wikipedia y BookCorpus.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos, sarcásticos o fuera de dominio.
- Limitación de idioma: el modelo base es inglés; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será pobre.
- Límite de contexto de 512 tokens: las reseñas largas se truncarán.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no hay restricciones adicionales declaradas.
- Para producción se recomienda validar sobre un conjunto etiquetado propio y considerar modelos de sentimiento con métricas publicadas si se requiere fiabilidad demostrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asamoahtekyi/customer_review_sentiment
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
