# alphaedge-ai/mmBERT-base-eus-16384

## Resumen

mmBERT-base-eus-16384 es una versión podada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-base, optimizada específicamente para euskera mediante reducción del vocabulario. El modelo resultante conserva 16.384 tokens de los 256.000 originales, lo que reduce el tamaño del modelo un 59,96% (de 306.939.648 a 122.914.560 parámetros) y rebaja la huella de memoria de forma drástica, manteniendo un rendimiento esperado similar al original en euskera.

El modelo está pensado para tareas de extracción de características y fill-mask en euskera, y es relevante porque permite desplegar un codificador multilingüe moderno en entornos con recursos limitados sin renunciar a la arquitectura ModernBERT subyacente. La poda se realizó con el método de trimming descrito en el blog de Hugging Face, usando 200.000 textos del conjunto lbourdois/fineweb-2-trimming para identificar los tokens relevantes del euskera.

Al estar especializado en un único idioma, no se recomienda su uso en otras lenguas: los tokens poco frecuentes en euskera fueron eliminados del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | euskera (eu) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un codificador transformer multilingüe presentado en el artículo arXiv:2509.06888 (mmBERT: A Modern Multilingual Encoder with Annealed Language Learning). No se ha entrenado desde cero: es una versión podada del modelo base, con el vocabulario reducido de 256.000 a 16.384 tokens (una reducción del 93,60%).

La poda se llevó a cabo con el método de trimming, que selecciona los tokens más relevantes para el euskera a partir de 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de información sobre el número de tokens de entrenamiento original, la composición del dataset de preentrenamiento ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia poda del vocabulario.

## Capacidades

- Extracción de características (feature-extraction) para textos en euskera.
- Relleno de máscaras (fill-mask) en euskera.
- Codificación de texto para tareas downstream: clasificación, NER, similitud semántica y recuperación.
- Soporte multilingüe limitado: solo euskera; el resto de idiomas puede degradarse por la eliminación de tokens.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento (es un encoder, no un modelo generativo).
- No se documenta soporte de visión ni audio.

## Casos de uso

- Clasificación de textos en euskera: usar los embeddings del modelo como entrada para un clasificador ligero (regresión logística o MLP) en tareas como análisis de sentimiento o detección de spam en medios vascos.
- Reconocimiento de entidades nombradas (NER) en euskera: ajustar una cabeza de token classification sobre las representaciones del encoder para extraer personas, lugares y organizaciones de noticias o documentos administrativos.
- Búsqueda semántica y recuperación de información: generar embeddings de documentos y consultas en euskera para un motor de búsqueda vectorial, aprovechando la reducción de memoria del modelo podado.
- Relleno de máscaras para asistencia de escritura: usar la tarea fill-mask para sugerir palabras en herramientas de corrección o edición de textos en euskera.
- Sistemas de preguntas y respuestas extractivas: combinar el encoder con una cabeza de QA para localizar respuestas en corpus en euskera.
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente 0,5 GB en el repositorio y tener 122,9 millones de parámetros, es adecuado para servidores modestos o incluso CPU en tareas de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para los pesos (122,9 millones de parámetros); menos aún en fp16 o cuantizado.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU para cargas moderadas.
- Cabe en cualquier GPU consumer, incluidas las integradas, gracias a su tamaño reducido.
- Opciones de despliegue: transformers (biblioteca indicada en la model card), y previsiblemente ONNX o llama.cpp no aplican por ser un encoder; vLLM y TGI no están documentados para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mmBERT-base-eus-16384 | 122.914.560 | no disponible | euskera | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | no disponible | multilingüe | no disponible | Hugging Face |
| mBERT (bert-base-multilingual-cased) | ~178.000.000 | 512 | multilingüe | Apache 2.0 | Hugging Face |

El modelo comparado más directo es su base jhu-clsp/mmBERT-base, del que hereda arquitectura y rendimiento esperado en euskera con un 59,96% menos de parámetros. Frente a mBERT, mmBERT-base-eus-16384 es más pequeño y está especializado en euskera, aunque pierde cobertura multilingüe.

## Limitaciones y advertencias

- El modelo solo está optimizado para euskera; su rendimiento en otros idiomas puede degradarse notablemente porque se eliminaron tokens del vocabulario.
- Al ser un encoder, no genera texto libre ni admite instrucciones; solo produce representaciones o predicciones fill-mask.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede haber errores en las predicciones de fill-mask y en tareas downstream.
- La licencia MIT permite uso comercial sin restricciones significativas, siempre que se conserve el aviso de copyright.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; conviene validar el modelo en el dominio concreto antes de producción.
- La información sobre longitud de contexto y cuantizaciones no está disponible en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-eus-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de poda: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Artículo mmBERT: https://arxiv.org/abs/2509.06888
