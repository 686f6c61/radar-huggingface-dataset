# alphaedge-ai/mmBERT-base-msa-16384

## Resumen

mmBERT-base-msa-16384 es una versión podada (*trimmed*) del codificador multilingüe jhu-clsp/mmBERT-base, especializada en malayo (código de idioma `ms`) mediante reducción del vocabulario. El modelo lo publica la organización alphaedge-ai y mantiene la arquitectura ModernBERT del original, pero reduce el vocabulario de 256.000 a 16.384 tokens, lo que se traduce en una disminución del 93,60 % en el tamaño del vocabulario y del 59,96 % en el número total de parámetros (de 306.939.648 a 122.914.560).

El objetivo es ofrecer un codificador de extracción de características y *fill-mask* con una huella de memoria mucho menor para aplicaciones en malayo, manteniendo un comportamiento cercano al modelo original en ese idioma. La poda se realizó con el método de *trimming* documentado por Hugging Face, usando 200.000 textos del conjunto lbourdois/fineweb-2-trimming para identificar los tokens relevantes del idioma.

Es relevante porque permite desplegar un codificador ModernBERT de calidad en entornos con recursos limitados (CPU, GPUs de gama media o incluso dispositivos periféricos) para tareas de clasificación, recuperación semántica y enmascaramiento de tokens en malayo, con licencia MIT y pesos en safetensors compatibles con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el nombre del modelo sugiere 16.384 tokens, pero no se confirma en la información proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | malayo (`ms`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un codificador transformer multilingüe presentado en el artículo arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). ModernBERT incorpora mejoras sobre el transformer encoder clásico, como atención con rotación posicional (RoPE), alternancia entre atención local y global y capas de normalización modernas, orientadas a contextos largos y eficiencia computacional.

Sobre ese modelo base, alphaedge-ai aplica una poda de vocabulario (*trimming*): se seleccionan los 16.384 tokens más relevantes para el malayo a partir de 200.000 textos del dataset lbourdois/fineweb-2-trimming, y se recorta la matriz de embeddings y la capa de salida en consecuencia. No se indica en la información disponible si hubo un reentrenamiento posterior ni detalles sobre el proceso de ajuste tras la poda. El resultado es un modelo con la misma profundidad y anchura de capas que el original, pero con una capa de embeddings y una *lm head* mucho más pequeñas.

## Capacidades

- Extracción de características (*feature-extraction*): genera representaciones vectoriales de texto en malayo para tareas posteriores.
- Relleno de máscaras (*fill-mask*): predice tokens enmascarados en una secuencia.
- Codificación de texto para recuperación semántica y *embeddings* de frases u oraciones.
- Clasificación de secuencias mediante cabezales añadidos sobre las representaciones del encoder.
- Soporte multilingüe limitado: el vocabulario se ha recortado para malayo, por lo que el rendimiento en otros idiomas puede degradarse.
- No dispone de generación de texto autoregresiva, *tool calling*, modo de razonamiento ni capacidades de visión o audio, al tratarse de un encoder.

## Casos de uso

- Clasificación de textos en malayo: usar las representaciones del encoder como entrada de un clasificador (por ejemplo, análisis de sentimiento o detección de spam) aprovechando que el modelo conserva la arquitectura ModernBERT y un vocabulario optimizado para ese idioma.
- Búsqueda semántica y recuperación de documentos: generar *embeddings* de consultas y pasajes en malayo para un motor de búsqueda vectorial, con menor huella de memoria que el modelo original.
- Rellenado de máscaras en herramientas de asistencia de escritura: el pipeline `fill-mask` permite sugerir palabras en contextos incompletos en malayo.
- Etiquetado de datos a gran escala: procesar corpus en malayo en CPU o GPU de gama media gracias a los 122,9 millones de parámetros y al vocabulario reducido.
- Moderación de contenido: clasificar comentarios o publicaciones en malayo con un modelo ligero desplegable en infraestructura modesta.
- Sistemas de preguntas y respuestas extractivas: combinar los *embeddings* del encoder con un cabezal de inicio/fin para localizar respuestas en pasajes en malayo.
- Filtrado y deduplicación de corpus: calcular similitud semántica entre documentos en malayo para pipelines de curación de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,5 GB para los pesos (122,9 M de parámetros), más memoria para activaciones y el tokenizador.
- En fp16/bf16: alrededor de 0,25 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo con holgura, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `transformers` (biblioteca indicada en la model card), y en principio exportable a ONNX o a formatos compatibles con llama.cpp/Ollama si se convierte, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-msa-16384 | 122.914.560 | 16.384 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible en la información | Hugging Face |
| Otros encoders multilingües para malayo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es con el modelo base jhu-clsp/mmBERT-base: el modelo podado reduce parámetros un 59,96 % y vocabulario un 93,60 %, a costa de perder cobertura en idiomas distintos del malayo.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens poco frecuentes en malayo, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- La model card advierte explícitamente de que el modelo puede no funcionar bien para idiomas distintos del seleccionado.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí puede producir predicciones poco fiables en `fill-mask` si el contexto contiene tokens fuera del vocabulario recortado.
- No se documentan sesgos específicos, pero al derivar de un modelo entrenado con datos web multilingües puede heredar sesgos del corpus original.
- Licencia MIT: permite uso comercial con atribución, según los términos estándar de la licencia.
- El modelo tiene muy pocas descargas (27) y ningún "like" en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.
- No se han publicado benchmarks que confirmen el rendimiento tras la poda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-msa-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de poda: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Artículo mmBERT: https://arxiv.org/abs/2509.06888
