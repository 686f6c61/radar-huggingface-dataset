# BTX24/BTX24-Bilge-Embedding-1B-INT8

## Resumen

BTX24-Bilge-Embedding-1B-INT8 es una versión cuantizada en INT8 del modelo de embeddings Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM y adaptado por BTX24. Se trata de un modelo de tipo Llama especializado en generar representaciones vectoriales (embeddings) para textos en turco, orientado a tareas de búsqueda semántica, similitud textual, clasificación y clustering.

La cuantización reduce el archivo de pesos de 2.418,6 MiB (BF16) a 1.211,4 MiB (INT8), un ahorro del 49,91 % en disco, manteniendo una similitud coseno media de 0,999796 entre los vectores generados por la versión original y la cuantizada. El modelo produce vectores de 2.048 componentes L2-normalizados, lo que permite usar directamente el producto escalar como similitud coseno.

Su relevancia radica en ofrecer una alternativa ligera para despliegues en producción de sistemas de recuperación de información en turco, con una pérdida mínima de calidad (0,13 puntos de nDCG@10 en TQuAD) respecto a la versión BF16 y un tamaño de archivo apto para GPUs de gama media.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (transformer encoder para embeddings) |
| Parámetros totales | 1.267.990.528 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens por defecto en el cargador TextEncoder; configurable vía max_length (hasta 512 tokens en las evaluaciones) |
| Tipos de cuantización | INT8 (cuantización simétrica por fila, escalas en FP32) |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 |
| Formato de pesos | safetensors (repo de 1,3 GB) |

## Arquitectura y entrenamiento

El modelo base, Bilge-embedding-1B, es un transformer de arquitectura Llama con aproximadamente 1.268 millones de parámetros, diseñado específicamente para generar embeddings de texto en turco. La versión INT8 aplica cuantización simétrica por fila sobre los 1.267.990.528 pesos, almacenando el factor de escala de cada fila en FP32 y dejando el resto de pesos en su precisión original. Durante la inferencia, las capas lineales convierten los pesos INT8 al tipo de coma flotante seleccionado para la multiplicación de matrices.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO en el modelo base. El modelo se acompaña de un runtime personalizado (`bilge_runtime`) con una clase `TextEncoder` que gestiona la carga y la codificación con tareas específicas (`query`, `document`, `sts`, `classification`, `clustering`).

## Capacidades

- Generación de embeddings de 2.048 componentes L2-normalizados para textos en turco.
- Codificación diferenciada por tarea mediante el parámetro `task`: `query`, `document`, `sts`, `classification` y `clustering`.
- Búsqueda semántica y ranking de documentos por similitud coseno.
- Medición de similitud semántica entre frases (tarea `sts`).
- Generación de vectores para clasificación de intención, tema o categoría.
- Preparación de vectores para clustering de textos no etiquetados.
- Soporte de entradas de hasta 512 tokens (configurable mediante `max_length`).
- No soporta tool calling, agentes, visión ni audio (es un modelo exclusivamente de embeddings).

## Casos de uso

- Búsqueda semántica en atención al cliente: el modelo codifica la consulta del usuario con `task="query"` y los documentos o respuestas candidatas con `task="document"`, permitiendo recuperar la respuesta más relevante por similitud coseno en un corpus turco.
- Sistemas RAG (retrieval-augmented generation) en turco: indexación de fragmentos de documentación o base de conocimiento con vectores de 2.048 dimensiones para alimentar un LLM generador con contexto recuperado.
- Clasificación de intenciones en chatbots: generación de embeddings con `task="classification"` que alimentan un clasificador ligero para enrutar consultas a departamentos o flujos concretos.
- Deduplicación y agrupamiento de documentos: uso de `task="clustering"` para agrupar noticias, tickets o reseñas por temática sin etiquetas previas.
- Detección de similitud entre pares de frases: evaluación con `task="sts"` en sistemas de control de calidad, moderación o comparación de traducciones.
- Búsqueda en catálogos o FAQs: recuperación de entradas relevantes en bases de preguntas frecuentes o catálogos de productos en turco, con despliegue en GPU de gama media gracias al tamaño INT8.
- Filtrado previo en pipelines de moderación: cálculo de similitud entre mensajes entrantes y patrones conocidos de abuso o spam.

## Benchmarks y rendimiento

Resultados en el conjunto TQuAD (892 consultas, 275 documentos, 512 tokens, Tesla T4). Las métricas están en escala 0-100.

| Modelo | Peso (MiB) | nDCG@10 | Diferencia vs BF16 | Recall@10 | MRR@10 | Hit@1 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (fuente) | 2418,64 | 86,4782 | 0,0000 | 97,7578 | 82,8293 | 74,8879 |
| **INT8 (este modelo)** | **1211,39** | **86,3481** | **-0,1301** | **97,7578** | **82,6620** | **74,6637** |
| INT4-G128 | 623,67 | 86,2725 | -0,2057 | 97,9821 | 82,4947 | 74,3274 |
| INT3-G32 | 529,20 | 86,3459 | -0,1323 | 98,2063 | 82,5308 | 74,3274 |
| INT2-G32 | 378,04 | 70,3409 | -16,1373 | 89,3498 | 64,2614 | 51,9058 |

En la tarea de recuperación, el documento relevante apareció en primera posición en 666 de las 892 consultas para INT8, frente a 668 en BF16. La similitud coseno media entre vectores BF16 e INT8 es de 0,999796.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,8 GB en INT8 (pesos de 1,2 GB más overhead de activaciones y runtime).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en Tesla T4 (usada en los benchmarks), RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPUs de consumo: sí, en RTX 3050, RTX 3060, RTX 4060 y superiores. También puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: el modelo incluye un runtime propio (`bilge_runtime.TextEncoder`) cargado vía `snapshot_download`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI. Requiere `transformers==4.57.1`, `torch`, `accelerate` y `safetensors`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Peso (MiB) | Contexto | nDCG@10 (TQuAD) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| BTX24-Bilge-Embedding-1B-INT8 | 1.268 M | 1211,39 | 384 (hasta 512) | 86,3481 | bilge-community-1.0 | Hugging Face |
| BILGEM-AI/Bilge-embedding-1B (BF16) | 1.268 M | 2418,64 | 384 (hasta 512) | 86,4782 | bilge-community-1.0 | Hugging Face |
| Versiones INT4/INT3 del mismo modelo | 1.268 M | 463-680 | 384 (hasta 512) | 84,63-86,35 | bilge-community-1.0 | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores especializados en embeddings en turco.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en turco; no se ha evaluado su rendimiento en otros idiomas.
- La ventana de contexto por defecto es de 384 tokens, insuficiente para documentos largos sin configurar `max_length` (máximo observado en benchmarks: 512 tokens).
- La cuantización INT8 introduce una pérdida media de 0,13 puntos de nDCG@10 respecto a BF16; para tareas sensibles a la precisión puede ser preferible la versión original.
- La métrica de similitud coseno (0,999796) mide la cercanía de vectores, no la calidad de la búsqueda; se requiere evaluación específica por tarea.
- Licencia `bilge-community-1.0`: es una licencia comunitaria con condiciones específicas; es necesario revisar el archivo LICENSE antes de uso comercial.
- Requiere un runtime personalizado (`bilge_runtime`) y una versión concreta de `transformers` (4.57.1), lo que puede complicar la integración en pipelines estándar.
- Riesgo de alucinación no aplicable directamente (es un modelo de embeddings, no generativo), pero la calidad de la recuperación depende de la calidad del corpus indexado.
- No se han publicado evaluaciones de sesgo ni de robustez frente a dominios especializados (legal, médico, técnico).

## Enlaces

- Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT8
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license/
- Dataset TQuAD: https://huggingface.co/datasets/trmteb/tquad/tree/2121f7b73a72b55e3ce9771b533d42d259d44071
