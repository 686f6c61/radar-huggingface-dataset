# alhern2627/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto en español obtenido mediante fine-tuning supervisado del modelo base mrm8488/electricidad-base-discriminator, un encoder de tipo ELECTRA entrenado originalmente en castellano. Lo publica el usuario alhern2627 en Hugging Face y está pensado para tareas de clasificación de textos, presumiblemente reseñas cinematográficas, a juzgar por el nombre del repositorio (muchocine es un conocido portal de críticas de cine en español). El modelo no cuenta con descargas ni interacciones en el momento de redactar esta ficha.

Técnicamente se trata de un encoder ELECTRA de aproximadamente 110 millones de parámetros (109.854.725 según los pesos en safetensors), con una longitud de contexto heredada del modelo base, que en la familia ELECTRA-base suele situarse en 512 tokens. El repositorio ocupa 0,4 GB y los pesos están en formato safetensors, listos para cargarse con la librería transformers en la pipeline de text-classification.

Su relevancia es limitada pero concreta: sirve como ejemplo de adaptación de un encoder español a una tarea de clasificación específica, con métricas de validación muy altas (accuracy de 0,9979 y loss de 0,0143). No obstante, la model card está generada automáticamente y carece de información sobre el dataset, las etiquetas o las limitaciones, lo que reduce su fiabilidad para uso en producción sin una evaluación adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (encoder transformer discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base ELECTRA, habitualmente 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original, presumiblemente fp32) |
| Idiomas soportados | no disponible en la model card; el modelo base es en español |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de mrm8488/electricidad-base-discriminator, un ELECTRA-base entrenado en español. ELECTRA emplea un esquema de preentrenamiento discriminativo en el que un generador pequeño enmascara tokens y un discriminador (el modelo que se conserva) aprende a detectar qué tokens han sido sustituidos, lo que resulta más eficiente en cómputo que el enmascaramiento clásico de BERT. La arquitectura resultante es un encoder transformer de 12 capas y aproximadamente 110 millones de parámetros, adecuado para tareas de comprensión y clasificación, no para generación.

El entrenamiento se realizó con el Trainer de transformers durante 3 épocas, con learning rate 5e-5, batch size de 64 (tanto en entrenamiento como en evaluación), semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, y scheduler lineal. La pérdida de entrenamiento bajó de 0,6615 en la época 1 a 0,0256 en la época 3, mientras que la accuracy de validación pasó de 0,9839 a 0,9979. No se especifica el dataset utilizado ("None dataset" en la model card), ni el número de tokens, ni si hubo técnicas de regularización adicionales. Las versiones de framework declaradas son transformers 5.27.1, PyTorch 2.14.1+cu130, datasets 5.2.0 y tokenizers 0.23.3.

## Capacidades

- Clasificación de texto: la pipeline text-classification devuelve etiquetas y puntuaciones para un texto de entrada.
- Especialización probable en análisis de sentimiento o categorización de reseñas cinematográficas, deducida del nombre del repositorio, aunque no se documenta explícitamente.
- Comprensión lectora a nivel de encoder: adecuado para tareas de sentence classification, no para generación.
- Soporte multilingüe: no documentado; el modelo base está entrenado en español, por lo que se espera un rendimiento notablemente inferior en otros idiomas.
- Tool calling / function calling: no soportado (no es un modelo generativo ni instruct).
- Agentes y razonamiento multi-paso: no soportado.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Análisis de sentimiento de reseñas de cine: el modelo puede clasificar críticas de películas en categorías positivas o negativas, aprovechando su fine-tuning sobre un corpus presumiblemente cinematográfico. Es adecuado por su bajo coste computacional y su alta accuracy declarada en validación.
- Moderación de comentarios en portales de contenido: clasificación de comentarios de usuarios para detectar toxicidad o spam, siempre que se reentrene o valide con datos propios, dado que las etiquetas del modelo no están documentadas.
- Etiquetado automático de críticas en bases de datos editoriales: asignación de categorías (género, tono, recomendación) a textos de reseñas para su indexación y búsqueda.
- Enrutamiento de tickets de atención al cliente: clasificación de mensajes entrantes en categorías predefinidas, aprovechando la velocidad de inferencia de un encoder de 110M de parámetros.
- Análisis de opinión en redes sociales: procesamiento por lotes de tuits o publicaciones para agregar sentimiento sobre estrenos o estrellas de cine.
- Filtrado previo en pipelines de datos: primera etapa de clasificación para descartar o priorizar documentos antes de pasarlos a un modelo generativo más costoso.
- Investigación académica sobre PLN en español: uso como baseline ligero para comparar con otros encoders (BETO, MarIA) en tareas de clasificación.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluación, que son los únicos datos disponibles:

| Métrica | Valor |
|---|---|
| Loss (validación) | 0,0143 |
| Accuracy (validación) | 0,9979 |

Evolución durante el entrenamiento:

| Época | Paso | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1.0 | 654 | 0,6615 | 0,0685 | 0,9839 |
| 2.0 | 1308 | 0,0875 | 0,0247 | 0,9951 |
| 3.0 | 1962 | 0,0256 | 0,0143 | 0,9979 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. El model-index del repositorio está vacío.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,45 GB solo para los pesos (110M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB en total.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una GTX 1060 de 6 GB, RTX 3060, RTX 4090 o incluso CPU pueden ejecutar el modelo con latencias aceptables.
- Cabe sobradamente en GPU consumer, incluidas las integradas con suficiente memoria compartida.
- Opciones de despliegue: pipeline de transformers, Text Generation Inference no aplica (no generativo), vLLM no aplica, ONNX Runtime, TorchScript o exportación a GGUF mediante herramientas de conversión para llama.cpp (aunque el soporte de ELECTRA en llama.cpp es limitado). Para producción en CPU, ONNX es la vía más eficiente.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en un encoder de este tamaño, en GPU se esperan latencias de pocos milisegundos por muestra y throughput de miles de muestras por segundo en batch.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-muchocine | 109,9M | no disponible (≈512) | Clasificación de texto en español | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ≈110M | ≈512 | Encoder base en español | no disponible en la información | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ≈110M | 512 | Encoder base en español | no disponible en la información | Hugging Face |
| MarIA (PlanTL-GOB-ES/roberta-base-bne) | ≈125M | 512 | Encoder base en español | no disponible en la información | Hugging Face |

La comparación de rendimiento con estas alternativas no está disponible, ya que no se han publicado evaluaciones cruzadas en la información proporcionada. La principal diferencia frente a los encoders base es que clasificador-muchocine ya está ajustado para una tarea concreta, mientras que BETO y MarIA requerirían fine-tuning adicional.

## Limitaciones y advertencias

- La model card está generada automáticamente e indica "More information needed" en las secciones de descripción, usos previstos, limitaciones y datos de entrenamiento: no se conocen las etiquetas, el dominio exacto ni la composición del dataset.
- Accuracy de 0,9979 en validación: un valor tan alto sugiere un dataset pequeño, poco diverso o con posible fuga de datos entre entrenamiento y validación; debe validarse de forma independiente antes de confiar en él.
- Riesgo de sobreajuste: con 3 épocas y una pérdida de entrenamiento muy baja, el modelo puede no generalizar bien fuera del corpus original.
- Sesgos conocidos: no documentados; al derivar de un encoder entrenado con corpus web en español, es probable que herede sesgos de género, origen o ideología presentes en dichos datos.
- Limitaciones de idioma: el modelo base es español; el rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- Restricciones de licencia: la licencia no está disponible, lo que impide determinar si se permite el uso comercial; debe contactarse con el autor antes de usarlo en producción.
- Sin garantías de mantenimiento: el repositorio tiene 0 descargas y 0 likes, lo que sugiere un proyecto personal sin soporte.
- Contexto limitado a 512 tokens (heredado del modelo base): textos más largos deben truncarse o dividirse.
- No es un modelo generativo ni instruct: no admite prompts conversacionales ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alhern2627/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Documentación de transformers (pipeline text-classification): https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TextClassificationPipeline
