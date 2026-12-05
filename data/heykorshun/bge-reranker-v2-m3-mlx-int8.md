# heykorshun/bge-reranker-v2-m3-mlx-int8

## Resumen

bge-reranker-v2-m3-mlx-int8 es una version cuantizada a 8 bits del cross-encoder multilingue BAAI/bge-reranker-v2-m3, preparada por el usuario heykorshun para su ejecucion en Apple Silicon mediante MLX Swift. El modelo original lo desarrolla BAAI (Beijing Academy of Artificial Intelligence) y esta disenado para reordenar candidatos de recuperacion (reranking) y para juzgar la relevancia entre una consulta y un pasaje, devolviendo un unico logit por par (query, passage).

La aportacion de este repositorio no es arquitectonica ni de entrenamiento: se trata exclusivamente de una cuantizacion afin de 8 bits con tamano de grupo 64 aplicada sobre los pesos fp32 originales, que reduce el peso de aproximadamente 2,2 GB a 0,64 GB. El autor reporta resultados identicos a nivel de byte frente a los pesos fp32 en un benchmark interno de vinculacion de items con cuatro packs multilingues (ingles, checo y un conjunto parlamentario multilingue).

Es relevante para desarrolladores que necesitan busqueda semantica y reranking completamente en dispositivo en Macs y dispositivos Apple, sin depender de servicios en la nube, manteniendo el soporte de mas de 100 idiomas del modelo base. La contrapartida es que los pesos solo son cargables con MLX Swift: no funcionan con transformers ni con sentence-transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (BertModel con cabeza de clasificacion de secuencia, nomenclatura MLXEmbedders) |
| Parametros totales | 160.209.089 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits afin (affine), group size 64, sobre capas Linear y Embedding |
| Idiomas soportados | multilingue (100+ idiomas segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX Swift), mas quantization.json, config.json y ficheros de tokenizer |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de la familia XLM-RoBERTa que recibe un par de textos (query, passage) y produce un unico logit de relevancia; aplicando sigmoide se obtiene una puntuacion entre 0 y 1 para ordenar candidatos. La arquitectura y el entrenamiento corresponden integramente al modelo base BAAI/bge-reranker-v2-m3 (revision 953dc6f6); este repositorio no aporta cambios en pesos mas alla de la cuantizacion.

El proceso de creacion consistio en cargar los pesos fp32 originales con un BertModel de MLX Swift (nomenclatura MLXEmbedders, tras su paso de sanitize), cuantizarlos en memoria con MLXNN.quantize en modo afin de 8 bits con group size 64, y guardar los parametros cuantizados sin modificaciones en model.safetensors. El fichero quantization.json registra el esquema (bits 8, groupSize 64, mode affine) como marcador que el cargador debe comprobar antes de aplicar la cuantizacion al modulo. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Puntuacion de relevancia cross-encoder: dado un par (query, passage), devuelve un logit que, tras sigmoide, sirve como score de 0 a 1.
- Reranking de candidatos de recuperacion en pipelines RAG y busqueda semantica.
- Juicio de equivalencia tematica entre dos textos (item linking, deduplicacion, entity resolution textual).
- Soporte multilingue de mas de 100 idiomas, heredado del modelo base.
- Ejecucion completamente en dispositivo (on-device) en Apple Silicon mediante MLX Swift.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Reranking en pipelines RAG sobre Mac: tras una recuperacion inicial por embeddings, el cross-encoder reordena los 20-100 candidatos por relevancia real antes de pasarlos al LLM, con 0,64 GB de pesos que caben en memoria unificada de cualquier Mac moderno.
- Busqueda semantica local en aplicaciones de escritorio: una app macOS puede incorporar el modelo via MLX Swift para ordenar resultados de un indice local sin enviar consultas ni documentos a servidores externos.
- Deduplicacion y vinculacion de registros: comparar pares de descripciones de productos, articulos o entidades para decidir si se refieren al mismo objeto, usando el logit como score de similitud.
- Filtrado de contexto en asistentes documentales: descartar pasajes irrelevantes antes de construir el prompt, reduciendo tokens de entrada y alucinaciones en el LLM posterior.
- Procesamiento de documentacion multilingue: al heredar el soporte de 100+ idiomas, permite reranking cruzado entre consultas en un idioma y documentos en otro dentro de una misma organizacion.
- Sistemas de busqueda con requisitos de privacidad: entornos juridicos, sanitarios o financieros donde el texto no puede salir del dispositivo del usuario y se necesita un reranker de calidad razonable en local.
- Prototipado rapido en Swift: integracion directa en apps nativas de Apple sin capa Python, usando MLXEmbedders como dependencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, MTEB, BEIR, etc.) en la informacion disponible. El autor unicamente reporta una verificacion interna: en un benchmark de vinculacion de items con cuatro packs multilingues (ingles, checo y un conjunto parlamentario multilingue), los resultados con estos pesos de 8 bits fueron identicos a nivel de byte a los obtenidos con los pesos fp32 originales.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 0,64 GB de pesos; con overhead de runtime, el consumo cabe holgadamente en la memoria unificada de cualquier Mac con Apple Silicon.
- GPU recomendadas: cualquier chip de la familia M (M1, M2, M3, M4) con MLX Swift; no requiere GPU dedicada.
- Cabe en GPU de consumo: si, en todas las variantes de Apple Silicon; no es compatible con CUDA ni con GPUs NVIDIA.
- Opciones de despliegue: exclusivamente MLX Swift (libreria mlx, tag mlx-swift). No es cargable con transformers, sentence-transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| heykorshun/bge-reranker-v2-m3-mlx-int8 | 160,2 M | no disponible | safetensors MLX Swift 8-bit (0,64 GB) | Apache-2.0 | Solo Apple Silicon via MLX Swift |
| BAAI/bge-reranker-v2-m3 | 160,2 M | no disponible | safetensors fp32 (aprox. 2,2 GB) | Apache-2.0 | Modelo base; compatible con transformers y sentence-transformers |
| BAAI/bge-reranker-base | no disponible | no disponible | safetensors | Apache-2.0 | Version anterior de la familia, sin cuantizar; datos de rendimiento no disponibles en esta ficha |

La comparativa se limita a la familia BGE porque la informacion proporcionada no incluye datos de rendimiento de alternativas como Cohere Rerank o jina-reranker que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Incompatibilidad de carga: los pesos son MLX Swift, no un checkpoint de Transformers; transformers y sentence-transformers no pueden cargarlos. Para esos frameworks debe usarse el repositorio original de BAAI.
- El cargador debe aplicar quantize(model:groupSize: 64, bits: 8, mode: .affine) antes de cargar model.safetensors; omitir este paso provoca un fallo de carga o resultados incorrectos.
- Plataforma restringida a Apple Silicon; no hay soporte para CUDA, ROCm ni CPU generica.
- No es un modelo generativo: no sirve para generar texto, responder preguntas directamente ni ejecutar agentes.
- Riesgo de sesgo y alucinacion heredado del modelo base: al ser un cross-encoder de relevancia, puede puntuar alto textos plausibles pero incorrectos; no debe usarse como verificador de veracidad.
- Longitud de contexto no documentada en la informacion disponible; conviene consultar la model card de BAAI/bge-reranker-v2-m3 para confirmar el maximo de tokens por par.
- El autor no publica benchmarks estandar; la unica validacion es interna y no replicable con los datos proporcionados.
- Licencia Apache-2.0 permite uso comercial, pero la atribucion a BAAI debe mantenerse.
- Repositorio con 0 likes y 112 descargas: madurez y mantenimiento no verificables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/heykorshun/bge-reranker-v2-m3-mlx-int8
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- MLX (framework de Apple): https://github.com/ml-explore/mlx
- MLX Swift: https://github.com/ml-explore/mlx-swift
- MLXEmbedders: https://github.com/ml-explore/mlx-swift-examples
