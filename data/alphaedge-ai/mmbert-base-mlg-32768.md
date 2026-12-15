# alphaedge-ai/mmBERT-base-mlg-32768

## Resumen

mmBERT-base-mlg-32768 es una versión podada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-base, optimizada específicamente para malgache (código de idioma `mg`). El modelo reduce el vocabulario original de 256.000 tokens a 32.768 tokens mediante la técnica de trimming, lo que rebaja el tamaño del modelo de 306.939.648 a 135.497.472 parámetros (un 55,86% menos) y el repositorio a 0,5 GB. Lo publica alphaedge-ai bajo licencia MIT y se distribuye en formato safetensors para la librería transformers.

El modelo conserva la arquitectura ModernBERT del original y está pensado para tareas de extracción de características y fill-mask en malgache, con una huella de memoria mucho menor que el modelo base. Es relevante para despliegues en entornos con recursos limitados que necesitan un codificador multilingüe especializado en un único idioma de bajos recursos, aunque pierde capacidad para el resto de idiomas al eliminar los tokens poco frecuentes en malgache.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base tiene relación "quantized" en el Hub) |
| Idiomas soportados | malgache (`mg`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-base, un codificador multilingüe de la familia ModernBERT presentado en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). La poda se realizó con el método de trimming descrito en el blog de Hugging Face "Introduction to Trimming", que reduce el vocabulario eliminando los tokens no utilizados en el idioma objetivo. El proceso de minería empleó 99.745 textos del dataset lbourdois/fineweb-2-trimming para determinar qué tokens conservar.

El resultado mantiene 32.768 tokens de vocabulario (una reducción del 87,20% respecto a los 256.000 originales) y 135.497.472 parámetros frente a los 306.939.648 del modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Extracción de características (feature-extraction) para representaciones de texto en malgache.
- Relleno de máscaras (fill-mask), tarea declarada en el pipeline del modelo.
- Codificación de texto para tareas downstream como clasificación, similitud semántica o recuperación.
- Capacidad multilingüe limitada: el vocabulario podado está orientado a malgache y puede degradar el rendimiento en otros idiomas.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Clasificación de textos en malgache: usar las representaciones del encoder como entrada para un clasificador ligero (por ejemplo, regresión logística o una cabeza fine-tuned) en tareas de moderación o categorización de contenido.
- Búsqueda semántica en corpus malgaches: generar embeddings con el modelo para indexar y recuperar documentos por similitud, aprovechando su huella reducida de 0,5 GB.
- Relleno de máscaras para corrección o autocompletado: emplear el pipeline fill-mask en herramientas de asistencia de escritura en malgache.
- Etiquetado de secuencias (NER, POS): fine-tuning del encoder para extracción de entidades en textos malgaches con recursos de GPU modestos.
- Análisis de sentimiento en reseñas o redes sociales en malgache: fine-tuning sobre un dataset etiquetado, con despliegue en CPU o GPU consumer.
- Sistemas de recomendación basados en contenido: calcular embeddings de descripciones de productos o artículos en malgache para medir similitud.
- Preprocesamiento en pipelines de NLP de bajos recursos: usar el modelo como backbone compacto cuando el presupuesto de memoria es limitado y el idioma objetivo es el malgache.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en precisión completa (135 millones de parámetros en fp32 rondan 0,54 GB); en fp16/bf16 alrededor de 0,27 GB más overhead.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 2 GB o más de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (librería declarada), y por compatibilidad con safetensors, potencialmente vLLM, TGI o llama.cpp si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-mlg-32768 | 135.497.472 | 32.768 | no disponible | MIT | Podado para malgache |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible | Modelo base multilingüe original |
| Otros encoders multilingües (p. ej. XLM-R base) | ~278M | ~250.000 | 512 | MIT | Alternativa multilingüe general |

La ventaja principal del modelo podado es su menor tamaño (55,86% menos parámetros) y su vocabulario específico para malgache, a costa de perder cobertura multilingüe.

## Limitaciones y advertencias

- El vocabulario reducido elimina tokens de otros idiomas, por lo que el rendimiento fuera del malgache puede degradarse notablemente.
- No se han publicado benchmarks que validen el rendimiento tras la poda; la model card afirma que "debería comportarse de forma similar" al original, pero sin datos cuantitativos.
- Riesgo de alucinación no aplica directamente a un encoder, pero sí la posible pérdida de precisión en representaciones semánticas.
- Licencia MIT: permite uso comercial con atribución, sin restricciones adicionales conocidas.
- La longitud de contexto no está documentada en la información proporcionada; conviene verificarla en la configuración del modelo antes de usarlo en secuencias largas.
- El modelo tiene pocas descargas (28) y ningún like, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-mlg-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Paper mmBERT: https://arxiv.org/abs/2509.06888
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
