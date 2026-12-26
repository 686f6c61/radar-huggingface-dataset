# gem-search/GEM-4B

## Resumen

GEM-4B es un modelo de embeddings generativo desarrollado por gem-search que unifica el razonamiento y la generacion de embeddings en una sola arquitectura. A diferencia de los modelos de recuperacion convencionales que comparan directamente pares consulta-documento, GEM razona explicitamente sobre la intencion del usuario y los criterios de relevancia antes de generar el embedding, pasando de un esquema de coincidencia consulta-documento a uno de consulta mas razonamiento de relevancia frente a documento.

El modelo parte del backbone Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.021 millones de parametros, y anade la capacidad de producir embeddings normalizados como una habilidad adicional aprendida. La innovacion principal es el metodo generate-then-encode, que genera incrementalmente el razonamiento y despues codifica el contexto reutilizando la cache KV de la generacion, lo que evita recalcular el contexto completo.

Es relevante porque permite usar un unico modelo tanto para generacion de texto como para recuperacion de informacion con razonamiento integrado, reduciendo la necesidad de pipelines separados con modelos de reasoning y modelos de embedding independientes. Esta publicado en arXiv (2608.13200) y dispone de codigo en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen3-4B-Instruct-2507, con modelado personalizado (custom code) para generacion de embeddings |
| Parametros totales | 4.021.787.136 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del backbone Qwen3-4B-Instruct-2507; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

GEM-4B se construye sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.021 millones de parametros. El modelo mantiene la capacidad generativa del backbone LLM y le anade una habilidad de embedding aprendida mediante codigo de modelado personalizado (modeling_gem.py). La innovacion tecnica central es el metodo generate-then-encode: el modelo genera incrementalmente el razonamiento sobre la consulta y, a continuacion, codifica el contexto anadiendo un token de embedding y reutilizando la cache KV generada durante la generacion. Esto produce embeddings alineados con el razonamiento, promoviendo consistencia entre el proceso de razonamiento y la recuperacion.

El modelo es promptable para la generacion de embeddings: por defecto usa un prompt de razonamiento, pero el usuario puede proporcionar prompts personalizados (con placeholder `{text}`) para tareas concretas como expansión de consulta. Ademas, `encode_queries` acepta razonamientos precomputados (`reasons`), permitiendo usar GEM como un encoder convencional cuando el razonamiento lo produce otro modelo. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto: el modelo sigue siendo generativo y puede usarse con prompts de chat como su backbone Qwen3.
- Generacion de embeddings normalizados: `encode_corpus` codifica textos directamente sin generacion; los embeddings resultantes estan normalizados y listos para producto interno.
- Embeddings aumentados con razonamiento: `generate_then_encode` y `encode_queries` generan razonamiento antes de codificar, alineando el embedding con la intencion de la consulta.
- Reutilizacion de cache KV durante la codificacion para evitar recalcular el contexto generado.
- Soporte de prompts personalizados para adaptar el comportamiento (por ejemplo, expansion de consulta).
- Soporte de razonamiento precomputado por modelos externos mediante el parametro `reasons`.
- Codigo de modelado personalizado con `trust_remote_code=True`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles (tags del Hub).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Recuperacion de informacion con razonamiento de intencion: usar `encode_queries` para generar embeddings de consultas que incorporan un razonamiento explicito sobre la intencion del usuario antes de la busqueda, mejorando la relevancia frente a la coincidencia literal consulta-documento.
- Busqueda de documentos similares o poesia y contenido creativo: el ejemplo de la model card muestra la busqueda de poemas similares a partir de una cita; el modelo razona sobre el criterio de similitud y codifica la consulta en consecuencia.
- Expansion de consulta personalizada: proporcionar un prompt que pida reescribir la consulta como un poema o reformulacion breve, y usar el embedding resultante para recuperacion; GEM actua como expansor de consulta guiado por prompt.
- Pipeline de atencion al cliente sobre base de conocimiento: indexar el corpus con `encode_corpus` y codificar las consultas de usuarios con razonamiento integrado para recuperar respuestas relevantes, usando un unico modelo para generacion y recuperacion.
- Integracion en sistemas RAG: sustituir el codificador de consultas de un pipeline RAG por GEM para que las consultas se codifiquen con razonamiento, y seguir usando el modelo como generador en la fase de respuesta.
- Despliegue con text-embeddings-inference y endpoints compatibles: servir el modelo como servicio de embeddings normalizados para aplicaciones de busqueda semantica, aprovechando la normalizacion de salida y la compatibilidad con infraestructura de inferencia de embeddings.
- Encoder de proposito general con razonador externo: si ya existe un modelo de razonamiento en el sistema, usar `encode_queries` con `reasons` precomputados para convertir GEM en un encoder convencional guiado por razonamiento externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8 GB solo para los pesos de 4.021 millones de parametros, mas la memoria de la cache KV durante la generacion.
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamano, encaja en GPU de consumo con al menos 12-16 GB de VRAM para generacion con contexto moderado.
- Cabe en consumer GPU: si, en tarjetas con VRAM suficiente (aproximadamente 12 GB o mas en bfloat16) para cargar los pesos y mantener la cache KV; no se dispone de estimaciones oficiales de cuantizacion.
- Opciones de despliegue: transformers (obligatorio con `trust_remote_code=True`), text-embeddings-inference y endpoints compatibles segun los tags del Hub. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni modelos comparables evaluados frente a GEM-4B.

| Modelo | Parametros | Contexto | Licencia | Rendimiento comparado |
|---|---|---|---|---|
| GEM-4B | 4.021 M | No disponible | Apache-2.0 | No disponible |
| No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: el modelo conserva capacidad generativa del backbone Qwen3, por lo que el texto generado durante el razonamiento (meta-razonamiento) puede contener errores; los embeddings dependen de la calidad de ese razonamiento.
- Limitaciones de contexto o idioma: no se detalla la longitud de contexto efectiva ni los idiomas soportados en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial con obligaciones de atribucion y conservacion de avisos; verificar el cumplimiento de la licencia del backbone Qwen3-4B-Instruct-2507.
- Requiere `trust_remote_code=True` para cargar el modelado personalizado, lo que implica ejecutar codigo del repositorio.
- El modelo usa `dtype="bfloat16"` en el ejemplo de uso y recomienda `flash_attention_2`; otros tipos de cuantizacion no estan documentados.
- No se dispone de evaluaciones de rendimiento en tareas de recuperacion ni de benchmarks publicados en la informacion proporcionada.
- El prompt personalizado para embeddings debe contener el placeholder `{text}`; su omision provoca un fallo segun la documentacion del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/gem-search/GEM-4B
- Paper (arXiv): https://arxiv.org/abs/2608.13200
- GitHub: https://github.com/ZhlSh17/GEM
- Codigo de modelado: https://huggingface.co/gem-search/GEM-4B/blob/main/modeling_gem.py
