# alphaedge-ai/mmBERT-base-mya-16384

## Resumen

mmBERT-base-mya-16384 es una versión recortada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-base, especializada en birmano (código de idioma `my`) mediante reducción del vocabulario. El modelo lo publica el usuario alphaedge-ai y deriva del trabajo original de JHU CLSP (Marc Marone, Orion Weller y colaboradores), presentado en el artículo arXiv 2509.06888 "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning".

La operación de trimming reduce el vocabulario de 256.000 a 16.384 tokens (un 93,60% menos) y el total de parámetros de 306.939.648 a 122.914.560 (un 59,96% menos), lo que se traduce en un repositorio de solo 0,5 GB. El resultado es un encoder ModernBERT de extracción de características y fill-mask con una huella de memoria mucho menor, pensado para despliegues en entornos con recursos limitados donde solo se necesita procesar birmano.

Su relevancia radica en que permite ejecutar un encoder multilingüe moderno en hardware modesto sin renunciar a la arquitectura original, a costa de perder cobertura en el resto de idiomas. Está etiquetado con licencia MIT y es compatible con los endpoints de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 122.914.560 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el modelo base se etiqueta como `quantized` en la relación con el base) |
| Idiomas soportados | birmano (`my`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingüe entrenado con la técnica de "annealed language learning" descrita en el artículo arXiv 2509.06888. No se ha reentrenado desde cero: la adaptación consiste en un recorte del vocabulario (trimming) para conservar únicamente los tokens relevantes para el birmano.

El proceso de selección de tokens se realizó sobre 200.000 textos del conjunto de datos lbourdois/fineweb-2-trimming, según indica la model card. El vocabulario resultante tiene 16.384 tokens frente a los 256.000 del original. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición completa del dataset ni si hubo fases de RLHF o DPO (en un encoder de este tipo no es lo habitual). Tampoco se detallan innovaciones adicionales más allá del propio recorte de vocabulario.

## Capacidades

- Extracción de características (feature extraction) para representaciones de texto en birmano.
- Tarea fill-mask (predicción de tokens enmascarados) en birmano.
- Codificación de texto para tareas downstream de clasificación, NER o similitud semántica.
- Soporte multilingüe limitado: solo birmano de forma fiable; el resto de idiomas puede degradarse al haberse eliminado tokens.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (es un encoder, no un modelo generativo).
- No se documentan capacidades de visión, audio ni modo de pensamiento.

## Casos de uso

- Búsqueda semántica en birmano: el modelo genera embeddings de 122,9 millones de parámetros que pueden indexarse en bases vectoriales para recuperación de documentos en birmano con un coste de memoria muy reducido.
- Clasificación de texto en birmano: se puede añadir una cabeza de clasificación sobre las representaciones del encoder para moderación de contenido, análisis de sentimiento o categorización de noticias.
- Reconocimiento de entidades nombradas (NER) en birmano: el encoder sirve como base para un modelo token-classification afinado con datos anotados en birmano.
- Rellenado de máscaras (fill-mask) para corrección o autocompletado de texto en birmano en editores y herramientas de escritura.
- Sistemas de preguntas y respuestas extractivas: combinado con un lector sobre las representaciones del encoder, permite localizar respuestas en pasajes en birmano.
- Despliegue en dispositivos con recursos limitados: al ocupar 0,5 GB en disco y 122,9 millones de parámetros, cabe en GPUs de consumo e incluso en CPU para inferencia por lotes de baja latencia.
- Deduplicación y agrupamiento de documentos en birmano: los embeddings permiten calcular similitud entre textos para eliminar duplicados en corpus de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta las métricas de reducción de vocabulario y parámetros (93,60% y 59,96% respectivamente) y afirma que el modelo recortado "debería comportarse de forma similar al original" en birmano, sin cifras de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (122,9 millones de parámetros × 4 bytes), más overhead de activaciones y tokenizador.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; funciona en RTX 3060, RTX 4090, A100, H100 y también en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (e incluso en GPUs integradas con suficiente memoria compartida).
- Opciones de despliegue: transformers (librería indicada en la model card), y por compatibilidad con safetensors y ModernBERT, potencialmente vLLM, TGI o llama.cpp si existe soporte para la arquitectura; no se documenta explícitamente en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-mya-16384 | 122.914.560 | 16.384 | birmano | MIT | no disponible |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | multilingüe | no disponible en la información | no disponible |
| Otros encoders birmanos (p. ej. bert-base-multilingual-cased) | no disponible | no disponible | multilingüe | no disponible | no disponible |

La comparación más directa es con su modelo base jhu-clsp/mmBERT-base: el recortado es un 59,96% más pequeño en parámetros y un 93,60% menor en vocabulario, a cambio de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo ni de otros modelos birmanos específicos en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en birmano, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- La model card advierte explícitamente de que el modelo "puede no funcionar bien para otros idiomas".
- No hay benchmarks publicados que confirmen la afirmación de rendimiento similar al original en birmano.
- Al ser un encoder, no genera texto libre ni soporta razonamiento multi-paso, tool calling ni agentes.
- No se documenta la longitud máxima de contexto soportada, lo que dificulta planificar despliegues con entradas largas.
- Riesgo de sesgos y alucinaciones no evaluado en la información disponible; en tareas fill-mask puede producir predicciones incorrectas o sesgadas según los datos de entrenamiento del modelo base.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no se detalla en la información proporcionada.
- El modelo tiene muy pocas descargas (25) y ningún like, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-mya-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Artículo mmBERT (arXiv): https://arxiv.org/abs/2509.06888
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
