# macollf/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning supervisado del modelo base mrm8488/electricidad-base-discriminator, un ELECTRA base preentrenado en español. Lo publica el usuario macollf en Hugging Face y su propósito declarado es clasificar textos relacionados con la plataforma MuchoCine, aunque la model card no detalla el conjunto de etiquetas ni la tarea exacta.

El modelo tiene 109.854.725 parámetros (aproximadamente 110 millones) y un tamaño de repositorio de 0,4 GB en formato safetensors. Es, por tanto, un modelo compacto de tipo encoder, adecuado para inferencia en CPU o en GPUs de consumo, y no un modelo generativo: su salida es una etiqueta de clasificación, no texto libre.

Su relevancia es limitada y muy específica: se trata de un artefacto de fine-tuning publicado automáticamente por el Trainer de Transformers, sin model card completada (secciones como "Model description", "Intended uses" o "Training and evaluation data" figuran como "More information needed"). Resulta útil como ejemplo de clasificador ELECTRA en español y como posible punto de partida para tareas de análisis de sentimiento o categorización de reseñas, pero no debe considerarse un modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (transformer encoder, discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base ELECTRA suele usar 512 tokens, pero no se confirma en la informacion) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion estandar de PyTorch, no documentada) |
| Idiomas soportados | español (heredado del modelo base); no confirmado explicitamente en la model card |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de mrm8488/electricidad-base-discriminator, un ELECTRA base entrenado en español. ELECTRA es una arquitectura de tipo transformer encoder que se preentrena con una tarea de detección de tokens reemplazados (replaced token detection), en la que un generador propone sustituciones y un discriminador aprende a distinguir tokens originales de reemplazados. El resultado es un encoder eficiente para tareas de comprensión del lenguaje, como la clasificación de secuencias.

El entrenamiento de fine-tuning se realizó con el Trainer de Transformers durante 3 épocas, con learning rate 5e-05, batch size de 64 (entrenamiento y evaluación), semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, y scheduler lineal. Se registraron 654 pasos por época (1962 pasos totales). La pérdida de entrenamiento bajó de 0,6731 a 0,0289 y la precisión de validación subió de 0,9819 a 0,9981. No se documenta el dataset de entrenamiento (figura como "None" en la model card), ni el número de tokens, ni si hubo RLHF/DPO (no aplicable en un clasificador). Las versiones de framework declaradas son Transformers 5.27.0, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de texto (pipeline text-classification): asigna una etiqueta a una secuencia de entrada.
- Especialización aparente en textos de reseñas o contenido de la plataforma MuchoCine, según el nombre del modelo, aunque las etiquetas concretas no se documentan.
- No es un modelo generativo: no produce texto, código ni razonamiento libre.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe no confirmada; el modelo base está orientado al español.
- No dispone de modo thinking, visión ni audio.
- Compatible con endpoints (tag endpoints_compatible) para despliegue como servicio de inferencia.

## Casos de uso

- Análisis de sentimiento de reseñas de cine: el modelo puede clasificar críticas o comentarios de usuarios en categorías predefinidas, aprovechando su fine-tuning sobre textos de temática cinematográfica. Requiere conocer las etiquetas reales del modelo antes de usarlo.
- Moderación de comentarios en plataformas de reseñas: como clasificador binario o multiclase podría filtrar contenido inapropiado, siempre que se valide su comportamiento con datos propios.
- Enrutamiento de tickets de soporte: clasificar mensajes entrantes de usuarios de una web de cine en categorías (queja, sugerencia, consulta) para dirigirlos al equipo adecuado.
- Etiquetado automático de corpus: procesar grandes volúmenes de reseñas para construir datasets etiquetados de forma semiautomática, con revisión humana posterior.
- Filtrado previo en pipelines de datos: descartar o priorizar documentos según su categoría antes de pasarlos a un modelo generativo mayor, reduciendo coste computacional.
- Prototipado rápido en CPU: al ser un modelo de 110 millones de parámetros y 0,4 GB, permite experimentar en portátiles sin GPU para validar una idea de clasificación antes de escalar a un modelo mayor.
- Base para fine-tuning adicional: puede servir como punto de partida para una tarea de clasificación propia en español, dado su reducido tamaño y su origen ELECTRA.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los de validación durante el entrenamiento, declarados por el autor en la model card. El model-index oficial no contiene resultados adicionales.

| Metrica | Epoch 1 | Epoch 2 | Epoch 3 |
|---|---|---|---|
| Training loss | 0,6731 | 0,1019 | 0,0289 |
| Validation loss | 0,0715 | 0,0222 | 0,0094 |
| Accuracy | 0,9819 | 0,9957 | 0,9981 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. La precisión de 0,9981 corresponde al conjunto de evaluación del propio autor, cuyo contenido y tamaño no se documentan, por lo que no es comparable con resultados de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (0,4 GB de pesos); en fp16 o int8, en torno a 0,2-0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso series antiguas), GTX 1050 o superiores, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: pipeline de Transformers, Text Generation Inference no aplica (es clasificación); se puede servir con FastAPI + Transformers, con ONNX Runtime, o mediante endpoints de Hugging Face (tag endpoints_compatible).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por secuencia en GPU moderna y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| macollf/clasificador-muchocine | 109,8 M | no disponible | Clasificación de texto (especializado) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | ~512 tokens (habitual en ELECTRA) | Modelo base ELECTRA español | no disponible | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens | Modelo base BERT español | no disponible en la info | Hugging Face |
| RoBERTa-base-bne (Plan TL) | ~125 M | 512 tokens | Modelo base RoBERTa español | no disponible en la info | Hugging Face |

La comparación es orientativa: los tres alternativos son modelos base sin fine-tuning para esta tarea concreta, por lo que no son directamente comparables en precisión de clasificación. No se dispone de benchmarks comunes para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La model card está incompleta: no se documentan las etiquetas, el dataset de entrenamiento ni los usos previstos, lo que impide conocer con certeza qué clasifica el modelo.
- La precisión de 0,9981 procede de un conjunto de evaluación no descrito; puede reflejar sobreajuste o un conjunto de evaluación poco representativo.
- Riesgo de sesgo desconocido: al no documentarse los datos de entrenamiento, no es posible evaluar sesgos de género, ideología u origen.
- Riesgo de alucinación no aplicable en sentido estricto (no genera texto), pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base (mrm8488/electricidad-base-discriminator) antes de cualquier despliegue.
- El modelo base ELECTRA tiene una ventana de contexto limitada (habitualmente 512 tokens); textos más largos requerirán truncamiento o segmentación.
- Sin validación externa ni adopción comunitaria (0 descargas, 0 likes en el momento de la consulta): no hay evidencia de robustez en producción.
- No apto para tareas generativas, de razonamiento, código o matemáticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/macollf/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Documentación de ELECTRA (paper original): https://arxiv.org/abs/2003.10555
- Documentación de Transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
