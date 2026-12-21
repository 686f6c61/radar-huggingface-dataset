# mlboydaisuke/G9v3-3B-MLX-w4h8

## Resumen

G9v3-3B-MLX-w4h8 es una cuantizacion en formato MLX del modelo G9v3-3B de ai9stars, publicada por el usuario mlboydaisuke. Se trata de un modelo de generacion de texto de tipo conversacional orientado a ejecucion local en Apple Silicon, con un esquema de cuantizacion mixta: 4 bits para las capas lineales del cuerpo y 8 bits para el embedding de tokens y la cabeza de salida, con grupos de 32 pesos.

La ficha se centra en su uso dentro de edge-llm-bench, un banco de pruebas que compara runtimes solo cuando cada uno almacena cada grupo de pesos con el mismo numero de bits. Por eso esta variante replica exactamente las anchuras de cuantizacion de G9v3-3B_int4.litertlm (LiteRT) y del GGUF Q4_0-head-emb-Q8_0, lo que permite comparaciones de rendimiento equivalentes entre MLX, LiteRT y llama.cpp.

El modelo base tiene 3B parametros segun su nombre, se distribuye bajo licencia Apache-2.0 y su unico proposito documentado es servir de referencia reproducible para benchmarks de inferencia en el borde (edge). No hay informacion publicada sobre arquitectura interna, datos de entrenamiento ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta llama; detalles internos no publicados) |
| Parametros totales | 3B (segun el nombre del modelo base; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine: 4 bits (grupo 32) en capas lineales; 8 bits (grupo 32) en embedding y lm_head; bfloat16 en tensores pequenos (105, p. ej. norms) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base ai9stars/G9v3-3B: la unica referencia es la etiqueta "llama" en los metadatos de Hugging Face, que sugiere una familia basada en transformer decoder-only, pero no hay confirmacion en la model card. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica de esta variante es puramente de cuantizacion: se genero con mlx-lm 0.32.2 mediante `convert` con cuantizacion affine y un predicado personalizado que asigna 8 bits a `embed_tokens` y `lm_head` y 4 bits al resto de modulos cuantizables, siempre con group_size 32. El objetivo es igualar la huella de bits por grupo de los artefactos LiteRT y GGUF del mismo modelo base, de modo que las diferencias medidas en edge-llm-bench reflejen el runtime y no la precision de los pesos. El modelo base indica soporte de modo thinking (configurable con `enable_thinking` en la plantilla de chat), aunque no se detallan sus caracteristicas.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Modo thinking configurable mediante la plantilla de chat (`enable_thinking`), segun el ejemplo de uso de la model card.
- Ejecucion en Apple Silicon mediante mlx-lm (probado con mlx-lm 0.32.2 en un Apple M4 Max).
- Participacion en benchmarks comparativos de runtimes (edge-llm-bench).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Benchmarking de runtimes en Apple Silicon: usar esta variante junto con los artefactos LiteRT y GGUF equivalentes en edge-llm-bench para comparar throughput y latencia de MLX frente a LiteRT y llama.cpp con pesos de identica anchura por grupo.
- Prototipado local de asistentes conversacionales: ejecutar el modelo con `mlx_lm.generate` en un Mac con chip M para probar plantillas de chat y flujos de generacion de hasta 256 tokens sin depender de la nube.
- Validacion de cuantizacion mixta: servir como referencia reproducible (con el script de conversion documentado y la revision fijada del modelo base) para estudiar el impacto de 4 bits en el cuerpo frente a 8 bits en embedding y cabeza de salida.
- Integracion en pipelines de evaluacion continua: incorporar el modelo a suites de CI que midan regresiones de calidad o velocidad tras actualizaciones de mlx-lm, aprovechando el pin de version 0.32.2.
- Educacion y experimentacion con MLX: ejemplo practico de cuantizacion selectiva por modulo con `quant_predicate` en mlx-lm para desarrolladores que quieran replicar el esquema en otros modelos.
- Generacion de texto en el borde con requisitos de memoria acotados: su tamano de repo de 2.1 GB y la cuantizacion de 4/8 bits lo hacen apto para equipos Apple con memoria unificada moderada, siempre que la tarea no exija contexto largo ni multilingueismo (no documentados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que el modelo se probo con mlx-lm 0.32.2 en un Apple M4 Max y que forma parte de edge-llm-bench, sin cifras de rendimiento ni de calidad.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 2.1 GB en disco; en inferencia se requiere al menos esa cantidad de memoria unificada mas la sobrecarga de KV cache (no cuantificada en la documentacion).
- GPU recomendadas: Apple Silicon; el autor lo probo en un Apple M4 Max.
- Compatibilidad con GPU consumer NVIDIA: no disponible (formato MLX, especifico de Apple Silicon).
- Opciones de despliegue: mlx-lm 0.32.2 (comando `mlx_lm.generate` documentado); vLLM, llama.cpp, Ollama o TGI no estan soportados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| G9v3-3B-MLX-w4h8 (este) | MLX safetensors | 4 bits cuerpo / 8 bits embedding y cabeza, grupo 32 | 3B (segun nombre) | no disponible | Apache-2.0 | Variante para Apple Silicon y edge-llm-bench |
| G9v3-3B_int4.litertlm (litert-community/G9v3-3B) | LiteRT | Mismas anchuras por grupo | 3B | no disponible | Apache-2.0 (heredada del base) | Runtime LiteRT; referencia de comparacion |
| G9v3-3B-Q4_0-head-emb-Q8_0.gguf (mlboydaisuke/edge-llm-bench-files) | GGUF | Mismas anchuras por grupo | 3B | no disponible | Apache-2.0 (heredada del base) | Runtime llama.cpp; referencia de comparacion |
| ai9stars/G9v3-3B | safetensors (original) | Sin cuantizar | 3B | no disponible | Apache-2.0 | Modelo base del que derivan las tres variantes |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentacion sobre el dataset de entrenamiento.
- Riesgo de alucinacion: no evaluado; no se han publicado benchmarks de calidad.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados, por lo que no deben asumirse capacidades multilingues ni ventanas largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que el repositorio fuente no incluia archivo de licencia y que la declaracion Apache-2.0 proviene del README del modelo base en una revision concreta.
- Dependencia de version: el artefacto se genero y probo con mlx-lm 0.32.2; versiones distintas pueden alterar el comportamiento o la compatibilidad.
- Alcance limitado: es una cuantizacion de referencia para benchmarks, no un modelo afinado para produccion; no hay garantias de calidad conversacional.
- Exclusivo de Apple Silicon: el formato MLX no es portable a otras plataformas sin reconversion.
- El recuento de parametros de 3B procede del nombre del modelo base y no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/G9v3-3B-MLX-w4h8
- Modelo base: https://huggingface.co/ai9stars/G9v3-3B
- Variante LiteRT: https://huggingface.co/litert-community/G9v3-3B
- Archivos GGUF de comparacion: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
- Repositorio edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
