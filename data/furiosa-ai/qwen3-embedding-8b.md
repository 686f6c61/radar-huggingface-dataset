# furiosa-ai/Qwen3-Embedding-8B

## Resumen

`furiosa-ai/Qwen3-Embedding-8B` es un paquete de despliegue publicado por FuriosaAI que combina los pesos del modelo de embeddings `Qwen/Qwen3-Embedding-8B` (desarrollado por el equipo Qwen de Alibaba) con un Furiosa Executable Bundle (FXB) precompilado para ejecutarse en aceleradores FuriosaAI RNGD mediante la librería Furiosa-LLM. No es un modelo nuevo: es una redistribución optimizada del modelo upstream, pensada para que los usuarios de hardware RNGD puedan servirlo sin pasar por un proceso de compilación propio.

El modelo subyacente es un transformer denso de la familia Qwen3 con 7.567.295.488 parámetros (aproximadamente 7,57 mil millones), especializado en generar representaciones vectoriales densas de texto para búsqueda semántica, recuperación de información y similitud entre frases. Su rasgo técnico más relevante es el soporte de Matryoshka Representation Learning (MRL), que permite solicitar embeddings de dimensionalidad reducida mediante el parámetro `dimensions` sin reentrenar el modelo.

La relevancia de esta ficha radica en que documenta una variante de infraestructura: el mismo modelo puede ejecutarse con Sentence Transformers, vLLM o Transformers, pero este repositorio añade el binario FXB y la integración con el servidor compatible con OpenAI de Furiosa-LLM, lo que simplifica el despliegue en producción sobre RNGD con precisión nativa BF16 y sin cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 densa (transformer decoder-only adaptado a embeddings) |
| Parametros totales | 7.567.295.488 (aproximadamente 7,57 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Sin cuantizacion; ejecucion en BF16 nativo |
| Idiomas soportados | Ingles (segun metadatos del Hub); la model card menciona cobertura multilingue amplia del modelo upstream |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors mas Furiosa Executable Bundle (FXB); tamano del repositorio 31,5 GB |
| Dimension de salida | Vector denso, con dimensionalidad reducible via parametro `dimensions` (MRL) |
| Estrategia de paralelismo | Tensor-parallel de 8 PEs, equivalente a una tarjeta RNGD |
| Hardware soportado | FuriosaAI RNGD |
| Motor de inferencia | Furiosa-LLM (servidor compatible con OpenAI y API Python) |
| Libreria | furiosa-llm |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 densa: un transformer decoder-only que, en lugar de generar tokens, produce una representacion vectorial agregada del texto de entrada. La model card de este repositorio no detalla el proceso de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card upstream de `Qwen/Qwen3-Embedding-8B`, que no se incluye en la informacion proporcionada.

La innovacion tecnica destacable que si aparece documentada es el soporte de Matryoshka Representation Learning (MRL), que entrena al modelo para que las primeras dimensiones del vector concentren la informacion mas relevante. Esto permite truncar la salida a dimensiones menores (por ejemplo, 1024 o 512 en lugar de la dimensionalidad completa) y reducir costes de almacenamiento y latencia en busquedas vectoriales, a cambio de una perdida controlada de calidad. El paquete anade ademas un FXB compilado especificamente para RNGD, con tensor-parallel de 8 PEs mapeado a una sola tarjeta, lo que evita al usuario final la compilacion del grafo.

## Capacidades

- Generacion de embeddings densos de texto para similitud semantica y recuperacion.
- Busqueda semantica y recuperacion aumentada (RAG) sobre corpus documentales.
- Reduccion de dimensionalidad mediante MRL a traves del parametro `dimensions`.
- Coincidencia de frases y deteccion de duplicados o near-duplicates.
- Clasificacion y agrupamiento (clustering) no supervisado a partir de vectores.
- Cobertura multilingue amplia segun la model card (aunque los metadatos del Hub solo declaran ingles).
- Servido mediante API compatible con OpenAI (`/v1/embeddings`), lo que facilita la integracion con clientes existentes.
- Uso offline mediante la API Python `LLM.embed()` de Furiosa-LLM.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento, porque su salida es un vector, no texto.

## Casos de uso

- Busqueda semantica en corpus empresariales: indexar documentos con embeddings de 8B y consultar por similitud coseno; la ventana de contexto y la calidad del backbone Qwen3 lo hacen adecuado para fragmentos largos, aunque la longitud exacta de contexto no esta documentada en esta ficha.
- RAG en produccion sobre RNGD: servir el modelo con `furiosa-llm serve` y consumir el endpoint `/v1/embeddings` desde el pipeline de recuperacion, aprovechando la compatibilidad con el cliente OpenAI para no reescribir integraciones existentes.
- Deduplicacion de datasets de entrenamiento: generar embeddings de millones de registros y aplicar clustering o umbrales de similitud para eliminar near-duplicates antes de entrenar otros modelos.
- Sistemas de recomendacion de contenido textual: representar articulos, tickets o productos como vectores y recuperar los mas proximos a la consulta o al historial del usuario.
- Moderacion y clasificacion zero-shot: comparar el embedding de un texto contra prototipos de clases definidas por el equipo para enrutar tickets de soporte o detectar contenido sensible.
- Evaluacion de calidad de traducciones o parafrasis: medir similitud semantica entre original y candidato como metrica automatica complementaria a BLEU o COMET.
- Agrupamiento de feedback de clientes: proyectar encuestas y reseñas en el espacio vectorial y aplicar k-means o HDBSCAN para descubrir temas emergentes sin etiquetas.
- Reduccion de costes de almacenamiento vectorial: solicitar dimensiones reducidas via MRL para indices en memoria o bases vectoriales con presupuesto limitado, manteniendo el modelo completo para re-ranking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye tablas de MMLU, MTEB, C-MTEB ni metricas de recuperacion; cualquier cifra de rendimiento habria que consultarla en la model card upstream de `Qwen/Qwen3-Embedding-8B`, que no forma parte de los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB en BF16 para los 7,57 B de parametros, mas overhead de activaciones y del runtime; el repositorio ocupa 31,5 GB porque incluye pesos y FXB.
- GPU o acelerador recomendado: FuriosaAI RNGD, con tensor-parallel de 8 PEs en una sola tarjeta, que es el objetivo principal de este paquete.
- Ejecucion en GPU consumer: no esta documentada para este repositorio; el modelo upstream puede ejecutarse en GPUs con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) usando Sentence Transformers, vLLM o Transformers, pero esa ruta no forma parte de este paquete.
- Opciones de despliegue: `furiosa-llm serve Qwen/Qwen3-Embedding-8B` para servidor compatible con OpenAI en el puerto 8000; API Python `LLM("Qwen/Qwen3-Embedding-8B").embed(...)` para uso offline; para otras plataformas, Sentence Transformers, vLLM o Transformers segun la model card upstream.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Precisión: BF16 nativo, sin cuantizacion; no se ofrecen variantes GGUF, AWQ ni GPTQ en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| furiosa-ai/Qwen3-Embedding-8B | 7,57 B | No disponible | Apache 2.0 | Hugging Face, con FXB para RNGD | Paquete de despliegue sobre Furiosa-LLM |
| Qwen/Qwen3-Embedding-8B (upstream) | 7,57 B | No disponible | Apache 2.0 | Hugging Face | Modelo base; ejecutable en Sentence Transformers, vLLM, Transformers |
| Otros modelos de embedding de ~7-8 B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al propio modelo upstream porque la informacion proporcionada no incluye datos de alternativas como E5, BGE, GTE o NV-Embed. Cualquier comparacion con esas familias requeriria consultar sus fichas y benchmarks MTEB de forma independiente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un derivado de Qwen3, hereda los sesgos del corpus de entrenamiento upstream, que no se detalla.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes espurias en dominios muy especializados o con textos muy cortos.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada en esta ficha; los metadatos del Hub declaran solo ingles, aunque la model card afirma cobertura multilingue amplia del modelo upstream. Conviene validar el comportamiento en castellano antes de produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay clausulas de uso aceptable adicionales en la informacion proporcionada.
- Dependencia de hardware: el FXB incluido solo es valido para FuriosaAI RNGD; en otras plataformas hay que usar los pesos con el runtime correspondiente.
- Ausencia de cuantizacion: no se ofrecen variantes de 8, 4 o menos bits en este repositorio, lo que limita el despliegue en entornos con poca memoria.
- Repositorio de 31,5 GB: el espacio en disco y el ancho de banda de descarga son considerables frente a variantes cuantizadas.
- Versionado: el repositorio se actualizo en diciembre de 2026; conviene fijar una revision concreta en produccion para evitar cambios inesperados en el FXB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/furiosa-ai/Qwen3-Embedding-8B
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Documentacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Servidor Furiosa-LLM (`furiosa-llm serve`): https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
- Guia de instalacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Hardware FuriosaAI RNGD: https://furiosa.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
