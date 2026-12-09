# dotproductx/breadbowl-embed-v1.2-preview

## Resumen

BreadBowl-Embed v1.2-preview es un modelo de recuperación de información (text-retrieval) desarrollado por dotproductx que propone una arquitectura de embeddings multi-vector con capacidad de reranking integrada. Se construye sobre el modelo base Qwen/Qwen3.5-0.8B-Base, con 856 millones de parámetros, y representa cada pasaje como 16 slots, cada uno compuesto por un vector de enrutamiento (routing) y un vector de valor (value). La idea central es que un único embedding pueda servir tanto para localizar documentos candidatos como para leer información relevante de ellos en función de la consulta, sin necesidad de una segunda pasada del backbone ni de un cross-encoder separado.

El modelo se publica como una research preview correspondiente al checkpoint step-4000 con entrenamiento KL+replay, y su relevancia radica en que explora si una representación reutilizable puede asumir parte del trabajo que normalmente se delega a una etapa de reranking independiente. En la evaluación BEIR de 15 tareas del paper, añadir la lectura de valores mejora el macro nDCG@10 de 48,47 a 51,54 sobre los mismos 100 candidatos, lo que constituye evidencia interna del componente de valor, no una afirmación de estado del arte.

La licencia es Apache 2.0 y el toolkit de inferencia en Python se distribuye desde GitHub, no desde PyPI. El modelo está pensado para experimentación en recuperación y reranking de pequeños corpus, con una implementación de índice deliberadamente simple basada en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-0.8B-Base) con representación multi-vector de 16 slots routing-value |
| Parametros totales | 856.038.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precisión mixta nativa; el toolkit usa dtype="native") |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base y añade una cabeza de representación que produce, para cada pasaje, 16 slots. Cada slot empareja un vector de enrutamiento L2-normalizado, usado para seleccionar candidatos por similitud con la consulta, con un vector de valor sin normalizar, que la consulta puede leer mediante atención sobre los slots del candidato. La puntuación final combina la similitud de routing con la lectura de valores, permitiendo un reranking sobre representaciones ya cacheadas sin volver a pasar el texto del documento por el backbone.

El checkpoint publicado corresponde al step-4000 de un entrenamiento con objetivo KL más replay, descrito por el autor como research preview. El paper adjunto reporta la evaluación en 15 tareas de BEIR, donde la lectura de valores eleva el macro nDCG@10 de 48,47 a 51,54 sobre el mismo conjunto de 100 candidatos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de embeddings de pasajes y consultas para recuperación de información.
- Representación multi-vector: 16 slots por pasaje, cada uno con vector de routing (L2-normalizado) y vector de valor.
- Recuperación por similitud de routing entre consulta y documentos.
- Reranking integrado leyendo los value slots cacheados, sin cross-encoder separado ni segunda pasada del backbone sobre el documento.
- Codificación única de documentos con reutilización para múltiples consultas posteriores.
- Puntuaciones desglosadas (routing, value, combined) accesibles como tensores de PyTorch.
- Índice simple en memoria con búsqueda por lotes, persistencia de slots e IDs y metadatos opcionales.
- Soporte de ejecución en CPU (por defecto), Apple Silicon vía MPS y CUDA (no validado en esta preview).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Búsqueda semántica en corpus pequeños: se codifican los pasajes una vez con `encode_documents`, se construye un `Index` y se lanzan consultas que solo requieren una pasada del backbone sobre la query, aprovechando el reranking por value slots para mejorar el orden de resultados.
- Reranking de resultados de un retriever existente: se pueden usar los slots cacheados para reordenar los candidatos devueltos por otro sistema sin reencodificar los documentos, combinando routing y value scores.
- Experimentación académica en recuperación multi-vector: la exposición directa de los tensores `routing` y `value` permite integrar el modelo en pipelines de investigación propios y analizar por separado cada componente de la puntuación.
- Prototipado de asistentes de documentación interna: con corpus de tamaño moderado, el índice en memoria y la persistencia con `index.save` facilitan desplegar una búsqueda sobre manuales o FAQs sin depender de una base de datos vectorial.
- Evaluación de la hipótesis encode-once: útil para equipos que quieran medir si el reranking sobre representaciones cacheadas reduce coste frente a pipelines con cross-encoder, usando las métricas del paper como referencia interna.
- Sistemas de recuperación con restricciones de infraestructura: al funcionar en CPU por defecto y requerir solo PyTorch y Python, encaja en entornos sin GPU o en estaciones Apple Silicon con `device="mps"`.
- Filtrado y ordenación de candidatos en pipelines de datos: la API `score` devuelve matrices de puntuaciones routing, value y combinadas que pueden alimentar etapas posteriores de selección.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del paper, medidos en 15 tareas de BEIR con macro nDCG@10 sobre los mismos 100 candidatos:

| Configuracion | Macro nDCG@10 (BEIR, 15 tareas) |
|---|---|
| Solo routing | 48,47 |
| Routing + lectura de valores | 51,54 |

No se han publicado resultados comparativos con otros modelos de recuperación en la información disponible, ni cifras de latencia o throughput. El autor indica explícitamente que no se trata de una afirmación de estado del arte ni de una mejora de velocidad medida frente a otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 856 millones de parámetros, los pesos en safetensors ocupan aproximadamente 1,7 GB en el repo, por lo que la inferencia en precisión nativa requiere del orden de 2 GB o más, según el overhead de runtime.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo es compatible con GPU de consumo como RTX 4090, RTX 3090 o superiores, aunque CUDA no está validado en esta preview.
- Cabe en GPU de consumo: sí, por el tamaño del modelo; el autor solo confirma pruebas funcionales en CPU y en Apple Silicon con MPS (precisión nativa y float32, con fallback a CPU desactivado).
- Opciones de despliegue: toolkit propio `breadbowl_embed` instalado desde GitHub (requiere Python 3.12+); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste de recuperación por routing crece linealmente con el número de documentos, ya que cada consulta escanea todo el corpus.
- Almacenamiento del índice: 32 KiB por pasaje para los dos tensores float32 de slots, antes de metadatos y overhead de runtime.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables, por lo que la comparación se limita a características estructurales conocidas:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BreadBowl-Embed v1.2-preview | 856 M | no disponible | Embedding multi-vector con reranking integrado | Apache 2.0 | Hugging Face + GitHub |
| BreadBowl-Embed v1.3 | no disponible | no disponible | Versión posterior del mismo modelo ("one model, as good as two") | no disponible | Hugging Face |
| Cross-encoders de reranking convencionales | variable | variable | Reranking con segunda pasada sobre el par consulta-documento | variable | variable |

No se han publicado comparaciones numéricas con alternativas en la información disponible.

## Limitaciones y advertencias

- Es una research preview (step-4000 KL+replay); el propio autor publica una versión posterior, v1.3, y esta página describe la anterior.
- El autor no reclama estado del arte: la mejora de 48,47 a 51,54 en nDCG@10 es evidencia interna del componente de valor, no una comparación con otros sistemas.
- El índice incluido escanea todo el corpus por consulta, con coste lineal en el número de documentos; no es un índice aproximado ni el pipeline de shortlist por slot del paper.
- El índice mantiene todos los slots en memoria y no almacena el texto original: hay que gestionar el mapeo ID-texto por separado.
- CUDA no está validado en esta preview; solo CPU y MPS han pasado pruebas funcionales pequeñas, que no son benchmarks de rendimiento.
- El paquete no está en PyPI y se instala desde GitHub, con dependencias fijadas a versiones validadas.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al ser un modelo de recuperación, el riesgo principal es un ranking incorrecto o una lectura de valores poco fiable, no la generación de texto.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de una preview conviene validar el comportamiento en el dominio propio antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dotproductx/breadbowl-embed-v1.2-preview
- Versión posterior v1.3: https://huggingface.co/dotproductx/breadbowl-embed-v1.3
- Blog de lanzamiento de v1.3: https://breadbowl.ai/blog/breadbowl-embed-v1-3/
- Paper (PDF en el repo): https://huggingface.co/dotproductx/breadbowl-embed-v1.2-preview/blob/main/BreadBowl-Embed-paper.pdf
- Código fuente: https://github.com/BreadBowlAI/breadbowl-embed
- Notebook de ejemplo: https://github.com/BreadBowlAI/breadbowl-embed/blob/main/notebooks/try_breadbowl.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
