# alphaedge-ai/mmBERT-small-bul-16384

## Resumen

mmBERT-small-bul-16384 es una versión reducida mediante trimming del modelo jhu-clsp/mmBERT-small, un encoder multilingüe de la familia ModernBERT. Lo publica el usuario alphaedge-ai y está optimizado específicamente para el idioma búlgaro (código `bg`) mediante la reducción del vocabulario de 256.000 a 16.384 tokens, lo que elimina el 93,60% de las entradas del vocabulario y reduce el tamaño del modelo un 65,49%, pasando de 140.493.696 a 48.481.152 parámetros.

El modelo está pensado para tareas de extracción de características y fill-mask en búlgaro, con una huella de memoria mucho menor que el original (repositorio de 0,2 GB en safetensors). Es relevante porque permite desplegar un encoder multilingüe moderno en entornos con recursos limitados cuando solo se necesita un idioma concreto, a costa de perder capacidad para otras lenguas.

La operación de trimming se realizó con 200.000 textos del dataset lbourdois/fineweb-2-trimming. La licencia es MIT y el modelo se distribuye en formato transformers/safetensors, compatible con endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se marca como quantized en los metadatos) |
| Idiomas soportados | búlgaro (bg) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Datos adicionales de la model card:

| Metrica | Original (mmBERT-small) | Trimmed | Reduccion |
|---|---|---|---|
| Tamano de vocabulario | 256.000 tokens | 16.384 tokens | 93,60% |
| Parametros | 140.493.696 | 48.481.152 | 65,49% |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small, un encoder transformer multilingüe presentado en el paper mmBERT: A Modern Multilingual Encoder with Annealed Language Learning (arXiv:2509.06888). No se ha entrenado desde cero: es un proceso de trimming (poda de vocabulario) aplicado sobre el modelo original, que conserva los pesos del encoder y reasigna el embedding y la cabeza de salida al nuevo vocabulario de 16.384 tokens.

El proceso de selección de tokens se realizó con 200.000 textos del dataset lbourdois/fineweb-2-trimming, orientado a identificar los tokens más relevantes para el búlgaro. No se dispone de información sobre el número de tokens de entrenamiento del modelo original, la composición detallada del dataset ni si hubo fases de RLHF o DPO (los encoders de este tipo normalmente no las usan). Tampoco se detallan innovaciones técnicas adicionales más allá del propio método de trimming descrito en el blog de Hugging Face.

## Capacidades

- Extracción de características (feature-extraction) y representaciones contextuales para texto en búlgaro.
- Relleno de máscaras (fill-mask), gracias a la cabeza de modelado de lenguaje enmascarado.
- Procesamiento de texto en búlgaro con un vocabulario optimizado para ese idioma.
- No soporta generación de texto autoregresiva, tool calling, agentes ni razonamiento multi-paso (es un encoder, no un modelo generativo).
- Capacidades multilingües muy limitadas: la model card advierte explícitamente de que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco usados en búlgaro.
- No se mencionan capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Clasificación de texto en búlgaro: usar los embeddings del encoder como entrada a un clasificador ligero (sentimiento, spam, categorización de tickets) en producción, aprovechando el reducido tamaño de 48 millones de parámetros.
- Búsqueda semántica y recuperación de información en búlgaro: generar embeddings de documentos y consultas para un motor de búsqueda vectorial, con menor coste de memoria que el modelo original.
- Reranking de resultados: puntuar pares consulta-documento en pipelines de RAG en búlgaro, donde un encoder pequeño ofrece baja latencia.
- Rellenado de huecos (fill-mask) en herramientas de edición o corrección: sugerir tokens faltantes en textos búlgaros para asistentes de escritura.
- Extracción de entidades y etiquetado de secuencias: afinar el modelo con una cabeza token-classification para NER en búlgaro en entornos con GPU modestas.
- Despliegue en dispositivos con recursos limitados: al ocupar 0,2 GB en safetensors, es adecuado para servicios edge o contenedores pequeños que solo atienden contenido en búlgaro.
- Filtrado y deduplicación de corpus: calcular similitudes entre documentos búlgaros en pipelines de curación de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "debería rendir de forma similar al original" con 16.384 tokens, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 48,5 millones de parámetros; en fp32 ocupa aproximadamente 0,19 GB de pesos, y en fp16/bf16 alrededor de 0,1 GB. Con activaciones y overhead, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU sin problemas para cargas moderadas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer, como indica la model card), y en general cualquier runtime compatible con safetensors; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (son orientados a modelos generativos, no a encoders).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-bul-16384 | 48,5 M | 16.384 | no disponible | bg | MIT |
| jhu-clsp/mmBERT-small (original) | 140,5 M | 256.000 | no disponible | multilingüe | no disponible en la informacion |
| Otros encoders búlgaros (p. ej. variantes de BERT multilingüe) | no disponible | no disponible | no disponible | bg/multilingüe | no disponible |

La comparativa directa más relevante es con el modelo base: el trimmed reduce parámetros un 65,49% y vocabulario un 93,60%, a cambio de perder cobertura multilingüe. No se dispone de datos de benchmarks para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- El modelo está especializado en búlgaro; su rendimiento en otros idiomas puede degradarse notablemente porque se eliminaron tokens no usados en búlgaro.
- Al ser un encoder, no genera texto ni soporta conversaciones, tool calling o agentes.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir predicciones erróneas en fill-mask o clasificación si el dominio se aleja de los datos de trimming.
- No se han publicado benchmarks que validen el rendimiento tras el trimming; la afirmación de que "debería rendir similar" no está cuantificada.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-small, cuyo detalle de licencia no aparece en la información proporcionada.
- El modelo tiene muy pocas descargas (25) y ningún like, por lo que no hay evidencia comunitaria de uso en producción.
- La longitud de contexto no está documentada en la información disponible; no debe asumirse un valor concreto.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-bul-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
