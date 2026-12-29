# DevQuasar/zai-org.GLM-5.4-NVFP4

## Resumen

GLM-5.4-NVFP4 es un checkpoint cuantizado del modelo GLM-5.4 de zai-org (Zhipu AI) en formato NVFP4 (ModelOpt), publicado por DevQuasar el 25 de diciembre de 2026. El modelo original es multimodal de tipo image-text-to-text, con arquitectura `glm_loop`, atencion MLA, una capa MTP (multi-token prediction) para decodificacion especulativa y tower de vision de 24 capas. La cuantizacion reduce pesos a 4 bits con activaciones BF16 (`W4A16_NVFP4`, group-16 RTN sin calibracion) y entrega 60 shards por un total de 428,4 GB.

El checkpoint esta disenado para desplegarse en vLLM sobre GPUs Blackwell (SM12x), concretamente sobre un cluster de cuatro DGX Spark (GB10, 128 GB cada uno) conectados en anillo RDMA 200G sin switch. La model card documenta una ventana de contexto de 262.144 tokens, hasta 32 peticiones en paralelo, y un throughput de 12,8 tokens/s totales (un usuario) hasta 62,2 tokens/s (32 usuarios). La cuantizacion mantiene en BF16 embeddings, lm_head, router, normas, el indexer DSA, las loop gates y el encoder de vision.

Es relevante ahora porque demuestra que un modelo de esta escala puede servirse en hardware de escritorio/cluster compacto (cuatro DGX Spark) gracias a la cuantizacion NVFP4 combinada con MLA y decodificacion especulativa (MTP), aunque requiere soporte no oficial de vLLM (PR #77220) y una imagen Docker concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `glm_loop`, transformer con atencion MLA, capas MTP (multi-token prediction), encoder de vision de 24 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (solo se documentan expertos enrutados en capas 3-78, lo que sugiere MoE, pero no se especifica conteo) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (ModelOpt `W4A16_NVFP4`, group-16 RTN, solo pesos, activaciones BF16); KV cache 4-bit (`nvfp4_ds_mla`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (60 shards, 428,4 GB) con `config.json` y `hf_quant_config.json` (mapa de precision mixta ModelOpt) |

## Arquitectura y entrenamiento

El checkpoint deriva de `zai-org/GLM-5.4` (version BF16). La arquitectura `glm_loop` emplea atencion MLA (multi-head latent attention), una combinacion de expertos enrutados (capas 3-78) con expertos compartidos y MLP denso en las capas 0-2, un indexer DSA (atención dispersa) y un modulo MTP para decodificacion especulativa. El tower de vision tiene 24 capas y se mantiene en BF16.

La cuantizacion se aplica con ModelOpt en esquema mixto: expertos enrutados y lineales densos (proyecciones MLA, expertos compartidos, MLP de capas 0-2) pasan a NVFP4 group-16 RTN; embeddings, lm_head, router, normas, indexer DSA, loop gates, tower de vision y capa MTP permanecen en BF16. No hay informacion sobre el corpus de entrenamiento, volumen de tokens, composicion del dataset, ni si se aplico RLHF o DPO. No hay informacion sobre innovaciones adicionales mas alla del soporte MTP y la cuantizacion.

## Capacidades

- Generacion de texto y conversaciones multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento y resolucion de problemas (la model card menciona prompts de matematicas y codigo evaluados).
- Comprension de imagenes: entrada `image_url`, hasta cuatro imagenes por peticion en el despliegue documentado.
- Lectura de texto pequeno en imagenes, facturas, graficos de barras y preguntas sobre formas (verificado manualmente por el autor; sin benchmarks de vision).
- Tool calling y function calling: la model card menciona prompts de tool-call probados.
- Decodificacion especulativa mediante MTP (hasta 3 tokens MTP por defecto, con barrido de 2 a 7).
- Multilingue: no disponible (no se docum entan idiomas soportados).

## Casos de uso

- Atencion al cliente multilingue y multi-turno: la ventana de 262.144 tokens permite mantener historiales extensos o documentacion de producto en contexto sin recortes, y la cuantizacion permite servir hasta 32 conversaciones concurrentes en cuatro DGX Spark.
- Analisis de documentos con imagenes: facturas, graficos y capturas con texto pequeno. El tower de vision en BF16 permite hasta 4 imagenes por peticion, adecuado para extraccion estructurada y revision documental.
- Generacion y revision de codigo asistida: la model card reporta 20,7 tokens/s en texto de codigo a un usuario y soporte de tool calling, util en asistentes de IDE o pipelines de revision.
- Razonamiento matematico y resolucion de problemas: 22,4 tokens/s en prompts de matematicas a un usuario; util para tutoria o verificacion de calculos.
- Generacion de JSON estructurado: 25,2 tokens/s en salida JSON, el formato mas rapido medido, adecuado para APIs que consumen respuestas estructuradas.
- Procesamiento de prompts largos: 257.000 tokens consumen unos 13 minutos hasta el primer token, con lo que tareas por lotes sobre documentos extensos o repositorios completos son viables aunque no interactivas.
- Despliegue on-premise en cluster compacto: cuatro DGX Spark con RDMA 200G permiten servir un modelo de este tamano sin centro de datos, con 262.144 tokens de KV cache en 4 bits repartida entre nodos.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) del checkpoint cuantizado. Los datos disponibles son mediciones de inferencia en cuatro DGX Spark con contexto de 262.144 tokens y 3 tokens MTP por defecto.

Peticiones en paralelo (prompts de ~510 tokens, 256 tokens de salida):

| Usuarios | Por usuario (tok/s) | Total (tok/s) | Primer token (s) |
|---:|---:|---:|---:|
| 1 | 13,9 | 12,8 | 1,6 |
| 2 | 10,8 | 19,2 | 2,4 |
| 4 | 7,4 | 25,8 | 3,9 |
| 8 | 5,5 | 36,6 | 7,2 |
| 16 | 3,7 | 47,1 | 12,8 |
| 32 | 2,6 | 62,2 | 24,4 |

Un usuario, por tipo de texto (velocidad de decodificacion media):

| Texto | 3 tokens MTP (tok/s) | 4 tokens MTP (tok/s) |
|---|---:|---:|
| Prosa | 17,8 | 17,3 |
| Codigo | 20,7 | 20,5 |
| Matematicas | 22,4 | 20,8 |
| JSON | 25,2 | 24,7 |
| **Media** | **21,5** | **20,8** |

Barrido de MTP (un usuario, media; 4 y 8 usuarios medidos en total): off 12,3 tok/s; 2 tokens 20,9; 3 (por defecto) 21,4; 4 22,6; 5 20,3; 6 19,0; 7 18,8. El autor advierte de que las diferencias pequenas pueden ser ruido.

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~102 GiB de pesos por Spark en el despliegue de cuatro nodos (repartidos mediante tensor parallelism 4). El repo completo ocupa 871,0 GB, pero el checkpoint cuantizado produce 60 shards de 428,4 GB.
- GPU recomendadas: cuatro DGX Spark (GB10, 128 GB, compute capability 12.1) conectados con RDMA 200G; el checkpoint requiere GPUs Blackwell (SM12x) para NVFP4.
- No cabe en una unica GPU consumer; el despliegue probado ocupa cuatro nodos con 102 GiB de pesos por nodo. Memoria libre minima: 4,0 GiB en el primer nodo con 32 usuarios concurrentes, 5,4 GiB o mas en los demas.
- Opciones de despliegue: vLLM con el PR #77220 (rama `glm54`) y la imagen Docker `devquasarai/vllm-glm54-dgx-spark:pr77220-f7cfc345-sm121`; receta `glm-5.4-nvfp4-tp4-ring.yaml` para spark-vllm-docker. La entrada de imagen requiere `VLLM_USE_RUST_FRONTEND=1`.
- Latencia: primer token de ~0,5-1,5 s con prompt corto, ~12 s con 4K tokens y ~13 min con 257K tokens.
- Throughput: 21,5 tok/s de media a un usuario; 62,2 tok/s totales con 32 usuarios. Arranque: ~6 minutos.
- KV cache: 264.371 tokens en 4 bits (`nvfp4_ds_mla`) repartida entre los cuatro Sparks.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-NVFP4 (DevQuasar) | no disponible | 262.144 | 21,5 tok/s (1 usuario, 4 DGX Spark) | no disponible | Hugging Face, 60 shards |
| GLM-5.4 / GLM-5.4-BF16 (zai-org) | no disponible | no disponible en esta ficha | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere soporte no incluido en vLLM main: el PR #77220 (rama `glm54`) y una imagen Docker concreta; no es un despliegue estandar.
- Destinado a GPUs Blackwell (SM12x); los kernels de atencion dispersa del PR no soportan DGX Spark sin el mod `glm54-sm12x`.
- La cuantizacion NVFP4 de 4 bits con activaciones BF16 puede degradar calidad frente al modelo BF16 original; no hay evaluaciones publicadas de la perdida de calidad.
- La model card no documenta idiomas soportados ni licencia; no se puede confirmar el uso comercial.
- El autor describe el despliegue como prueba de concepto; las pruebas de vision son manuales, sin benchmarks y sin test de video.
- Rendimiento modesto por usuario (13,9 tok/s a un usuario; 2,6 tok/s con 32 usuarios) y primer token de hasta 13 minutos con 257K tokens.
- Riesgo de alucinacion inherente a modelos generativos; no se documentan mitigaciones.
- Los datos de parametros totales y activos no se verifican; el tamano del repo no debe usarse para inferir el numero de parametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevQuasar/zai-org.GLM-5.4-NVFP4
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- PR de vLLM #77220: https://github.com/vllm-project/vllm/pull/77220
- Receta sin vision: https://github.com/devquasar-ai/spark-vllm-recipes/blob/main/recipes/4x-spark-cluster/glm-5.4-nvfp4-tp4-ring.yaml
- Receta con vision: https://github.com/devquasar-ai/spark-vllm-recipes/blob/main/recipes/4x-spark-cluster/glm-5.4-nvfp4-tp4-ring-vision.yaml
- Repositorio de recetas: https://github.com/devquasar-ai/spark-vllm-recipes
- spark-vllm-docker: https://github.com/eugr/spark-vllm-docker
- Imagen Docker vLLM: https://hub.docker.com/r/devquasarai/vllm-glm54-dgx-spark
- Web del autor: https://devquasar.com
