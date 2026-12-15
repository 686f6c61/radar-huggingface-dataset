# alphaedge-ai/mmBERT-base-fas-16384

## Resumen

mmBERT-base-fas-16384 es una versión recortada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-base, adaptada específicamente al idioma persa (farsi) mediante reducción de vocabulario. Lo publica el usuario alphaedge-ai sobre la arquitectura ModernBERT del modelo base de JHU CLSP, y su propósito es ofrecer un encoder de extracción de características y fill-mask con una huella de memoria mucho menor que el original, manteniendo un comportamiento cercano en persa.

La reducción es notable: el vocabulario pasa de 256.000 a 16.384 tokens (un 93,60% menos) y el total de parámetros baja de 306.939.648 a 122.914.560 (un 59,96% menos). El resultado es un modelo de unos 123 millones de parámetros y 0,5 GB de repositorio, orientado a tareas de representación de texto en persa, no a generación.

Su relevancia actual radica en que permite desplegar un encoder multilingüe de calidad en entornos con recursos limitados, a costa de perder cobertura léxica en idiomas distintos del persa. La licencia es MIT, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base recortado |
| Parámetros totales | 122.914.560 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 16384 corresponde al tamaño de vocabulario, no al contexto) |
| Tipos de cuantización | no disponible de forma explícita; pesos en safetensors, compatible con cuantización estándar de transformers |
| Idiomas soportados | persa (fa) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | fill-mask / feature-extraction |
| Vocabulario | 16.384 tokens (original: 256.000) |
| Modelo base | jhu-clsp/mmBERT-base |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-base, un encoder transformer moderno diseñado para representaciones multilingües. Sobre ese base se aplica la técnica de trimming descrita en el blog de Hugging Face: se mina un subconjunto de tokens relevantes para el persa a partir de 200.000 textos del dataset lbourdois/fineweb-2-trimming y se recorta el vocabulario y las matrices de embeddings asociadas, conservando el resto de pesos del modelo original.

No se ha realizado un reentrenamiento completo desde cero; el ajuste consiste en la reducción del vocabulario y el remapeo de embeddings. No se dispone de información sobre número de tokens de entrenamiento adicionales, composición del dataset de preentrenamiento original ni uso de RLHF o DPO (no aplica en un encoder de este tipo). La innovación técnica destacable es precisamente el recorte de vocabulario, que reduce el tamaño del modelo casi un 60% manteniendo el rendimiento esperado en el idioma objetivo.

## Capacidades

- Extracción de características y embeddings de texto en persa (feature-extraction).
- Relleno de máscaras (fill-mask) para tareas de predicción de tokens.
- Codificación de texto para tareas downstream: clasificación, NER, similitud semántica, recuperación.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No dispone de soporte documentado de tool calling, function calling ni agentes.
- Capacidad multilingüe muy limitada: el recorte elimina tokens poco frecuentes en persa, por lo que el rendimiento en otros idiomas puede degradarse.
- Sin capacidades de visión, audio ni modo de razonamiento (thinking).

## Casos de uso

- Clasificación de textos en persa: usar los embeddings del modelo como entrada a un clasificador ligero (regresión logística o una cabeza entrenada) para categorizar noticias, reseñas o tickets en persa, aprovechando su reducido tamaño para inferencia en CPU.
- Búsqueda semántica y recuperación: generar embeddings de documentos y consultas en persa para un motor de búsqueda vectorial, con un coste de memoria muy inferior al del mmBERT-base completo.
- Reconocimiento de entidades nombradas (NER): afinar el encoder con un dataset etiquetado en persa para extraer nombres, lugares y organizaciones en pipelines de procesamiento documental.
- Análisis de sentimiento en redes sociales: procesar grandes volúmenes de publicaciones en persa en lotes, donde el ahorro de memoria del modelo recortado permite mayor throughput por GPU.
- Relleno de máscaras para corrección o autocompletado: usar la cabeza fill-mask para sugerir tokens faltantes en textos persas, útil en herramientas de edición o limpieza de datos.
- Filtrado y deduplicación de corpus: calcular similitudes entre documentos persas para eliminar duplicados o agrupar temáticamente antes de entrenar otros modelos.
- Sistemas de recomendación de contenido: representar ítems textuales en persa (títulos, descripciones) como vectores para calcular afinidad con el usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (122,9 M de parámetros); en fp16/bf16 alrededor de 0,25 GB, más el overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona bien en GPU de consumo como RTX 3060, RTX 4060 o superiores, e incluso en CPU para cargas moderadas.
- Cabe en GPU de consumo sin problema, incluidas GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y por ser un encoder estándar es compatible con ONNX Runtime, TensorRT y frameworks de serving de embeddings; no se documenta compatibilidad específica con vLLM, llama.cpp u Ollama (orientados a modelos generativos).
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un encoder de 123 M de parámetros, se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-fas-16384 | 122.914.560 | 16.384 | persa | MIT | no disponible |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | multilingüe | no disponible en la información | no disponible |
| Otros encoders persas (p. ej. ParsBERT, XLM-R base) | no disponible en la información | no disponible | persa / multilingüe | no disponible | no disponible |

El competidor directo es el propio mmBERT-base original: el recortado reduce parámetros un 59,96% y vocabulario un 93,60%, a cambio de perder cobertura multilingüe. Frente a encoders específicos de persa como ParsBERT, no hay datos comparativos en la información disponible.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en persa, por lo que el rendimiento en otros idiomas (árabe, inglés, etc.) puede degradarse respecto al mmBERT-base original.
- Es un encoder, no un modelo generativo: no debe usarse para generación de texto ni conversación.
- Riesgo de alucinación no aplica en el sentido generativo, pero en fill-mask puede producir predicciones poco fiables en contextos ambiguos o fuera de dominio.
- No hay benchmarks publicados que validen el rendimiento real tras el recorte; la afirmación de que "debería comportarse de forma similar" es del autor y no está contrastada con métricas.
- La longitud de contexto no está especificada en la información disponible; conviene verificarla antes de usarlo con secuencias largas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no se detalla en la información proporcionada.
- El modelo tiene muy pocas descargas (21) y ningún like, lo que sugiere poca validación comunitaria; para producción conviene evaluarlo con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-fas-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
