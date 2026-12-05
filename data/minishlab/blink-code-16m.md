# minishlab/blink-code-16M

## Resumen

blink-code-16M es un modelo de embeddings estáticos para recuperación de código (code retrieval) desarrollado por Minish (minishlab). A diferencia de los transformers convencionales, no tiene parámetros activos más allá de una única tabla de embeddings de tokens de 62.500 × 256, lo que suma 16,0 millones de parámetros (64 MB en float32). El modelo se usa para generar representaciones vectoriales de consultas en lenguaje natural y fragmentos de código, de modo que puedan compararse por similitud semántica en sistemas de búsqueda y RAG sobre repositorios de software.

La propuesta de valor es la velocidad: al ser un modelo estático (sin atención ni capas de cómputo por token), es varios órdenes de magnitud más rápido que un transformer de tamaño comparable en la fase de codificación, con un coste de calidad acotado. Sustituye a potion-code-16M-v2 del mismo autor, manteniendo el tamaño y mejorando todas las métricas medidas: la media de CoIR pasa de 40,67 a 46,82 (nDCG@10).

Es relevante ahora porque cubre un hueco práctico: indexar y buscar en bases de código grandes con latencia mínima y huella de memoria reducida, sin necesidad de GPU. La licencia MIT y el formato de pesos safetensors facilitan su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Model2Vec: embedding estático con pooling de media (sin capas transformer) |
| Parametros totales | 16.000.000 |
| Parametros activos | No aplica (modelo estático, sin parámetros activos) |
| Longitud de contexto | No disponible (no se especifica límite explícito de tokens) |
| Tipos de cuantizacion | No disponible (pesos en float32; 64 MB) |
| Idiomas soportados | Código (multilenguaje: Python, Java, JavaScript, Go, PHP, Ruby, TypeScript, C, C++, Rust, Swift, Scala, Shell) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 256 |
| Tamano del vocabulario | 62.500 tokens |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

blink-code-16M sigue la arquitectura Model2Vec: una tabla de embeddings de tokens de 62.500 × 256 y un pooling de media sobre los embeddings de los tokens de entrada. No hay capas de atención ni feed-forward; cada token se proyecta directamente a su vector y la representación final es la media de los vectores de la secuencia. Esto elimina el coste cuadrático de la atención y reduce la inferencia a una búsqueda en tabla más una media, lo que explica su velocidad.

El entrenamiento se apoya en varios conjuntos de datos orientados a recuperación de código: minishlab/cornstack-queries-docs, tokenlearn-cornstack-docs-coderankembed-v2, tokenlearn-cornstack-queries-coderankembed-v2, coir-train-hard-negatives, cornstack-hard-negatives y los datasets nomic-ai/cornstack-{python,java,javascript,go,php,ruby}-v1. El uso de negativos duros (hard negatives) en el entrenamiento es una innovación clave para afinar la separación semántica entre consultas y fragmentos de código. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO (no aplicables a un modelo de embeddings).

## Capacidades

- Generación de embeddings de texto y código para similitud semántica (pipeline feature-extraction).
- Recuperación text-to-code: dada una descripción en lenguaje natural, encontrar el fragmento de código relevante.
- Recuperación code-to-code: encontrar código similar a un fragmento dado.
- Recuperación code-to-text y code Q&A: relacionar código con documentación o respuestas.
- Recuperación de cambios de código (diffs) a partir del mensaje de commit (evaluado en CodeEditSearch).
- Soporte multilenguaje de programación: Python, Java, JavaScript, Go, PHP, Ruby, TypeScript, C, C++, Rust, Swift, Scala y Shell.
- Integración con Sentence Transformers, model2vec (Python) y model2vec-rs (Rust).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.

## Casos de uso

- Búsqueda semántica en repositorios de código: indexar funciones y ficheros como vectores de 256 dimensiones y recuperar los más relevantes para una consulta en lenguaje natural, con latencia mínima gracias a la ausencia de cómputo transformer.
- RAG sobre bases de código: alimentar un asistente de programación con los fragmentos de código correctos antes de la generación, usando blink-code-16M como recuperador barato en CPU.
- Detección de código duplicado o similar: comparar embeddings code-to-code para identificar funciones equivalentes entre módulos o repositorios.
- Búsqueda de commits y diffs: localizar el cambio de código asociado a un mensaje de commit, útil en herramientas de auditoría y revisión histórica.
- Enrutamiento de issues a ficheros: dado un issue de GitHub, recuperar los ficheros fuente candidatos a modificarse (evaluado en SWE-bench, con margen de mejora).
- Autocompletado de documentación: relacionar docstrings o documentación con el código que describen para mantenerla sincronizada.
- Filtrado previo en pipelines de CI/CD: descartar rápidamente parches o ficheros irrelevantes antes de pasarlos a un modelo mayor, reduciendo coste computacional.

## Benchmarks y rendimiento

Resultados en CoIR (nDCG@10, mteb 2.27.1):

| Modelo | Media | Apps | CodeSearchNet | CodeFeedbackMT | CodeFeedbackST | CodeSearchNetCC | CodeTransContest | CodeTransDL | CosQA | StackOverflow | Text2SQL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| blink-code-16M | 46,82 | 6,08 | 53,59 | 51,72 | 65,87 | 51,42 | 57,31 | 38,34 | 24,34 | 64,03 | 55,45 |
| BM25 | 42,31 | 4,76 | 40,86 | 59,19 | 68,15 | 53,97 | 47,78 | 34,42 | 18,75 | 70,26 | 24,94 |
| potion-code-16M-v2 | 40,67 | 5,05 | 46,34 | 46,50 | 54,40 | 43,70 | 48,55 | 33,48 | 24,39 | 60,13 | 44,12 |
| potion-code-16M | 38,78 | 4,11 | 43,10 | 45,09 | 52,24 | 43,09 | 45,40 | 32,81 | 22,19 | 58,10 | 41,66 |

Resultados en RTEB(Code) (nDCG@10):

| Modelo | Media | DS1000 | HumanEval | MBPP | WikiSQL | FreshStack | SWE-bench |
|---|---:|---:|---:|---:|---:|---:|---:|
| blink-code-16M | 34,67 | 29,17 | 64,84 | 56,75 | 30,94 | 22,92 | 3,39 |
| BM25 | 29,90 | 41,45 | 38,47 | 11,64 | 52,16 | 27,89 | 7,76 |
| potion-code-16M-v2 | 29,21 | 20,83 | 55,31 | 51,53 | 22,96 | 21,14 | 3,50 |
| potion-code-16M | 27,34 | 20,14 | 49,95 | 47,03 | 22,54 | 21,55 | 2,83 |

En CodeEditSearch (recuperación de diffs por mensaje de commit, 1.000 commits por lenguaje) los resultados están truncados en la información disponible; no se dispone de la tabla completa.

## Requisitos de hardware

- VRAM estimada: 64 MB en float32 para el modelo completo; en la práctica cabe en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En GPU, cualquier tarjeta con más de 1 GB de memoria (RTX 3060, RTX 4090, A100, H100) lo ejecuta sin problema.
- Cabe en cualquier GPU de consumo y en entornos sin GPU (edge, contenedores ligeros, funciones serverless).
- Opciones de despliegue: model2vec (Python), model2vec-rs (Rust), Sentence Transformers. No requiere vLLM, TGI ni llama.cpp al no ser un modelo generativo.
- Latencia y throughput: no se publican cifras concretas en la información disponible; el autor afirma que es varios órdenes de magnitud más rápido que transformers comparables.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | CoIR (media) | RTEB(Code) (media) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| blink-code-16M | 16M | Estático (Model2Vec) | 46,82 | 34,67 | MIT | Hugging Face |
| potion-code-16M-v2 | 16M | Estático (Model2Vec) | 40,67 | 29,21 | MIT | Hugging Face |
| potion-code-16M | 16M | Estático (Model2Vec) | 38,78 | 27,34 | MIT | Hugging Face |
| BM25 | No aplica | Léxico (baseline) | 42,31 | 29,90 | No aplica | Librería estándar |

blink-code-16M supera a sus predecesores potion-code en ambas medias y a BM25 en CoIR, aunque BM25 sigue siendo superior en tareas concretas (StackOverflow, WikiSQL, SWE-bench). No se dispone de comparación con embeddings transformer de código (por ejemplo, de la familia jina-code o CodeSage) en la información proporcionada.

## Limitaciones y advertencias

- Modelo estático sin atención: no captura dependencias de largo alcance ni sintaxis compleja con la misma fidelidad que un transformer; el coste de calidad es real aunque acotado.
- Inferior a BM25 en varias tareas: CodeFeedbackMT, CodeFeedbackST, CodeSearchNetCC, StackOverflow, DS1000, WikiSQL, FreshStack y SWE-bench. En SWE-bench el rendimiento es muy bajo (3,39), por lo que no es adecuado para enrutamiento de issues sin un recuperador complementario.
- Riesgo de falsos positivos en similitud: al basarse en medias de embeddings de tokens, puede confundir fragmentos con vocabulario compartido pero semántica distinta.
- Idiomas: optimizado para código; no está pensado para texto general ni para tareas multilingües naturales.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene revisar las licencias de los datasets de entrenamiento (nomic-ai/cornstack, entre otros) si se redistribuye el modelo.
- Sin soporte de generación, tool calling ni agentes: no debe confundirse con un LLM.
- No se especifica límite de contexto explícito; para fragmentos muy largos el pooling de media puede diluir la señal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minishlab/blink-code-16M
- Minish: https://minish.ai
- Repositorio model2vec (Python): https://github.com/MinishLab/model2vec
- Repositorio model2vec-rs (Rust): https://github.com/MinishLab/model2vec-rs
- Sentence Transformers: https://www.sbert.net
- Benchmark CoIR: https://github.com/CoIR-team/coir
- Blog RTEB: https://huggingface.co/blog/rteb
- Dataset CodeEditSearch: https://huggingface.co/datasets/cassanof/CodeEditSearch
- Modelo predecesor potion-code-16M-v2: https://huggingface.co/minishlab/potion-code-16M-v2
