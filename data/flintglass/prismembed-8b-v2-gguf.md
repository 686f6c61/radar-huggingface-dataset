# flintglass/PrismEmbed-8B-v2-GGUF

## Resumen

PrismEmbed-8B-v2-GGUF es la versión cuantizada en formato GGUF del modelo de embeddings `flintglass/PrismEmbed-8B-v2`, desarrollado por el usuario flintglass. Se trata de un modelo de extracción de características (feature-extraction) orientado a la generación de representaciones vectoriales densas para tareas de recuperación de información y RAG, con una ventana de contexto de 32K tokens y soporte de embeddings Matryoshka (representaciones truncables a dimensiones menores sin reentrenamiento). El modelo cuenta con 7.567.295.488 parámetros (aproximadamente 7,57 mil millones) y se distribuye bajo licencia Apache 2.0.

La relevancia de esta versión radica en su empaquetado GGUF, que permite ejecutar el modelo con llama.cpp y servidores compatibles con la API de OpenAI para embeddings, sin necesidad de infraestructura de GPU dedicada de gran escala. La model card declara resultados destacados en benchmarks propios de recuperación (`PrismRetrieve-Hard`, `LongDoc-8K`) y un enfoque de entrenamiento sin datos de MS MARCO, que el autor presenta como "100% commercial-safe".

El modelo está pensado para desarrolladores que necesitan un encoder de recuperación de alta calidad en pipelines de búsqueda semántica, RAG o clustering de documentos, con la posibilidad de desplegarlo en entornos locales o de borde gracias a las cuantizaciones Q4_K_M (~4,4 GB) y Q8_0 (~7,5 GB).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings tipo transformer encoder; detalles no especificados en la información proporcionada) |
| Parametros totales | 7.567.295.488 (~7,57 B) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32K tokens (según la model card); el ejemplo de despliegue usa `--ctx-size 8192` |
| Tipos de cuantizacion | Q8_0 (~7,5 GB), Q4_K_M (~4,4 GB), F16 (~15,0 GB) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 27,9 GB con las tres cuantizaciones) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna más allá de que se trata de un modelo de embeddings con pooling de tipo "last" (verificado con `llama-embedding --pooling last`) y con soporte de representaciones Matryoshka, lo que permite truncar los vectores de salida a dimensiones menores (la model card menciona evaluación hasta `512d`). El modelo base es `flintglass/PrismEmbed-8B-v2`, con aproximadamente 7,57 B de parámetros y una ventana de contexto declarada de 32K tokens.

En cuanto al entrenamiento, la model card indica que el modelo se ha construido sin utilizar datos de MS MARCO ("Zero MS MARCO"), lo que el autor presenta como una garantía de seguridad comercial. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones arquitectónicas adicionales más allá del soporte Matryoshka y el pooling de última capa.

## Capacidades

- Generación de embeddings densos para texto, orientados a recuperación de información y búsqueda semántica.
- Embeddings Matryoshka: permite truncar las representaciones a dimensiones menores (evaluado hasta 512 dimensiones) manteniendo calidad de recuperación.
- Ventana de contexto larga de hasta 32K tokens, adecuada para documentos extensos y escenarios de LongDoc.
- Soporte multilingüe declarado (etiquetas `en` y `multilingual`).
- Compatibilidad con llama.cpp mediante `llama-server --embeddings` y con la API de embeddings compatible con OpenAI.
- Pooling de última capa (`--pooling last`), verificado por el autor.
- No se declaran capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo exclusivamente de extracción de características.

## Casos de uso

- Búsqueda semántica en corpus documentales: el modelo genera embeddings de consultas y documentos para un índice vectorial; su contexto de 32K permite indexar fragmentos largos sin truncar en exceso.
- RAG (retrieval-augmented generation): como encoder de recuperación en pipelines que alimentan a un LLM generador, con la ventaja de poder truncar los vectores a 512 dimensiones para reducir el coste de almacenamiento y la latencia de búsqueda.
- Despliegue en portátiles y entornos de borde: la cuantización Q4_K_M (~4,4 GB) permite ejecutar el modelo en equipos con recursos limitados mediante llama.cpp u Ollama.
- Clustering y deduplicación de documentos: los embeddings permiten agrupar documentos similares o detectar duplicados en grandes colecciones multilingües.
- Recuperación sobre documentos largos: el benchmark `LongDoc-8K` declarado por el autor sugiere idoneidad para búsqueda en documentos de hasta 8K tokens o más.
- Servicio de embeddings compatible con OpenAI: se puede desplegar con `llama-server --embeddings` en el puerto 8081 y consumir desde aplicaciones que ya usan la API de OpenAI, facilitando la migración.
- Filtrado y ranking de candidatos en sistemas de recomendación basados en contenido textual.

## Benchmarks y rendimiento

La model card declara los siguientes resultados, todos ellos en benchmarks propios del autor y sin comparación pública verificable en la información proporcionada:

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| PrismRetrieve-Hard Top-1 (OOD) | 100,00% (800/800) | Hasta 512d; +4,37 pts sobre v1, +8,75 pts sobre Base |
| LongDoc-8K | 90,26% | Declarado como nuevo récord histórico según el autor |
| All-7 NDCG@10 | 66,00% | Métrica agregada sobre siete tareas |

No se han publicado resultados de benchmarks estándar ampliamente reconocidos (MMLU, MTEB, etc.) en la información disponible. Los datos anteriores proceden exclusivamente de la model card y deben interpretarse con cautela al no ser verificables de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: ~7,5 GB con Q8_0, ~4,4 GB con Q4_K_M y ~15,0 GB con F16 (tamaños de fichero declarados; el consumo real en memoria puede ser algo superior).
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 (24 GB) o A100/H100 pueden ejecutar cualquier cuantización con holgura; una GPU consumer de 8 GB puede alojar Q4_K_M.
- Cabe en GPU consumer: sí, con Q4_K_M en GPUs de 6-8 GB y con Q8_0 en GPUs de 8-12 GB, siempre que se ajuste el contexto.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (etiqueta `ollama` en el repo), y cualquier servidor compatible con la API de embeddings de OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la información proporcionada. Como referencia cualitativa, los modelos de embeddings de ~7-8B suelen compararse con alternativas como E5-Mistral-7B-instruct o GTE-Qwen2-7B-instruct, pero no se han facilitado parámetros, contextos ni resultados de benchmarks de estos modelos en la búsqueda, por lo que la comparación cuantitativa se marca como no disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| PrismEmbed-8B-v2-GGUF | ~7,57 B | 32K | Apache 2.0 | Sí (Q8_0, Q4_K_M, F16) |
| Alternativas de ~7-8B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo exclusivamente de embeddings: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- Los benchmarks declarados son propios del autor y no se han verificado de forma independiente; deben tomarse como indicativos.
- El soporte multilingüe está declarado pero no se detalla qué idiomas cubre ni con qué calidad; el ejemplo de uso y la etiqueta principal apuntan al inglés.
- El contexto de 32K es el declarado por el autor; el ejemplo de despliegue usa 8192 tokens, por lo que conviene validar el comportamiento en contextos largos con el pooling configurado.
- Riesgo de sesgos y alucinaciones inherente a los modelos de representación: los embeddings pueden reflejar sesgos presentes en los datos de entrenamiento, no especificados.
- Aunque la licencia es Apache 2.0 y el autor afirma que el entrenamiento es "commercial-safe" (sin MS MARCO), no se aporta documentación detallada del dataset que permita auditar esa afirmación.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- No se especifican requisitos de normalización de vectores, instrucciones de prefijo de consulta/documento ni otros detalles operativos relevantes para producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismEmbed-8B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismEmbed-8B-v2
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos distintos de los enlaces anteriores.
