# Gabalo/hw1-hc3-detector

## Resumen

Gabalo/hw1-hc3-detector es un modelo de clasificación de texto basado en BERT, publicado en Hugging Face por el usuario Gabalo. Su función concreta es distinguir respuestas humanas de respuestas generadas por ChatGPT en el marco del conjunto de datos HC3 (Human-ChatGPT Comparison Corpus), una tarea de detección de texto generado por IA. El identificador del repositorio (hw1-hc3-detector) sugiere que se trata de un trabajo académico o de un ejercicio práctico (probablemente una asignación de curso, "hw1") más que de un modelo de producción.

El modelo cuenta con 22.713.986 parámetros totales en formato safetensors y un tamaño de repositorio de 0,1 GB, lo que lo sitúa en la categoría de modelos pequeños (del orden de BERT-base). La model card es extremadamente escueta: se limita a declarar la tarea y a presentar una tabla de resultados, sin especificar arquitectura exacta, datos de entrenamiento, idiomas, licencia ni hiperparámetros. La información disponible es, por tanto, muy limitada.

A pesar de la escasez de documentación, el dato más relevante es su precisión reportada: 0,9970 en el split de test, frente a 0,8449 de una línea base con embeddings congelados y regresión logística. Esa diferencia de más de 15 puntos porcentuales indica que el ajuste fino sobre el modelo base aporta una mejora sustancial en esta tarea concreta, aunque la métrica debe interpretarse con cautela por la naturaleza del corpus y la ausencia de detalles metodológicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (familia transformer encoder-only; variante exacta no disponible) |
| Parametros totales | 22.713.986 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via librerias externas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es de tipo BERT, según los tags del repositorio y el pipeline de `text-classification`. El recuento de 22.713.986 parámetros es coherente con una variante de BERT-base con una cabeza de clasificación, aunque no se especifica la configuración exacta (número de capas, dimensión oculta, número de cabezas de atención). El modelo se distribuye únicamente en safetensors y está preparado para `text-embeddings-inference` y endpoints compatibles.

La model card indica que el modelo fue ajustado fino sobre la tarea de clasificación de respuestas humanas frente a respuestas de ChatGPT del corpus HC3. No se documentan el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO (poco probable en un clasificador de este tamaño) ni los hiperparámetros de entrenamiento (épocas, tasa de aprendizaje, tamaño de lote). Tampoco se indica si el ajuste se realizó sobre un modelo base BERT estándar o sobre una variante concreta. La única información metodológica disponible es la comparación con una línea base de embeddings congelados más regresión logística, lo que sugiere una evaluación controlada sobre el mismo split de test.

## Capacidades

- Clasificación binaria de texto: distingue respuestas humanas de respuestas generadas por ChatGPT en el dominio de HC3.
- Clasificación de secuencias cortas a medias, propia de la tarea de pares pregunta-respuesta de HC3.
- Inferencia rápida y ligera: 22,7 millones de parámetros permiten ejecución en CPU con latencias bajas.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles con Hugging Face.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo thinking.
- Capacidades multilingües: no disponibles (la model card no especifica idiomas; HC3 original es predominantemente en inglés).

## Casos de uso

- Detección de contenido generado por IA en foros y plataformas educativas: el modelo puede clasificar respuestas de usuarios como humanas o generadas por ChatGPT, útil para moderación o para estudios de integridad académica en el dominio de HC3.
- Investigación sobre detección de texto sintético: sirve como punto de partida reproducible para comparar con detectores más grandes o con enfoques basados en perplexity, dado su bajo coste computacional.
- Filtrado de datos para curación de corpus: en pipelines de construcción de datasets, puede etiquetar respuestas sospechosas de ser generadas por IA para su revisión manual o exclusión.
- Docencia y evaluación de modelos: su tamaño reducido y su entrenamiento sobre una tarea bien definida lo hacen adecuado como ejemplo práctico de ajuste fino de BERT en cursos de NLP.
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPUs de gama baja, puede integrarse en servicios de clasificación de bajo coste con throughput alto.
- Prototipado rápido de clasificadores de texto: la arquitectura BERT y el formato safetensors permiten reutilizarlo como base para otras tareas de clasificación binaria mediante ajuste fino adicional.

## Benchmarks y rendimiento

| Modelo | Test accuracy |
|---|---:|
| Frozen sentence-embedding baseline (Logistic Regression) | 0,8449 |
| Fine-tuned `sentence-transformers/all-MiniLM-L6-v2` classifier | 0,9970 |

Los únicos datos disponibles son los de la model card. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible. Tampoco se detalla el tamaño del split de test ni la métrica exacta más allá de la accuracy.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22,7 M de parámetros); en torno a 0,1-0,2 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU moderna es suficiente; A100, H100 o RTX 4090 quedan sobredimensionadas para este modelo.
- Cabe en cualquier GPU de consumo (GTX 1650, RTX 3060, etc.) e incluso en CPU con latencias aceptables.
- Opciones de despliegue: transformers, text-embeddings-inference (soportado según tags), endpoints compatibles de Hugging Face; llama.cpp/Ollama no son la vía natural para un BERT de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera un throughput alto en lote sobre CPU y GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gabalo/hw1-hc3-detector | 22,7 M | no disponible | Clasificación humano vs. ChatGPT (HC3) | no disponible | Hugging Face |
| RoBERTa-base (clasificación) | ~125 M | 512 tokens | Clasificación de texto general | MIT | Hugging Face |
| Detectores de texto IA comerciales (p. ej. GPTZero) | no disponible | no disponible | Detección de texto generado por IA | propietaria | API |
| Baselines de HC3 con modelos grandes (p. ej. DeBERTa) | >100 M | 512 tokens | Detección humano vs. IA | variable | Hugging Face |

No se dispone de resultados comparativos directos con estos modelos en la información proporcionada; la comparación es estructural, no de rendimiento. El modelo destaca por su tamaño reducido, pero carece de documentación sobre licencia y contexto, lo que limita su comparabilidad formal.

## Limitaciones y advertencias

- Model card prácticamente vacía: no se documentan datos de entrenamiento, hiperparámetros, composición del dataset ni metodología de evaluación.
- Licencia no disponible: no puede confirmarse el uso comercial; debe contactarse con el autor antes de usarlo en producción.
- Idiomas no especificados: probablemente entrenado sobre HC3 en inglés, con rendimiento incierto en castellano u otros idiomas.
- Riesgo de sobreajuste al dominio HC3: la accuracy de 0,9970 puede no generalizar a otros dominios, estilos de escritura o generadores distintos de ChatGPT.
- Sesgos conocidos: no documentados; los detectores de texto IA suelen penalizar estilos formales o no nativos.
- Riesgo de alucinación no aplica directamente (es un clasificador), pero sí de falsos positivos y negativos en la clasificación.
- Longitud de contexto no disponible: secuencias más largas que el máximo entrenado pueden truncarse o degradar la predicción.
- Origen aparentemente académico (nombre "hw1"): sin garantías de mantenimiento, soporte ni actualizaciones.
- Sin datos de calibración: la probabilidad de salida no está validada, por lo que no debe usarse como umbral fiable sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabalo/hw1-hc3-detector
- Corpus HC3 (referencia de la tarea): no se proporciona enlace en la información disponible
- Paper de HC3: no disponible en la información proporcionada
- Repositorio de código: no disponible
- Demo: no disponible
