# alphaedge-ai/mmBERT-small-msa-16384

## Resumen

mmBERT-small-msa-16384 es una versión podada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-small, especializada en malayo (código de idioma `ms`). El autor, alphaedge-ai, reduce el vocabulario original de 256.000 tokens a 16.384, lo que recorta el modelo de 140.493.696 a 48.481.152 parámetros (un 65,49% menos) y reduce el tamaño del repositorio a unos 0,2 GB. El modelo conserva la arquitectura ModernBERT del original y se distribuye en formato safetensors bajo licencia MIT.

La poda se realizó con el método de trimming descrito en el blog de Hugging Face, usando 200.000 textos del conjunto lbourdois/fineweb-2-trimming para identificar los tokens relevantes del malayo. El resultado es un encoder ligero pensado para extracción de características y fill-mask en ese idioma, con una huella de memoria mucho menor que el modelo base. Es relevante para despliegues en entornos con recursos limitados o para procesar grandes volúmenes de texto malayo con menor coste de inferencia.

Al estar especializado en un único idioma, el modelo no debe esperarse que rinda bien en otras lenguas: los tokens poco frecuentes en malayo se eliminaron del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no detalla cuantizaciones publicadas) |
| Idiomas soportados | malayo (`ms`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de jhu-clsp/mmBERT-small, un encoder transformer multilingüe presentado en el paper mmBERT: A Modern Multilingual Encoder with Annealed Language Learning (arXiv:2509.06888). No se ha entrenado desde cero: es una versión cuantizada/podada del modelo base, con el vocabulario reducido de 256.000 a 16.384 tokens (una reducción del 93,60%).

El proceso de trimming utilizó 200.000 textos del dataset lbourdois/fineweb-2-trimming para seleccionar el vocabulario específico del malayo. No se dispone de información sobre el número de tokens de entrenamiento adicional, la composición del dataset de preentrenamiento original ni si hubo fases de ajuste como RLHF o DPO; estos datos no están disponibles en la información proporcionada.

## Capacidades

- Extracción de características (feature-extraction) y representaciones contextuales de texto en malayo.
- Relleno de máscaras (fill-mask), tarea declarada en el pipeline del modelo.
- Codificación de texto para tareas downstream: clasificación, recuperación semántica o clustering, siempre que se añada una cabeza específica.
- Procesamiento de texto en malayo con un vocabulario reducido y eficiente en memoria.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes; al ser un encoder, no está diseñado para esas tareas.
- No se documenta soporte multilingüe más allá del malayo; el propio autor advierte que el rendimiento en otros idiomas puede degradarse.

## Casos de uso

- Clasificación de documentos en malayo: usar las representaciones del encoder como entrada para un clasificador ligero (por ejemplo, detección de spam, categorización de noticias o moderación de contenido) en pipelines donde el coste de memoria es crítico.
- Búsqueda semántica y recuperación: generar embeddings de pasajes y consultas en malayo para un motor de búsqueda vectorial, aprovechando el tamaño reducido del modelo para indexar grandes corpus.
- Relleno de máscaras para asistencia de escritura: completar palabras o fragmentos en textos malayos mediante la tarea fill-mask, útil en herramientas de corrección o autocompletado.
- Extracción de características para agrupamiento (clustering) de reseñas o tickets de soporte en malayo, reduciendo el coste de anotación manual.
- Preprocesamiento en pipelines de NLP para análisis de sentimiento o detección de temas en redes sociales malayas, donde el modelo actúa como backbone congelado o ajustado.
- Despliegue en entornos con recursos limitados: al ocupar unos 0,2 GB en safetensors y 48,5 millones de parámetros, puede ejecutarse en CPU o en GPU de gama baja para tareas de inferencia por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 48,5 millones de parámetros en safetensors (unos 0,2 GB), la inferencia en FP32 ocuparía aproximadamente 0,2 GB de pesos, y en FP16/BF16 alrededor de 0,1 GB, sin contar activaciones.
- GPU recomendadas: no se especifican; por tamaño, el modelo cabe en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: transformers (según la model card), y por compatibilidad con el ecosistema Hugging Face podría usarse con servidores de inferencia estándar; no se documentan opciones específicas como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-msa-16384 | 48.481.152 | no disponible | malayo | MIT | Versión podada de mmBERT-small, vocabulario de 16.384 tokens |
| jhu-clsp/mmBERT-small | 140.493.696 | no disponible | multilingüe | no disponible en la información | Modelo base original, vocabulario de 256.000 tokens |
| Otros encoders multilingües (p. ej. variantes de ModernBERT/BERT) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de benchmarks ni de otros modelos comparables.

## Limitaciones y advertencias

- Especialización en un solo idioma: el vocabulario se recortó para malayo, por lo que el rendimiento en otras lenguas puede ser deficiente, tal como advierte el autor.
- Sesgos conocidos: no se documentan; al derivar de un modelo entrenado con datos web, es previsible que herede sesgos del corpus original, aunque no hay información específica.
- Riesgo de alucinación: al ser un encoder para extracción de características y fill-mask, no genera texto libre; el riesgo se limita a predicciones de máscaras o representaciones sesgadas.
- Limitaciones de contexto: la longitud máxima de contexto no está disponible en la información proporcionada.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no se indican restricciones adicionales.
- Caveats para producción: el modelo tiene pocas descargas (34) y ningún like en el momento de la consulta, lo que sugiere una validación limitada por la comunidad; conviene evaluar su rendimiento en la tarea concreta antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-msa-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
