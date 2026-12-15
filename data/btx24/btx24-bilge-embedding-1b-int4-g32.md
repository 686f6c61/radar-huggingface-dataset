# BTX24/BTX24-Bilge-Embedding-1B-INT4-G32

## Resumen

BTX24-Bilge-Embedding-1B-INT4-G32 es una version cuantizada a 4 bits del modelo de embeddings turco Bilge-embedding-1B, desarrollado originalmente por TUBITAK BILGEM y adaptado por el usuario BTX24. El modelo transforma texto en turco en vectores densos de 2048 dimensiones normalizados en L2, pensados para tareas de recuperacion de informacion, busqueda semantica y similitud entre textos. La cuantizacion reduce el peso de los archivos de 2418,64 MiB (BF16) a 680,35 MiB, un 71,87 % menos, manteniendo una calidad de recuperacion muy cercana al modelo original.

La arquitectura subyacente es de tipo Llama (transformer decoder) adaptada como encoder de embeddings, con un total de aproximadamente 1.000 millones de parametros. La cuantizacion INT4 con agrupacion G32 aplica escalas FP16 compartidas por cada 32 valores consecutivos de una fila de la matriz de pesos, lo que permite un equilibrio entre tamano y fidelidad numerica. El modelo esta orientado exclusivamente al turco y se distribuye bajo la licencia comunitaria bilge-community-1.0.

Su relevancia actual radica en que permite desplegar un modelo de embeddings de calidad en entornos con recursos limitados (GPU de consumo o incluso CPU), facilitando la busqueda semantica en turco sin necesidad de infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (encoder de embeddings) |
| Parametros totales | ~1.000 millones (1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las evaluaciones se hicieron con limite de 512 tokens) |
| Tipos de cuantizacion | INT4 con agrupacion G32 (escalas FP16 por grupo de 32 valores); existen variantes G64, G128 y G256 |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 |
| Formato de pesos | safetensors (con codigo personalizado `bilge_lowbit`) |

## Arquitectura y entrenamiento

El modelo base, Bilge-embedding-1B, es un transformer de tipo Llama con aproximadamente 1.000 millones de parametros, entrenado por TUBITAK BILGEM especificamente para tareas de embeddings en turco. La version INT4-G32 es una cuantizacion post-entrenamiento realizada por BTX24 sobre la revision `fe3d333f21dca7dc28d62bffc9d9a8660f2efd16` del modelo original. La cuantizacion se aplica a las capas lineales y a la tabla de embeddings de tokens; el resto de tensores se mantienen en su precision original (BF16).

El esquema de cuantizacion INT4-G32 selecciona para cada peso el nivel entero mas cercano en el rango -7 a +7 (15 niveles incluyendo el cero), almacenado en 4 bits. Cada grupo de 32 valores consecutivos de una fila de matriz comparte una unica escala FP16 calculada a partir del maximo valor absoluto del grupo. En una fila de 2048 columnas hay 64 escalas. Durante la inferencia, el runtime de PyTorch descomprime cada matriz lineal a punto flotante cuando es necesario, y en la tabla de embeddings solo se descomprimen las filas utilizadas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de embeddings de texto en turco con vectores de 2048 dimensiones normalizados en L2.
- Soporte de tareas diferenciadas de codificacion: `query` para consultas y `document` para documentos, optimizado para recuperacion de informacion.
- Busqueda semantica y ranking de documentos por similitud coseno.
- Recuperacion de informacion a gran escala (evaluado con hasta 5.183 documentos por consulta en SciFact-TR).
- Procesamiento de textos de hasta al menos 512 tokens (limite usado en las evaluaciones).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un modelo de extraccion de caracteristicas (`feature-extraction`).
- Capacidad multilingue limitada al turco.

## Casos de uso

- Busqueda semantica en turco para sitios web y aplicaciones: el modelo codifica consultas y documentos en el mismo espacio vectorial de 2048 dimensiones, permitiendo recuperar los documentos mas relevantes mediante similitud coseno con un consumo de memoria reducido gracias a la cuantizacion INT4.
- Sistemas de preguntas y respuestas sobre documentacion (RAG): integrado como motor de recuperacion en un pipeline RAG en turco, el modelo indexa fragmentos de documentos y recupera los pasajes mas relevantes para alimentar a un LLM generador.
- Atencion al cliente automatizada: el modelo puede clasificar y enrutar consultas de usuarios hacia respuestas predefinidas o articulos de ayuda, como demuestra la evaluacion con consultas sobre envios, contrasenas y devoluciones.
- Deduplicacion y agrupacion de documentos: al generar embeddings normalizados, permite detectar documentos duplicados o similares mediante umbrales de similitud coseno, util en corpus legales, periodisticos o administrativos en turco.
- Recomendacion de contenido: los embeddings de articulos, productos o noticias permiten construir sistemas de recomendacion por similitud semantica sin necesidad de entrenar modelos adicionales.
- Clasificacion de textos por similitud a prototipos: el modelo puede usarse para clasificar tickets, correos o incidencias comparando el embedding del texto con embeddings de referencia de cada categoria.
- Despliegue en entornos con recursos limitados: gracias a sus 680,35 MiB de pesos, puede ejecutarse en GPU de consumo o incluso en CPU para servicios de busqueda semantica de baja latencia y bajo coste.

## Benchmarks y rendimiento

Los datos disponibles provienen de evaluaciones realizadas por el autor en una Tesla T4 con limite de 512 tokens.

**Experimento de busqueda en turco (4 consultas, 5 documentos):**

| Version | Pesos (MiB) | Primer documento correcto | Mismo primer documento que BF16 | Similitud coseno consulta | Similitud coseno documento | MRR@5 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 2418,64 | 4/4 | 4/4 | 1,000000 | 1,000000 | No disponible |
| INT4-G32 | 680,35 | 4/4 | 4/4 | 0,980242 | 0,983517 | 1,000000 |
| INT4-G64 | 642,57 | 4/4 | 4/4 | 0,976686 | 0,979425 | No disponible |
| INT4-G128 | 623,67 | 4/4 | 4/4 | 0,973203 | 0,976153 | 1,000000 |
| INT4-G256 | 614,22 | 4/4 | 4/4 | 0,969630 | 0,971107 | 1,000000 |

**TQuAD (892 consultas, 275 documentos, nDCG@10 en escala 0-100):**

| Modelo | Pesos (MiB) | nDCG@10 | Diferencia vs BF16 (puntos) | Recall@10 | MRR@10 | Hit@1 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 fuente | 2418,64 | 86,4782 | 0,0000 | 97,7578 | 82,8293 | 74,8879 |
| INT8 | 1211,39 | 86,3481 | -0,1301 | 97,7578 | 82,6620 | 74,6637 |
| INT3-G32 | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

En SciFact-TR, el documento relevante aparecio en primer lugar en 166 de 300 consultas, con 5.183 documentos ordenados por consulta. En TQuAD, el documento relevante fue el primero en 655 de 892 consultas. La puntuacion nDCG@10 de INT4-G32 queda 0,5312 puntos por debajo del modelo BF16 fuente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB para los pesos INT4-G32, mas el overhead de descompresion a punto flotante de las matrices lineales activas y los embeddings de batch, que puede anadir entre 0,5 y 2 GB adicionales segun el tamano del batch y la longitud de las secuencias. En la practica, cabe en GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3050, RTX 4060 o superiores. En entornos de servidor, Tesla T4, L4, A10, A100 o H100 (las evaluaciones del autor se realizaron en Tesla T4).
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060, RTX 4070 o superiores. Tambien puede ejecutarse en CPU con memoria RAM suficiente, aunque con mayor latencia.
- Opciones de despliegue: el modelo requiere codigo personalizado (`bilge_lowbit`) y no es compatible directamente con vLLM, llama.cpp u Ollama en su forma actual. Se usa mediante la libreria `transformers` (version 4.57.1), `accelerate`, `safetensors` y `huggingface_hub<1`, cargando el modulo `bilge_lowbit.TextEncoder` desde el repositorio descargado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TQuAD nDCG@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BTX24-Bilge-Embedding-1B-INT4-G32 | ~1B | No disponible (evaluado a 512 tokens) | ~86 (0,53 puntos por debajo de BF16) | bilge-community-1.0 | Hugging Face |
| Bilge-embedding-1B (BF16 fuente) | ~1B | No disponible | 86,4782 | bilge-community-1.0 | Hugging Face (BILGEM-AI) |
| Bilge-embedding-1B INT8 | ~1B | No disponible | 86,3481 | bilge-community-1.0 | No disponible en la informacion proporcionada |
| Bilge-embedding-1B INT4-G64 | ~1B | No disponible | No disponible | bilge-community-1.0 | Hugging Face (mismo autor) |
| Bilge-embedding-1B INT4-G128 | ~1B | No disponible | No disponible | bilge-community-1.0 | Hugging Face (mismo autor) |
| Bilge-embedding-1B INT4-G256 | ~1B | No disponible | No disponible | bilge-community-1.0 | Hugging Face (mismo autor) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado y optimizado exclusivamente para turco; su rendimiento en otros idiomas no esta garantizado ni documentado.
- La cuantizacion INT4 introduce perdida de fidelidad numerica: la similitud coseno media frente al BF16 es de 0,9802 en consultas y 0,9835 en documentos, y el nDCG@10 en TQuAD cae 0,5312 puntos.
- Las evaluaciones publicadas se basan en conjuntos reducidos (4 consultas en el experimento de busqueda, 892 en TQuAD, 300 en SciFact-TR) y con un limite de 512 tokens; el comportamiento con textos mas largos no esta documentado.
- La licencia bilge-community-1.0 impone condiciones especificas de uso, atribucion y marcas registradas; es necesario revisar los archivos LICENSE, NOTICE y TRADEMARK.md del repositorio antes de un uso comercial.
- El modelo requiere codigo personalizado (`bilge_lowbit`) y una version concreta de `transformers` (4.57.1); no es compatible con herramientas de inferencia estandar como vLLM, llama.cpp u Ollama sin adaptaciones.
- Al ser un modelo de embeddings, no genera texto ni razona; no debe usarse para tareas generativas.
- Riesgo de alucinacion no aplica directamente, pero la calidad de la recuperacion depende de la similitud semantica y puede fallar en consultas ambiguas o dominios muy especializados no cubiertos por los datos de entrenamiento del modelo base.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G32
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revision del modelo base utilizada: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Licencia Bilge: https://bilge.gov.tr/license/
- Resultados de recuperacion (archivo del repositorio): ./retrieval_results.json
- Licencia del repositorio: ./LICENSE
- Aviso de atribucion: ./NOTICE
- Marcas registradas: ./TRADEMARK.md
