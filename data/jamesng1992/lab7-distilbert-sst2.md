# jamesng1992/lab7-distilbert-sst2

## Resumen

Lab 7: DistilBERT fine-tuned on SST-2 es un clasificador binario de sentimiento en inglés desarrollado por el usuario jamesng1992 como demostración de un curso. Se construye a partir del checkpoint preentrenado distilbert/distilbert-base-uncased y se ajusta de forma supervisada sobre un subconjunto del dataset SST-2 (Stanford Sentiment Treebank), que contiene reseñas de cine etiquetadas como positivas o negativas.

El modelo resuelve una tarea muy acotada: asignar una de dos etiquetas (NEGATIVE = 0, POSITIVE = 1) a textos cortos en inglés. Con 66.955.010 parámetros, es un modelo pequeño y ligero (0,3 GB en el repositorio) pensado para ejecutarse en CPU o GPU de gama baja con latencia mínima. Su relevancia es fundamentalmente didáctica: ilustra el flujo completo de ajuste fino de un transformer sobre una tarea de clasificación.

No debe confundirse con un modelo de propósito general. La model card declara explícitamente que es una demostración de curso y no un clasificador de producción. La ventana de contexto efectiva es de 128 tokens, el entrenamiento se limita a 2048 ejemplos de entrenamiento y 872 de validación, y solo se realizan 2 épocas. Todo ello acota drásticamente su fiabilidad fuera del dominio de reseñas de cine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantización dinámica de PyTorch y GGUF si se convierte) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (con caveat sobre los términos del dataset SST-2) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un transformer encoder con 6 capas, 12 cabezas de atención y dimensión oculta de 768, obtenido por destilación de conocimiento a partir de BERT-base. Sobre el checkpoint base se añade una cabeza de clasificación lineal para dos clases. El modelo base es distilbert/distilbert-base-uncased, con vocabulario WordPiece en minúsculas.

El ajuste fino se realiza con 2048 ejemplos del split de entrenamiento y 872 del split de validación de SST-2, ambos barajados con semilla 42 antes de la selección. Se entrena durante 2 épocas con learning rate 2e-05, batch size 16, longitud máxima de 128 tokens y weight decay 0.01, con todas las capas entrenables. No se reporta uso de RLHF, DPO ni técnicas de alineación adicionales; es un ajuste supervisado estándar con pérdida de entropía cruzada. No se documentan innovaciones técnicas destacables más allá del propio proceso de destilación heredado del checkpoint base.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en textos cortos en inglés.
- Inferencia rápida en CPU y GPU de gama baja gracias a su tamaño reducido (67M de parámetros).
- Integración directa con la librería transformers mediante pipeline("sentiment-analysis").
- Compatibilidad con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking ni de etiquetas think.
- No tiene capacidades de visión, audio ni generación de texto libre.
- Multilingüismo: únicamente inglés; no se ha entrenado ni evaluado en otros idiomas.

## Casos de uso

- Docencia y aprendizaje de ajuste fino: sirve como ejemplo reproducible para enseñar el pipeline de Hugging Face, la tokenización con max_length=128 y la evaluación con métricas de clasificación en un curso introductorio de NLP.
- Clasificación de reseñas de cine en prototipos: puede etiquetar rápidamente reseñas cortas en inglés para validar una idea de producto antes de invertir en un modelo mayor.
- Enrutamiento preliminar de feedback de usuarios: en un sistema interno de pruebas, se podría usar para separar comentarios positivos y negativos de un foro de películas y priorizar la revisión manual.
- Benchmark de referencia educativa: útil como línea base de comparación frente a modelos ajustados con más datos o arquitecturas mayores en experimentos académicos.
- Filtrado de datasets de demostración: para construir conjuntos de ejemplo etiquetados por sentimiento en inglés dentro de tutoriales o notebooks.
- Pruebas de integración de pipelines: al ser pequeño y rápido, sirve para validar infraestructura de despliegue (endpoints, contenedores, CI) antes de migrar a modelos de producción.

## Benchmarks y rendimiento

Resultados de validación reportados por el autor (no son resultados de test independiente):

| Metrica | Resultado |
|---|---:|
| Loss | 0.3528 |
| Accuracy | 0.8452 |
| Precision (positiva) | 0.8441 |
| Recall (positiva) | 0.8536 |
| F1 (positiva) | 0.8488 |

No se han publicado resultados de benchmarks en la informacion disponible más allá de estas métricas de validación. No se aportan comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (67M de parámetros, ~268 MB de pesos más activaciones); en cuantización de 8 bits, por debajo de 100 MB.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; funciona bien en T4, L4, RTX 3060, RTX 4090 e incluso en CPU.
- Cabe en cualquier GPU consumer e integrada; también en Raspberry Pi y entornos sin GPU.
- Opciones de despliegue: transformers (pipeline), Text Embeddings Inference (TEI), TorchServe, FastAPI con PyTorch, ONNX Runtime; conversión a GGUF posible mediante herramientas externas para llama.cpp/Ollama, aunque no se documenta oficialmente.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por lote en CPU y throughput alto en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jamesng1992/lab7-distilbert-sst2 | 66,9M | 128 tokens | Clasificación de sentimiento binaria | apache-2.0 | Hugging Face |
| distilbert/distilbert-base-uncased-finetuned-sst-2-english | ~67M | 512 tokens | Clasificación de sentimiento binaria | apache-2.0 | Hugging Face |
| textattack/bert-base-uncased-SST-2 | ~110M | 512 tokens | Clasificación de sentimiento binaria | apache-2.0 | Hugging Face |
| ProsusAI/finbert | ~110M | 512 tokens | Clasificación de sentimiento financiero | apache-2.0 | Hugging Face |

El modelo de este análisis se distingue por un contexto efectivo mucho menor (128 frente a 512 tokens) y por un conjunto de entrenamiento muy reducido, lo que se traduce en menor fiabilidad fuera del dominio. Frente a distilbert-base-uncased-finetuned-sst-2-english, que se entrena sobre el dataset completo, este checkpoint es una versión educativa con menos datos y menos épocas. No se dispone de comparaciones de rendimiento publicadas entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse solo con reseñas de cine en inglés, puede heredar sesgos de dominio y de estilo de ese corpus; no se documenta un análisis de sesgo.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede producir etiquetas erróneas con alta confianza en textos ambiguos, sarcásticos o de dominio distinto.
- Limitaciones de contexto: ventana efectiva de 128 tokens; textos más largos se truncan y pueden perder información relevante.
- Limitaciones de idioma: solo inglés; no se ha evaluado en otros idiomas.
- Restricciones de licencia: el modelo se distribuye bajo apache-2.0, pero la model card advierte de que la licencia no otorga derechos sobre el dataset SST-2; debe consultarse la licencia del dataset antes de redistribuir o usar comercialmente.
- Caveat para producción: el autor declara explícitamente que es una demostración de curso, no un clasificador de producción; no debe usarse para decisiones consecuentes sin evaluación adicional.
- El conjunto de validación es pequeño (872 ejemplos) y los resultados no constituyen una prueba independiente de fiabilidad en el mundo real.
- El modelo solo distingue dos clases; no cubre sentimiento neutro ni granularidad de intensidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesng1992/lab7-distilbert-sst2
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2: https://huggingface.co/datasets/stanfordnlp/sst2
- Paper original de DistilBERT: https://arxiv.org/abs/1910.01108
- Documentación de pipelines de transformers: https://huggingface.co/docs/transformers/main_classes/pipelines
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
