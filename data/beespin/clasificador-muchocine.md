# beespin/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto en español obtenido mediante fine-tuning supervisado del modelo base mrm8488/electricidad-base-discriminator, un transformer tipo ELECTRA de arquitectura discriminatoria preentrenado sobre corpus en castellano. Lo desarrolla el usuario beespin y se publica en Hugging Face bajo la librería transformers. Su propósito, a juzgar por el nombre, es clasificar textos relacionados con la plataforma Muchocine (reseñas o contenidos cinematográficos), aunque la model card no documenta la taxonomía de etiquetas ni la composición del dataset de entrenamiento.

El modelo resuelve una tarea acotada de clasificación de secuencias: recibe un texto y devuelve una etiqueta. Con 109,8 millones de parámetros y un repositorio de 1,3 GB, es un modelo compacto que puede ejecutarse en CPU o en GPU de consumo, lo que lo hace adecuado para tareas de clasificación a escala con requisitos de latencia moderados.

La relevancia actual es limitada: se trata de un artefacto de fine-tuning de propósito específico, sin documentación de idiomas, licencia ni dataset, y con cero descargas y cero likes en el momento de la consulta. Resulta útil como referencia de un pipeline de clasificación en español sobre ELECTRA, pero no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (transformer discriminatorio, base) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base ELECTRA base suele usar 512 tokens, pero no se documenta en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion dinámica estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base está orientado a español) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de mrm8488/electricidad-base-discriminator, un ELECTRA en su variante discriminatoria. ELECTRA sustituye el objetivo de modelado de lenguaje enmascarado por detección de tokens reemplazados (replaced token detection), lo que en la práctica permite un preentrenamiento más eficiente en cómputo que BERT con un tamaño comparable. La cabeza de clasificación se añade sobre el encoder y se entrena de forma supervisada para la tarea de clasificación de texto.

El entrenamiento se realizó con el Trainer de transformers durante 3 épocas, con learning rate 5e-5, batch de 64 en entrenamiento y evaluación, semilla 42, optimizador AdamW (variante fused) con betas (0.9, 0.999) y epsilon 1e-8, y scheduler lineal. El dataset de entrenamiento no se especifica ("unknown dataset" según la model card). La pérdida de validación descendió de 0,0482 en la época 1 a 0,0041 en la época 3, con precisión de validación de 0,9894, 0,9976 y 0,9994 respectivamente. No se documenta RLHF, DPO ni ninguna innovación técnica adicional.

## Capacidades

- Clasificación de texto: devuelve una etiqueta por secuencia de entrada (pipeline text-classification).
- Dominio probable: contenidos cinematográficos o reseñas de la plataforma Muchocine, según el nombre del modelo; la taxonomía exacta no está documentada.
- No soporta generación de texto, razonamiento, código ni matemáticas: es un encoder con cabeza de clasificación.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas; el modelo base está orientado a español.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de reseñas cinematográficas: el modelo puede etiquetar reseñas de películas en español (por ejemplo, sentimiento o categoría) en un pipeline de transformers; es adecuado por su tamaño compacto y su entrenamiento específico sobre datos de ese dominio.
- Moderación de comentarios en plataformas de cine: clasificar comentarios de usuarios en categorías predefinidas antes de publicarlos, con inferencia en CPU a bajo coste.
- Enrutado de tickets de soporte: usar la etiqueta predicha para dirigir consultas de usuarios a la cola adecuada dentro de una plataforma de contenidos.
- Etiquetado de datasets a escala: procesar grandes volúmenes de textos con un modelo de 110 M de parámetros, viable en lotes sobre una sola GPU de consumo.
- Filtrado previo en pipelines de búsqueda: clasificar documentos para descartar los irrelevantes antes de pasarlos a un modelo mayor o a un reranker.
- Prototipado rápido de clasificación en español: servir como línea base sobre ELECTRA para comparar con modelos más grandes en una tarea concreta.

## Benchmarks y rendimiento

La model card declara resultados sobre el conjunto de evaluación, pero el model-index no incluye entradas de benchmark estándar (MMLU, GLUE, etc.).

| Metrica | Valor |
|---|---|
| Loss (validacion, epoca 3) | 0,0041 |
| Accuracy (validacion, epoca 3) | 0,9994 |
| Loss (validacion, epoca 1) | 0,0482 |
| Accuracy (validacion, epoca 1) | 0,9894 |
| Loss (validacion, epoca 2) | 0,0126 |
| Accuracy (validacion, epoca 2) | 0,9976 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,45 GB solo para pesos (110 M de parámetros × 4 bytes), más activaciones y overhead del runtime; en la práctica, menos de 1 GB.
- VRAM estimada en fp16: en torno a 0,25 GB para pesos; inferior a 1 GB con overhead.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona también en CPU. Una RTX 4090 o A100 están sobredimensionadas para este modelo.
- Cabe en cualquier GPU de consumo (GTX 1650, RTX 3060, etc.) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: pipeline de transformers, TGI (Text Generation Inference no aplica a clasificación; usar Inference Endpoints o un servidor FastAPI propio), ONNX Runtime y TorchScript. llama.cpp y Ollama no son adecuados para un encoder de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada; con 110 M de parámetros se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beespin/clasificador-muchocine | 109,8 M | no disponible | Clasificación de texto (español) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | no disponible | Encoder base (español) | no disponible | Hugging Face |
| BERT base multilingüe (bert-base-multilingual-cased) | ~178 M | 512 | Encoder base multilingüe | Apache 2.0 | Hugging Face |
| RoBERTa base en español (BSC-TeMU/roberta-base-bne) | ~125 M | 512 | Encoder base (español) | Apache 2.0 | Hugging Face |

La comparación directa con alternativas es limitada porque no se documentan métricas de rendimiento del modelo en benchmarks estándar ni la tarea exacta. Frente a los encoders base, clasificador-muchocine aporta un fine-tuning específico de dominio, pero carece de la documentación de licencia e idioma que sí ofrecen los modelos de referencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un dataset no especificado, pueden heredar sesgos de ese corpus y del preentrenamiento de ELECTRA en español.
- Riesgo de alucinación: bajo en el sentido generativo (no genera texto), pero la clasificación puede ser errónea en entradas fuera de distribución.
- La accuracy de 0,9994 en validación sugiere un posible sobreajuste o un conjunto de evaluación poco representativo; conviene validar en datos propios antes de usarlo en producción.
- Idiomas soportados no documentados; probablemente limitado a español por el modelo base.
- Licencia no disponible: no se puede confirmar el uso comercial; es un riesgo legal relevante para producción.
- Dataset de entrenamiento desconocido: no se puede evaluar la cobertura de etiquetas ni la calidad de las anotaciones.
- Modelo con cero descargas y cero likes: sin validación por parte de la comunidad.
- Longitud de contexto no documentada: textos largos pueden truncarse si se aplica el límite por defecto del tokenizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beespin/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
