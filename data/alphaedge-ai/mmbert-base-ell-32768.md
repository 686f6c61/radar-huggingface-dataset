# alphaedge-ai/mmBERT-base-ell-32768

## Resumen

mmBERT-base-ell-32768 es una versión recortada (trimmed) del encoder multilingüe mmBERT-base de JHU CLSP, optimizada específicamente para griego mediante reducción del vocabulario. El modelo original tiene 256.000 tokens de vocabulario y 306,9 millones de parámetros; esta variante reduce el vocabulario a 32.768 tokens y el total de parámetros a 135,5 millones, lo que supone un 87,20% menos de vocabulario y un 55,86% menos de parámetros. Lo publica el usuario alphaedge-ai bajo licencia MIT.

La relevancia de esta ficha radica en que ilustra una técnica práctica de compresión de encoders multilingües: eliminar los tokens poco frecuentes en el idioma objetivo para reducir huella de memoria y coste de inferencia sin reentrenar desde cero. El modelo mantiene la arquitectura ModernBERT del original y se distribuye en formato safetensors para la librería transformers, con pipeline de fill-mask y feature-extraction.

Al estar especializado en griego, el modelo es adecuado para tareas de representación y clasificación en ese idioma, pero pierde capacidad en otros idiomas cuyos tokens fueron eliminados del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag indica relación "quantized" respecto al base) |
| Idiomas soportados | griego (el) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (frente a 256.000 del original) |
| Modelo base | jhu-clsp/mmBERT-base |
| Pipeline | fill-mask, feature-extraction |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-base, un encoder transformer multilingüe presentado en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). La modificación aplicada es el trimming de vocabulario: se minaron 200.000 textos del conjunto lbourdois/fineweb-2-trimming para identificar los tokens relevantes en griego y se recortó el vocabulario de 256.000 a 32.768 entradas. No se indica que se haya realizado un reentrenamiento completo tras el recorte; la model card señala que el modelo recortado "debería comportarse de forma similar al original" con solo 32.768 tokens.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset de preentrenamiento ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de representaciones (embeddings) para textos en griego mediante feature-extraction.
- Relleno de máscaras (fill-mask) en griego.
- Clasificación y tareas de comprensión de lenguaje natural derivadas de un encoder.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un encoder, no un modelo generativo).
- Capacidades multilingües: limitadas al griego; la model card advierte que puede no funcionar bien en otros idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Búsqueda semántica en griego: usar los embeddings del modelo para indexar y recuperar documentos en griego con un coste de memoria reducido frente al mmBERT-base completo.
- Clasificación de textos griegos: ajuste fino (fine-tuning) para tareas como detección de spam, análisis de sentimiento o categorización de noticias, aprovechando el menor tamaño del vocabulario.
- Relleno de máscaras en pipelines de corrección o sugerencia: el pipeline fill-mask permite predecir tokens enmascarados en textos griegos.
- Sistemas de moderación de contenido en griego: clasificación de comentarios o publicaciones con un encoder ligero desplegable en CPU.
- Extracción de características para modelos downstream: generar embeddings de entrada para clasificadores o sistemas de ranking en griego.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB en el repositorio y 135,5 millones de parámetros, es viable en máquinas sin GPU dedicada para inferencia por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 135,5 millones de parámetros en fp32 serían aproximadamente 0,54 GB de pesos, y en fp16 unos 0,27 GB (estimación a partir del número de parámetros, no dato del autor).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1 GB de VRAM libre.
- Opciones de despliegue: transformers (librería indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-ell-32768 | 135,5 M | 32.768 | griego | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306,9 M | 256.000 | multilingüe | no disponible en la información | Hugging Face |
| Otros encoders especializados en griego | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el modelo base del que deriva: esta variante reduce parámetros un 55,86% y vocabulario un 87,20%, a cambio de perder cobertura multilingüe.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo puede no funcionar bien en idiomas distintos del griego, ya que los tokens poco frecuentes en esos idiomas se eliminaron del vocabulario.
- No hay datos publicados de benchmarks que confirmen el rendimiento tras el recorte; la afirmación de que "debería comportarse de forma similar" al original no está respaldada con métricas en la información disponible.
- Riesgo de sesgos: no disponible.
- Riesgo de alucinación: no aplica de forma directa al ser un encoder, pero no hay evaluación disponible.
- Licencia MIT: permite uso comercial con atribución; no se indican restricciones adicionales.
- Al ser un encoder, no es adecuado para generación de texto libre ni para tareas de razonamiento generativo.
- El campo "quantized" en los tags de relación con el modelo base sugiere que el recorte se trata como una forma de cuantización estructural; conviene verificar la compatibilidad con herramientas que esperen el vocabulario original de 256.000 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-ell-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
