# alphaedge-ai/mmBERT-small-cat-16384

## Resumen

mmBERT-small-cat-16384 es una version podada (*trimmed*) del modelo de codificacion multilingue jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y optimizada especificamente para catalan mediante reduccion del vocabulario. El modelo pasa de 256.000 tokens en el vocabulario original a 16.384 tokens (una reduccion del 93,60%), lo que rebaja el numero total de parametros de 140.493.696 a 48.481.152 (un 65,49% menos) y reduce drasticamente la huella de memoria.

La poda se realizo con el metodo de *trimming* descrito en el blog de Hugging Face, usando 200.000 textos en catalan del dataset lbourdois/fineweb-2-trimming para identificar que tokens del vocabulario son realmente necesarios. El resultado es un encoder tipo ModernBERT de ~48 millones de parametros, con licencia MIT, pensado para tareas de extraccion de caracteristicas y *fill-mask* en catalan, con una ventana de contexto que, segun la nomenclatura del propio identificador, corresponde a 16.384 tokens.

Es relevante porque demuestra una via practica de especializacion linguistica: mantener la arquitectura y el comportamiento del modelo base mientras se recorta el vocabulario para un idioma concreto, obteniendo un modelo mucho mas ligero y barato de servir sin reentrenar desde cero. Es una alternativa interesante para despliegues en produccion centrados exclusivamente en catalan, donde el vocabulario multilingue completo es un desperdicio de parametros y memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (segun el identificador del modelo; no detallado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Catalan (ca) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). ModernBERT es un encoder transformer con mejoras de eficiencia respecto a BERT clasico, orientado a tareas de comprension y extraccion de representaciones. El modelo original contaba con un vocabulario de 256.000 tokens y 140.493.696 parametros.

La intervencion de alphaedge-ai no consiste en un reentrenamiento completo, sino en una poda del vocabulario (*trimming*): se usaron 200.000 textos en catalan del dataset lbourdois/fineweb-2-trimming para determinar que tokens son relevantes para el idioma y eliminar el resto, reduciendo el vocabulario a 16.384 tokens. Los embeddings y la capa de salida se recortan en consecuencia, lo que explica la reduccion del 65,49% en parametros. No se especifica en la informacion disponible si hubo un paso adicional de ajuste fino tras la poda, ni detalles sobre datos de entrenamiento, RLHF o tecnicas de decodificacion especulativa.

## Capacidades

- Extraccion de caracteristicas (*feature-extraction*) y generacion de representaciones densas para texto en catalan.
- Relleno de mascaras (*fill-mask*), la tarea declarada en el pipeline del modelo.
- Procesamiento de secuencias largas gracias a la ventana de contexto de 16.384 tokens (segun el identificador).
- Especializacion en catalan: el vocabulario esta optimizado para este idioma.
- No se documentan capacidades de generacion de texto libre, razonamiento generativo, codigo, matematicas, vision, tool calling ni modo *thinking*; es un encoder, no un modelo generativo.
- Compatible con endpoints de inferencia del Hub (*endpoints_compatible* en los tags).

## Casos de uso

- Clasificacion de texto en catalan: usar los embeddings del modelo como entrada para un clasificador ligero (sentimiento, tematica, toxicidad) en un pipeline de moderacion o analisis de contenido, aprovechando que el modelo es un encoder compacto de ~48 millones de parametros.
- Busqueda semantica y recuperacion aumentada (RAG) en catalan: generar embeddings de documentos y consultas para un indice vectorial, con un coste de memoria muy inferior al del modelo multilingue original.
- Relleno de mascaras y asistencia de escritura: completar palabras o fragmentos en textos catalanes mediante la tarea *fill-mask* declarada.
- Analisis de documentos largos: con 16.384 tokens de contexto, procesar articulos, contratos o informes en catalan en una sola pasada sin truncar.
- Extraccion de entidades y rasgos linguisticos: alimentar modelos *downstream* de NER o etiquetado morfosintactico con representaciones contextuales en catalan.
- Despliegue en entornos con recursos limitados: servir el modelo en CPU o en GPU de gama baja para tareas de inferencia por lotes, gracias a su tamano reducido (repo de 0,2 GB).
- Filtrado y deduplicacion de corpus: calcular similitudes entre textos catalanes para limpieza de datasets o deteccion de duplicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~48 millones de parametros en safetensors (repo de 0,2 GB), la inferencia en precision completa ocupa aproximadamente 0,2 GB de pesos; con overhead de activaciones para secuencias de 16.384 tokens, el consumo puede situarse en torno a 1-2 GB, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en GPU de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), y por compatibilidad con safetensors y arquitectura ModernBERT, potencialmente ONNX Runtime, vLLM o TGI si soportan la arquitectura; no se confirma soporte en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-cat-16384 | 48.481.152 | 16.384 | 16.384 (segun id) | Catalan | MIT |
| jhu-clsp/mmBERT-small | 140.493.696 | 256.000 | no disponible | Multilingue | no disponible en la informacion |
| Modelos BERT/RoBERTa en catalan (p. ej. de la familia BSC) | no disponible | no disponible | no disponible | Catalan | no disponible |

La comparativa principal es frente al modelo base jhu-clsp/mmBERT-small: el modelo podado reduce parametros un 65,49% y vocabulario un 93,60%, a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks para comparar el rendimiento real frente al original ni frente a otros encoders en catalan.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en catalan; la model card advierte de que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Al ser un encoder, no genera texto libre ni soporta razonamiento generativo, tool calling ni agentes.
- No se han publicado benchmarks que confirmen que el rendimiento se mantiene respecto al modelo original; la model card solo afirma que "deberia" comportarse de forma similar.
- Riesgo de sesgos heredados del modelo base y de los datos de mineria (200.000 textos de fineweb-2), no evaluados en la informacion disponible.
- La ventana de contexto de 16.384 tokens se deduce del identificador del modelo y no esta confirmada explicitamente en la model card.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de mineria.
- El modelo tiene un uso muy bajo en el Hub (26 descargas, 0 likes) y fue creado en 2026, por lo que su validacion en produccion es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-cat-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
