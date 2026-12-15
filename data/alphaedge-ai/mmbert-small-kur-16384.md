# alphaedge-ai/mmBERT-small-kur-16384

## Resumen

mmBERT-small-kur-16384 es una versión recortada (trimmed) del modelo jhu-clsp/mmBERT-small, un encoder multilingüe moderno desarrollado por el Johns Hopkins University Computational Language and Speech Processing (CLSP). La variante publicada por alphaedge-ai reduce el vocabulario original de 256.000 tokens a 16.384 tokens y ajusta las dimensiones de la matriz de embeddings, lo que rebaja el total de parámetros de 140.493.696 a 48.481.152, un 65,49 % menos, con un tamaño de repositorio de aproximadamente 0,2 GB.

El modelo está especializado en kurdo (código de idioma `ku`) y se obtiene mediante la técnica de trimming descrita en el blog de Hugging Face, que elimina del vocabulario los tokens poco frecuentes en el corpus seleccionado y recorta las filas correspondientes de la capa de embeddings. El resultado es un encoder de extracción de características y fill-mask mucho más ligero, pensado para despliegues con recursos limitados en tareas de comprensión del kurdo.

Es relevante porque demuestra una vía práctica de compresión de encoders multilingües sin cambiar la arquitectura ni requerir reentrenamiento completo: se conserva la estructura ModernBERT del modelo base y se reduce drásticamente el coste de memoria, a cambio de perder cobertura léxica en idiomas distintos del kurdo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el nombre sugiere 16.384 tokens, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el metadato base_model:quantized se refiere al recorte de vocabulario) |
| Idiomas soportados | kurdo (`ku`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (reduccion del 93,60 % frente a 256.000) |
| Reduccion de parametros | 65,49 % respecto al modelo base |
| Modelo base | jhu-clsp/mmBERT-small |
| Pipeline | fill-mask / feature-extraction |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-small, un encoder transformer con mejoras modernas (rotary position embeddings, atención con soporte de contexto largo y capas normalizadas eficientes) descrito en el paper mmBERT (arXiv:2509.06888). No se ha reentrenado: la variante es un recorte estructural del modelo original.

El proceso de trimming consistió en muestrear 200.000 textos del conjunto lbourdois/fineweb-2-trimming para identificar los tokens relevantes en kurdo, conservar los 16.384 más frecuentes y eliminar el resto del vocabulario, recortando en consecuencia la matriz de embeddings y la capa de salida. No se dispone de información sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones técnicas propias más allá del propio procedimiento de trimming.

## Capacidades

- Extracción de características (embeddings) para textos en kurdo, adecuada para clasificación, clustering y búsqueda semántica.
- Relleno de máscaras (fill-mask) para tareas de enmascaramiento de tokens.
- Comprensión de texto en kurdo gracias al vocabulario especializado.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No dispone de soporte documentado de tool calling, function calling ni razonamiento multi-paso.
- Capacidad multilingüe muy limitada: el recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del kurdo puede degradarse notablemente.

## Casos de uso

- Clasificación de textos en kurdo: usar los embeddings del modelo como entrada de un clasificador ligero (regresión logística o cabeza MLP) para detección de temas, sentimiento o moderación de contenido.
- Búsqueda semántica en corpus kurdos: generar embeddings de documentos y consultas para un motor de recuperación vectorial con huella de memoria reducida (0,2 GB de pesos).
- Relleno de máscaras para preprocesado o aumentación de datos: emplear la cabeza fill-mask para generar candidatos léxicos en tareas de etiquetado o corrección.
- Sistemas de recuperación aumentada (RAG) en kurdo: indexar documentos con este encoder en entornos con GPU modesta, aprovechando su tamaño reducido frente al modelo base.
- Análisis de similitud y deduplicación de textos kurdos: calcular distancias coseno entre embeddings para agrupar documentos duplicados o relacionados.
- Despliegue en dispositivos con recursos limitados: al ocupar unos 0,2 GB, puede ejecutarse en CPU o en GPU de gama baja para servicios de inferencia de embeddings en producción.
- Investigación lingüística sobre kurdo: obtener representaciones contextuales para estudios de vocabulario y análisis morfológico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,2 GB en fp32 para los pesos (48,5 M de parámetros); con cuantización a fp16 o int8 el consumo baja a unos 100-200 MB, más el overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y en general cualquier runtime compatible con safetensors; no se documentan recetas específicas para vLLM, llama.cpp, Ollama o TGI (son orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño reducido se espera baja latencia en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-kur-16384 | 48,5 M | 16.384 | no disponible | MIT | Encoder kurdo recortado |
| jhu-clsp/mmBERT-small | 140,5 M | 256.000 | no disponible | no disponible | Encoder multilingüe base |
| Modelos de embeddings multilingües tipo multilingual-e5-small | no disponible | no disponible | no disponible | no disponible | Embeddings multilingües |

La ventaja principal del modelo recortado es el menor tamaño (65,49 % menos de parámetros) y la especialización léxica en kurdo; su desventaja es la pérdida de cobertura multilingüe frente al base. No se dispone de datos comparativos de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Sesgos: al derivar de un modelo entrenado con datos web multilingües y recortarse el vocabulario, pueden persistir sesgos del corpus original y sesgos léxicos derivados del muestreo de 200.000 textos.
- Riesgo de alucinación: no aplica en sentido generativo (es un encoder), pero los embeddings y predicciones fill-mask pueden ser poco fiables en dominios no representados.
- Limitación de idioma: el modelo está optimizado solo para kurdo; el rendimiento en otros idiomas puede degradarse seriamente por la eliminación de tokens.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; conviene revisar también las condiciones del modelo base jhu-clsp/mmBERT-small.
- Caveat de producción: el nombre sugiere contexto de 16.384 tokens, pero no está confirmado en la model card; verificar antes de usarlo con secuencias largas.
- El modelo no es generativo: no debe emplearse para tareas de generación de texto, diálogo ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-kur-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
