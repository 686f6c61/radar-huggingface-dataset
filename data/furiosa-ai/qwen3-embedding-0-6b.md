# furiosa-ai/Qwen3-Embedding-0.6B

## Resumen

`furiosa-ai/Qwen3-Embedding-0.6B` es un paquete de despliegue publicado por FuriosaAI que contiene el modelo de embeddings de texto Qwen3-Embedding-0.6B (desarrollado originalmente por Alibaba Qwen) junto con un Furiosa Executable Bundle (FXB) para ejecutarlo en aceleradores FuriosaAI RNGD mediante la libreria Furiosa-LLM. No es un modelo nuevo: es una adaptacion del checkpoint upstream `Qwen/Qwen3-Embedding-0.6B` con artefactos precompilados para el hardware de FuriosaAI.

El modelo convierte texto en vectores densos para busqueda semantica, recuperacion de informacion (RAG) y calculo de similitud entre frases. Se apoya en el backbone transformer denso de Qwen3 con 595.776.512 parametros (~0,6B) y soporta Matryoshka Representation Learning (MRL), lo que permite solicitar embeddings de dimensionalidad reducida mediante el parametro `dimensions`.

Su relevancia actual es practica: permite desplegar un modelo de embeddings pequeno y de licencia Apache 2.0 sobre hardware RNGD con un servidor compatible con la API de OpenAI (`/v1/embeddings`) o mediante la API Python de Furiosa-LLM, sin necesidad de recompilar ni convertir pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso) |
| Parametros totales | 595.776.512 (~0,6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | sin cuantizacion; ejecucion en BF16 nativo |
| Idiomas soportados | ingles (etiqueta `en` en el Hub); la model card menciona cobertura multilingue del modelo upstream |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors + Furiosa Executable Bundle (FXB) |
| Entrada / salida | texto / embeddings (vector denso) |
| Motor de inferencia soportado | Furiosa-LLM |
| Hardware soportado | FuriosaAI RNGD |
| Estrategia de paralelismo | tensor-parallel de 8 PEs (una tarjeta RNGD) |
| Tamano del repositorio | 1,9 GB |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-Embedding-0.6B, un transformer denso de la familia Qwen3 orientado a generacion de embeddings de texto. La salida es un vector denso por entrada, pensado para similitud semantica y recuperacion. Incorpora Matryoshka Representation Learning (MRL), tecnica que entrena la representacion para que los primeros componentes del vector sean informativos por si solos, permitiendo truncar la dimensionalidad en inferencia con perdida controlada de calidad.

El repositorio de furiosa-ai no aporta detalles propios sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO; esos datos corresponden al modelo upstream y no estan incluidos en la informacion disponible. La contribucion de este repositorio es el empaquetado: un Furiosa Executable Bundle (FXB) que Furiosa-LLM selecciona automaticamente al cargar el modelo, con ejecucion en BF16 nativo y tensor-parallel de 8 PEs sobre una unica tarjeta RNGD.

## Capacidades

- Generacion de embeddings densos de texto para similitud semantica y recuperacion.
- Reduccion de dimensionalidad del embedding mediante el parametro `dimensions` (MRL).
- Procesamiento por lotes de entradas (`input` como lista de cadenas).
- Servidor compatible con la API de OpenAI, incluido el endpoint `/v1/embeddings`.
- Uso offline mediante la API Python de Furiosa-LLM (`LLM(...).embed(...)`).
- Cobertura multilingue heredada del modelo upstream (la model card cita "strong multilingual coverage"); los metadatos del Hub solo declaran `en`.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Busqueda semantica en corpus documentales: indexar fragmentos de texto como vectores y recuperar los mas cercanos a una consulta; el tamano de 0,6B permite indexar grandes volumenes con coste de inferencia bajo.
- RAG (generacion aumentada por recuperacion): generar embeddings de chunks y de preguntas de usuario para alimentar un LLM generador con los pasajes mas relevantes.
- Deduplicacion y agrupacion de documentos: calcular similitud coseno entre pares de textos para detectar duplicados o clusterizar contenidos.
- Sistemas de recomendacion basados en contenido: representar descripciones de articulos o articulos y comparar con el perfil del usuario.
- Clasificacion zero-shot por similitud: comparar el embedding de un texto con embeddings de etiquetas o prototipos de clase.
- Filtrado de moderacion o spam: medir proximidad de mensajes a conjuntos de ejemplos etiquetados.
- Despliegue en infraestructura FuriosaAI RNGD: servir el endpoint `/v1/embeddings` con `furiosa-llm serve Qwen/Qwen3-Embedding-0.6B` y consumirlo con el cliente OpenAI de Python sin cambios en el codigo de aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye tablas de MMLU, MTEB ni metricas de recuperacion; para resultados del modelo base habria que consultar la model card upstream de `Qwen/Qwen3-Embedding-0.6B`, que no forma parte de la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 595.776.512 parametros en BF16, el peso del modelo ronda 1,2 GB; el repositorio ocupa 1,9 GB incluyendo el FXB.
- Hardware objetivo: FuriosaAI RNGD, una tarjeta por instancia (8 PEs, tensor-parallel de 8).
- GPU consumer: no disponible; el paquete FXB esta orientado a RNGD. La model card indica que el mismo modelo puede ejecutarse en otros frameworks (Sentence Transformers, vLLM, Transformers) usando el checkpoint upstream.
- Opciones de despliegue:
  - `furiosa-llm serve Qwen/Qwen3-Embedding-0.6B` (servidor OpenAI-compatible en el puerto 8000 por defecto).
  - API Python de Furiosa-LLM: `LLM("Qwen/Qwen3-Embedding-0.6B").embed([...])`.
  - Frameworks alternativos con el modelo upstream: Sentence Transformers, vLLM, Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| furiosa-ai/Qwen3-Embedding-0.6B | ~0,6B | no disponible | Apache 2.0 | Paquete FXB para FuriosaAI RNGD; mismo modelo que el upstream |
| Qwen/Qwen3-Embedding-0.6B | ~0,6B | no disponible | Apache 2.0 | Modelo upstream; ejecutable en Sentence Transformers, vLLM y Transformers |
| Qwen/Qwen3-Embedding-4B | no disponible en la informacion | no disponible | no disponible en la informacion | Version mayor de la misma serie citada en la model card; datos no verificados aqui |

No se dispone de datos de rendimiento comparativo (MTEB u otras metricas) en la informacion proporcionada para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- Los metadatos del Hub declaran solo ingles (`en`), aunque la model card afirma cobertura multilingue del modelo upstream; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- No es un modelo generativo: no debe emplearse para chat, razonamiento, codigo ni tool calling.
- Longitud maxima de contexto no documentada en la informacion disponible; textos muy largos requeriran troceado.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la calidad de recuperacion depende de la dimensionalidad elegida con MRL y del dominio de los datos.
- El paquete FXB esta atado al hardware FuriosaAI RNGD y a la libreria Furiosa-LLM; para otros entornos hay que usar el checkpoint upstream.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos de la licencia.
- Sesgos conocidos del modelo upstream no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furiosa-ai/Qwen3-Embedding-0.6B
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Documentacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Referencia de `furiosa-llm serve`: https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
- Guia de instalacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- FuriosaAI: https://furiosa.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
