# alphaedge-ai/mmBERT-base-gla-16384

## Resumen

mmBERT-base-gla-16384 es una versión podada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai y optimizada específicamente para gaélico escocés (gd). El proceso de trimming reduce el vocabulario original de 256.000 tokens a 16.384, lo que elimina los tokens poco frecuentes en el idioma objetivo y disminuye el tamaño del modelo un 59,96% (de 306.939.648 a 122.914.560 parámetros). El resultado es un modelo de extracción de características y fill-mask con una huella de memoria mucho menor, pensado para despliegues en entornos con recursos limitados.

La relevancia de esta ficha radica en que muestra una técnica práctica de compresión de vocabulario aplicada a un modelo ModernBERT multilingüe: mantiene la arquitectura y el conocimiento del modelo base mientras recorta drásticamente el coste de embedding y de inferencia. El modelo se distribuye en formato safetensors bajo licencia MIT y es compatible con la librería transformers y con endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el nombre del modelo sugiere 16.384 tokens, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como relación "quantized" en los metadatos del Hub) |
| Idiomas soportados | gaélico escocés (gd) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). No se ha entrenado desde cero: es un proceso de trimming que reduce el vocabulario de 256.000 a 16.384 tokens (una reducción del 93,60%) y, con ello, el tamaño total del modelo en un 59,96%.

El vocabulario podado se seleccionó mediante minería sobre 195.647 textos del conjunto de datos lbourdois/fineweb-2-trimming, orientado al gaélico escocés. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo fases de RLHF o DPO; al tratarse de un encoder de extracción de características, estas técnicas no son habituales. La innovación técnica destacable es precisamente el método de trimming descrito en el blog de Hugging Face "Introduction to Trimming".

## Capacidades

- Extracción de características (feature-extraction) y representaciones contextuales de texto en gaélico escocés.
- Relleno de máscaras (fill-mask), tarea declarada en el pipeline del modelo.
- Codificación de texto para tareas downstream de clasificación, NER o similitud semántica, siempre que se ajuste con datos del idioma objetivo.
- Capacidades multilingües muy limitadas: al eliminar tokens de otros idiomas, el rendimiento fuera del gaélico escocés puede degradarse notablemente.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento (etiquetas think).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Búsqueda semántica en corpus en gaélico escocés: el modelo genera embeddings contextuales con una ventana de contexto amplia (según el nombre, 16.384 tokens), adecuados para indexar documentos y recuperar pasajes relevantes con un coste de memoria reducido.
- Clasificación de textos y análisis de sentimiento en gaélico: se puede ajustar (fine-tuning) la cabeza de clasificación sobre las representaciones del encoder, aprovechando que el vocabulario está especializado en el idioma.
- Reconocimiento de entidades nombradas (NER) en documentos históricos o administrativos en gaélico: el modelo sirve como base para etiquetado de secuencias con un footprint de 122,9 millones de parámetros.
- Relleno de huecos (fill-mask) en herramientas de asistencia a la escritura o corrección de textos en gaélico escocés, tarea para la que el pipeline está declarado.
- Despliegue en entornos con recursos limitados (edge, CPU o GPU de gama baja): la reducción del 59,96% en parámetros y del 93,60% en vocabulario facilita la inferencia en dispositivos con poca VRAM o RAM.
- Investigación lingüística computacional sobre gaélico escocés: obtención de representaciones para estudios de similitud léxica o clustering de documentos con un modelo ligero y de licencia permisiva (MIT).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 122,9 millones de parámetros en safetensors, la inferencia en precisión completa (fp32) requiere aproximadamente 0,5 GB de memoria; en fp16/bf16, alrededor de 0,25 GB. No se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es más que suficiente; también puede ejecutarse en CPU sin problemas dado el tamaño reducido.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: transformers (librería declarada), endpoints de inferencia del Hub (tag endpoints_compatible); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-gla-16384 | 122.914.560 | no disponible (sugerido 16.384) | gd | MIT | Versión podada del mmBERT-base para gaélico escocés |
| jhu-clsp/mmBERT-base | 306.939.648 | no disponible | multilingüe | no disponible en la información | Modelo base original, vocabulario de 256.000 tokens |
| Otros modelos para gaélico escocés | no disponible | no disponible | gd | no disponible | No se dispone de alternativas comparables en la información proporcionada |

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede no funcionar bien en otros idiomas, ya que los tokens no frecuentes en el idioma seleccionado se eliminaron del vocabulario.
- El proceso de trimming puede degradar ligeramente el rendimiento respecto al modelo base, aunque el autor indica que debería ser similar en el idioma objetivo.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos; al ser un encoder de extracción de características, el riesgo de generación libre es bajo, pero los sesgos del corpus de minería (fineweb-2) pueden persistir.
- Limitaciones de contexto: la longitud de contexto no está confirmada en la model card; el sufijo "16384" del nombre sugiere 16.384 tokens, pero debe verificarse antes de usarlo en producción.
- Restricciones de licencia: MIT permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no se detalla en la información disponible.
- Caveat para producción: el modelo tiene muy pocas descargas (24) y 0 likes, lo que sugiere un uso limitado y poca validación comunitaria; se recomienda evaluar con datos propios antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-gla-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
