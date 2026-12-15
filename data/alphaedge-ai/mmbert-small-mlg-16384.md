# alphaedge-ai/mmBERT-small-mlg-16384

## Resumen

mmBERT-small-mlg-16384 es una version recortada (trimmed) del encoder multilingue jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y optimizada especificamente para el idioma malgache (codigo ISO `mg`). El modelo reduce el vocabulario original de 256.000 tokens a 16.384, lo que se traduce en una disminucion del 93,60% en el tamano del vocabulario y del 65,49% en el numero total de parametros (de 140.493.696 a 48.481.152), manteniendo la arquitectura ModernBERT del modelo base.

La relevancia de este modelo radica en su reducida huella de memoria (0,2 GB en el repositorio) y su adecuacion para tareas de extraccion de caracteristicas y fill-mask en malgache, un idioma de bajos recursos computacionales. Al eliminar los tokens poco frecuentes en malgache, el modelo puede desplegarse en entornos con recursos limitados, aunque pierde capacidad para otros idiomas.

El modelo se publica bajo licencia MIT y esta disponible en formato safetensors compatible con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | malgache (mg) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-small, un encoder multilingue basado en la arquitectura ModernBERT descrita en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). La innovacion principal de esta variante es el proceso de trimming: se reduce el vocabulario del tokenizer de 256.000 a 16.384 tokens mediante mineria sobre 99.745 textos del dataset lbourdois/fineweb-2-trimming, seleccionando los tokens mas relevantes para el malgache.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el modelo recortado deberia comportarse de forma similar al original en malgache, pero puede degradarse en otros idiomas.

## Capacidades

- Extraccion de caracteristicas (feature-extraction) para representaciones vectoriales de texto en malgache.
- Relleno de mascaras (fill-mask) para prediccion de tokens enmascarados.
- Procesamiento de texto en malgache con un vocabulario especializado.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al malgache (los tokens de otros idiomas fueron eliminados).

## Casos de uso

- Busqueda semantica en malgache: el modelo genera embeddings de texto que pueden indexarse en bases vectoriales para recuperacion de documentos en malgache, aprovechando su vocabulario especializado.
- Clasificacion de texto en malgache: usando las representaciones del encoder como entrada para cabezales de clasificacion en tareas como analisis de sentimiento o deteccion de spam.
- Relleno de mascaras para correccion ortografica: la tarea fill-mask permite predecir tokens faltantes o erroneos en textos en malgache.
- Sistemas de recomendacion basados en contenido: los embeddings del modelo pueden alimentar motores de recomendacion para contenidos en malgache.
- Deduplicacion y agrupamiento de documentos: las representaciones vectoriales permiten detectar textos duplicados o similares en corpus en malgache.
- Despliegue en entornos con recursos limitados: con solo 48,5 millones de parametros y 0,2 GB de repositorio, el modelo cabe en CPU y GPUs de gama baja para inferencia de extraccion de caracteristicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (48,5 millones de parametros en fp32 equivalen a aproximadamente 194 MB de pesos), y menos de 100 MB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente para inferencia.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (libreria nativa), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta soporte explicito.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-mlg-16384 | 48.481.152 | 16.384 | mg | MIT | no disponible |
| jhu-clsp/mmBERT-small | 140.493.696 | 256.000 | multilingue | no disponible | no disponible |
| Modelos encoder para malgache de otros autores | no disponible | no disponible | mg | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en malgache; su rendimiento en otros idiomas puede ser deficiente porque los tokens no frecuentes en malgache fueron eliminados del vocabulario.
- No se han publicado benchmarks que validen el rendimiento tras el trimming; la model card solo afirma que "deberia" comportarse de forma similar al original.
- La longitud de contexto no esta documentada en la informacion disponible.
- Riesgo de alucinacion: al ser un encoder de extraccion de caracteristicas y fill-mask, no genera texto libre, pero las predicciones de fill-mask pueden ser incorrectas en contextos ambiguos.
- La licencia MIT permite uso comercial sin restricciones significativas, pero se recomienda verificar la licencia del modelo base jhu-clsp/mmBERT-small.
- El modelo tiene solo 23 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.
- No se documentan sesgos conocidos especificos.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-mlg-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
