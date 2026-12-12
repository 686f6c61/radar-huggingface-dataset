# BTX24/BTX24-Bilge-Embedding-1B-INT3-G128

## Resumen

BTX24-Bilge-Embedding-1B-INT3-G128 es una cuantización de 3 bits con granularidad de grupo 128 (INT3-G128) del modelo de embeddings turco Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM. El paquete lo publica el usuario BTX24 y su propósito es reducir el coste de almacenamiento y memoria del modelo original manteniendo una calidad de recuperación de documentos lo más cercana posible a la fuente en BF16. Se trata de un modelo de extracción de características (feature-extraction) orientado a búsqueda semántica y recuperación de información en turco.

El modelo base es un encoder de 1B parámetros del que no se detallan en la información disponible ni la arquitectura exacta ni la longitud de contexto nativa. La cuantización aplicada es de tipo INT3 con un factor de escala FP16 compartido por cada bloque de 128 pesos consecutivos dentro de cada fila de matriz, lo que reduce los pesos a 472,51 MiB en disco frente a los 2418,64 MiB del modelo BF16.

Su relevancia radica en la evaluación publicada sobre TQuAD: el modelo cuantizado a INT3-G128 alcanza un nDCG@10 de 85,5518 frente a 86,4782 del BF16, es decir, una pérdida de 0,9264 puntos. Esto lo sitúa como una opción de muy bajo coste de almacenamiento para sistemas de recuperación en turco, aunque con una degradación medible respecto a cuantizaciones más conservadoras como INT8 o INT4.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings tipo encoder; arquitectura del base no detallada) |
| Parametros totales | 1B (según nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con límite de 512 tokens en las pruebas publicadas) |
| Tipos de cuantizacion | INT3 con grupo de 128 y escala FP16 por bloque (INT3-G128) |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License, basada en Apache 2.0 con términos adicionales) |
| Formato de pesos | no disponible (pesos cuantizados; tamaño total 472,51 MiB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Bilge-embedding-1B (tipo de transformer, número de capas, dimensión de hidden state, etc.). Lo que sí se especifica es el proceso de cuantización: cada fila de matriz comparte una escala FP16 por cada 128 pesos consecutivos, dando lugar al esquema INT3-G128. Los pesos resultantes ocupan 472,51 MiB en disco, frente a 1211,39 MiB de la variante INT8 y 2418,64 MiB del BF16 original.

No se han publicado en la información disponible datos sobre el corpus de entrenamiento del modelo base, el número de tokens utilizados, la composición del dataset ni si hubo fases de RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El modelo se distribuye como artefacto de inferencia para extracción de embeddings, no como modelo generativo.

## Capacidades

- Generación de embeddings de texto para tareas de recuperación de información y búsqueda semántica en turco.
- Codificación diferenciada por rol: el autor indica el uso de la tarea `query` para las consultas y `document` para los documentos de la colección.
- Ranking por similitud coseno entre embeddings de consulta y de documento.
- Evaluado en recuperación de documentos sobre el conjunto TQuAD con 892 consultas y 275 documentos.
- Capacidades multilingües: únicamente turco según la etiqueta de idioma del modelo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento; es un modelo de embeddings, no generativo.

## Casos de uso

- Búsqueda semántica en corpus turcos: el modelo codifica consultas y documentos para recuperar los pasajes más relevantes por similitud coseno; su tamaño de 472,51 MiB permite desplegarlo en entornos con almacenamiento y memoria limitados.
- Motor de recuperación para sistemas RAG en turco: al ser un encoder de 1B cuantizado a INT3, puede integrarse como recuperador en pipelines de generación aumentada por recuperación donde el presupuesto de memoria es ajustado.
- Indexación de documentación interna en empresas turcas: la reducción de peso frente a BF16 (472,51 MiB frente a 2418,64 MiB) facilita alojar el índice y el modelo en la misma máquina sin GPU de gran capacidad.
- Búsqueda en bases de conocimiento de tamaño medio: la evaluación sobre 275 documentos y 892 consultas en TQuAD demuestra un rendimiento de recuperación razonable (nDCG@10 de 85,5518) para colecciones de escala similar.
- Clasificación y deduplicación de textos turcos por similitud de embeddings: el modelo puede generar vectores para agrupar documentos o detectar duplicados sin necesidad de un modelo generativo.
- Despliegue en dispositivos con recursos limitados: el formato INT3-G128 reduce el peso a menos de medio GiB, lo que permite ejecutar la extracción de embeddings en hardware modesto o en CPU, siempre que el runtime soporte el esquema de cuantización.
- Filtrado previo en pipelines de búsqueda híbrida: puede actuar como primera etapa de recuperación densa antes de un re-ranking más costoso, dado su bajo coste de almacenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre TQuAD (892 consultas, 275 documentos, 512 tokens máximos, Tesla T4, métricas en escala 0-100):

| Modelo | Peso (MiB) | nDCG@10 | Diferencia vs BF16 | Recall@10 | MRR@10 | Hit@1 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (fuente) | 2418,64 | 86,4782 | 0,0000 | 97,7578 | 82,8293 | 74,8879 |
| INT8 | 1211,39 | 86,3481 | -0,1301 | 97,7578 | 82,6620 | 74,6637 |
| INT3-G32 | 529,20 | 86,3459 | -0,1323 | 98,2063 | 82,5308 | 74,3274 |
| INT4-G128 | 623,67 | 86,2725 | -0,2057 | 97,9821 | 82,4947 | 74,3274 |
| INT4-G256 | 614,22 | 86,1217 | -0,3565 | 97,9821 | 82,2802 | 73,8789 |
| INT4-G64 | 642,57 | 86,0565 | -0,4217 | 97,8700 | 82,2550 | 74,2152 |
| INT4-G32 | 680,35 | 85,9470 | -0,5312 | 97,8700 | 82,0588 | 73,4305 |
| INT3-G64 | 491,41 | 85,8473 | -0,6309 | 97,6457 | 81,9607 | 72,6457 |
| INT3-G128 (este modelo) | 472,51 | 85,5518 | -0,9264 | 97,6457 | 81,6057 | 72,5336 |
| INT3-G256 | 463,06 | 84,6319 | -1,8463 | 97,4215 | 80,4832 | 71,1883 |
| INT2-G32 | 378,04 | 70,3409 | -16,1373 | 89,3498 | 64,2614 | 51,9058 |
| INT2-G64 | 340,26 | 64,8891 | -21,5891 | 85,2018 | 58,4483 | 45,6278 |
| INT2-G128 | 321,36 | 58,7688 | -27,7094 | 80,7175 | 51,8558 | 38,5650 |
| INT2-G256 | 311,91 | 35,5500 | -50,9282 | 52,6906 | 30,2522 | 21,4126 |

El autor indica además que, en una comprobación inicial con cuatro consultas y cinco documentos, el documento esperado quedó en primera posición en cuatro de los casos.

## Requisitos de hardware

- Los pesos ocupan 472,51 MiB en disco, por lo que la inferencia requiere muy poca memoria en comparación con el modelo BF16 (2418,64 MiB).
- No se especifica en la información disponible el runtime ni el framework necesario para ejecutar el esquema INT3-G128; es imprescindible que la librería de inferencia soporte cuantización de 3 bits con grupo de 128 y escala FP16.
- Las evaluaciones publicadas se realizaron en una GPU Tesla T4, lo que indica que el modelo es ejecutable en GPUs de gama media e incluso en hardware más modesto.
- Por su tamaño reducido, es plausible su ejecución en CPU, aunque no se documentan cifras de latencia ni throughput.
- No se proporcionan datos de latencia ni de rendimiento (consultas por segundo) en la información disponible.
- Opciones de despliegue como vLLM, llama.cpp, Ollama o TGI no se mencionan en la información proporcionada; la compatibilidad con cada una de ellas no está confirmada.

## Comparativa con modelos similares

La información disponible solo permite comparar con las distintas cuantizaciones del mismo modelo base (Bilge-embedding-1B) evaluadas por el autor. No se proporcionan datos de otros modelos de embeddings comparables.

| Variante | Peso (MiB) | nDCG@10 | Diferencia vs BF16 |
|---|---:|---:|---:|
| BF16 (fuente) | 2418,64 | 86,4782 | 0,0000 |
| INT8 | 1211,39 | 86,3481 | -0,1301 |
| INT4-G128 | 623,67 | 86,2725 | -0,2057 |
| INT3-G64 | 491,41 | 85,8473 | -0,6309 |
| INT3-G128 (este modelo) | 472,51 | 85,5518 | -0,9264 |
| INT2-G32 | 378,04 | 70,3409 | -16,1373 |

Comparado con INT4-G128, este modelo ahorra 151,16 MiB a costa de 0,7207 puntos de nDCG@10. Frente a INT3-G64, ahorra 18,90 MiB con una pérdida adicional de 0,2955 puntos. Frente a INT8, el ahorro es de 738,88 MiB con una pérdida de 0,7963 puntos.

## Limitaciones y advertencias

- La pérdida de calidad respecto al BF16 es de 0,9264 puntos de nDCG@10 en TQuAD, superior a la de INT8 (0,1301) e INT4-G128 (0,2057); para aplicaciones sensibles a la precisión del ranking puede ser preferible una cuantización más conservadora.
- El modelo solo soporta turco según la etiqueta de idioma; no se ha validado su comportamiento en otros idiomas.
- No se documenta la longitud de contexto nativa; las evaluaciones se limitaron a 512 tokens, por lo que el rendimiento con textos más largos no está verificado.
- No se detallan sesgos conocidos del modelo base ni del proceso de cuantización.
- La licencia bilge-community-1.0 incorpora la Apache 2.0 con términos adicionales, incluida una política de atribución y de uso de la marca Bilge; es necesario revisar el archivo LICENSE, el NOTICE y el TRADEMARK.md antes de un uso comercial.
- El esquema INT3-G128 requiere soporte específico en el runtime de inferencia; no se confirma la compatibilidad con las herramientas de despliegue habituales.
- El modelo no es generativo: no puede usarse para generación de texto, razonamiento, código ni tool calling.
- No se han publicado métricas de latencia ni de throughput, lo que dificulta estimar su comportamiento en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G128
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revisión concreta del modelo base referenciada: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Conjunto de datos TQuAD: https://huggingface.co/datasets/trmteb/tquad/tree/2121f7b73a72b55e3ce9771b533d42d259d44071
- Resultados TQuAD de esta versión: ./benchmarklar/tquad.json
- Tabla comparativa en CSV: ./benchmarklar/tquad_karsilastirma.csv
- Licencia: https://huggingface.co/BILGEM-AI/Bilge-9B-base/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/BILGEM-AI/Bilge-9B-base/raw/main/NOTICE
- Política de marca: https://huggingface.co/BILGEM-AI/Bilge-9B-base/blob/main/TRADEMARK.md
- Información de licencia Bilge: https://bilge.gov.tr/license
