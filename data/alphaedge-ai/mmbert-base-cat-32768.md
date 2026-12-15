# alphaedge-ai/mmBERT-base-cat-32768

## Resumen

mmBERT-base-cat-32768 es una versión podada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai y optimizada específicamente para catalán mediante reducción del vocabulario. El proceso de trimming recorta el vocabulario original de 256.000 tokens hasta 32.768, lo que reduce el número de parámetros de 306.939.648 a 135.497.472 (un 55,86 % menos) y disminuye de forma notable la huella de memoria del modelo.

El modelo mantiene la arquitectura ModernBERT del original y se distribuye con pipeline de fill-mask y feature-extraction, por lo que está pensado para tareas de representación y enmascaramiento de tokens en catalán, no para generación de texto libre. Su relevancia radica en que permite desplegar un encoder multilingüe moderno en entornos con recursos limitados sin renunciar a la calidad del modelo base para el idioma objetivo, a costa de perder cobertura en otros idiomas.

El modelo se publica bajo licencia MIT, con pesos en formato safetensors y compatibilidad con la librería transformers. El repositorio ocupa aproximadamente 0,5 GB y las etiquetas del Hub indican que es compatible con endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ca (catalan) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). No se ha entrenado desde cero: es el resultado de aplicar la técnica de trimming al modelo base, es decir, se eliminan del vocabulario los tokens poco frecuentes en catalán y se recorta la matriz de embeddings en consecuencia, manteniendo el resto de pesos del encoder.

El proceso de selección de tokens se realizó sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming. El vocabulario resultante tiene 32.768 tokens frente a los 256.000 originales, una reducción del 87,20 %. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición completa del dataset ni si hubo fases de ajuste fino adicionales tras el trimming.

## Capacidades

- Extracción de características (embeddings) para textos en catalán, adecuada para clasificación, clustering y búsqueda semántica.
- Rellenado de máscaras (fill-mask) para predicción de tokens enmascarados.
- Representaciones contextuales de doble dirección propias de un encoder.
- Soporte de tokenización específica para catalán con un vocabulario reducido de 32.768 tokens.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No dispone de soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe muy limitada: el propio autor advierte de que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en catalán.

## Casos de uso

- Clasificación de documentos en catalán: usar los embeddings del modelo como entrada para un clasificador ligero (regresión logística, SVM o una cabeza densa) en tareas de moderación, etiquetado temático o detección de spam, aprovechando que el modelo cabe en memoria reducida.
- Búsqueda semántica y recuperación de información: generar embeddings de pasajes y consultas en catalán para un motor de búsqueda vectorial; el tamaño reducido del vocabulario acelera la tokenización y reduce el coste de almacenamiento de índices.
- Rellenado de huecos en textos catalanes: utilizar la pipeline fill-mask para autocompletar palabras enmascaradas en correctores ortográficos, sistemas de ayuda a la redacción o ejercicios educativos.
- Análisis de sentimiento y opiniones: emplear el modelo como encoder congelado o ajustado con una cabeza de clasificación sobre reseñas y comentarios en catalán.
- Deduplicación y agrupamiento de contenidos: calcular similitudes entre documentos catalanes para detectar duplicados o agrupar noticias por temática en pipelines de procesamiento de datos.
- Extracción de entidades con ajuste fino: añadir una capa de clasificación de tokens (token classification) para reconocimiento de entidades nombradas en catalán en dominios como administración pública o prensa local.
- Filtrado previo en pipelines de datos: usar el modelo para puntuar o filtrar textos en catalán antes de alimentar modelos generativos de mayor tamaño, reduciendo el coste computacional global.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,55 GB solo para pesos, más overhead de activaciones y tokenizador; en la práctica, alrededor de 1 GB.
- En fp16/bf16: aproximadamente 0,27 GB de pesos, cómodo en cualquier GPU consumer.
- Cabe en GPU consumer de gama baja y media (GTX 1650, RTX 3060, RTX 4060) y también en CPU para cargas por lotes moderadas.
- GPU recomendadas para producción de alto throughput: A10, L4, A100 o H100, aunque el modelo es lo bastante pequeño para no requerir hardware de datacenter.
- Opciones de despliegue: transformers (librería nativa), y en principio exportable a ONNX o a formatos compatibles con llama.cpp/Ollama si se convierte a GGUF, aunque no hay documentación oficial al respecto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-cat-32768 | 135.497.472 | no disponible | ca | MIT | Encoder podado para catalán |
| jhu-clsp/mmBERT-base | 306.939.648 | no disponible | multilingüe | no disponible | Modelo base original, vocabulario de 256.000 tokens |
| Modelos BERT/RoBERTa en catalán (p. ej. variantes de RoBERTa-base) | ~125 M | 512 | ca | variable | Alternativas clásicas de encoder para catalán; no se dispone de datos concretos en la información proporcionada |

La comparativa con alternativas específicas en catalán no está disponible con datos verificables en la información proporcionada; la referencia principal es el propio modelo base jhu-clsp/mmBERT-base, del que este modelo es una versión podada con un 55,86 % menos de parámetros.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del catalán puede degradarse de forma significativa, ya que se eliminaron tokens no frecuentes en catalán del vocabulario.
- Al ser un modelo de tipo encoder, no es adecuado para generación de texto, diálogo ni tareas generativas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de predicciones erróneas en fill-mask y en clasificación, especialmente con vocabulario reducido.
- No hay información publicada sobre sesgos; al derivar de un modelo multilingüe entrenado con datos web, es previsible que herede sesgos de esos datos.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no se detalla en la información proporcionada.
- No se dispone de información sobre la longitud máxima de contexto soportada ni sobre requisitos específicos de versiones de transformers.
- El modelo tiene un uso muy bajo en el Hub (22 descargas, 0 likes), por lo que no hay evidencia comunitaria de su comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-cat-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
