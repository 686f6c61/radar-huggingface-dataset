# flintglass/PrismEmbed-4B-v2-GGUF

## Resumen

PrismEmbed-4B-v2 es un modelo de embeddings de 4.021.774.336 parámetros desarrollado por flintglass, diseñado específicamente para tareas de recuperación de información (retrieval) y generación aumentada por recuperación (RAG). Se distribuye en formato GGUF bajo licencia Apache 2.0, lo que permite su uso comercial sin restricciones. La versión publicada en este repositorio es la cuantización GGUF del modelo base `flintglass/PrismEmbed-4B-v2`, orientada a su ejecución con llama.cpp y Ollama.

El modelo destaca por su ventana de contexto de 32K tokens y por emplear embeddings Matryoshka, una técnica que permite truncar las representaciones vectoriales a dimensiones menores sin reentrenar, facilitando el equilibrio entre calidad y coste de almacenamiento en bases de datos vectoriales. El autor declara que el entrenamiento se realizó sin datos de MS MARCO ("Zero MS MARCO"), lo que elimina una fuente habitual de contaminación en benchmarks de recuperación y refuerza la validez de sus resultados en evaluación out-of-distribution.

Su relevancia actual radica en que ofrece un equilibrio poco común: un modelo de 4B parámetros con contexto largo, cuantizaciones ligeras (desde ~2,4 GB en Q4_K_M) y métricas de recuperación declaradas competitivas (99,87% Top-1 en PrismRetrieve-Hard, 54,76% en BEIR-5). No obstante, debe tenerse en cuenta que las métricas proceden de la propia model card del autor y no de una evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para embeddings (detalles de capas y atencion no disponibles) |
| Parametros totales | 4.021.774.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (declarado en la model card; el ejemplo de despliegue usa 8192) |
| Tipos de cuantizacion | Q8_0 (~4,0 GB), Q4_K_M (~2,4 GB), F16 (~7,5 GB) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo de embeddings de 4B parámetros con contexto de 32K tokens y representaciones Matryoshka. Los embeddings Matryoshka permiten que un mismo vector pueda truncarse a dimensiones progresivamente menores (por ejemplo, 1024, 512 o 256) manteniendo una calidad de recuperación razonable, lo que simplifica el escalado de índices vectoriales. El pooling recomendado por el autor es "last" (último token), tal y como se especifica en el comando de verificación con `llama-embedding --pooling last`.

En cuanto a los datos de entrenamiento, la model card solo indica que el modelo se entrenó sin utilizar MS MARCO ("Zero MS MARCO"), lo que el autor presenta como una garantía de seguridad comercial y de ausencia de contaminación en benchmarks. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones técnicas adicionales más allá del uso de Matryoshka y del contexto extendido.

## Capacidades

- Generación de embeddings de texto para recuperación densa (dense retrieval) y búsqueda semántica.
- Soporte de contexto largo de hasta 32K tokens, adecuado para documentos extensos.
- Embeddings Matryoshka: permite truncar dimensiones de los vectores para optimizar almacenamiento y latencia.
- Multilingüe (etiquetas en y multilingual), aunque el grado de cobertura por idioma no está especificado.
- Compatible con llama.cpp y Ollama mediante el formato GGUF, incluyendo servidor de embeddings (`llama-server --embeddings`).
- No se declaran capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo exclusivamente de extracción de características (feature-extraction).

## Casos de uso

- RAG sobre documentación técnica extensa: con 32K tokens de contexto, el modelo puede indexar fragmentos largos de manuales o código sin trocear en exceso, reduciendo la pérdida de contexto en la recuperación.
- Búsqueda semántica en bases vectoriales con restricciones de memoria: la cuantización Q4_K_M (~2,4 GB) permite desplegar el índice y el modelo en entornos con poca VRAM, como portátiles o dispositivos edge.
- Atención al cliente con base de conocimiento: el modelo genera embeddings de preguntas frecuentes y artículos de ayuda para recuperar la respuesta más relevante en conversaciones multi-turno.
- Deduplicación y clustering de documentos: los embeddings permiten agrupar textos similares en pipelines de limpieza de datos o análisis de corpus.
- Filtrado y ranking en motores de búsqueda internos: combinado con un re-ranker, el modelo actúa como primera etapa de recuperación sobre catálogos grandes.
- Sistemas multilingües de recuperación: al declarar soporte multilingüe, puede emplearse para búsqueda cross-lingual, aunque conviene validar la calidad por idioma antes de producción.
- Prototipado rápido con Ollama: al estar en GGUF, se puede integrar en flujos locales de desarrollo sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden de la model card del autor y no han sido verificados de forma independiente:

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| PrismRetrieve-Hard Top-1 (OOD) | 99,87% (799/800) | +7,25 pts sobre v1; +18,24 pts sobre Base |
| BEIR-5 | 54,76% | Supera a v1 según el autor |
| All-7 NDCG@10 | 65,09% | Métrica agregada declarada por el autor |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores, ni comparaciones directas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,5-3 GB con Q4_K_M, ~4,5 GB con Q8_0 y ~8 GB con F16 (incluyendo overhead de contexto y runtime).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para Q8_0/F16; A100 o H100 no son necesarias para este tamaño, aunque pueden usarse para alto throughput.
- Cabe en GPU de consumo: sí, prácticamente cualquier GPU con 6 GB o más puede ejecutar Q4_K_M; Q8_0 requiere ~6-8 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-embedding`), Ollama, y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor no publica cifras de rendimiento por lote ni de latencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con alternativas de terceros, y no se han publicado datos independientes que permitan establecer una comparativa fiable. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Las métricas de rendimiento proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente; deben tomarse con cautela.
- No se detalla la composición del dataset de entrenamiento ni el número de tokens, lo que dificulta evaluar sesgos y cobertura lingüística.
- El soporte multilingüe está declarado, pero no se especifica qué idiomas cubre ni con qué calidad; conviene validar en el idioma objetivo antes de producción.
- Riesgo de alucinación: al ser un modelo de embeddings, no genera texto, pero puede recuperar documentos irrelevantes si el dominio difiere del entrenamiento; la calidad del RAG depende también del re-ranker y del generador.
- El ejemplo de despliegue usa `--ctx-size 8192`, muy por debajo de los 32K declarados; verificar que el runtime y la memoria permiten aprovechar el contexto completo.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datos de entrenamiento (no especificados).
- El repositorio no tiene descargas ni likes en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismEmbed-4B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismEmbed-4B-v2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
