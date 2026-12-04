# mouhssineB/roberta-avis-livres

## Resumen

`roberta-avis-livres` es un modelo de clasificación de texto obtenido mediante fine-tuning de `FacebookAI/roberta-base` sobre reseñas de libros de Amazon. Su tarea es predecir la nota (de 1 a 5 estrellas) asignada a una reseña a partir de su texto, concatenando el resumen y el cuerpo de la reseña y truncando a 256 tokens. Lo desarrolla el usuario de Hugging Face mouhssineB y se publica bajo licencia MIT.

El modelo resuelve un problema clásico de análisis de sentimiento granular: no solo clasificar en positivo/neutro/negativo, sino estimar una puntuación ordinal de cinco niveles. Es relevante por su tamaño contenido (124,6 millones de parámetros, aproximadamente 0,6 GB de repositorio) y por incluir una versión ONNX cuantizada en int8 pensada para ejecutarse en el navegador mediante Transformers.js, lo que facilita su despliegue en entornos sin GPU.

La arquitectura es la de RoBERTa base (transformer encoder con 12 capas), con una cabeza de clasificación de cinco clases. El entrenamiento se realizó sobre un conjunto equilibrado de 100 000 reseñas y se evaluó sobre un conjunto de test de 20 635 reseñas con la distribución real de notas, donde el 60 % son de 5 estrellas. El modelo está etiquetado para inglés, aunque el nombre del repositorio y la model card están en francés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base) con cabeza de clasificación de 5 clases |
| Parametros totales | 124.649.477 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado en el preprocesado) |
| Tipos de cuantizacion | ONNX int8 (versión comprimida para navegador); safetensors en precisión completa |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `roberta-base`, un transformer encoder de 12 capas y 124,6 millones de parámetros preentrenado por Facebook AI. Sobre esa base se añade una cabeza de clasificación lineal con cinco salidas, correspondientes a las notas de 1 a 5 estrellas (`LABEL_0` a `LABEL_4`). El texto de entrada combina el resumen de la reseña y el cuerpo, truncado a 256 tokens.

El fine-tuning se realizó sobre el dataset público Amazon Books Reviews de Kaggle, con un conjunto de entrenamiento equilibrado de 100 000 reseñas (20 000 por cada nota). La evaluación se hizo sobre 20 635 reseñas que mantienen la distribución real de notas, con un 60 % de reseñas de 5 estrellas. No se documentan en la información disponible detalles sobre número de épocas, hiperparámetros, técnicas de regularización ni si se aplicó algún tipo de ajuste adicional más allá del fine-tuning supervisado estándar. El repositorio incluye además una exportación ONNX cuantizada en int8 para la demo en navegador, que el autor indica como algo menos precisa que el modelo completo.

## Capacidades

- Clasificación de texto multietiqueta ordinal: predice una nota de 1 a 5 estrellas a partir del texto de una reseña.
- Análisis de sentimiento granular: la model card reporta métricas también para una agrupación en 3 clases (negativo, neutro, positivo).
- Entrada de texto con resumen y cuerpo concatenados, truncada a 256 tokens.
- Ejecución en navegador mediante Transformers.js gracias a la exportación ONNX int8.
- Compatible con `text-embeddings-inference` y con endpoints compatibles según las etiquetas del repositorio.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada: el modelo está etiquetado únicamente para inglés.

## Casos de uso

- Moderación y priorización de reseñas en marketplaces: clasificar automáticamente reseñas de libros por nota estimada para detectar reseñas muy negativas que requieran revisión manual, aprovechando el bajo coste de inferencia del modelo.
- Análisis de sentimiento agregado en catálogos editoriales: procesar grandes volúmenes de reseñas y estimar la distribución de notas por título o autor sin depender únicamente de la nota declarada por el usuario.
- Filtrado de reseñas sesgadas o incoherentes: comparar la nota declarada con la nota predicha por el modelo para detectar reseñas cuyo texto no concuerda con su puntuación, un indicador habitual de spam o manipulación.
- Enriquecimiento de datasets de investigación: etiquetar corpus de reseñas sin nota asociada para tareas de análisis de opinión o estudios de mercado, dado el tamaño manejable del modelo.
- Demo interactiva en navegador: integrar el modelo ONNX int8 en una aplicación web con Transformers.js para ofrecer una estimación de nota en tiempo real sin infraestructura de servidor, como hace la demo publicada por el autor.
- Clasificación por lotes en pipelines de datos: ejecutar inferencia sobre miles de reseñas en CPU con la versión ONNX o en GPU con safetensors, integrándolo en flujos ETL de análisis de opinión.
- Prototipado rápido de análisis de sentimiento: servir como línea base para equipos que necesiten un clasificador de sentimiento de cinco niveles antes de invertir en un modelo mayor o en un LLM.

## Benchmarks y rendimiento

| Metrica | 5 clases | 3 clases (negativo / neutro / positivo) |
|---|---|---|
| F1 macro | 0,619 | 0,770 |
| Accuracy | 70,5 % | 90,0 % |

Datos reportados por el autor en la model card sobre el conjunto de test de 20 635 reseñas con la distribución real de notas. No se han publicado en la información disponible resultados comparativos con otros modelos en benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 para los pesos (124,6 millones de parámetros), con picos adicionales por activaciones y batch; la versión ONNX int8 reduce el peso a aproximadamente 0,12-0,15 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para ellas.
- Cabe en cualquier GPU de consumo e incluso en CPU: es un modelo pequeño que puede ejecutarse en portátiles sin acelerador.
- Opciones de despliegue: Transformers con PyTorch, ONNX Runtime, Transformers.js en navegador, `text-embeddings-inference` y endpoints compatibles. No se documenta soporte específico para vLLM, llama.cpp u Ollama, que no son el entorno natural para un encoder de clasificación.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible; por el tamaño del modelo, la inferencia en CPU es viable para lotes moderados y en GPU para lotes grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| roberta-avis-livres | 124,6 M | 256 tokens | Clasificación de nota 1-5 en reseñas | MIT | Hugging Face, ONNX |
| roberta-base (base) | 124,6 M | 512 tokens | Modelo base sin fine-tuning para esta tarea | MIT | Hugging Face |
| DistilBERT base | ~66 M | 512 tokens | Clasificación de texto genérica | Apache 2.0 | Hugging Face |
| Modelos de análisis de sentimiento en español (p. ej. `pysentimiento/robertuito-sentiment-analysis`) | ~110 M | 128 tokens | Sentimiento en 3 clases | MIT | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamaño, ya que no se dispone de resultados de benchmarks frente a alternativas específicas de predicción de nota ordinal en reseñas de libros. El modelo se distingue por su salida de cinco clases y por la exportación ONNX int8 para navegador.

## Limitaciones y advertencias

- Sesgo de distribución: el conjunto de test tiene un 60 % de reseñas de 5 estrellas, lo que puede favorecer la predicción de notas altas; el F1 macro en 5 clases (0,619) refleja dificultad para separar clases adyacentes.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea: reseñas ambiguas, irónicas o muy cortas pueden recibir una nota incorrecta.
- Ventana de contexto de 256 tokens: reseñas más largas se truncan, lo que puede perder información relevante para la nota.
- Idioma: etiquetado solo para inglés; su uso con reseñas en castellano no está validado y probablemente degrade el rendimiento.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos de las reseñas de libros de Amazon.
- La versión ONNX int8 es menos precisa que el modelo completo, según indica el propio autor; conviene validarla antes de usarla en producción.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso; su uso está acotado a clasificación.
- El modelo tiene pocas descargas y likes (23 y 0 en el momento de la consulta), por lo que no cuenta con validación amplia de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mouhssineB/roberta-avis-livres
- Dataset de entrenamiento (Amazon Books Reviews): https://www.kaggle.com/datasets/mohamedbakhet/amazon-books-reviews
- Código y análisis de errores: https://github.com/mouhssine572/projet_ml_avis
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/mouhssineB/note-avis-livres
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
