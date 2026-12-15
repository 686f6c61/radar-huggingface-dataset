# BTX24/BTX24-Bilge-Embedding-1B-INT4-G256

## Resumen

BTX24-Bilge-Embedding-1B-INT4-G256 es una versión cuantizada a 4 bits del modelo de embeddings turco Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM y adaptado por el usuario BTX24. Su función es convertir textos en turco en vectores densos de 2048 dimensiones, normalizados en L2, listos para tareas de búsqueda semántica, recuperación de información y similitud textual.

La cuantización aplicada reduce el tamaño de los pesos de 2418,64 MiB (BF16) a 614,22 MiB, un 74,60 % menos, manteniendo una similitud coseno media de 0,971107 respecto al modelo original. El esquema utilizado es INT4 con grupos de 256 (G256): cada bloque de 256 valores consecutivos comparte una escala FP16, lo que permite un equilibrio entre compresión y fidelidad numérica.

Es relevante porque demuestra que es posible desplegar un modelo de embeddings de 1B parámetros en entornos con recursos limitados (GPU de consumo o incluso CPU) sin perder capacidad de recuperación práctica: en la prueba de búsqueda con cuatro consultas, el modelo acierta el primer documento en 4 de 4 casos, igual que la versión BF16. La licencia es la Bilge Community 1.0, de tipo comunitario con condiciones específicas de atribución y uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (encoder de embeddings, según tags) |
| Parametros totales | 1B (modelo base Bilge-embedding-1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las pruebas se hicieron con límite de 512 tokens) |
| Tipos de cuantizacion | INT4 con grupos de 256 (G256), escalas FP16; pesos restantes en precisión original |
| Idiomas soportados | Turco (tr) |
| Licencia | Bilge Community 1.0 (bilge-community-1.0) |
| Formato de pesos | Safetensors (repo de 0,7 GB; pesos de 614,22 MiB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Bilge-embedding-1B de TÜBİTAK BİLGEM, un encoder de embeddings basado en arquitectura transformer de tipo Llama con 1B parámetros y dimensión de salida de 2048. El proceso de cuantización transforma los pesos de las capas lineales y de la tabla de embeddings de tokens a enteros con signo de 4 bits (15 niveles, de -7 a +7), usando una escala FP16 por cada grupo de 256 valores consecutivos. Los tensores restantes (no lineales) se mantienen en su precisión original. En tiempo de inferencia, el runtime de PyTorch descomprime las matrices lineales bajo demanda y, en la tabla de embeddings, solo materializa las filas utilizadas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card no detalla innovaciones como decodificación especulativa o atención lineal; el foco técnico está exclusivamente en el esquema de cuantización y su evaluación.

## Capacidades

- Generación de embeddings de texto en turco con dimensión 2048 y normalización L2.
- Codificación diferenciada por tarea mediante el parámetro `task="query"` o `task="document"`, optimizada para búsqueda asimétrica.
- Recuperación semántica y ranking de documentos por similitud coseno.
- Soporte para búsqueda de documentos largos (evaluado con límite de 512 tokens en TQuAD).
- Uso en pipelines de feature-extraction mediante la librería `transformers` y código personalizado (`bilge_lowbit`).
- No se mencionan capacidades de generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en atención al cliente: el modelo puede indexar artículos de ayuda, FAQs y tickets en turco y recuperar el documento más relevante para consultas como "Kargom hâlâ gelmedi, nerede?", con acierto del primer resultado en las pruebas realizadas.
- Sistemas RAG (retrieval-augmented generation) en turco: sirve como recuperador en pipelines donde un LLM generativo consume los fragmentos recuperados; su tamaño reducido (614 MiB) permite desplegarlo junto al generador en la misma GPU.
- Deduplicación y agrupación de documentos: al generar vectores normalizados, se pueden calcular similitudes coseno para detectar contenido duplicado o casi duplicado en corpus turcos.
- Clasificación de texto por similitud: comparando el embedding de un documento con prototipos de cada categoría se pueden construir clasificadores few-shot sin entrenamiento adicional.
- Motor de recomendación de contenido: indexar artículos, noticias o productos en turco y recomendar los más similares a un ítem o consulta del usuario.
- Moderación y filtrado semántico: detectar mensajes similares a patrones conocidos de spam o abuso comparando embeddings contra una base de ejemplos etiquetados.
- Búsqueda en bases de conocimiento internas: desplegado en entornos con GPU de consumo o CPU gracias a la cuantización INT4, permite búsqueda semántica sobre documentación corporativa en turco sin infraestructura de gran escala.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación del propio autor en TQuAD (892 consultas sobre 275 documentos, límite de 512 tokens, Tesla T4). La tabla siguiente muestra los resultados de las variantes cuantizadas comparadas con el modelo BF16 original; los valores de nDCG@10, Recall@10, MRR@10 y Hit@1 están en escala 0-100.

| Modelo | Pesos (MiB) | nDCG@10 | Diferencia vs BF16 (puntos) | Recall@10 | MRR@10 | Hit@1 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (fuente) | 2418,64 | 86,4782 | 0,0000 | 97,7578 | 82,8293 | 74,8879 |
| INT8 | 1211,39 | 86,3481 | -0,1301 | 97,7578 | 82,6620 | 74,6637 |
| INT3-G32 | 529,20 | 86,3459 | -0,1323 | No disponible | No disponible | No disponible |
| INT4-G32 | 680,35 | No disponible | No disponible | No disponible | No disponible | No disponible |
| INT4-G64 | 642,57 | No disponible | No disponible | No disponible | No disponible | No disponible |
| INT4-G128 | 623,67 | No disponible | No disponible | No disponible | No disponible | No disponible |
| INT4-G256 (este modelo) | 614,22 | No disponible en la tabla; la model card indica que queda 0,3565 puntos por debajo del BF16 | -0,3565 | 97,9821 (igual que G128) | No disponible | No disponible (659 aciertos en primer lugar frente a 663 de G128) |

Además, en la prueba de búsqueda con cuatro consultas y cinco documentos, INT4-G256 obtiene 4/4 aciertos en primer lugar y MRR@5 de 1,000000, con similitud coseno media de 0,969630 para consultas y 0,971107 para documentos respecto al BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,5 GB para los pesos en INT4 (614 MiB en disco) más overhead de activaciones y runtime; el modelo descomprime capas lineales bajo demanda, por lo que el pico de memoria es mayor que el tamaño de los pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor evaluó en Tesla T4. Funciona en RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 sin aprovechar su capacidad completa.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna con 4 GB o más de VRAM; también es viable en CPU para cargas moderadas.
- Opciones de despliegue: el modelo requiere código personalizado (`bilge_lowbit.TextEncoder`) y `transformers==4.57.1`, `accelerate`, `safetensors` y `huggingface_hub<1`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el formato de cuantización es propietario del autor y no es GGUF.
- Latencia y throughput estimados: no disponibles. Las evaluaciones se realizaron en Tesla T4 con límite de 512 tokens, pero no se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (TQuAD nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BTX24-Bilge-Embedding-1B-INT4-G256 | 1B (INT4) | No disponible (evaluado a 512 tokens) | 86,12 aprox. (0,3565 por debajo del BF16) | Bilge Community 1.0 | Hugging Face, código personalizado |
| Bilge-embedding-1B BF16 (base) | 1B (BF16) | No disponible | 86,4782 | Bilge Community 1.0 | Hugging Face |
| Bilge-embedding-1B INT8 | 1B (INT8) | No disponible | 86,3481 | Bilge Community 1.0 | Hugging Face |
| Bilge-embedding-1B INT3-G32 | 1B (INT3) | No disponible | 86,3459 | Bilge Community 1.0 | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores (por ejemplo, embeddings multilingües de tamaño similar) en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al estar entrenado exclusivamente en turco, su comportamiento fuera de ese idioma no está garantizado.
- Riesgo de alucinación: al ser un modelo de embeddings y no generativo, no produce texto; el riesgo se limita a recuperaciones semánticamente incorrectas en casos límite.
- Limitaciones de contexto o idioma: solo soporta turco (tag `tr`); la longitud de contexto máxima no está documentada, y las evaluaciones se hicieron con un límite de 512 tokens, por lo que textos más largos pueden requerir truncado o fragmentación.
- Restricciones de licencia: la licencia Bilge Community 1.0 impone condiciones de atribución y uso comunitario; es necesario revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de un uso comercial.
- Caveats para producción: el modelo depende de código personalizado (`bilge_lowbit`) y de una versión concreta de `transformers` (4.57.1); la cuantización INT4-G256 introduce una pérdida de 0,3565 puntos de nDCG@10 frente al BF16, aceptable en la mayoría de aplicaciones pero relevante en tareas de alta precisión. El esquema de cuantización no es estándar, lo que limita la portabilidad a frameworks de inferencia habituales.

## Enlaces

- Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G256
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revisión del modelo base utilizada: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Licencia Bilge: https://bilge.gov.tr/license/
