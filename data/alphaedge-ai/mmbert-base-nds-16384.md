# alphaedge-ai/mmBERT-base-nds-16384

## Resumen

mmBERT-base-nds-16384 es una versión podada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai y optimizada específicamente para el bajo alemán (nds, Low German). El proceso de trimming reduce el vocabulario original de 256.000 tokens a 16.384, lo que elimina el 93,60% de las entradas del vocabulario y Reduce el tamaño del modelo de 306.939.648 a 122.914.560 parámetros (un 59,96% menos), manteniendo la arquitectura ModernBERT del modelo original.

El objetivo es ofrecer un encoder de extracción de características y fill-mask con una huella de memoria mucho menor para aplicaciones en bajo alemán, a costa de perder cobertura en otros idiomas cuyos tokens fueron eliminados del vocabulario. Es relevante para despliegues en entornos con recursos limitados donde solo se necesita procesar texto en nds, ya que el modelo resultante cabe en el repositorio con 0,5 GB de pesos en safetensors.

La poda se realizó mediante minería sobre 64.948 textos del dataset lbourdois/fineweb-2-trimming, seleccionando los tokens más relevantes para el bajo alemán antes de recortar la matriz de embeddings y la capa de salida del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base es cuantizable, pero no se detallan formatos) |
| Idiomas soportados | nds (bajo alemán) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingüe presentado en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). ModernBERT incorpora mejoras sobre BERT clásico como atención con rotatory position embeddings (RoPE), atención alterna local/global y mayor eficiencia computacional, aunque la model card no detalla la configuración exacta de capas ni la longitud de contexto máxima.

El entrenamiento del modelo base está documentado en el paper de mmBERT, pero esta versión concreta no ha sido reentrenada: es el resultado de aplicar trimming (poda de vocabulario) sobre el modelo base. El proceso consistió en minar 64.948 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens más frecuentes y relevantes en bajo alemán, y posteriormente recortar el vocabulario de 256.000 a 16.384 tokens, eliminando las filas correspondientes de la matriz de embeddings y de la capa de salida. No se indica si hubo fine-tuning posterior tras la poda, ni datos sobre RLHF/DPO (no aplica a un encoder de este tipo).

## Capacidades

- Extracción de características (feature-extraction): genera representaciones vectoriales de texto para tareas downstream como clasificación, NER o similitud semántica.
- Fill-mask: predicción de tokens enmascarados, útil para tareas de lenguaje enmascarado y evaluación intrínseca.
- Procesamiento de texto en bajo alemán (nds) con un vocabulario especializado de 16.384 tokens.
- Compatible con la librería transformers y con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta generación de texto autoregresiva, tool calling, agentes ni capacidades multimodales (es un encoder, no un modelo generativo).
- Capacidad multilingüe muy limitada: al eliminar tokens de otros idiomas, el rendimiento fuera del bajo alemán se degrada notablemente según advierte la propia model card.

## Casos de uso

- Clasificación de textos en bajo alemán: usar el modelo como encoder para extraer embeddings y entrenar un clasificador ligero (por ejemplo, detección de temas o análisis de sentimiento) en corpus de nds, aprovechando su reducido tamaño de 122,9M de parámetros.
- Búsqueda semántica y recuperación de documentos: generar embeddings de documentos y consultas en bajo alemán para un motor de búsqueda vectorial, con menor coste de memoria que el modelo base completo.
- Etiquetado de secuencias (NER, POS): afinar el encoder para tareas token-level en textos en nds, donde el vocabulario reducido cubre los tokens más frecuentes del idioma.
- Fill-mask para corrección o autocompletado asistido: utilizar la cabeza de fill-mask para sugerir tokens enmascarados en textos de bajo alemán, por ejemplo en herramientas de asistencia editorial.
- Evaluación lingüística intrínseca: medir la calidad de representaciones en nds mediante tareas de fill-mask o probing, como referencia para comparar con el modelo base.
- Despliegue en entornos con recursos limitados: servir el modelo en CPU o GPU de gama baja para pipelines de procesamiento de texto en nds, gracias a que el repo ocupa 0,5 GB y el modelo es un 59,96% más pequeño que el original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 122,9M de parámetros en fp32 serían aproximadamente 0,5 GB de pesos, y en fp16/bf16 alrededor de 0,25 GB, más el overhead de activaciones.
- GPU recomendadas: no disponible; por tamaño, el modelo es apto para GPUs consumer (RTX 3060, RTX 4090) e incluso CPU.
- Cabe en GPU consumer: sí, por su tamaño reducido (122,9M de parámetros), aunque no hay datos oficiales de latencia.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), endpoints de Hugging Face (tag endpoints_compatible); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-nds-16384 | 122.914.560 | 16.384 | no disponible | nds | MIT |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | multilingüe | no disponible en la información |
| Otros encoders podados para nds | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base jhu-clsp/mmBERT-base es la referencia directa: triplica aproximadamente el número de parámetros y tiene un vocabulario 15,6 veces mayor, pero cubre muchos más idiomas. La versión podada sacrifica cobertura multilingüe por eficiencia en bajo alemán.

## Limitaciones y advertencias

- Rendimiento degradado fuera del bajo alemán: la model card advierte explícitamente de que los tokens no comunes en nds fueron eliminados, por lo que el modelo puede no funcionar bien en otros idiomas.
- Riesgo de alucinación: al ser un encoder de fill-mask, las predicciones de tokens enmascarados pueden ser incorrectas; no es un modelo generativo, pero el fill-mask puede producir sugerencias poco fiables.
- Sesgos: no se documentan sesgos específicos en la información disponible; al derivar de un modelo multilingüe podado, puede heredar sesgos del corpus de entrenamiento original.
- Limitaciones de contexto: la longitud máxima de contexto no está indicada en la información proporcionada.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no se indican restricciones adicionales.
- Caveat para producción: el proceso de trimming no garantiza paridad exacta con el modelo original; la model card indica que "debería comportarse de forma similar" pero no aporta métricas que lo confirmen. El modelo tiene solo 6 descargas y 0 likes en el Hub, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-nds-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
