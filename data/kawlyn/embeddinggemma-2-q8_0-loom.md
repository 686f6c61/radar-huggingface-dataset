# Kawlyn/embeddinggemma-2-q8_0-loom

## Resumen

EmbeddingGemma-2 (Q8_0) Loom es un paquete de embeddings de texto en formato GGUF Q8_0 derivado de `google/embeddinggemma-2` y empaquetado por Kawlyn para ejecutarse de forma nativa sobre GPU AMD mediante el SDK `hrx-loom` (version 0.3.0) y su servidor `loom-serve`. El problema que resuelve es la ausencia de soporte directo de la arquitectura `gemma-embedding2` en el stack de AMD sin proxys ni parches al host, ofreciendo un endpoint compatible con OpenAI `/v1/embeddings`.

El modelo tiene 271.002.648 parametros en pesos completos y un tamano de repositorio de 0,3 GB. Soporta un maximo de 1024 tokens por secuencia y hasta 4 secuencias por cohorte (`batch_units = 4096`), con soporte de dimensiones Matryoshka de 1 a 768 (por defecto 768). Es relevante ahora porque permite desplegar embeddings de calidad de produccion sobre hardware RDNA3/RDNA4 (verificado en RX 9070 XT, `gfx1201`) con un servidor HTTP listo para usar.

La licencia es Apache-2.0 (heredada del modelo base). El bundle esta orientado exclusivamente a texto: `loom-serve 0.3.0` no soporta aun entradas de imagen en `/v1/embeddings`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma-embedding2` (bidireccional con atencion global y sliding-window simetrica ±512, V RMSNorm sin pesos, PLE basada en proyeccion, mean pooling, proyeccion de salida 512→768 y normalizacion L2) |
| Parametros totales | 271.002.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens por secuencia |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (empaquetado `hrx-loom`) |

## Arquitectura y entrenamiento

El bundle empaca el modelo `google/embeddinggemma-2` en cuantizacion Q8_0 y lo ejecuta con la implementacion completa de la arquitectura `gemma-embedding2` sobre `amdgpu`. Esa arquitectura combina atencion global bidireccional con atencion de ventana deslizante simetrica de ±512 tokens, normalizacion RMS sin pesos en la V, PLE (per-layer embeddings) basada en proyeccion, mean pooling, una proyeccion final de 512 a 768 dimensiones y normalizacion L2, lo que permite usar el vector resultante como embedding normalizado de forma unitaria.

No hay informacion disponible sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni sobre fases de RLHF/DPO o ajuste por preferencias en la informacion proporcionada; esos detalles corresponden al modelo base `google/embeddinggemma-2`, cuya model card no se incluye aqui. La innovacion principal del paquete es de infraestructura: la ejecucion directa sobre `amdgpu` (RDNA3 y RDNA4) sin proxy intermedio ni parches al host, con verificacion numerica frente a `llama-server --embeddings --pooling mean` (coseno de paridad entre 0,999467 y 0,999875).

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones, con normalizacion L2 unitaria (norma verificada de 1,000000).
- Reduccion de dimensionalidad Matryoshka: soporta `dimensions` entre 1 y 768 (por defecto 768) manteniendo norma L2 unitaria sobre el prefijo (coseno 1,000000 frente al prefijo de 768).
- Endpoint compatible con OpenAI `/v1/embeddings` mediante `loom-serve` 0.3.0, aceptando cadenas UTF-8 o IDs de tokens explicitos.
- Batching: hasta 4 secuencias por cohorte con `batch_units = 4096`; el batching multi-fila muestra un coseno minimo de 0,999908–1,000000 frente a las bases de una sola fila.
- Contexto de hasta 1024 tokens por secuencia.
- Ejecucion nativa sobre GPU AMD `amdgpu` (RDNA3/RDNA4, `gfx1201`, p. ej. RX 9070 XT).
- Capacidad multimodal: no disponible; el bundle es solo de texto y `loom-serve 0.3.0` no admite imagenes en `/v1/embeddings`.
- Tool calling, agentes, razonamiento multi-paso o modo "thinking": no disponibles; es un modelo de extraccion de caracteristicas, no generativo.

## Casos de uso

- Busqueda semantica sobre documentacion tecnica: el modelo indexa fragmentos de hasta 1024 tokens y devuelve vectores L2-normalizados de 768 dimensiones, aptos para busqueda por similitud coseno en un motor vectorial mediante el endpoint `/v1/embeddings`.
- RAG en despliegues sobre GPU AMD: integrable en pipelines de recuperacion aumentada ya que expone la API compatible con OpenAI que esperan la mayoria de orquestadores, sin proxy intermedio sobre `amdgpu`.
- Deduplicacion y agrupamiento de contenidos: los embeddings normalizados permiten calcular similitud coseno directa para agrupar tickets, articulos o registros duplicados con un umbral fijo.
- Memoria vectorial de agentes: como capa de recuperacion para agentes que consultan cachés de conocimiento, aprovechando el batching de 4 secuencias y el empaquetado en 0,3 GB.
- Clasificacion ligera por k-NN o regresion logistica: los vectores reducidos con `dimensions=256` o `512` sirven de caracteristicas de entrada economicas para clasificadores sin GPU dedicada adicional.
- Recomendacion de contenido por afinidad: similitud entre el embedding de un articulo o consulta y los de un catalogo precomputado, actualizable incrementalmente.
- Moderacion y deteccion de casi-duplicados en ingesta: embeddings de baja latencia sobre lotes pequeños para marcar contenidos similares antes de su publicacion, usando la reduccion Matryoshka para bajar coste de almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta verificaciones numericas propias frente a `llama-server --embeddings --pooling mean` sobre la misma cuantizacion Q8_0:

| Comprobacion | Resultado |
|---|---|
| Norma L2, fila unica de 768 dimensiones | 1,000000 |
| Norma L2 con `dimensions=256` y `512` | 1,000000 |
| Coseno del prefijo reducido frente a 768 dimensiones | 1,000000 |
| Batching `R=2` y `R=4`, coseno minimo frente a base mono-fila | 0,999908–1,000000 |
| Paridad global frente a `llama-server` | coseno 0,999467–0,999875 |

Estas cifras miden fidelidad numerica de la ejecucion en `hrx-loom`, no calidad de tarea (MTEB u otros).

## Requisitos de hardware

- Huella en disco: 0,3 GB de repositorio; el peso Q8_0 de aproximadamente 271 millones de parametros ocupa del orden de 270 MB, por lo que cabe con holgura en cualquier GPU con 1–2 GB libres de VRAM.
- GPU recomendadas: probado y verificado en AMD RX 9070 XT (`gfx1201`, RDNA4); el autor declara soporte para `amdgpu` RDNA3 y RDNA4.
- GPU de consumo: si, en tarjetas AMD RDNA3/RDNA4; no se declara soporte para CUDA en esta informacion.
- Despliegue: `loom-fetch huggingface:Kawlyn/embeddinggemma-2-q8_0-loom --output=./embeddinggemma-2-q8_0-loom` seguido de `loom-serve --model=./embeddinggemma-2-q8_0-loom --device=amdgpu://0 --listen=127.0.0.1:8095`.
- Alternativa de referencia: el mismo GGUF se compara con `llama-server --embeddings --pooling mean`.
- Latencia y throughput: no disponibles; no se publican medidas de tokens por segundo ni latencia por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Licencia | Notas |
|---|---|---|---|---|---|
| EmbeddingGemma-2 Q8_0 Loom | 271.002.648 | 1.024 tokens | 1–768 (Matryoshka) | apache-2.0 | Paquete GGUF para `hrx-loom` sobre `amdgpu`; 0 descargas |
| google/embeddinggemma-2 (modelo base) | 271.002.648 | 1.024 tokens segun el bundle | 768 | apache-2.0 | Original; soporte oficial de la arquitectura `gemma-embedding2` |
| Otras alternativas de embeddings de tamano similar | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos comparables en la informacion recibida |

## Limitaciones y advertencias

- Es un modelo exclusivamente de extraccion de caracteristicas: no genera texto, no razona ni ejecuta tool calling.
- Sin soporte de imagenes: `loom-serve` 0.3.0 no admite entradas de imagen en `/v1/embeddings` (referencia `ROCm/hrx-system#3784`).
- Limite de 1024 tokens por secuencia; documentos mas largos deben trocearse antes de la codificacion.
- Vocabulario y cobertura idiomatica: no disponibles en la informacion proporcionada; no se puede garantizar buen rendimiento multilingue.
- Dependencia de un SDK joven: requiere `hrx-loom` 0.3.0 exacto y una GPU AMD RDNA3/RDNA4; no hay ruta de despliegue documentada para NVIDIA ni CPU en esta ficha.
- Paquete comunitario con 0 descargas y 0 "likes": sin comunidad de uso ni informes de produccion independientes.
- La verificacion del autor se limita a paridad numerica con `llama-server`, no a calidad de recuperacion en tareas reales.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene revisar las condiciones del modelo base `google/embeddinggemma-2` antes de desplegar en productos.

## Enlaces

- Hugging Face: https://huggingface.co/Kawlyn/embeddinggemma-2-q8_0-loom
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Issue relacionada (imagenes en `/v1/embeddings`): https://github.com/ROCm/hrx-system/issues/3784
