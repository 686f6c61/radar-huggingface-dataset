# BTX24/BTX24-Bilge-Embedding-1B-INT4-G64

## Resumen

BTX24-Bilge-Embedding-1B-INT4-G64 es una version cuantizada a 4 bits del modelo de embeddings turco Bilge-embedding-1B, desarrollado originalmente por TUBITAK BILGEM y adaptado por el usuario BTX24. El modelo resuelve el problema de generar representaciones vectoriales densas para busqueda semantica y recuperacion de informacion en turco, un idioma con menos recursos que el ingles en el ecosistema de modelos de embeddings. La relevancia actual radica en que comprime los pesos originales en BF16 (2.418,6 MiB) hasta 642,6 MiB, una reduccion del 73,43 %, manteniendo practicamente intacta la calidad de recuperacion en las pruebas publicadas.

Arquitectura tipo transformer con 1.267.990.528 parametros cuantizados a INT4 en grupos de 64 pesos con escala FP16. Produce vectores de 2.048 dimensiones normalizados L2. El modelo base es Bilge-embedding-1B de BILGEM-AI, y esta version se distribuye bajo licencia bilge-community-1.0 con restricciones de uso comunitario. La longitud de contexto por defecto del cargador es de 384 tokens, ajustable mediante el parametro `max_length`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder de texto para embeddings) |
| Parametros totales | 1.267.990.528 (pesos cuantizados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens por defecto (ajustable via `max_length`) |
| Tipos de cuantizacion | INT4 con grupos de 64 pesos (G64) y escala FP16 por grupo |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | safetensors (custom code, requiere `bilge_int4_runtime`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del modelo Bilge-embedding-1B de BILGEM-AI. La conversion se realizo desde los pesos BF16 originales (revision `fe3d333f21dca7dc28d62bffc9d9a8660f2efd16`) sobre 113 capas lineales y el modulo de embedding de tokens. Cada fila de matriz se divide en grupos de 64 pesos, con una escala FP16 por grupo y dos codigos de 4 bits empaquetados por byte. En inferencia, el cargador `Int4TextEncoder` descomprime las capas lineales bajo demanda y solo expande las filas del vocabulario presentes en la entrada.

No se dispone de informacion sobre el proceso de entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO o tecnicas de contraste). El modelo produce embeddings normalizados L2 de 2.048 dimensiones y soporta tareas diferenciadas mediante instrucciones de tarea: `query`, `document`, `sts`, `classification` y `clustering`.

## Capacidades

- Generacion de embeddings de texto de 2.048 dimensiones normalizados L2.
- Busqueda semantica y recuperacion de informacion en turco mediante tareas `query` y `document`.
- Similitud semantica simetrica (tarea `sts`).
- Clasificacion y agrupamiento (tareas `classification` y `clustering`).
- Soporte de instrucciones de tarea integradas en el cargador (`task` parameter).
- No soporta generacion de texto, razonamiento, codigo ni tool calling: es un modelo exclusivamente de extraccion de caracteristicas.
- Capacidad multilingue limitada al turco.

## Casos de uso

- Busqueda semantica en turco: el modelo genera embeddings de consultas y documentos para sistemas de recuperacion, con la tarea `query` para la consulta y `document` para los candidatos. Los resultados publicados en TQuAD muestran un nDCG@10 de 86,06 sobre 892 consultas y 275 documentos.
- Sistemas de preguntas frecuentes y atencion al cliente: con la tarea `query`/`document` se pueden indexar respuestas y recuperar la mas relevante para consultas como "Kargom hâlâ gelmedi, nerede?" con una similitud coseno de 0,4583 frente a la segunda opcion con 0,3260.
- Deduplicacion y agrupamiento de documentos: usando la tarea `clustering` se pueden agrupar documentos turcos por similitud semantica en pipelines de limpieza de datos.
- Clasificacion de textos: con la tarea `classification` el modelo genera representaciones utiles como entrada para clasificadores supervisados en turco.
- Similitud semantica entre pares de frases: con la tarea `sts` se puede medir la similitud entre dos textos turcos para tareas de parafraseo o deteccion de duplicados.
- Despliegue en entornos con recursos limitados: con 642,6 MiB de pesos en disco, el modelo cabe en GPUs de consumo y puede servir como componente de recuperacion en aplicaciones embebidas o de borde con presupuesto de memoria reducido.

## Benchmarks y rendimiento

Resultados en TQuAD (892 consultas, 275 documentos, medicion en Tesla T4 con limite de 512 tokens, escala 0-100):

| Modelo | Peso (MiB) | nDCG@10 | Diferencia vs BF16 | Recall@10 | MRR@10 | Hit@1 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 origen | 2418,64 | 86,4782 | 0,0000 | 97,7578 | 82,8293 | 74,8879 |
| INT8 | 1211,39 | 86,3481 | -0,1301 | 97,7578 | 82,6620 | 74,6637 |
| INT4-G128 | 623,67 | 86,2725 | -0,2057 | 97,9821 | 82,4947 | 74,3274 |
| **INT4-G64** | **642,57** | **86,0565** | **-0,4217** | **97,8700** | **82,2550** | **74,2152** |
| INT4-G32 | 680,35 | 85,9470 | -0,5312 | 97,8700 | 82,0588 | 73,4305 |

Similitud coseno media entre vectores del modelo cuantizado y el original BF16 en 4 consultas y 5 documentos:

| Version | Peso (MiB) | Coseno medio consultas | Coseno medio documentos | Mismo primer resultado | Documento esperado primero |
|---|---:|---:|---:|---:|---:|
| BF16 | 2418,6 | Referencia | Referencia | Referencia | 4/4 |
| INT8 | 1211,4 | 0,999782 | 0,999809 | 4/4 | 4/4 |
| INT4-G64 | 642,6 | 0,976686 | 0,979425 | 4/4 | 4/4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no se han medido latencia ni pico de memoria en la informacion disponible. El archivo de pesos ocupa 642,6 MiB en disco; la memoria en ejecucion dependera de la expansion bajo demanda de capas lineales y filas de vocabulario.
- GPU recomendadas: no disponible. El modelo se evaluo en una Tesla T4.
- Cabe en GPU de consumo: si, el archivo de pesos de 642,6 MiB es compatible con GPUs de consumo con al menos 1-2 GB de VRAM libre, aunque no se han publicado mediciones especificas.
- Opciones de despliegue: el modelo requiere codigo personalizado (`custom_code`), concretamente el modulo `bilge_int4_runtime` incluido en el repositorio y descargado via `snapshot_download`. Dependencias: `torch`, `transformers==4.57.1`, `accelerate`, `safetensors`, `huggingface_hub`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (no se midieron en el proceso de conversion).

## Comparativa con modelos similares

| Modelo | Peso (MiB) | nDCG@10 (TQuAD) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| BF16 origen (Bilge-embedding-1B) | 2418,64 | 86,4782 | bilge-community-1.0 | Hugging Face |
| INT8 (BTX24) | 1211,39 | 86,3481 | bilge-community-1.0 | Hugging Face |
| INT4-G128 (BTX24) | 623,67 | 86,2725 | bilge-community-1.0 | Hugging Face |
| INT4-G64 (BTX24) | 642,57 | 86,0565 | bilge-community-1.0 | Hugging Face |
| INT4-G32 (BTX24) | 680,35 | 85,9470 | bilge-community-1.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente en turco: no soporta otros idiomas de forma fiable.
- Contexto limitado a 384 tokens por defecto; textos mas largos requieren ajustar `max_length` y pueden degradar la calidad.
- La cuantizacion INT4 introduce una perdida de 0,4217 puntos de nDCG@10 respecto al BF16 original en TQuAD, y reduce la separacion entre el primer y segundo resultado en algunos casos (por ejemplo, de 0,1485 a 0,1229 en la consulta de devolucion).
- Los resultados publicados se basan en un conjunto reducido (4 consultas y 5 documentos para la comparacion de similitud coseno; 892 consultas y 275 documentos para TQuAD), por lo que la generalizacion a otros dominios no esta validada.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero los vectores pueden no capturar matices semanticos finos en dominios especializados.
- Licencia bilge-community-1.0: restricciones de uso comercial no detalladas en la informacion disponible; es necesario consultar el archivo LICENSE del repositorio.
- Requiere codigo personalizado (`bilge_int4_runtime`) y una version concreta de transformers (4.57.1); no es compatible con cargadores estandar.
- No se han medido latencia ni consumo de memoria en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G64
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Version INT8 de BTX24: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT8
- Licencia Bilge: https://bilge.gov.tr/license/
- Resultados de recuperacion: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G64/blob/main/retrieval_results.json
