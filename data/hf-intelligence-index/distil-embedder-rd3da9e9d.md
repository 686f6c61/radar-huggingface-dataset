# hf-intelligence-index/distil-embedder-rd3da9e9d

## Resumen

distil-embedder-rd3da9e9d es un modelo de embeddings estatico desarrollado por hf-intelligence-index, derivado de `sentence-transformers/static-similarity-mrl-multilingual-v1`. Su proposito es la recuperacion de informacion (retrieval) en centros de ayuda (help-centre) para aleman e ingles, mediante un enfoque de embeddings estaticos por token con una cabeza de reconstruccion lineal.

El modelo combina una capa `StaticEmbedding` de 28.000 tokens de vocabulario y 344 dimensiones con una proyeccion densa lineal a 1.024 dimensiones, seguida de normalizacion a longitud unitaria para similitud coseno. Con 9.984.256 parametros entrenables, esta disenado para escenarios de alto rendimiento y baja latencia, midiendo mas de 16.000 queries por segundo en CPU de dos nucleos.

Su relevancia radica en que ofrece una alternativa extremadamente ligera y rapida para pipelines de busqueda semantica en dominios acotados (soporte al cliente en aleman e ingles), donde modelos de embeddings densos mas grandes resultan sobredimensionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StaticEmbedding (344 dim) + proyeccion Dense lineal (1024 dim) + Normalize |
| Parametros totales | 9.984.256 entrenables (9.632.000 en metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de embeddings estaticos: una capa `StaticEmbedding` con vocabulario de 28.000 tokens orientado a aleman e ingles y 344 dimensiones, seguida de una proyeccion lineal densa a 1.024 dimensiones y una capa de normalizacion a longitud unitaria. No requiere codigo remoto para su ejecucion.

El modelo se deriva de `sentence-transformers/static-similarity-mrl-multilingual-v1` mediante destilacion. El vocabulario se selecciono usando texto externo en aleman e ingles, y se aplico una reconstruccion lineal de bajo rango. Los ejemplos de help-centre proporcionados se usaron unicamente para evaluacion held-out, no para entrenar los pesos finales. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion.
- Separacion de roles mediante `encode_query` (para consultas) y `encode_document` (para documentos), optimizada para el flujo de trabajo de help-centre.
- Soporte de similitud coseno tras normalizacion de embeddings.
- Capacidad multilingue limitada a aleman e ingles.
- Formateo especifico de documentos como `category + "\n" + answer` para el dominio objetivo.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Busqueda semantica en centros de ayuda: el modelo permite indexar articulos formateados como `category + "\n" + answer` y recuperar los mas relevantes ante consultas de usuarios en aleman o ingles mediante similitud coseno, con throughput superior a 16.000 queries/s en CPU de dos nucleos.
- Atencion al cliente automatizada: integrado en un sistema de FAQ, el modelo empareja preguntas entrantes con respuestas existentes en tiempo real, aprovechando su baja latencia para entornos con requisitos de 150 queries/s o superiores.
- Enrutamiento de tickets de soporte: clasificacion de consultas hacia categorias o departamentos mediante comparacion de embeddings de consulta frente a embeddings de documentos de referencia.
- Deduplicacion de articulos de conocimiento: deteccion de entradas redundantes en bases de conocimiento comparando embeddings de documentos normalizados.
- Motores de busqueda interna en documentacion tecnica bilingue (aleman/ingles): recuperacion de fragmentos relevantes en portales de documentacion con recursos de computo limitados.
- Sistemas de recomendacion de contenido: sugerencia de articulos relacionados a partir de la similitud coseno entre embeddings de documentos precalculados.
- Filtrado y moderacion de contenido en dominios acotados: comparacion de textos entrantes contra un conjunto de referencia para detectar duplicados o contenido no deseado en aleman e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es el throughput: en CPU de dos nucleos, `encode_query` con batch size 32 midio mas de 16.000 queries por segundo para consultas cortas de estilo help-centre, superando el requisito de 150 queries/s.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (9,98 M de parametros en safetensors); puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; funciona en CPU de dos nucleos con mas de 16.000 queries/s.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `sentence-transformers` (probado con version 6.3.0) y `transformers` (probado con version 5.27.0). Compatible con endpoints (`endpoints_compatible` en tags).
- Latencia y throughput: mas de 16.000 queries/s en CPU de dos nucleos con batch size 32 para consultas cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| distil-embedder-rd3da9e9d | 9,98 M | No disponible | de, en | Apache 2.0 | safetensors |
| sentence-transformers/static-similarity-mrl-multilingual-v1 | No disponible | No disponible | Multilingue | No disponible | No disponible |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible (el modelo genera embeddings, no texto).
- Limitaciones de contexto: la longitud de contexto no esta disponible; el modelo es estatico por token y no modela interacciones contextuales complejas.
- Limitaciones de idioma: soporta unicamente aleman e ingles; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Caveats para produccion: el modelo esta especializado en el dominio help-centre y espera documentos formateados como `category + "\n" + answer`; su uso fuera de ese formato puede degradar la calidad de recuperacion. Es un modelo de embeddings, no de generacion, por lo que no debe emplearse para tareas generativas. No se han publicado resultados de benchmarks que permitan validar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/hf-intelligence-index/distil-embedder-rd3da9e9d
- Modelo base: https://huggingface.co/sentence-transformers/static-similarity-mrl-multilingual-v1
