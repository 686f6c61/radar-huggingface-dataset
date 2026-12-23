# alphaedge-ai/mmBERT-base-new-32768

## Resumen

`alphaedge-ai/mmBERT-base-new-32768` es una version reducida por vocabulario (trimming) del encoder multilingue `jhu-clsp/mmBERT-base`, especializada en el idioma newari (new). El proceso de trimming elimina del vocabulario los tokens poco relevantes para el idioma objetivo, reduciendo el modelo de 306.939.648 a 123.650.304 parametros (un 59,72% menos) y el vocabulario de 256.000 a 17.342 tokens (un 93,23% menos).

El modelo mantiene la arquitectura ModernBERT del original y se distribuye como encoder de extraccion de caracteristicas y fill-mask, con licencia MIT. Su interes practico radica en que permite desplegar un encoder multilingue de calidad en entornos con memoria muy limitada para tareas en newari, a costa de degradar el rendimiento en otros idiomas.

Es relevante ahora porque el metodo de trimming se ha consolidado como una tecnica sencilla para adaptar encoders grandes a idiomas de bajos recursos, y este repositorio documenta un caso real con un corpus de mineria de solo 89.471 textos y 12.716 tokens distintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 123.650.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el nombre del repo indica 32768, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (relacion con el modelo base: quantized) |
| Idiomas soportados | new (newari) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base `jhu-clsp/mmBERT-base`, un encoder transformer multilingue presentado en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). No se ha entrenado desde cero: es un proceso de trimming, es decir, se recorta el vocabulario del modelo original y se conservan los pesos correspondientes a los tokens supervivientes.

El vocabulario final tiene 17.342 tokens, resultado de mantener los 12.716 tokens distintos del corpus de mineria en newari (dataset `lbourdois/fineweb-2-trimming`, 89.471 textos), junto con los tokens especiales, los tokens de byte fallback y los tokens intermedios de merge BPE necesarios para generarlos. Aunque el nombre del repositorio indica 32768, el autor aclara que el vocabulario real es de 17.342 tokens porque el corpus no alcanzaba el objetivo de 32.768. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO, ya que es un encoder y no un modelo generativo.

## Capacidades

- Extraccion de caracteristicas (embeddings de texto) para tareas de clasificacion, similitud semantica y recuperacion.
- Relleno de mascaras (fill-mask) en newari.
- Procesamiento de texto en newari con un vocabulario compacto y eficiente en memoria.
- Capacidad multilingue muy limitada: el autor advierte que puede no funcionar bien en otros idiomas porque se eliminaron tokens.
- No dispone de tool calling, modo agente, vision, audio ni modo de razonamiento, al ser un encoder y no un modelo generativo.
- No se documentan capacidades de generacion de texto, codigo ni matematicas.

## Casos de uso

- Clasificacion de textos en newari: usar los embeddings del encoder como entrada para un clasificador ligero (regresion logistica o una cabeza lineal) en tareas de moderacion, deteccion de spam o categorizacion de noticias, aprovechando el bajo consumo de memoria.
- Busqueda semantica en corpus en newari: generar embeddings de documentos y consultas y almacenarlos en un indice vectorial para recuperacion por similitud coseno.
- Relleno de mascaras para correccion o autocompletado: el pipeline fill-mask permite sugerir tokens faltantes en frases en newari, util en herramientas de edicion o anotacion linguistica.
- Agrupamiento (clustering) de documentos: agrupar noticias o comentarios en newari por temas sin necesidad de etiquetas, usando los embeddings del modelo.
- Analisis de sentimiento en redes sociales: fine-tuning de una cabeza de clasificacion sobre los embeddings para monitorizar opiniones en newari.
- Investigacion linguistica de bajos recursos: extraer representaciones para estudios de similitud lexica o analisis morfologico en newari, con un modelo que cabe en 0,5 GB de repositorio.
- Despliegue en entornos con recursos limitados: servir el modelo en CPU o en GPUs de gama baja para tareas de extraccion de caracteristicas en produccion, gracias a la reduccion del 59,72% de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB en precision completa (fp32, ~495 MB para 123,65 M de parametros); en fp16/bf16 aproximadamente 0,25 GB; en int8 aproximadamente 0,13 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: transformers (libreria indicada), y en principio exportable a ONNX o a formatos compatibles con llama.cpp/Ollama, aunque no se documentan en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-new-32768 | 123.650.304 | no disponible | new | MIT | Hugging Face |
| jhu-clsp/mmBERT-base (original) | 306.939.648 | no disponible | multilingue | no disponible en la informacion | Hugging Face |
| Encoders multilingues tipo XLM-R base | no disponible en la informacion | no disponible | multilingue | no disponible en la informacion | no disponible |

El modelo trimmed es un 59,72% mas pequeno que su base y reduce el vocabulario un 93,23%, a cambio de perder cobertura en idiomas distintos del newari. Frente a encoders multilingues genericos, ofrece un footprint mucho menor pero una especializacion muy estrecha.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del newari: el autor advierte explicitamente que puede no funcionar bien fuera del idioma objetivo.
- El nombre del repositorio (32768) no coincide con el vocabulario real (17.342 tokens), lo que puede confundir en integraciones.
- Riesgo de alucinacion no aplica como tal al ser un encoder, pero el fill-mask puede producir sugerencias incorrectas en contextos ambiguos.
- No se documenta la longitud de contexto efectiva ni el maximo de tokens de entrada.
- Restricciones de licencia: MIT, permite uso comercial con atribucion.
- No se han publicado benchmarks que permitan validar la calidad del modelo trimmed frente al original.
- El modelo tiene muy pocas descargas (34) y 0 likes, por lo que no hay validacion comunitaria.
- Al ser un modelo de extraccion de caracteristicas, no es adecuado para generacion de texto ni para tareas conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-new-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
