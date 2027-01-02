# hanzoai/zen-reranker-4B

## Resumen

Zen Reranker 4B es un modelo de reranking basado en cross-encoder publicado por Hanzo AI, Inc. y Zoo Labs Foundation bajo el paraguas del proyecto Zen LM. Su funcion es puntuar pares consulta-documento para reordenar resultados de recuperacion en pipelines de RAG y busqueda semantica de alta precision. Esta ficha corresponde a la edicion `hanzoai/zen-reranker-4B`, una distribucion empresarial y agentica derivada por finetune del modelo canonico `zenlm/zen-reranker-4B`, orientada a Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

El modelo parte de una arquitectura Qwen3 con 4.021.784.576 parametros totales (aproximadamente 4B) y se distribuye en formato `safetensors` con un tamano de repositorio de 8,1 GB. La model card lo etiqueta como `text-classification` dentro de `transformers`, con soporte declarado para ingles y chino. Su relevancia practica radica en que ofrece una alternativa open-weight con licencia Apache-2.0 para la etapa de reranking de sistemas de recuperacion, un componente critico para la calidad final de asistentes con RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en Qwen3 (transformers, `text-classification`) |
| Parametros totales | 4.021.784.576 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

Se trata de un cross-encoder para reranking: el modelo recibe conjuntamente una consulta y un documento candidato y produce una puntuacion de relevancia, en lugar de generar representaciones independientes como un bi-encoder. La arquitectura subyacente es Qwen3, segun los tags del repositorio, con 4.021.784.576 parametros. El modelo es un finetune del checkpoint canonico `zenlm/zen-reranker-4B` para la distribucion de Hanzo AI.

La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Tampoco se documenta la longitud maxima de entrada que el cross-encoder procesa conjuntamente. El pipeline declarado es `text-classification`, lo que es coherente con la salida escalar de relevancia propia de un reranker. No se dispone de informacion adicional sobre el proceso de entrenamiento en la documentacion suministrada.

## Capacidades

- Reranking de pares consulta-documento para reordenar resultados de busqueda o recuperacion.
- Puntuacion de relevancia dentro de pipelines de RAG (retrieval-augmented generation).
- Clasificacion de texto mediante la cabecera de `text-classification` de `transformers`.
- Integracion en motores de busqueda hibrida como etapa de re-scoring posterior a un retriever.
- Soporte declarado de ingles y chino.
- Compatibilidad con `text-embeddings-inference` segun los tags del repositorio.
- Compatibilidad con `endpoints_compatible` segun los tags del repositorio.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling, agentes ni modo thinking en la informacion disponible.

## Casos de uso

- RAG de alta precision en produccion: usar el modelo como segunda etapa de ranking tras un retriever (por ejemplo, busqueda densa o BM25), reordenando los top-k candidatos para que los documentos mas relevantes entren en el contexto del LLM generador. Es adecuado por su naturaleza de cross-encoder, que puntua conjuntamente consulta y documento.
- Atencion al cliente automatizada con base de conocimiento: reordenar articulos y preguntas frecuentes antes de construir la respuesta, reduciendo el ruido en el contexto y, con ello, las alucinaciones del modelo generador.
- Busqueda documental interna: integrar el reranker en un motor de busqueda empresarial para reordenar resultados recuperados sobre documentacion interna, wikis o contratos.
- Sistemas de recomendacion de contenido textual: puntuar la relevancia de articulos, noticias o fichas respecto a una consulta o preferencia textual del usuario.
- Evaluacion y filtrado de datasets de recuperacion: clasificar pares consulta-documento para construir conjuntos de datos limpios o medir la calidad de un sistema de recuperacion existente.
- Despliegue en entornos multilingues ingles-chino: aplicaciones de busqueda o soporte con corpus mixto en ingles y chino, gracias al soporte declarado de ambos idiomas.
- Integracion via API en Hanzo Cloud: la edicion esta orientada a `api.hanzo.ai` y `hanzo-engine`, lo que facilita su uso como servicio gestionado para equipos que no quieran mantener infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en precision nativa (bf16/fp16): aproximadamente 8-9 GB solo para pesos, mas memoria para activaciones y el par consulta-documento; en la practica, se recomienda al menos 16-24 GB para un despliegue comodo.
- VRAM estimada en cuantizacion de 8 bits: del orden de 4-5 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: del orden de 2,5-3,5 GB para pesos.
- GPU recomendadas para produccion: A100 40/80 GB, H100, L40S o A10G para mayor throughput y batching.
- Cabe en GPU de consumo: si, en tarjetas como RTX 4090 (24 GB) en bf16; en tarjetas de 12-16 GB conviene cuantizar.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference` (segun tags), y opciones orientadas a Hanzo Cloud/`api.hanzo.ai`. No se confirma soporte explicito de vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanzoai/zen-reranker-4B | 4.021.784.576 | No disponible | Reranking / text-classification | Apache-2.0 | Hugging Face (hanzoai) |
| zenlm/zen-reranker-4B (master) | No disponible en esta ficha | No disponible | Reranking / text-classification | Apache-2.0 | Hugging Face (zenlm) |
| BGE-reranker-v2-m3 | No disponible en la informacion suministrada | No disponible | Reranking | No disponible en esta ficha | No disponible en esta ficha |

El comparativo con modelos externos de la misma categoria no puede completarse con datos verificados, ya que la informacion suministrada solo cubre el modelo canonico y esta edicion de Hanzo AI.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un finetune sobre Qwen3 y entrenado solo en ingles y chino, es esperable un rendimiento inferior en otros idiomas.
- Riesgo de alucinacion no aplica directamente al reranking como tarea de clasificacion, pero si puede producir puntuaciones mal calibradas en dominios alejados de su entrenamiento.
- La longitud maxima de entrada no esta documentada; documentos largos podrian truncarse y perder informacion relevante.
- No hay datos publicados de benchmarks, por lo que la calidad relativa frente a otros rerankers debe validarse con evaluaciones propias.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio antes de desplegar.
- Esta es una edicion derivada por finetune del checkpoint canonico `zenlm/zen-reranker-4B`, orientada a Hanzo Cloud; el comportamiento puede diferir del modelo base original.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe aun validacion comunitaria amplia.
- No se confirma soporte para despliegue en vLLM, llama.cpp u Ollama en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hanzoai/zen-reranker-4B
- Modelo canonico: https://huggingface.co/zenlm/zen-reranker-4B
- Ficheros del repositorio: https://huggingface.co/zenlm/zen-reranker-4B/tree/main
- Coleccion Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
