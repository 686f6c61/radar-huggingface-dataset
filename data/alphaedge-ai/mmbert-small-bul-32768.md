# alphaedge-ai/mmBERT-small-bul-32768

## Resumen

`alphaedge-ai/mmBERT-small-bul-32768` es una versión recortada (trimmed) del encoder multilingüe `jhu-clsp/mmBERT-small`, optimizada específicamente para el idioma búlgaro mediante reducción del vocabulario. El modelo original, desarrollado por JHU CLSP (Johns Hopkins University), es un encoder moderno de tipo ModernBERT orientado a tareas de extracción de características y fill-mask, con 140,5 millones de parámetros y un vocabulario de 256.000 tokens. Tras el recorte, el modelo conserva 54,77 millones de parámetros y un vocabulario de 32.768 tokens, lo que supone una reducción del 61,01 % en tamaño y del 87,20 % en vocabulario.

La relevancia de esta variante radica en su menor huella de memoria y su despliegue más ligero para aplicaciones monolingües en búlgaro, manteniendo un rendimiento esperado similar al del modelo original en ese idioma. El recorte se realizó mediante la técnica de trimming documentada por Hugging Face, usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del búlgaro. El modelo se distribuye bajo licencia MIT y en formato safetensors compatible con la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (segun el sufijo del nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | búlgaro (bg) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del `jhu-clsp/mmBERT-small` original, un encoder transformer moderno diseñado para tareas de comprensión y extracción de características, con atención optimizada y soporte para contextos largos. El modelo base fue entrenado por JHU CLSP con aprendizaje de idiomas con annealing (annealed language learning), según el paper `mmBERT: A Modern Multilingual Encoder with Annealed Language Learning` (arXiv:2509.06888).

La innovación principal de esta variante es el proceso de trimming: se analizaron 200.000 textos en búlgaro del dataset `lbourdois/fineweb-2-trimming` para determinar qué tokens del vocabulario original de 256.000 eran relevantes para ese idioma, y se eliminaron los tokens no utilizados, reduciendo el vocabulario a 32.768 tokens. Esto reduce el tamaño del modelo en un 61,01 % (de 140,5 M a 54,77 M de parámetros) y el vocabulario en un 87,20 %. No se dispone de información sobre el proceso de entrenamiento posterior al recorte (fine-tuning, RLHF/DPO, etc.) en la información proporcionada.

## Capacidades

- Extracción de características (feature-extraction) para representaciones de texto en búlgaro.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Procesamiento de texto en búlgaro con un vocabulario especializado que reduce la fragmentación de tokens en ese idioma.
- Soporte de contextos largos (hasta 32.768 tokens según el nombre del modelo, no confirmado en la model card).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo general; el modelo está orientado a tareas de encoder y está limitado al búlgaro.

## Casos de uso

- Clasificación de textos en búlgaro: el modelo puede generar embeddings para clasificar reseñas, noticias o documentos en búlgaro con un coste de memoria reducido, adecuado para entornos con recursos limitados.
- Búsqueda semántica y recuperación de información en búlgaro: los embeddings del encoder permiten construir índices vectoriales para motores de búsqueda semántica monolingües en búlgaro, con menor huella de memoria que el modelo original.
- Relleno de máscaras para corrección o autocompletado en búlgaro: la tarea fill-mask permite sugerir tokens enmascarados en textos búlgaros, útil en herramientas de edición o asistencia de escritura.
- Análisis de sentimiento y moderación de contenido en búlgaro: el modelo puede servir como base para clasificadores de sentimiento o filtros de contenido en plataformas que operan en búlgaro.
- Extracción de características para pipelines de NLP descendentes: los embeddings pueden alimentar modelos de NER, análisis de temas o clustering de documentos en búlgaro.
- Despliegue en entornos con memoria limitada: gracias a sus 54,77 M de parámetros y su vocabulario reducido, el modelo es adecuado para inferencia en CPU o GPUs de gama baja en aplicaciones monolingües en búlgaro.
- Procesamiento de documentos largos en búlgaro: si se confirma la ventana de 32.768 tokens, el modelo puede manejar documentos extensos en una sola pasada para tareas de representación o clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 54,77 M de parámetros en safetensors (tamaño del repo 0,2 GB), la inferencia en precisión completa requiere aproximadamente 0,2-0,5 GB de memoria, dependiendo del batch y la longitud de secuencia.
- GPU recomendadas: no se especifican en la información disponible; por su tamaño, el modelo puede ejecutarse en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, con margen amplio, dado su tamaño reducido.
- Opciones de despliegue: compatible con `transformers` (librería indicada en los metadatos); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-bul-32768 | 54,77 M | 32.768 (no confirmado) | búlgaro | MIT | Versión trimmed del mmBERT-small |
| jhu-clsp/mmBERT-small | 140,49 M | no disponible | multilingüe | no disponible | Modelo base original, vocabulario de 256.000 tokens |
| Otros encoders multilingües (p. ej. XLM-R base) | no disponible | no disponible | multilingüe | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparativa se limita al modelo base del que deriva; no se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está optimizado únicamente para búlgaro; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens no comunes en búlgaro del vocabulario.
- El proceso de trimming puede introducir pérdida de rendimiento en tareas que requieran tokens poco frecuentes incluso en búlgaro.
- No se han publicado benchmarks que confirmen el rendimiento real tras el recorte; la model card indica que "debería" comportarse de forma similar al original, pero no lo garantiza.
- Riesgo de alucinación: al ser un encoder orientado a fill-mask y feature-extraction, no genera texto libre, pero las predicciones de fill-mask pueden ser inexactas en contextos ambiguos.
- La longitud de contexto de 32.768 tokens se deduce del nombre del modelo y no está confirmada explícitamente en la model card.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base `jhu-clsp/mmBERT-small` y del dataset utilizado para el trimming.
- El modelo tiene muy pocas descargas (29) y ningún like en el momento de la consulta, lo que puede indicar una validación limitada por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-bul-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
