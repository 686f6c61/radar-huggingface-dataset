# alphaedge-ai/mmBERT-base-fra-32768

## Resumen

mmBERT-base-fra-32768 es una versión recortada (trimmed) del modelo de codificación multilingüe jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai y optimizada específicamente para el idioma francés. El recorte se ha realizado mediante reducción del vocabulario, pasando de 256.000 a 32.768 tokens, lo que elimina el 87,20% de las entradas del vocabulario y reduce el tamaño del modelo un 55,86%, de 306.939.648 a 135.497.472 parámetros.

El modelo está pensado para tareas de extracción de características (feature-extraction) y fill-mask en francés, con una huella de memoria mucho menor que el modelo original. Es relevante porque permite desplegar un encoder moderno de calidad en entornos con recursos limitados, a costa de perder cobertura en idiomas distintos del francés.

La arquitectura subyacente es ModernBERT (encoder transformer), según las etiquetas del repositorio, y la licencia es MIT. El repositorio ocupa 0,5 GB y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como quantized) |
| Idiomas soportados | fr (francés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingüe presentado en el artículo "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). No se ha entrenado desde cero: es un proceso de trimming (recorte) aplicado sobre el modelo base, en el que se reduce el vocabulario a los 32.768 tokens más relevantes para el francés.

El proceso de minería de vocabulario utilizó 200.000 textos del conjunto de datos lbourdois/fineweb-2-trimming. No se dispone de información sobre el número de tokens de entrenamiento original, la composición del dataset ni si hubo fases de RLHF o DPO, ya que el modelo es un encoder y no un modelo generativo.

## Capacidades

- Extracción de características (embeddings) para texto en francés.
- Relleno de máscaras (fill-mask) en francés.
- Codificación de texto para tareas downstream: clasificación, similitud semántica, recuperación de información.
- Soporte multilingüe limitado: el recorte de vocabulario elimina tokens poco frecuentes en francés, por lo que el rendimiento en otros idiomas puede degradarse.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento (es un encoder, no un modelo generativo).

## Casos de uso

- Clasificación de textos en francés: el modelo puede generar embeddings de documentos o reseñas para alimentar un clasificador ligero (regresión logística, SVM) en tareas de análisis de sentimiento o categorización, con una huella de memoria reducida.
- Búsqueda semántica en corpus franceses: los embeddings del modelo permiten construir índices vectoriales para recuperación de información en francés, con un coste de almacenamiento mucho menor que el modelo original.
- Relleno de máscaras para corrección o autocompletado: la cabeza fill-mask permite sugerir tokens en textos franceses, útil en herramientas de edición o validación lingüística.
- Sistemas de preguntas y respuestas extractivas: combinado con un cabezal de QA, el encoder puede localizar respuestas en pasajes franceses.
- Deduplicación y agrupamiento de documentos: los embeddings permiten detectar textos duplicados o similares en grandes colecciones en francés.
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente la mitad que el modelo original, es adecuado para servicios en CPU o GPU de gama baja donde el modelo completo no cabría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 135 millones de parámetros en safetensors (aproximadamente 0,5 GB en fp32), la inferencia en fp16 requiere alrededor de 0,3 GB de VRAM, más el overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: transformers (según la model card), y potencialmente ONNX o llama.cpp si se convierte, aunque no se documenta soporte explícito.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-fra-32768 | 135.497.472 | no disponible | fr | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | no disponible | multilingüe | no disponible | Hugging Face |
| Modelos BERT franceses (p. ej. camembert-base) | no disponible | no disponible | fr | no disponible | Hugging Face |

El modelo recortado ofrece aproximadamente la mitad de parámetros que su base, con una cobertura lingüística restringida al francés. Frente a encoders franceses clásicos como CamemBERT, no se dispone de datos comparativos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en francés, por lo que el rendimiento en otros idiomas puede ser deficiente.
- Es un encoder, no un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se han publicado benchmarks que validen la degradación real frente al modelo original.
- Riesgo de sesgos heredados del modelo base y del corpus de minería (fineweb-2).
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-base.
- La longitud de contexto no está documentada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-fra-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Artículo mmBERT: https://arxiv.org/abs/2509.06888
