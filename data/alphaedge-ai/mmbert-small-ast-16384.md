# alphaedge-ai/mmBERT-small-ast-16384

## Resumen

mmBERT-small-ast-16384 es una versión recortada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-small, especializada en asturiano mediante reducción del vocabulario. El modelo lo publica el usuario alphaedge-ai y deriva del trabajo original de JHU CLSP sobre mmBERT, un encoder moderno multilingüe presentado en el paper arXiv:2509.06888. La operación de trimming reduce el vocabulario de 256.000 a 16.384 tokens (un 93,60% menos) y el número de parámetros de 140.493.696 a 48.481.152 (un 65,49% menos), lo que da un modelo de aproximadamente 48,5 millones de parámetros con un peso en disco de unos 0,2 GB.

El modelo está pensado para tareas de extracción de características y fill-mask en asturiano, con una huella de memoria mucho menor que el original. Es relevante ahora porque el trimming permite desplegar encoders multilingües en entornos con recursos limitados (CPU, GPUs de gama baja, edge) manteniendo un rendimiento cercano al modelo base para el idioma seleccionado, a costa de degradar el rendimiento en otros idiomas cuyos tokens fueron eliminados del vocabulario.

La arquitectura subyacente es ModernBERT (encoder transformer con atención lineal y RoPE), según los tags del repositorio, y la licencia es MIT. El modelo se distribuye en formato safetensors y es compatible con la librería transformers y con endpoints de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, según tags del repo) |
| Parámetros totales | 48.481.152 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; el tag base_model:quantized indica que es una versión reducida del base) |
| Idiomas soportados | Asturiano (ast) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mmBERT-small, un encoder transformer moderno de la familia ModernBERT con atención lineal y codificación posicional rotatoria (RoPE), diseñado para ser un encoder multilingüe eficiente. El proceso de trimming consiste en seleccionar un subconjunto del vocabulario original de 256.000 tokens y quedarse con 16.384 tokens relevantes para el asturiano, reduciendo consecuentemente la matriz de embeddings y la capa de salida del modelo. El dataset de minería utilizado para seleccionar los tokens es lbourdois/fineweb-2-trimming, con 63.347 textos empleados para el minado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni si hubo fases de RLHF o DPO. El modelo base mmBERT se describe en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"), que introduce un esquema de aprendizaje de idiomas con annealing, pero los detalles concretos de entrenamiento del modelo recortado no están disponibles en la información proporcionada.

## Capacidades

- Extracción de características (feature-extraction) para representaciones de texto en asturiano.
- Relleno de máscaras (fill-mask), tarea principal declarada en el pipeline.
- Codificación de texto para tareas downstream como clasificación, NER o similitud semántica, siempre que se ajuste con datos del idioma.
- Soporte multilingüe limitado: el recorte de vocabulario elimina tokens poco usados en asturiano, por lo que el rendimiento en otros idiomas puede degradarse.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se ha documentado soporte de visión, audio ni otras modalidades.

## Casos de uso

- Clasificación de textos en asturiano: usar el modelo como encoder para obtener embeddings y entrenar un clasificador ligero (por ejemplo, análisis de sentimiento o detección de spam) con un coste de memoria muy reducido gracias a sus 48,5 M de parámetros.
- Búsqueda semántica y recuperación de documentos en asturiano: generar embeddings de pasajes y consultas para un motor de búsqueda vectorial, aprovechando el tamaño reducido para indexar en CPU.
- Relleno de máscaras para corrección o autocompletado: utilizar la cabeza fill-mask para sugerir tokens en textos asturianos, útil en herramientas de edición o asistencia de escritura.
- Extracción de entidades nombradas (NER): ajustar el modelo con un conjunto etiquetado en asturiano para reconocer personas, lugares y organizaciones en corpus locales.
- Procesamiento en entornos edge o con recursos limitados: desplegar el modelo en dispositivos con poca VRAM o en CPU para tareas de análisis de texto en tiempo real, donde el modelo original de 140 M de parámetros sería demasiado pesado.
- Análisis de corpus lingüísticos: generar representaciones de textos asturianos para estudios de similitud, agrupamiento o detección de temas en corpus de investigación.
- Filtrado y deduplicación de datos: usar los embeddings para detectar documentos duplicados o casi duplicados en conjuntos de datos en asturiano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 48,5 M de parámetros en safetensors (aproximadamente 0,2 GB en disco), la inferencia en precisión completa (fp32) requiere alrededor de 0,2 GB de memoria para los pesos, más el overhead de activaciones; en fp16/bf16 se reduce a unos 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también funciona en GPUs de gama baja y en CPU.
- Cabe en consumer GPU: sí, en cualquier GPU consumer, e incluso en CPU sin problemas.
- Opciones de despliegue: transformers (AutoModel, AutoTokenizer), endpoints de Hugging Face (tag endpoints_compatible), y potencialmente ONNX o llama.cpp si se convierte, aunque no se documenta soporte explícito para estas últimas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-ast-16384 | 48,5 M | No disponible | ast | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (base) | 140,5 M | No disponible | Multilingüe | No disponible en la información | Hugging Face |
| Modelos encoder multilingües tipo XLM-R base | ~278 M | No disponible | Multilingüe | No disponible en la información | Hugging Face |

El modelo recortado ofrece una reducción del 65,49% en parámetros frente a su base, a cambio de especializarse en asturiano y perder cobertura en otros idiomas. Frente a encoders multilingües más grandes como XLM-R, el ahorro en memoria es sustancial, aunque no se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en asturiano, por lo que el rendimiento en otros idiomas puede degradarse significativamente.
- Riesgo de alucinación: al ser un encoder para fill-mask y extracción de características, no genera texto libre, pero las predicciones de fill-mask pueden ser incorrectas en contextos ambiguos.
- Sesgos conocidos: no se documentan sesgos específicos, pero el modelo hereda los del corpus de preentrenamiento de mmBERT y del dataset de minería fineweb-2-trimming.
- Limitaciones de contexto: la longitud máxima de contexto no está disponible en la información proporcionada.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no obstante, conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small.
- Caveat para producción: el modelo tiene muy pocas descargas (3) y ningún like, lo que sugiere que no ha sido ampliamente validado por la comunidad; se recomienda evaluar su rendimiento en tareas concretas antes de desplegarlo.
- El tag base_model_relation: quantized indica que es una versión reducida del base, no una cuantización numérica estándar; no confundir con cuantizaciones de precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-ast-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
