# 8treenet/Muse-Glimmer-1.5-30B-Uncensored-FP8

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-FP8 es un modelo publicado por el usuario 8treenet en Hugging Face, cuya model card prácticamente no contiene información más allá de la declaración de licencia. Por el nombre se infiere que se trata de una variante "uncensored" de un modelo base de 30.000 millones de parámetros llamado Muse-Glimmer 1.5, distribuida en formato de precisión reducida FP8. Es relevante únicamente como referencia de catálogo: el repositorio no documenta arquitectura, contexto, datos de entrenamiento ni resultados de evaluación, por lo que no es posible validar ninguna de las afirmaciones implícitas en su nombre.

La ficha se ha redactado con la información disponible en la búsqueda web, que se limita a los metadatos del propio repositorio: licencia Apache 2.0, región US, cero descargas y un like en el momento de la consulta. Cualquier dato técnico no publicado se marca explícitamente como "no disponible" en lugar de inferirse.

Dado el estado del repositorio, esta ficha debe considerarse incompleta para fines de evaluación técnica en producción. Los lectores deberían comprobar si el autor publica posteriormente una model card completa o versiones en marcha antes de adoptarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible (el nombre sugiere 30B, sin confirmar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (por el sufijo del nombre) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (se infiere safetensors por el estándar de HF, sin confirmar) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura del modelo, ni su familia (transformer, MoE, híbrida u otra), ni el número de capas, cabezas o dimensión de los estados ocultos. Tampoco se documentan los datos de entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación.

El sufijo "FP8" del identificador indica que los pesos están almacenados en precisión de 8 bits, lo cual suele reducir el tamaño en disco a unos 30 GB para 30B parámetros, pero no se documenta si se trata de una cuantización dinámica o estática, ni si el autor ha aplicado recetas específicas de calibración. Tampoco hay información sobre el modelo base original, ni sobre cómo se ha llevado a cabo la variante "uncensored" (por ejemplo, fine-tuning sobre un modelo alineado o ablación de direcciones de rechazo).

## Capacidades
- Generación de texto: presumible por el nombre de la serie, pero no documentada.
- Razonamiento multi-paso, código o matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Alineación: el nombre "Uncensored" sugiere menor rechazo en respuestas sensibles, pero no hay documentación que lo respalde.

## Casos de uso
- Evaluación de cuantizaciones en FP8: el uso más inmediato y verificable es como objeto de estudio para medir la degradación de calidad respecto a una versión original de referencia. Sin model card, hay que asumir un protocolo experimental propio.
- Análisis de modelos "uncensored": útil en investigación sobre seguridad y alineación si se compara con una versión alineada del mismo modelo, aunque sin documentación del proceso de "uncensoring" esta comparación es difícil de justificar.
- Servicio de inferencia autoalojado con GPU H100 o A100: las variantes FP8 suelen desplegarse con motores como vLLM o TensorRT-LLM para reducir latencia y memoria, pero no se han publicado métricas de throughput.
- Pruebas de integración en pipelines de generación de texto: puede usarse como sustituto de modelos de 30B si el contexto lo permite, previa validación de calidad en las tareas concretas.
- Prototipado de chatbots internos: solo si el equipo asume el riesgo de alucinación y sesgos no medidos y realiza una evaluación propia.
- Investigación sobre formatos FP8 en Hugging Face: útil para estudiar cómo se publican pesos cuantizados, cómo se cargan con Transformers o vLLM y qué problemas aparecen con la calibración.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 30 GB para los pesos en FP8, más KV cache dependiente del contexto (no documentado). Si el modelo carga con precisión bf16 o fp16 adicional, podría requerir ~60 GB de VRAM.
- GPU recomendadas: NVIDIA H100 80 GB, A100 80 GB o GPUs con al menos 40 GB de VRAM si el modelo se carga en FP8.
- GPU consumer: plausible en RTX 4090 24 GB solo si el modelo cabe comprimido a 4–8 bits adicionales, cosa no confirmada; en cualquier caso requeriría pruebas propias.
- Opciones de despliegue: no disponible; FP8 suele requerir vLLM, TensorRT-LLM o llama.cpp en modo compatible.
- Latencia y throughput: no publicados.

## Comparativa con modelos similares
No se dispone de datos verificables sobre el modelo base ni de benchmarks propios, por lo que no es posible construir una comparativa con alternativas equivalentes (por ejemplo, otros modelos de 30B en FP8 con licencia Apache 2.0). Tampoco se ha informado de si es una variante de un modelo público conocido.

| Modelo | Parámetros | Contexto | Licencia | Documentación |
|---|---|---|---|---|
| 8treenet/Muse-Glimmer-1.5-30B-Uncensored-FP8 | ~30B (sugerido por nombre) | no disponible | Apache 2.0 | insuficiente |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Ausencia total de model card: no se documentan arquitectura, entrenamiento, idiomas, ni evaluación.
- Riesgo de alucinación no medido: sin datos de evaluación, no se puede estimar la tasa de errores factuales.
- Sesgos desconocidos: no se ha publicado información sobre sesgos sociales, culturales o de idioma.
- "Uncensored": implica una reducción esperable de los filtros de seguridad, lo que aumenta el riesgo de generar contenido dañino o ilegal. Es responsabilidad del usuario validar el cumplimiento legal aplicable.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero el autor no proporciona términos adicionales sobre contenido generado ni sobre responsabilidades.
- Idoneidad para producción: no recomendable sin evaluación propia y sin confirmar la procedencia del modelo base.
- Datos de disponibilidad: cero descargas y un like en el momento de la publicación, lo que no implica calidad técnica.
- No se han encontrado papers, blog posts ni repositorios de referencia que avalen el modelo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/8treenet/Muse-Glimmer-1.5-30B-Uncensored-FP8
