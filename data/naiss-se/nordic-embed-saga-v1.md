# naiss-se/nordic-embed-saga-v1

## Resumen

`naiss-se/nordic-embed-saga-v1` es un modelo de embeddings de texto para las lenguas nordicas (sueco, danes, noruego y sus variantes) desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden). Se construye mediante ajuste fino del modelo sueco `naiss-se/sv-embed-saga-v2`, que emplea un backbone ModernBERT-large como bi-encoder, y anade capacidad de recuperacion y similitud semantica en danes y noruego sin degradar de forma significativa el rendimiento en sueco.

El modelo cuenta con 394.781.696 parametros (395M) y produce embeddings de 1024 dimensiones con soporte de Matryoshka, lo que permite truncar las representaciones a dimensiones menores para reducir coste de almacenamiento y busqueda. Su ventana de contexto alcanza los 8.192 tokens, un valor notablemente amplio para un modelo de embeddings y util para documentos largos, y se distribuye bajo licencia Apache 2.0.

Su relevancia actual reside en cubrir un hueco practico: la mayoria de modelos de embeddings de alto rendimiento estan centrados en ingles o en lenguas mayoritarias, mientras que las lenguas nordicas cuentan con menos opciones especializadas. Este modelo mejora el rendimiento en danes (+0.46) y noruego (+0.12) sobre su base sueca segun MTEB(Scandinavian, v1), manteniendo el sueco dentro de -0.10, lo que lo convierte en una opcion Pareto para sistemas de recuperacion multilingues en el espacio nordico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large bi-encoder (sentence-transformers) |
| Parametros totales | 394.781.696 (395M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sueco (sv), danes (da), noruego bokmal (nb), noruego nynorsk (nn), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en ModernBERT-large, con 395M de parametros y una cabeza de embeddings de 1024 dimensiones. ModernBERT incorpora mejoras sobre el transformer clasico, como atencion con rotacion posicional y mayor eficiencia en contextos largos, lo que le permite procesar hasta 8.192 tokens. La salida de embeddings es de tipo Matryoshka, de modo que las representaciones pueden truncarse a dimensiones inferiores conservando buena parte de la calidad semantica.

El ajuste fino parte de `naiss-se/sv-embed-saga-v2` y utiliza datos nordicos abiertos: tripletas sinteticas descontaminadas de DDSC (`DDSC/nordic-embedding-training-data`), pares noruegos de salud publica y recuperacion general de NorskHelsenett, tripletas noruegas con negativos duros de `thivy/eti-embedding-training-data-2048-triplets-v4` y pares QA verificados de Wikipedia en danes de `oliverkinch/multi-wiki-qa-high-quality-subset`. El autor declara excluir libros con copyright, sentencias judiciales suecas, decisiones de JO y todos los conjuntos de test de MTEB y EuroEval. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de embeddings de texto para tareas de similitud semantica, recuperacion (retrieval), clustering y clasificacion zero-shot.
- Soporte multilingue en sueco, danes, noruego (bokmal y nynorsk) e ingles.
- Contexto largo de hasta 8.192 tokens, adecuado para documentos extensos y pasajes largos.
- Embeddings Matryoshka de 1024 dimensiones truncables para optimizar almacenamiento y latencia.
- Normalizacion de embeddings mediante `normalize_embeddings=True` para similitud coseno.
- Compatible con Text Embeddings Inference (TEI) y con endpoints de Hugging Face, segun los tags del repositorio.
- No se documentan capacidades de tool calling, agentes, vision ni audio; es un modelo exclusivamente de representacion de texto.

## Casos de uso

- Busqueda semantica multilingue en el espacio nordico: indexar documentacion en sueco, danes y noruego con un unico modelo y recuperar pasajes relevantes con similitud coseno, aprovechando que cubre las tres lenguas con un mismo espacio de embeddings.
- RAG sobre documentacion publica nordica: usar los embeddings para recuperar fragmentos de normativa o guias administrativas (por ejemplo, sobre parentalidad en Suecia o subsidio de vivienda en Dinamarca) y alimentar un generador, con contexto de hasta 8.192 tokens por pasaje.
- Deduplicacion y clustering de articulos periodicos: agrupar noticias en danes, noruego y sueco por similitud semantica para detectar copias o temas recurrentes entre medios nordicos.
- Clasificacion zero-shot de tickets de soporte: representar consultas de usuarios en cualquiera de las lenguas soportadas y asignarlas a categorias mediante comparacion con embeddings de etiquetas descriptivas.
- Busqueda en bases de conocimiento de salud publica: emplear los pares noruegos de NorskHelsenett en el ajuste para recuperar informacion sanitaria en noruego con negativos duros, adecuado para portales ciudadanos.
- Sistemas de recomendacion de contenido editorial: calcular similitud entre resumenes y articulos en varias lenguas nordicas para sugerir lecturas relacionadas.
- Evaluacion de similitud de respuestas en pipelines de QA: comparar respuestas candidatas con una referencia usando embeddings normalizados, con truncado Matryoshka para reducir coste en produccion.

## Benchmarks y rendimiento

Resultados publicados por el autor en MTEB(Scandinavian, v1):

| Modelo | Parametros | Sueco (media) | Danes (media) | Noruego (media) |
|---|---|---|---|---|
| `naiss-se/nordic-embed-saga-v1` | 395M | 68.14 | 63.54 (+0.46) | 61.37 (+0.12) |
| `naiss-se/sv-embed-saga-v2` | 395M | 68.24 | 63.08 | 61.25 |

No se han publicado en la informacion disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K, que ademas no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp32) unos 1,6 GB; en fp16/bf16 unos 0,8 GB; en cuantizacion de 8 bits aproximadamente 0,4 GB. Los valores son estimaciones a partir del numero de parametros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; A100, H100 o L4 para despliegues de alto throughput con TEI.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas, incluso en fp16.
- Opciones de despliegue: sentence-transformers (Python), Text Embeddings Inference (TEI), endpoints de Hugging Face; no se documenta soporte explicito de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/nordic-embed-saga-v1` | 395M | 8.192 | sv, da, nb, nn, en | Apache 2.0 | Hugging Face |
| `naiss-se/sv-embed-saga-v2` | 395M | 8.192 | sv (principal), en | Apache 2.0 | Hugging Face |
| Modelos de embeddings multilingues genericos (por ejemplo, familia BGE-M3 o E5) | variable | variable | multilingue amplio | variable | Hugging Face |

La comparacion cuantitativa con alternativas genericas no esta disponible en la informacion proporcionada; el unico contraste documentado es frente a `sv-embed-saga-v2`, donde este modelo mejora danes y noruego a costa de una ligera perdida en sueco.

## Limitaciones y advertencias

- Modelo especializado en lenguas nordicas e ingles; el rendimiento en otras lenguas no esta documentado y probablemente sea limitado.
- No se han publicado analisis de sesgos; al entrenarse con datos sinteticos y publicos, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion no aplica directamente a la generacion, pero los embeddings pueden producir similitudes erroneas en dominios muy especializados o con vocabulario tecnico no representado.
- El contexto maximo de 8.192 tokens implica truncado o perdida de informacion en documentos mas largos si no se segmentan.
- La licencia Apache 2.0 permite uso comercial, pero el autor excluye ciertos datos de entrenamiento (libros con copyright, sentencias judiciales suecas, decisiones de JO) y conviene verificar que el uso previsto no dependa de esas fuentes.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion independiente de la comunidad.
- No se documentan cuantizaciones oficiales ni soporte en runtimes alternativos, lo que limita opciones de despliegue fuera de sentence-transformers y TEI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/nordic-embed-saga-v1
- Modelo base: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Dataset de tripletas nordicas: https://huggingface.co/datasets/DDSC/nordic-embedding-training-data
- Dataset noruego de salud publica: https://huggingface.co/datasets/NorskHelsenett/eti-embedding-training-data-2048-v3
- Dataset de tripletas noruegas: https://huggingface.co/datasets/thivy/eti-embedding-training-data-2048-triplets-v4
- Dataset QA en danes: https://huggingface.co/datasets/oliverkinch/multi-wiki-qa-high-quality-subset
