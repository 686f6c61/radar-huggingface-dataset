# Lysandra999/Senik-Embed-300M-GGUF

## Resumen

Senik-Embed-300M-GGUF es un modelo de embeddings distribuido en formato GGUF por el autor Lysandra999, pensado para ejecutarse en CPU y ser consumido por el sistema Senik v1.0 en tareas de enrutamiento semántico, clasificación de intenciones y recuperación de memoria en pipelines RAG. El repositorio contiene un único archivo, `embeddinggemma-2.gguf`, de aproximadamente 160 MB, cuantizado en Q8_0 y con dimensión de salida de 256 reducida mediante MRL (Matryoshka Representation Learning).

Los metadatos del Hub indican 271.002.648 parámetros en los pesos completos, lo que sitúa al modelo en la categoría de ~300M. La ficha del autor no documenta arquitectura base, datos de entrenamiento ni resultados de evaluación; el nombre del archivo sugiere que deriva de la familia EmbeddingGemma, pero no se aporta confirmación explícita en la model card.

Su relevancia práctica es acotada: se trata de un artefacto de despliegue local-first, orientado a entornos sin GPU, con instrucciones concretas para servirlo mediante `llama-server` en el puerto 18094 con pooling por media y contexto de 2048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de embeddings; el nombre del archivo sugiere base EmbeddingGemma, sin confirmar) |
| Parametros totales | 271.002.648 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (según el comando de ejemplo con `-c 2048`) |
| Tipos de cuantizacion | Q8_0 (única incluida en el repo) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | GGUF |
| Dimension de embedding | 256 (MRL) |
| Tamano del archivo | ~160 MB (`embeddinggemma-2.gguf`) |
| Pooling | mean |
| Repo total | 0.2 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el número de capas, la dimensión oculta ni el mecanismo de atención. El modelo se publica exclusivamente como artefacto de inferencia en GGUF, sin pesos originales en safetensors ni código de definición.

Tampoco se documentan el corpus de entrenamiento, el número de tokens vistos, la composición del dataset ni si hubo fases de ajuste supervisado o preferencia. El único dato técnico explícito es el uso de MRL para truncar la representación a 256 dimensiones, técnica que permite reducir el coste de almacenamiento y búsqueda vectorial a cambio de cierta pérdida de calidad semántica frente a dimensiones mayores.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información.
- Enrutamiento semántico entre intenciones o herramientas dentro de un sistema de agentes.
- Clasificación de intenciones mediante similitud vectorial contra prototipos.
- Recuperación de memoria en pipelines RAG, con vectores de 256 dimensiones.
- Ejecución en CPU sin GPU, mediante `llama.cpp` con `-ngl 0`.
- Servido como endpoint HTTP compatible con la API de embeddings de `llama-server`.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Enrutamiento de consultas en un asistente local: el modelo vectoriza la pregunta del usuario y la compara contra descripciones de herramientas o intenciones precalculadas; con 256 dimensiones y Q8_0 el coste por consulta en CPU es mínimo, adecuado para un router que se ejecuta en cada turno.
- Recuperación de memoria en un agente RAG: se indexan fragmentos de conversaciones o documentos y se recuperan los k vecinos más similares antes de construir el prompt; el contexto de 2048 tokens limita el tamaño de los fragmentos indexados.
- Búsqueda semántica en documentación técnica local: indexación de manuales o notas en un equipo sin GPU, usando `llama-server --embeddings --pooling mean` como servicio en `127.0.0.1:18094`.
- Deduplicación y agrupación de tickets o mensajes: cálculo de similitud coseno entre embeddings para detectar duplicados o clusterizar incidencias por temática.
- Filtrado previo en pipelines de CI: clasificación de issues o commits por intención antes de invocar un modelo generativo más costoso, reduciendo el número de llamadas al LLM.
- Clasificación de intenciones en un chatbot de bajo recursos: comparación del embedding de la consulta contra un conjunto fijo de etiquetas, sin necesidad de un modelo generador en la ruta crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el archivo Q8_0 ocupa ~160 MB y puede residir íntegramente en RAM.
- GPU recomendadas: no aplica; el comando de referencia usa `-ngl 0`, es decir, cero capas en GPU.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada, con menos de 1 GB de RAM libre para el modelo.
- Despliegue: `llama.cpp` (`llama-server` con `--embeddings --pooling mean -c 2048`) o el instalador propio `senik init --download-models`.
- Latencia y throughput: no disponibles; al ser un modelo de ~271M parámetros en Q8_0 sobre CPU, se espera una latencia por embedding del orden de milisegundos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Formato |
|---|---|---|---|---|---|
| Senik-Embed-300M-GGUF | 271M | 2048 | 256 (MRL) | other | GGUF |
| EmbeddingGemma (familia base, no confirmada) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas concretas: la model card no identifica el modelo base ni publica métricas que permitan contrastar calidad de recuperación.

## Limitaciones y advertencias

- La licencia es "other" y no se incluye el texto completo en la model card; antes de un uso comercial es necesario localizar y revisar los términos aplicables, que podrían heredar restricciones del modelo base.
- No se documentan idiomas soportados; el rendimiento multilingüe es desconocido.
- El contexto de 2048 tokens limita la longitud máxima de los fragmentos indexados.
- La dimensión de 256 mediante MRL implica una pérdida de capacidad representativa frente a dimensiones mayores; no se publican métricas de recuperación que cuantifiquen esa pérdida.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad; el pipeline no está declarado en el Hub.
- No hay información sobre sesgos, riesgo de alucinación en la recuperación ni evaluación en dominios específicos.
- El nombre del archivo (`embeddinggemma-2.gguf`) sugiere un origen en la familia EmbeddingGemma, pero no se confirma ni se acredita en la documentación; conviene verificarlo antes de asumir compatibilidad o licencia del modelo original.
- Al ser un modelo exclusivamente de embeddings, no debe usarse para generación de texto ni para tareas que requieran razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Lysandra999/Senik-Embed-300M-GGUF
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
