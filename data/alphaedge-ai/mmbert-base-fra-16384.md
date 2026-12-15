# alphaedge-ai/mmBERT-base-fra-16384

## Resumen

mmBERT-base-fra-16384 es una versión recortada (trimmed) del modelo de codificación multilingüe jhu-clsp/mmBERT-base, especializada en francés y publicada por alphaedge-ai. El modelo reduce el vocabulario original de 256.000 tokens a 16.384 tokens mediante la técnica de trimming, lo que disminuye el tamaño total de 306.939.648 a 122.914.560 parámetros, una reducción del 59,96 %, y reduce el repositorio a 0,5 GB.

La operación mantiene la arquitectura ModernBERT del modelo base y su funcionalidad de extracción de características y fill-mask, pero optimiza la huella de memoria para despliegues en francés. Es relevante porque permite ejecutar un encoder moderno en entornos con recursos limitados sin renunciar por completo a las capacidades del modelo original, aunque a costa de perder cobertura léxica para otros idiomas.

El modelo se distribuye en formato safetensors con licencia MIT y etiquetas de transformers, feature-extraction, fill-mask y trimmed. Su uso previsto es el procesamiento de texto en francés: embeddings, clasificación, búsqueda semántica y tareas de relleno de máscaras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base) |
| Parámetros totales | 122.914.560 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 16384 corresponde al tamaño de vocabulario, no al contexto) |
| Tipos de cuantización | no disponible (pesos safetensors; cuantización no especificada) |
| Idiomas soportados | francés (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | fill-mask / feature-extraction |
| Modelo base | jhu-clsp/mmBERT-base |
| Tamaño del repositorio | 0,5 GB |
| Vocabulario | 16.384 tokens (original: 256.000; reducción del 93,60 %) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer moderno orientado a representaciones multilingües. La modificación principal consiste en el recorte del vocabulario de 256.000 a 16.384 tokens mediante trimming, una técnica que identifica y elimina los tokens menos relevantes para el idioma objetivo.

El proceso de minería de vocabulario utilizó 200.000 textos del conjunto de datos lbourdois/fineweb-2-trimming para determinar qué tokens conservar en francés. El resultado reduce el número de parámetros en un 59,96 % y el tamaño del repositorio a 0,5 GB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino posterior (RLHF/DPO) en la información proporcionada.

## Capacidades

- Extracción de características (embeddings) para texto en francés.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Generación de representaciones contextuales para clasificación y búsqueda semántica.
- Procesamiento de texto en francés con un vocabulario optimizado para ese idioma.
- Compatibilidad con la librería transformers y el ecosistema Hugging Face.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio) en la información disponible.
- Capacidad multilingüe limitada: el recorte de vocabulario elimina tokens poco usados en francés, por lo que el rendimiento en otros idiomas puede degradarse.

## Casos de uso

- Búsqueda semántica en francés: el modelo genera embeddings de documentos y consultas para sistemas de recuperación de información, aprovechando su vocabulario optimizado para francés y su menor huella de memoria.
- Clasificación de textos franceses: se puede usar como encoder para tareas de análisis de sentimiento, detección de spam o categorización de documentos, con un coste de inferencia reducido frente al modelo original.
- Relleno de máscaras en herramientas de edición: el pipeline fill-mask permite sugerir palabras en contextos franceses, útil en correctores o asistentes de escritura.
- Indexación de corpus en entornos con recursos limitados: al ocupar 0,5 GB y 122,9 millones de parámetros, es adecuado para despliegues en CPU o GPUs de gama media donde el modelo original de 306,9 millones de parámetros no cabría con holgura.
- Sistemas de recomendación basados en contenido: los embeddings del modelo pueden representar artículos o productos en francés para calcular similitud y generar recomendaciones.
- Procesamiento por lotes en pipelines de datos: su menor tamaño permite procesar grandes volúmenes de texto francés en tareas de deduplicación, clustering o etiquetado automático con menor consumo de memoria.
- Búsqueda dentro de aplicaciones: integración como encoder en motores de búsqueda locales para consultas en francés, con latencia reducida gracias al menor número de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 122,9 millones de parámetros en safetensors, el modelo ocupa aproximadamente 0,5 GB en precisión de 32 bits, por lo que cabría en GPUs consumer de gama media y en CPU.
- GPU recomendadas: no disponible; por tamaño, es viable en GPUs consumer como RTX 3060, RTX 4060 o superiores, así como en A100, H100 o T4 para despliegues en servidor.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre, aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: transformers (librería indicada en la model card); no se ha documentado compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-fra-16384 | 122.914.560 | 16.384 | fr | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | multilingüe | no disponible en la información | Hugging Face |
| Modelos encoder en francés de tamaño similar | no disponible | no disponible | fr | no disponible | no disponible |

El modelo comparativo principal es su base jhu-clsp/mmBERT-base, del que hereda arquitectura y capacidades pero con un 59,96 % menos de parámetros y un vocabulario reducido un 93,60 %. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en francés, por lo que el rendimiento en otros idiomas puede ser deficiente.
- El modelo está optimizado exclusivamente para francés; no debe usarse como encoder multilingüe general.
- Riesgo de alucinación no aplica de forma directa a un encoder, pero los embeddings y predicciones fill-mask pueden reflejar sesgos presentes en los datos de minería (200.000 textos de fineweb-2-trimming).
- No se han publicado benchmarks que validen la degradación exacta respecto al modelo original.
- La licencia MIT permite uso comercial, pero se recomienda verificar los términos del modelo base jhu-clsp/mmBERT-base, cuya licencia no se detalla en la información proporcionada.
- El sufijo 16384 del nombre corresponde al tamaño de vocabulario, no a la longitud de contexto; no se ha documentado la ventana de contexto real.
- No se ha documentado soporte para tool calling, agentes ni tareas generativas; su uso previsto es de extracción de características y fill-mask.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-fra-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT (arXiv:2509.06888): https://arxiv.org/abs/2509.06888
