# alphaedge-ai/mmBERT-small-arg-32768

## Resumen

mmBERT-small-arg-32768 es un modelo encoder de tipo modernbert publicado por alphaedge-ai, derivado de jhu-clsp/mmBERT-small mediante la técnica de *trimming* de vocabulario para optimizarlo en aragonés. Se trata de una versión cuantizada/recortada del modelo base: reduce el vocabulario de 256.000 a 32.768 tokens, lo que se traduce en una reducción del 87,20 % en el tamaño del vocabulario y del 61,01 % en el número total de parámetros (de 140.493.696 a 54.772.608). El resultado es un encoder de 54,8 M de parámetros con un footprint en disco de 0,2 GB, pensado para tareas de extracción de características y *fill-mask* en aragonés.

La relevancia de este modelo radica en su eficiencia: al eliminar los tokens poco frecuentes en aragonés, el modelo conserva el comportamiento del original para ese idioma con una huella de memoria mucho menor, lo que facilita su despliegue en entornos con recursos limitados. Sin embargo, el propio autor advierte de que el rendimiento puede degradarse en otros idiomas, ya que los tokens eliminados no estaban orientados a ellos.

El modelo se distribuye bajo licencia MIT, en formato safetensors, con soporte para la librería `transformers` y compatible con endpoints. Está etiquetado con el código de idioma `an` (aragonés) y fue entrenado/ajustado usando el conjunto de datos `lbourdois/fineweb-2-trimming`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernbert (encoder transformer, según tags y modelo base mmBERT) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo ya es una versión recortada/cuantizada del base) |
| Idiomas soportados | aragonés (código `an`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia modernbert, concretamente una versión derivada de mmBERT-small (jhu-clsp/mmBERT-small), un encoder multilingüe moderno presentado en el artículo arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). La innovación principal de esta variante no reside en un nuevo entrenamiento desde cero, sino en la técnica de *trimming* de vocabulario: se analizaron 21.977 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en aragonés y se eliminaron los tokens poco frecuentes, reduciendo el vocabulario de 256.000 a 32.768 tokens.

El proceso de trimming reduce el tamaño del modelo en un 61,01 % (de 140,5 M a 54,8 M de parámetros) y el vocabulario en un 87,20 %. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO; al ser un encoder de extracción de características y fill-mask, estos métodos de alineación no son habituales. No se mencionan innovaciones adicionales como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Extracción de características (*feature-extraction*): genera representaciones vectoriales de texto en aragonés para tareas downstream como clasificación, búsqueda semántica o clustering.
- Rellenado de máscaras (*fill-mask*): predice tokens enmascarados en una secuencia, útil para tareas de comprensión del lenguaje.
- Procesamiento de texto en aragonés con un vocabulario optimizado para ese idioma.
- Compatible con la librería `transformers` y con endpoints de inferencia.
- No se dispone de información sobre soporte de *tool calling*, agentes, razonamiento multi-paso, visión, audio o modo *thinking*; al ser un encoder y no un modelo generativo de chat, estas capacidades no aplican.

## Casos de uso

- Clasificación de textos en aragonés: el modelo puede usarse como encoder para extraer embeddings y entrenar clasificadores de noticias, opiniones o documentos administrativos en aragonés, aprovechando su vocabulario específico y su reducido tamaño.
- Búsqueda semántica en corpus aragoneses: al generar representaciones vectoriales, permite indexar y recuperar documentos en aragonés con una huella de memoria de solo 0,2 GB, adecuada para entornos con recursos limitados.
- Rellenado de máscaras para corrección o autocompletado: la tarea *fill-mask* permite sugerir palabras faltantes en textos en aragonés, útil en herramientas de asistencia editorial.
- Análisis de sentimiento y moderación de contenido: como encoder ligero, puede integrarse en pipelines de clasificación de comentarios o reseñas en aragonés con baja latencia.
- Extracción de entidades y etiquetado de secuencias: los embeddings del modelo sirven de base para modelos de NER o POS tagging en aragonés, entrenando cabezas específicas sobre las representaciones.
- Despliegue en dispositivos con recursos limitados: su tamaño de 54,8 M de parámetros y 0,2 GB en disco lo hacen apto para entornos edge o contenedores pequeños donde un modelo multilingüe completo de 140 M no cabría.
- Investigación lingüística sobre el aragonés: permite experimentar con representaciones y predicciones de tokens en un idioma de bajos recursos sin cargar un vocabulario de 256.000 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 54,8 M de parámetros en safetensors (0,2 GB en disco), la inferencia en fp32 requiere aproximadamente 0,22 GB de VRAM solo para pesos, más overhead de activaciones; en fp16/bf16 se reduce a unos 0,11 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso GPUs de gama media como RTX 3060 lo ejecutan con holgura.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer con más de 1 GB de VRAM; también es viable en CPU.
- Opciones de despliegue: `transformers` (librería indicada), endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-arg-32768 | 54,8 M | 32.768 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (base) | 140,5 M | 256.000 | no disponible | no disponible en la información | Hugging Face |
| Otros encoders multilingües pequeños | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base jhu-clsp/mmBERT-small es la referencia directa: tiene 140,5 M de parámetros y un vocabulario de 256.000 tokens, frente a los 54,8 M y 32.768 tokens de esta versión recortada. La diferencia clave es el idioma objetivo: el base es multilingüe, mientras que esta variante está optimizada para aragonés y puede degradarse en otros idiomas. No se dispone de datos de benchmarks para comparar el rendimiento numérico entre ambos.

## Limitaciones y advertencias

- Rendimiento degradado en otros idiomas: el propio autor advierte de que el modelo puede no funcionar bien en idiomas distintos del aragonés, ya que se eliminaron tokens no comunes en el idioma seleccionado.
- Sesgos conocidos: no disponible; no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: al ser un encoder de extracción de características y fill-mask (no generativo), el riesgo de alucinación como tal es limitado, pero las predicciones de *fill-mask* pueden ser incorrectas en contextos ambiguos.
- Limitaciones de contexto: la longitud de contexto no está disponible en la información proporcionada.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no se indican restricciones adicionales.
- Caveat para producción: el modelo tiene solo 28 descargas y 0 likes en el Hub, lo que sugiere un uso muy limitado y poca validación comunitaria; conviene evaluar su rendimiento en el caso de uso concreto antes de desplegarlo.
- Al ser una versión recortada del base, no se garantiza paridad exacta de rendimiento con el original ni se publican métricas que lo respalden.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-arg-32768
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Artículo mmBERT (arXiv): https://arxiv.org/abs/2509.06888
