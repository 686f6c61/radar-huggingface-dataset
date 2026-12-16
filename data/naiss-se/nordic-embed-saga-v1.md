# naiss-se/nordic-embed-saga-v1

## Resumen

`naiss-se/nordic-embed-saga-v1` es un modelo de embeddings de texto para lenguas nordicas (sueco, danes, noruego y sus variantes `nb`/`nn`) desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden). Se construye mediante fine-tuning de `naiss-se/sv-embed-saga-v2`, un bi-encoder basado en ModernBERT-large, y anade cobertura de danes y noruego manteniendo el rendimiento en sueco.

El modelo cuenta con 394,78 millones de parametros, una longitud de contexto de hasta 8.192 tokens y embeddings de 1.024 dimensiones con soporte Matryoshka (truncables). Su relevancia actual radica en que cubre un hueco en recuperacion de informacion multilingue nordica con datos de entrenamiento abiertamente licenciados y sin contaminacion con conjuntos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (bi-encoder, sentence-transformers) |
| Parametros totales | 394.781.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sv, da, nb, nn, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea un backbone ModernBERT-large configurado como bi-encoder para generar embeddings de frase y documento. La dimension de salida es de 1.024 y soporta Matryoshka, lo que permite truncar los vectores a dimensiones menores sin reentrenar. El contexto maximo es de 8.192 tokens, lo que permite indexar pasajes largos sin fragmentacion excesiva.

El fine-tuning parte de `naiss-se/sv-embed-saga-v2` y utiliza triplets y pares de datos nordicos abiertos: `DDSC/nordic-embedding-training-data` (pares sinteticos daneses, noruegos y suecos), `NorskHelsenett/eti-embedding-training-data-2048-v3` (pares noruegos, CC-BY-4.0), `thivy/eti-embedding-training-data-2048-triplets-v4` (triplets con negativos duros, Apache-2.0) y `oliverkinch/multi-wiki-qa-high-quality-subset` (QA en danes, CC-BY-4.0). Se excluyen explicitamente libros con derechos de autor, sentencias judiciales suecas, decisiones JO y todos los conjuntos de test de MTEB y EuroEval para evitar contaminacion. El entrenamiento se realizo en el superordenador Berzelius de la Universidad de Linkoping (financiado por KAW y operado por NAISS).

## Capacidades

- Generacion de embeddings de frase y documento (pipeline `feature-extraction`).
- Recuperacion semantica y busqueda densa en sueco, danes, noruego (bokmal y nynorsk) e ingles.
- Embeddings Matryoshka de 1.024 dimensiones truncables para optimizar almacenamiento y latencia.
- Contexto de hasta 8.192 tokens, adecuado para pasajes largos y documentos extensos.
- Similitud semantica y agrupamiento (clustering) multilingue nordico.
- Compatible con `text-embeddings-inference` y `sentence-transformers`.
- No soporta generacion de texto, tool calling ni agentes (es un modelo de embeddings, no generativo).

## Casos de uso

- Busqueda semantica en sitios publicos nordicos: indexacion de documentacion administrativa en sueco, danes y noruego con un unico modelo, usando embeddings normalizados y similitud coseno.
- RAG sobre bases de conocimiento multilingues nordicas: el contexto de 8.192 tokens permite indexar articulos o secciones completas sin troceado agresivo, mejorando la recuperacion en pipelines de recuperacion aumentada.
- Atencion al cliente automatizada en idiomas nordicos: recuperacion de respuestas frecuentes o articulos de ayuda a partir de consultas en sv/da/nb/nn, con un encoder compartido que evita mantener un modelo por idioma.
- Deduplicacion y agrupamiento de catalogos documentales: generacion de embeddings para detectar documentos duplicados o casi duplicados entre corpus suecos, daneses y noruegos.
- Clasificacion de tickets y correos: uso de los embeddings como caracteristicas para clasificadores ligeros de soporte en idiomas nordicos, aprovechando las dimensiones Matryoshka para reducir costes de almacenamiento.
- Sistemas de recomendacion de contenido editorial: similitud entre articulos o noticias en distintos idiomas nordicos para sugerencias cross-idioma.
- Evaluacion de calidad de traduccion: comparacion semantica entre original y traduccion mediante similitud de embeddings.

## Benchmarks y rendimiento

Resultados publicados en la model card para `MTEB(Scandinavian, v1)`:

| Modelo | Parametros | Sueco (Mean) | Danes (Mean) | Noruego (Mean) |
|---|---:|---:|---:|---:|
| `naiss-se/nordic-embed-saga-v1` | 395M | 68,14 | 63,54 (+0,46) | 61,37 (+0,12) |
| `naiss-se/sv-embed-saga-v2` | 395M | 68,24 | 63,08 | 61,25 |

El modelo mejora danes y noruego respecto a su base a costa de una perdida marginal en sueco (-0,10).

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 1,6 GB solo para pesos; en FP16/BF16 alrededor de 0,8 GB; en cuantizacion de 8 bits alrededor de 0,4 GB.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100). En CPU es viable para cargas moderadas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (etiqueta `endpoints_compatible`), y exportacion a ONNX si se requiere.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---:|---:|---|---|---|
| `naiss-se/nordic-embed-saga-v1` | 395M | 8.192 | sv, da, nb, nn, en | apache-2.0 | ModernBERT-large, Matryoshka 1024 |
| `naiss-se/sv-embed-saga-v2` | 395M | 8.192 | sv, en | apache-2.0 | Base del modelo; solo sueco, mayor puntuacion en sv |
| Otros modelos de embeddings nordicos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de embeddings: no genera texto ni responde preguntas directamente.
- El rendimiento en sueco es ligeramente inferior (-0,10) al de su base `sv-embed-saga-v2`; si solo se necesita sueco, la base puede ser preferible.
- Cobertura limitada a cinco idiomas (sv, da, nb, nn, en); no se ha evaluado en otras lenguas.
- Los datos de entrenamiento excluyen fuentes con derechos de autor, lo que puede reducir cobertura en dominios legales o editoriales especificos.
- Riesgo de alucinacion no aplica como tal, pero la recuperacion depende de la calidad del indice y del troceado; embeddings no verifican hechos.
- No se han publicado detalles sobre cuantizacion ni sobre sesgos; conviene evaluar en el dominio concreto antes de produccion.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/nordic-embed-saga-v1
- Modelo base: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Dataset DDSC: https://huggingface.co/datasets/DDSC/nordic-embedding-training-data
- Dataset NorskHelsenett: https://huggingface.co/datasets/NorskHelsenett/eti-embedding-training-data-2048-v3
- Dataset thivy: https://huggingface.co/datasets/thivy/eti-embedding-training-data-2048-triplets-v4
- Dataset oliverkinch: https://huggingface.co/datasets/oliverkinch/multi-wiki-qa-high-quality-subset
