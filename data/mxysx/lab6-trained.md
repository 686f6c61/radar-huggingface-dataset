# Mxysx/lab6-trained

## Resumen

`Mxysx/lab6-trained` es un modelo de clasificación de texto obtenido mediante fine-tuning de `distilbert-base-uncased`, la variante destilada de BERT desarrollada por Hugging Face. Lo publica el usuario Mxysx en Hugging Face y, por su nombre y contexto (sin model card descriptiva, con campos "More information needed" sin completar), parece tratarse de un artefacto de un ejercicio académico o de laboratorio (probablemente un "lab 6" de un curso de aprendizaje automático) más que de un modelo destinado a producción.

Técnicamente es un transformer encoder de tipo BERT destilado, con 66.958.086 parámetros totales (unos 67 millones) y un tokenizador WordPiece en inglés sin distinción de mayúsculas. La model card declara métricas de evaluación de accuracy 0,8677 y F1 0,8611 sobre un conjunto de validación no especificado, junto con una pérdida de validación de 0,6183. No se documenta la tarea concreta, el dataset de entrenamiento ni el número de clases, lo que limita seriamente su reutilización fuera del contexto original.

Su relevancia actual es escasa como modelo de referencia: se trata de un fine-tuning pequeño, con 12 descargas y 0 likes en el momento de la consulta, licencia Apache 2.0 y pesos en safetensors. Resulta útil únicamente como ejemplo de pipeline de entrenamiento con `Trainer` de Transformers o como caso de estudio de clasificación ligera; para cualquier aplicación real conviene partir del modelo base o de un checkpoint con documentación completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización dinámica estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | inglés (heredado de `distilbert-base-uncased`; no declarado explícitamente por el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parámetros obtenido por destilación de conocimiento de BERT-base (12 capas, 110 millones de parámetros). DistilBERT reduce el tamaño aproximadamente un 40 % y conserva en torno al 97 % del rendimiento de BERT en las tareas originales de GLUE, según los datos publicados por Hugging Face; el modelo aquí presentado hereda esa arquitectura y ese tokenizador WordPiece en minúsculas.

El entrenamiento se realizó con la librería Transformers (versión 5.14.1) y PyTorch 2.9.1+cu128, usando el optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal, learning rate 5e-05, batch size de 8 (entrenamiento y evaluación), semilla 42 y 2 épocas. El conjunto de datos no se especifica ("unknown dataset"). La evolución registrada es: época 1 con pérdida de entrenamiento 0,6466, pérdida de validación 0,5825, accuracy 0,8519 y F1 0,8492; época 2 con pérdida de entrenamiento 0,2843, pérdida de validación 0,6183, accuracy 0,8677 y F1 0,8611. El aumento de la pérdida de validación en la segunda época sugiere un ligero sobreajuste. No consta uso de RLHF, DPO ni ninguna innovación técnica adicional.

## Capacidades

- Clasificación de texto: es la única tarea declarada en el pipeline (`text-classification`). El número de etiquetas y su significado no están documentados.
- Generación de texto: no soportada; es un encoder sin cabeza generativa.
- Razonamiento, matemáticas y código: no soportados de forma nativa.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: limitadas al inglés del tokenizador `uncased` original; no se declaran idiomas adicionales.
- Capacidades especiales (modo thinking, visión, audio): ninguna.
- Embeddings: puede extraer representaciones del token `[CLS]` o de la última capa oculta, pero no está optimizado ni evaluado como modelo de embeddings.

## Casos de uso

- Clasificación de textos cortos en inglés dentro de un pipeline educativo: replicar el experimento del autor para comparar técnicas de fine-tuning sobre DistilBERT con un conjunto de datos propio y las mismas hiperparámetros (lr 5e-05, 2 épocas, batch 8).
- Filtrado de contenido en prototipos: usar el checkpoint como clasificador binario o multiclase rápido (67 M de parámetros) para descartar textos irrelevantes antes de pasarlos a un modelo mayor; su bajo coste computacional lo hace adecuado para preprocesado.
- Etiquetado de tickets o reseñas en inglés: si el dataset original coincide con dominios de opinión o soporte, el modelo puede servir como línea base para asignar categorías, aunque la falta de documentación obliga a validarlo con datos propios.
- Detección de tópicos en corpus pequeños: con contexto de 512 tokens, puede clasificar párrafos completos de artículos o correos en inglés para enrutarlos a la cola adecuada.
- Docencia y evaluación de pipelines de Hugging Face: sirve como ejemplo reproducible de `Trainer`, métricas de accuracy/F1 y publicación en el Hub, con versiones de framework documentadas (Transformers 5.14.1, PyTorch 2.9.1).
- Servicio ligero vía Text Embeddings Inference o endpoints compatibles: los tags incluyen `text-embeddings-inference` y `endpoints_compatible`, por lo que puede desplegarse en infraestructura de Inferencia de Hugging Face para clasificación de baja latencia en CPU.
- Comparación de estrategias de destilación: usar este checkpoint junto a otros fine-tunings de DistilBERT para medir la variabilidad de resultados con 2 épocas y datasets pequeños.

## Benchmarks y rendimiento

El model-index del autor no contiene resultados (`results: []`). Las únicas métricas disponibles son las de la model card, sobre un conjunto de evaluación no identificado:

| Metrica | Valor |
|---|---|
| Loss (validacion) | 0,6183 |
| Accuracy | 0,8677 |
| F1 | 0,8611 |

| Epoca | Step | Training loss | Validation loss | Accuracy | F1 |
|---|---|---|---|---|---|
| 1,0 | 547 | 0,6466 | 0,5825 | 0,8519 | 0,8492 |
| 2,0 | 1094 | 0,2843 | 0,6183 | 0,8677 | 0,8611 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para los pesos (67 M de parámetros × 4 bytes), más activaciones y overhead del runtime; en la práctica, menos de 1 GB en cualquier GPU.
- En fp16: alrededor de 135 MB de pesos; en int8 dinámico, en torno a 70 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, L4, RTX 3060, RTX 4090, A100 o H100, aunque el modelo está sobredimensionado para estas últimas.
- Cabe holgadamente en GPU de consumo e incluso en CPU: la inferencia en CPU con ONNX o PyTorch es viable para lotes pequeños.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles de Hugging Face, TorchScript/ONNX para producción y `optimum` para cuantización.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera del orden de milisegundos por muestra en GPU moderna, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mxysx/lab6-trained | 66,96 M | 512 (heredado) | Clasificación de texto | Apache 2.0 | Hugging Face, 12 descargas |
| distilbert-base-uncased | 66,96 M | 512 | Modelo base (MLM, embeddings) | Apache 2.0 | Hugging Face, ampliamente usado |
| distilbert-base-uncased-finetuned-sst-2-english | 66,96 M | 512 | Análisis de sentimiento (2 clases) | Apache 2.0 | Hugging Face, muy usado |
| bert-base-uncased | 109,5 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face, ampliamente usado |

No se dispone de datos de rendimiento comparables para `lab6-trained` frente a estas alternativas, ya que el conjunto de evaluación no está documentado.

## Limitaciones y advertencias

- Dataset de entrenamiento desconocido: la model card indica "unknown dataset"; no se puede saber qué etiquetas predice ni en qué dominio fue entrenado.
- Métricas no reproducibles: accuracy 0,8677 y F1 0,8611 proceden de un conjunto de evaluación no descrito, sin información sobre el número de clases ni la distribución.
- Sesgos heredados: al partir de `distilbert-base-uncased`, arrastra los sesgos de género, raza y dominio presentes en los corpus web en inglés usados para preentrenar BERT.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí de clasificaciones erróneas o sobreconfiadas fuera de la distribución de entrenamiento.
- Limitación de idioma: tokenizador `uncased` en inglés; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será deficiente.
- Límite de contexto: 512 tokens; textos más largos requieren truncado o segmentación.
- Sobreajuste probable: la pérdida de validación sube de 0,5825 a 0,6183 entre épocas mientras la de entrenamiento cae de 0,6466 a 0,2843.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la ausencia de documentación sobre el dataset impide verificar la procedencia de los datos y posibles restricciones adicionales.
- No apto para producción sin validación previa: no hay información sobre la tarea, las etiquetas ni el rendimiento fuera del conjunto de validación del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mxysx/lab6-trained
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT en Transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Paper de BERT (Devlin et al., 2018): https://arxiv.org/abs/1810.04805
- Documentación de Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
