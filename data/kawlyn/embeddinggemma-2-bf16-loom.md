# Kawlyn/embeddinggemma-2-bf16-loom

## Resumen

EmbeddingGemma-2 (BF16) — AMD Loom Text Embedding Bundle es un paquete de pesos en formato GGUF BF16 preparado por el usuario Kawlyn para el SDK `hrx-loom` 0.3.0, que ejecuta el servidor `loom-serve` de forma nativa sobre GPU AMD con pila `amdgpu` (RDNA3 y RDNA4, incluyendo `gfx1201` y RX 9070 XT). El modelo subyacente es `google/embeddinggemma-2`, un modelo de extraccion de caracteristicas (embeddings de texto) de la familia Gemma, distribuido aqui como bundle listo para servir sin proxies ni parches en el host.

Resuelve el problema de servir embeddings de calidad en hardware AMD de consumo y profesional sin depender de ROCm completo ni de capas de compatibilidad externas: `loom-serve` expone un endpoint compatible con la API de OpenAI (`/v1/embeddings`) que acepta cadenas UTF-8 o IDs de token explicitos. El repositorio ocupa 0,6 GB y los metadatos del Hub declaran 271.002.648 parametros en los pesos.

Es relevante ahora para desarrolladores que despliegan pipelines de RAG, busqueda semantica o deduplicacion sobre GPUs RDNA3/RDNA4, ya que ofrece una alternativa verificada frente a `llama-server --embeddings --pooling mean` con una paridad coseno documentada de 0,999983 a 0,999997. No es un modelo nuevo: es un empaquetado de inferencia especializado que hereda las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de la familia Gemma (`gemma-embedding2`): atencion global bidireccional combinada con atencion de ventana deslizante simetrica ±512, RMSNorm en V sin ponderar, PLE basado en proyeccion, mean pooling, proyeccion de salida de 512 a 768 dimensiones y normalizacion L2 |
| Parametros totales | 271.002.648 (metadatos del Hub); 271 M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 1.024 tokens por secuencia |
| Tipos de cuantizacion | BF16 (GGUF BF16); el bundle no documenta otras cuantizaciones |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (BF16), empaquetado para `hrx-loom` / `loom-serve` |

## Arquitectura y entrenamiento

El bundle implementa la arquitectura completa `gemma-embedding2` sobre `amdgpu`. Incluye atencion global bidireccional, atencion de ventana deslizante simetrica de ±512 tokens, RMSNorm sobre V sin ponderar, codificacion posicional basada en PLE mediante proyeccion, agregacion por mean pooling, proyeccion final de 512 a 768 dimensiones y normalizacion L2. El modelo es denso, con 271 M de parametros, y produce vectores unitarios de hasta 768 dimensiones.

Soporta Matryoshka: el parametro `dimensions` admite cualquier valor de 1 a 768 (por defecto 768) y devuelve un prefijo normalizado con norma L2 unitaria. Segun la verificacion del autor, las dimensiones 256 y 512 mantienen norma L2 de 1,000000 y una similitud coseno de 1,000000 respecto al prefijo de la salida de 768 dimensiones.

No se ha proporcionado informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones especificas mas alla de las descritas en la arquitectura. El bundle en si no anade entrenamiento: empaqueta los pesos de `google/embeddinggemma-2` en BF16 GGUF para `hrx-loom`.

## Capacidades

- Generacion de embeddings de texto de hasta 1.024 tokens por secuencia, con mean pooling y normalizacion L2.
- Extraccion de caracteristicas (`pipeline_tag: feature-extraction`) para tareas de similitud, recuperacion y clasificacion semantica.
- Matryoshka: truncado controlado de dimensiones entre 1 y 768 manteniendo normalizacion unitaria del prefijo.
- Endpoint compatible con OpenAI `/v1/embeddings`, con entrada en cadenas UTF-8 o IDs de token explicitos.
- Procesamiento por lotes: hasta 4 secuencias por cohorte con `batch_units = 4096`.
- Ejecucion nativa en GPU AMD con pila `amdgpu` sobre RDNA3 y RDNA4 (por ejemplo, `gfx1201` y RX 9070 XT), sin proxy ni parches de host.
- No soporta tool calling, generacion autoregresiva ni agentes: es un modelo exclusivamente de embeddings.
- No soporta entradas de imagen en esta version; `loom-serve` 0.3.0 no las admite en `/v1/embeddings` (se cita la incidencia `ROCm/hrx-system#3784`).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Busqueda semantica sobre documentacion tecnica: indexar hasta 1.024 tokens por fragmento con mean pooling y consultar con el endpoint `/v1/embeddings`; las dimensiones Matryoshka (por ejemplo 256) reducen el coste del indice vectorial sin reentrenar.
- RAG en produccion sobre GPUs AMD de consumo: servir el modelo en una RX 9070 XT con `loom-serve` y consumir el endpoint compatible con OpenAI desde la misma aplicacion que usa la API de OpenAI, reduciendo cambios de codigo.
- Deduplicacion y agrupamiento de registros: generar embeddings unitarios por fila y usar la similitud coseno (paridad de 1,000000 en lotes de R=2 y R=4 frente a las referencias de una sola fila) para agrupar duplicados.
- Clasificacion y enrutado de tickets: calcular el embedding del mensaje y compararlo con prototipos por categoria; el contexto de 1.024 tokens cubre la mayoria de mensajes de soporte.
- Motor de recomendacion de contenido: embeder titulos y descripciones y recuperar los vecinos mas cercanos con la proyeccion final de 768 dimensiones y la normalizacion L2 integrada.
- Deteccion de anomalias o fraude textual: comparar la distancia coseno de cada nuevo texto frente a los patrones conocidos, aprovechando el truncado Matryoshka para ajustar la sensibilidad y el coste del indice.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, MTEB u otros) en la informacion disponible. Si se documentan metricas de paridad de la implementacion frente a `llama-server --embeddings --pooling mean` con el mismo GGUF BF16, verificadas en RX 9070 XT (`gfx1201`, `hrx-loom` 0.3.0):

| Prueba | Resultado |
|---|---|
| Norma L2 en una fila de 768 dimensiones | 1,000000 |
| Matryoshka `dimensions=256` y `dimensions=512`: norma L2 unitaria | 1,000000 |
| Coseno de `dimensions=256` / `512` frente al prefijo de 768 | 1,000000 |
| Batching multi-fila (`R=2`, `R=4`): coseno minimo frente a baselines de una fila | 1,000000 |
| Paridad frente a `llama-server` | Coseno 0,999983–0,999997 |

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 0,6 GB; los pesos BF16 de 271 M de parametros ocupan aproximadamente 0,5 GB, mas el estado de inferencia y la cache KV, lo que situa la inferencia en un rango inferior a 1 GB de VRAM.
- GPUs recomendadas: objetivo nativo AMD RDNA4 (`gfx1201`, RX 9070 XT) y RDNA3; la verificacion publicada se realizo en RX 9070 XT.
- Cabe en GPU de consumo: si, en tarjetas AMD RDNA3 y RDNA4 con al menos 1 GB de VRAM disponible. No se documenta soporte para NVIDIA ni para GPU integradas en la informacion proporcionada.
- Opciones de despliegue: `hrx-loom` SDK 0.3.0 con `loom-fetch` y `loom-serve` sobre `amdgpu://0`; la paridad se verifico contra `llama-server` de llama.cpp con `--embeddings --pooling mean`. No hay indicacion de soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. Se conocen limites de procesamiento por lotes (hasta 4 secuencias por cohorte con `batch_units = 4096`) y hasta 1.024 tokens por secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| Kawlyn/embeddinggemma-2-bf16-loom | 271 M | 1.024 tokens | Hasta 768 (Matryoshka 1..768) | Apache-2.0 | GGUF BF16 para `hrx-loom` en AMD `amdgpu` |
| google/embeddinggemma-2 | No disponible | No disponible | No disponible | Apache-2.0 (segun se indica en el bundle) | Modelo base original del Hub |
| `llama-server` con el mismo GGUF | 271 M | 1.024 tokens | Hasta 768 | Apache-2.0 | llama.cpp con `--embeddings --pooling mean`, usado como referencia de paridad |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de embeddings de tamano equivalente (parametros, contexto, MTEB, licencia y disponibilidad).

## Limitaciones y advertencias

- Es un bundle de inferencia, no un modelo nuevo: cualquier sesgo, limitacion linguistica o riesgo de alucinacion semantica proviene de `google/embeddinggemma-2`.
- Solo produce embeddings de texto; no genera texto ni mantiene conversacion, por lo que no sirve para tareas generativas.
- No admite entradas de imagen en `loom-serve` 0.3.0 (incidencia `ROCm/hrx-system#3784`), aunque el modelo base pueda contemplar modalidades adicionales.
- El contexto maximo por secuencia es de 1.024 tokens; los documentos mas largos deben fragmentarse.
- El limite de 4 secuencias por cohorte (`batch_units = 4096`) condiciona el throughput en cargas de indexacion masiva.
- La verificacion publicada se limita a RX 9070 XT (`gfx1201`) con `hrx-loom` 0.3.0; en otras GPU AMD o versiones del SDK el comportamiento no esta demostrado.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta: es un empaquetado de terceros, no oficial de Google, con soporte y mantenimiento limitados.
- Idiomas soportados no documentados: debe validarse el comportamiento en castellano antes de desplegarlo en produccion.
- La licencia Apache-2.0 permite uso comercial, pero conviene confirmar las condiciones del modelo base y las dependencias del SDK `hrx-loom`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kawlyn/embeddinggemma-2-bf16-loom
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Incidencia de soporte de imagenes en `loom-serve`: referencia `ROCm/hrx-system#3784` (no se proporciona URL directa en la informacion disponible)
