# ClaudiuO/learn_hf_food_not_food_text_classifier_distilbert-base-uncased

## Resumen

`ClaudiuO/learn_hf_food_not_food_text_classifier_distilbert-base-uncased` es un clasificador de texto binario obtenido mediante fine-tuning de `distilbert-base-uncased`, la variante destilada de BERT desarrollada por Hugging Face. El nombre del modelo indica que la tarea consiste en distinguir textos que describen comida de textos que no lo hacen, aunque la model card no documenta explícitamente el dataset ni el etiquetado empleado.

Se trata de un modelo pequeño (66,9 millones de parámetros) con encoder transformer de 6 capas, pensado para inferencia rápida y económica en CPU o GPU de gama baja. El autor lo publica bajo licencia Apache 2.0 y lo genera con la librería `Trainer` de Transformers, lo que se traduce en una model card automática con información mínima sobre datos, uso previsto y limitaciones.

Su relevancia es limitada fuera del contexto educativo: sirve como ejemplo de fine-tuning de un clasificador DistilBERT y como pieza reutilizable para filtrado temático de textos, pero no aporta innovaciones arquitectónicas ni resultados de benchmarks publicados más allá de la accuracy de validación reportada por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT destilado (DistilBERT, 6 capas) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | no disponible (modelo base entrenado principalmente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parámetros que destila el conocimiento de BERT-base reduciendo el tamaño en aproximadamente un 40 % y manteniendo cerca del 97 % del rendimiento en tareas de comprensión del lenguaje según los datos originales de DistilBERT. Sobre esta base se añade una cabeza de clasificación para la tarea binaria comida / no comida.

El fine-tuning se realizó con el `Trainer` de Transformers durante 10 épocas, con learning rate 1e-4, batch size 32 (entrenamiento y evaluación), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal y semilla 42. El número de pasos registrados (70 en total, 7 por época) implica un conjunto de entrenamiento muy reducido, de aproximadamente 224 ejemplos. No se documenta la composición del dataset, el número de tokens vistos ni si hubo validación cruzada o conjunto de test independiente.

No hay indicios de RLHF, DPO ni técnicas de alineación adicionales; es un fine-tuning supervisado convencional sobre una tarea de clasificación. Las versiones de framework declaradas son Transformers 5.22.1, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de texto binaria orientada a distinguir contenido relacionado con comida de contenido que no lo está.
- Inferencia rápida y de bajo coste computacional gracias al tamaño reducido del encoder.
- Compatible con `text-embeddings-inference` y con `endpoints_compatible`, lo que facilita su despliegue como endpoint HTTP.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingües no documentadas; el modelo base está entrenado principalmente en inglés.
- No dispone de modo de razonamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Filtrado de reseñas gastronómicas: clasificar automáticamente reseñas o comentarios de usuarios para separar los que tratan sobre comida de los que abordan otros temas (servicio, local, entrega) y enrutarlos al equipo adecuado.
- Moderación de contenido en foros de recetas: detectar publicaciones fuera de temática en una comunidad culinaria y derivarlas a revisión o a otra sección.
- Etiquetado previo en pipelines de datos: usar el clasificador como primer paso de un pipeline de anotación para reducir el volumen que debe revisar un anotador humano.
- Enriquecimiento de catálogos de productos: clasificar descripciones de productos de un e-commerce para marcar cuáles son alimentación y cuáles no, alimentando un sistema de categorización.
- Filtrado de datasets para entrenamiento: descartar documentos no relacionados con alimentación antes de entrenar o ajustar un modelo mayor especializado en gastronomía.
- Prototipado educativo: servir como ejemplo reproducible de fine-tuning de DistilBERT con el `Trainer` de Transformers en cursos y talleres de NLP.
- Preprocesado en sistemas de recomendación: clasificar ítems de texto libre (títulos, descripciones) para alimentar un recomendador de recetas o de productos alimentarios.

## Benchmarks y rendimiento

La model card declara una accuracy de 1,0 y una loss de validación de 0,0005 sobre el conjunto de evaluación, pero no se especifica el tamaño ni la composición de dicho conjunto. El `model-index` no contiene resultados formales.

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 1,0 | evaluación (no documentado) |
| Validation loss | 0,0005 | evaluación (no documentado) |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. La accuracy de 1,0 debe interpretarse con cautela: con solo 70 pasos de entrenamiento y un conjunto de evaluación no descrito, es probable que el conjunto sea muy pequeño y que la métrica no sea representativa.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 270 MB de pesos, más overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp16: aproximadamente 135 MB de pesos.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4090, T4, A10 o A100 son más que suficientes. También funciona en CPU con latencias aceptables para clasificación por lotes.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, `text-embeddings-inference`, endpoints compatibles de Hugging Face, ONNX Runtime y cuantización vía `optimum` para CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de este tamaño se espera un throughput alto en GPU y moderado en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClaudiuO/learn_hf_food_not_food_text_classifier_distilbert-base-uncased | 66,9 M | 512 (estándar DistilBERT) | Clasificación binaria comida / no comida | Apache 2.0 | Hugging Face |
| distilbert/distilbert-base-uncased | 66,9 M | 512 | Modelo base enmascarado, sin cabeza de clasificación | Apache 2.0 | Hugging Face |
| distilbert/distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 | Análisis de sentimiento binario | Apache 2.0 | Hugging Face |
| google/bert_uncased_L-4_H-256_A-4 | ~11 M | 512 | Modelo base ligero | Apache 2.0 | Hugging Face |

La comparación directa con otros clasificadores temáticos no es posible porque no hay benchmarks públicos ni datasets documentados. Frente a los modelos de la tabla, este modelo se distingue únicamente por la tarea específica y por su origen educativo.

## Limitaciones y advertencias

- La model card es automática y no documenta el dataset, el etiquetado ni el uso previsto; la información sobre el dominio real de aplicación es mínima.
- La accuracy de 1,0 se obtuvo sobre un conjunto de evaluación no descrito y con muy pocos pasos de entrenamiento (70), lo que sugiere un posible sobreajuste o un conjunto de evaluación trivial.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- Idiomas soportados no documentados; el modelo base está entrenado principalmente en inglés, por lo que el rendimiento en castellano es incierto.
- Sesgos conocidos: no documentados, pero hereda los sesgos de `distilbert-base-uncased` en los datos de preentrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No apto para producción crítica sin una evaluación previa sobre un conjunto de test propio y representativo.
- El nombre del modelo sugiere una tarea concreta (comida / no comida), pero no hay documentación que confirme la definición exacta de las etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ClaudiuO/learn_hf_food_not_food_text_classifier_distilbert-base-uncased
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Documentación de Transformers: https://huggingface.co/docs/transformers
- Documentación de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference
