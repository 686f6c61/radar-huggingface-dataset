# MMohamedAlZawqari/arabic-sentiment

## Resumen

`arabic-sentiment` es un modelo de clasificación de texto en árabe obtenido mediante fine-tuning de `asafaya/bert-base-arabic`, un BERT base entrenado específicamente para árabe. Lo publica el usuario MMohamedAlZawqari en Hugging Face y está pensado para tareas de análisis de sentimiento (clasificación de secuencias) sobre texto en árabe.

El modelo parte de la arquitectura BERT base (encoder transformer bidireccional) con 110,6 millones de parámetros y se ha ajustado durante 3 épocas con un learning rate de 2e-05 y AdamW fused, alcanzando una accuracy de 0,9083 y una pérdida de validación de 0,2558 en el conjunto de evaluación. El repositorio ocupa 0,4 GB y los pesos están en formato safetensors.

Su relevancia es limitada pero práctica: cubre un nicho concreto (sentimiento en árabe) sobre una base lingüística ya adaptada al idioma, lo que suele superar a modelos multilingües genéricos en tareas específicas de árabe. La model card es mínima y no documenta el dataset de entrenamiento ni la licencia, por lo que debe tratarse como un modelo experimental o de uso interno hasta verificar su procedencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer bidireccional) |
| Parametros totales | 110.618.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por BERT base, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible (compatible con cuantización estándar de transformers: fp16, int8, int4 vía bitsandbytes) |
| Idiomas soportados | árabe (implícito por el modelo base; no declarado explícitamente) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `asafaya/bert-base-arabic`, un BERT base de 12 capas y 110,6 millones de parámetros adaptado al árabe. La tarea es clasificación de secuencias (`text-classification`), orientada a análisis de sentimiento. No se especifica el número de clases ni el esquema de etiquetas en la información disponible.

El entrenamiento se realizó con el Trainer de Hugging Face durante 3 épocas, con batch de entrenamiento de 16, batch de evaluación de 8, learning rate de 2e-05, scheduler lineal, optimizador AdamW fused (betas 0,9 y 0,999, epsilon 1e-08) y semilla 42. Los resultados por época muestran sobreajuste leve a partir de la tercera: la accuracy sube de 0,8833 (época 1) a 0,9083 (época 2) y baja a 0,9056 (época 3), mientras la pérdida de validación pasa de 0,2717 a 0,2558 y luego a 0,3052. El dataset de entrenamiento no está documentado ("unknown dataset"). No se menciona uso de RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Clasificación de texto en árabe orientada a análisis de sentimiento.
- Inferencia de etiquetas de sentimiento sobre secuencias de texto (número de clases no disponible).
- Compatible con el pipeline `text-classification` de transformers.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni visión.
- Capacidad multilingüe no declarada; el modelo base está especializado en árabe.

## Casos de uso

- Análisis de opiniones en redes sociales árabes: clasificar tuits o comentarios en positivo/negativo para monitorización de marca, aprovechando el ajuste específico al árabe del modelo base.
- Moderación de contenido en foros y plataformas árabes: detectar mensajes con carga negativa o tóxica como primera capa de filtrado antes de revisión humana.
- Encuestas de satisfacción en árabe: procesar respuestas abiertas de clientes y agregar el sentimiento por producto o servicio.
- Análisis de reseñas de comercio electrónico: clasificar reseñas en árabe para calcular puntuaciones agregadas y detectar productos problemáticos.
- Monitorización de reputación en medios: rastrear menciones en prensa y blogs árabes y clasificar su tono para alertas tempranas.
- Enriquecimiento de datasets para investigación: etiquetar automáticamente corpus árabes no anotados y usarlos como datos de entrenamiento para modelos mayores o para validación cruzada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (evaluación) | 0,9083 |
| Loss (evaluación) | 0,2558 |
| Accuracy época 1 | 0,8833 |
| Accuracy época 2 | 0,9083 |
| Accuracy época 3 | 0,9056 |
| Validation loss época 1 | 0,2717 |
| Validation loss época 2 | 0,2558 |
| Validation loss época 3 | 0,3052 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El model-index del autor está vacío (`results: []`).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos más overhead de activaciones; en fp16 alrededor de 0,22 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, así como en CPU.
- GPU recomendadas para producción de alto throughput: A100, H100 o L4 para servir lotes grandes; para uso puntual, cualquier GPU con más de 1 GB de VRAM es suficiente.
- Opciones de despliegue: transformers (pipeline `text-classification`), Text Embeddings Inference (tag incluido), ONNX Runtime, y exportación a otros runtimes estándar de BERT.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arabic-sentiment (este modelo) | 110,6 M | no disponible (BERT base, ~512) | accuracy 0,9083 en evaluación propia | no disponible | Hugging Face |
| asafaya/bert-base-arabic (base) | 110,6 M | ~512 | no aplica (modelo base, sin cabeza de clasificación) | no disponible | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-msa-sentiment | no disponible | ~512 | no disponible | no disponible | Hugging Face |
| UBC-NLP/MARBERTv2 | no disponible | ~512 | no disponible | no disponible | Hugging Face |

La comparación con alternativas específicas de sentimiento en árabe no está respaldada por datos en la información proporcionada; los modelos citados son referencias de la misma familia lingüística y deben verificarse antes de usarse como comparativa formal.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset de entrenamiento, el esquema de etiquetas ni el número de clases.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue en producción.
- El modelo base está especializado en árabe; no hay evidencia de rendimiento en otros idiomas.
- Riesgo de sobreajuste: la accuracy cae entre la época 2 y la 3, y la pérdida de validación aumenta en la época 3.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios alejados del dataset de entrenamiento (desconocido).
- Longitud de contexto limitada por la arquitectura BERT base (típicamente 512 tokens); textos más largos requieren truncado o segmentación.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.
- No se han publicado benchmarks estándar que permitan comparar su rendimiento con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/MMohamedAlZawqari/arabic-sentiment
- Modelo base: https://huggingface.co/asafaya/bert-base-arabic
