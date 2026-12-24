# kkalyfo/geopres-qwen3-embedding-0.6b-64

## Resumen

GeoPres projection: Qwen3-Embedding-0.6B -> 64 dimensiones es un mapa lineal de dimensión 64 x 1024 entrenado con la librería GeoPres para reducir la dimensionalidad de los embeddings generados por el modelo Qwen/Qwen3-Embedding-0.6B. Lo publica el usuario kkalyfo (Konstantinos Kalyfommatos) bajo el identificador kkalyfo/geopres-qwen3-embedding-0.6b-64 y está asociado al artículo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027).

El modelo no genera texto ni es un modelo de lenguaje: es una matriz de proyección que transforma embeddings de 1024 dimensiones en vectores de 64 dimensiones preservando las distancias euclídeas por pares. Su relevancia radica en que permite reducir el coste de almacenamiento y búsqueda en bases de datos vectoriales sin reentrenar el backbone, que permanece congelado.

La inferencia consiste en una única multiplicación de matrices, lo que reduce drásticamente la latencia y el consumo de memoria respecto al modelo original. El repositorio tiene un tamaño de 0,0 GB porque no incluye los pesos del backbone, que debe descargarse por separado desde Qwen/Qwen3-Embedding-0.6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapa lineal (proyección) de 64 x 1024 sobre embeddings de Qwen/Qwen3-Embedding-0.6B |
| Parametros totales | No disponible (el repositorio no incluye pesos del backbone; los parámetros del mapa lineal no se detallan numéricamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone Qwen/Qwen3-Embedding-0.6B, no especificada en la información) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los hereda del backbone Qwen/Qwen3-Embedding-0.6B, no especificados aquí) |
| Licencia | No disponible |
| Formato de pesos | No disponible (librería `geopres`, sin formato indicado) |

## Arquitectura y entrenamiento

El modelo es una matriz de proyección lineal `W` de dimensiones 64 x 1024 entrenada con GeoPres para preservar las distancias euclídeas por pares entre los embeddings de Qwen/Qwen3-Embedding-0.6B. El backbone está congelado y no se incluye en el repositorio; la inferencia se reduce a una operación de multiplicación de matrices.

El entrenamiento se realizó sobre embeddings producidos por Qwen/Qwen3-Embedding-0.6B con el mismo pooling, normalización y prefijos que los datos de entrenamiento. No se detallan el número de tokens, la composición del dataset ni técnicas de ajuste como RLHF o DPO. El artículo de referencia es "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027).

## Capacidades

- Proyección de embeddings de 1024 dimensiones a 64 dimensiones preservando distancias euclídeas por pares.
- Reducción de dimensionalidad post-hoc sin reentrenar el backbone.
- Dos modos de uso: codificación completa (texto a embedding reducido) mediante `GeoPres` y proyección de embeddings ya existentes mediante `Projection`.
- Uso directo como matriz de proyección sin descargar el backbone cuando los embeddings proceden de otra fuente (TEI, base de datos vectorial, jobs por lotes).
- No es un modelo generativo: no produce texto, no realiza razonamiento ni tool calling.
- No se documentan capacidades multilingües propias; dependen del backbone.

## Casos de uso

- Búsqueda vectorial a gran escala: la reducción de 1024 a 64 dimensiones reduce el almacenamiento y el coste de comparación en bases de datos vectoriales, manteniendo las distancias euclídeas entre embeddings.
- Sistemas de recuperación de información (RAG): permite almacenar índices densos de menor tamaño sin perder la geometría de los embeddings originales, acelerando la búsqueda por similitud.
- Proyección de embeddings en pipelines existentes: si los embeddings ya se han calculado con Qwen/Qwen3-Embedding-0.6B (por ejemplo, en un job por lotes o en una base vectorial), `Projection` reduce los vectores sin volver a codificar texto ni descargar el backbone.
- Clasificación y clustering sobre embeddings: los vectores de 64 dimensiones reducen la memoria y el coste computacional en tareas de agrupación o clasificación downstream.
- Despliegue en entornos con recursos limitados: al ser una única multiplicación de matrices, la proyección puede ejecutarse en CPU o en GPUs de gama baja sin necesidad de cargar un modelo de 0,6B de parámetros.
- Deduplicación y detección de similitud: la preservación de distancias permite comparar documentos o registros mediante la distancia euclídea entre vectores proyectados con menor coste.
- Filtrado previo en recuperación en dos etapas: usar los vectores de 64 dimensiones para una primera fase rápida y los de 1024 para el refinamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas de calidad de recuperación ni de preservación de distancias.

## Requisitos de hardware

- La proyección en sí es una multiplicación de matrices de 64 x 1024: requiere memoria mínima y cabe en CPU.
- Si se usa el modo `GeoPres` (codificación completa), hay que cargar el backbone Qwen/Qwen3-Embedding-0.6B (0,6B de parámetros), con el requisito de VRAM correspondiente a ese modelo.
- El modo `Projection` no descarga el backbone y solo necesita los embeddings de entrada de 1024 dimensiones.
- No se especifican GPU recomendadas, latencia ni throughput en la información disponible.
- Opciones de despliegue: la librería `geopres` (instalable con `pip install geopres`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- No se especifican tipos de cuantización soportados.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La entrada debe ser obligatoriamente embeddings de Qwen/Qwen3-Embedding-0.6B calculados con el mismo pooling, normalización y prefijos que los datos de entrenamiento; usar otra configuración invalida la proyección.
- No es un modelo generativo: no sirve para tareas de texto, razonamiento, código o tool calling.
- La licencia no está especificada en la información disponible, por lo que no se puede confirmar el uso comercial sin consultar el repositorio original.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma propias; dependen del backbone.
- Al reducir de 1024 a 64 dimensiones se pierde información; no se han publicado métricas que cuantifiquen esa pérdida.
- El repositorio no incluye los pesos del backbone, que deben obtenerse por separado.
- El número de descargas (37) y de likes (0) indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-qwen3-embedding-0.6b-64
- Backbone: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Paper: https://arxiv.org/abs/2612.29450
- Código: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
