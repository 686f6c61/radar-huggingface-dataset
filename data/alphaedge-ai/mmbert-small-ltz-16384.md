# alphaedge-ai/mmBERT-small-ltz-16384

## Resumen

mmBERT-small-ltz-16384 es una versión podada (trimmed) del modelo encoder multilingüe jhu-clsp/mmBERT-small, publicada por alphaedge-ai y optimizada específicamente para luxemburgués. El proceso de trimming reduce el vocabulario original de 256.000 tokens a 16.384, lo que recorta el tamaño del modelo un 65,49% (de 140.493.696 a 48.481.152 parámetros) manteniendo la arquitectura ModernBERT subyacente.

El modelo se distribuye como feature-extraction / fill-mask con licencia MIT y está pensado para tareas de representación y enmascaramiento en luxemburgués con una huella de memoria mucho menor que el original. Es relevante para despliegues en entornos con recursos limitados o para pipelines que solo necesitan un idioma concreto, aunque el autor advierte de que el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens poco frecuentes en la selección.

La poda se realizó con el método de trimming documentado por Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para minar los tokens a conservar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como quantized) |
| Idiomas soportados | luxemburgués (lb) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de jhu-clsp/mmBERT-small, un encoder transformer multilingüe presentado en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). No se ha entrenado desde cero: es el modelo base al que se le ha aplicado una reducción de vocabulario mediante trimming, pasando de 256.000 a 16.384 tokens (reducción del 93,60% en vocabulario).

El proceso de selección de tokens se basó en el minado de 200.000 textos del dataset lbourdois/fineweb-2-trimming, orientado al luxemburgués. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset original ni si hubo fases de RLHF o DPO; el autor indica únicamente que el modelo podado debería comportarse de forma similar al original en el idioma objetivo.

## Capacidades

- Generación de representaciones (embeddings) para feature extraction.
- Relleno de máscaras (fill-mask) en luxemburgués.
- Procesamiento de texto en luxemburgués con vocabulario reducido y específico.
- Compatible con la librería transformers y con endpoints del Hub.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad.
- Capacidad multilingüe limitada: el autor advierte de que el rendimiento en otros idiomas puede ser deficiente tras la poda.

## Casos de uso

- Búsqueda semántica en luxemburgués: usar los embeddings del modelo para indexar y recuperar documentos en luxemburgués en un motor vectorial, aprovechando su reducida huella de memoria (0,2 GB de repo) para despliegues ligeros.
- Clasificación de textos en luxemburgués: extraer representaciones y entrenar una cabeza de clasificación para moderación, categorización o análisis de sentimiento en corpus luxemburgueses.
- Relleno de máscaras en herramientas de asistencia de escritura: el pipeline fill-mask permite sugerir tokens en contextos incompletos para editores o correctores en luxemburgués.
- Preprocesado en pipelines de NLP de bajo recurso: servir como encoder base en entornos con GPU consumer o incluso CPU, donde el modelo original de 140M parámetros resultaría demasiado pesado.
- Extracción de características para sistemas de clustering o deduplicación de documentos en luxemburgués, con menor coste de almacenamiento de embeddings al usar un vocabulario de 16.384 tokens.
- Integración en microservicios de inferencia: al ser compatible con transformers y endpoints del Hub, puede desplegarse como servicio de embeddings para aplicaciones internas con presupuesto de memoria ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (48,5M parámetros), aproximadamente 0,2-0,4 GB en fp16/bf16; el tamaño del repo es de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), endpoints del Hub; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-ltz-16384 | 48.481.152 | 16.384 | luxemburgués | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (original) | 140.493.696 | 256.000 | multilingüe | no disponible en la informacion | Hugging Face |
| Otros encoders multilingües pequeños (p. ej. familia mBERT/XLM-R small) | no disponible | no disponible | multilingüe | no disponible | no disponible |

La comparación principal es con su modelo base: el podado reduce parámetros un 65,49% y vocabulario un 93,60%, a cambio de perder cobertura multilingüe fuera del luxemburgués.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al derivar de un corpus web (fineweb-2) puede heredar sesgos del mismo.
- Riesgo de alucinación: al ser un encoder de fill-mask y feature extraction, el riesgo se limita a predicciones de tokens; no genera texto libre extenso.
- Limitaciones de contexto o idioma: el rendimiento en idiomas distintos del luxemburgués puede degradarse notablemente porque se eliminaron tokens poco frecuentes en la selección; la longitud de contexto no está documentada.
- Restricciones de licencia: MIT, permite uso comercial con atribución; el modelo base jhu-clsp/mmBERT-small debe verificarse por separado.
- Caveats para producción: el modelo tiene 28 descargas y 0 likes, sin benchmarks publicados; conviene validar su calidad frente al original antes de sustituirlo en producción. El tag base_model_relation: quantized sugiere que los pesos pueden estar cuantizados, aunque no se detalla el esquema.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-ltz-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
