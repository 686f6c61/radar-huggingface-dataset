# DevQuasar/zai-org.GLM-5.4-BF16-NVFP4

## Resumen

GLM-5.4 es un modelo de lenguaje multimodal (texto e imagen) desarrollado por Z.ai (zai-org), distribuido en esta ficha como cuantizacion NVFP4 en formato ModelOpt generada por DevQuasar a partir de los pesos BF16 originales. El checkpoint es un derivado "weight-only" W4A16_NVFP4 pensado especificamente para ejecutarse en Blackwell (SM12x), y la model card indica que, en el momento de su publicacion, GLM-5.4 aun no estaba integrado en vLLM main, por lo que requiere el PR abierto #77220 (rama `glm54`) y un mod especifico (`glm54-sm12x`) para GPUs DGX Spark.

La arquitectura interna es un transformer con mezcla de expertos (MoE) en capas 3-78, atencion MLA (multi-head latent attention), un indexer DSA de atencion dispersa, capas "looped" con compuertas (loop gates) y una capa MTP (multi-token prediction) para decodificacion especulativa. Incluye torre de vision de 24 capas en BF16, lo que permite entrada de imagen (hasta 4 imagenes por peticion segun la receta probada). El repo ocupa 871 GB y el checkpoint cuantizado se reparte en 60 shards que suman 428,4 GB.

Su relevancia practica radica en que demuestra que un modelo de este tamano puede servirse en un cluster de cuatro DGX Spark (GB10, 128 GB cada uno) con 262.144 tokens de contexto y 32 peticiones paralelas, con throughput agregado de hasta 62,2 tok/s. Los datos publicados son de despliegue, no de capacidades cognitivas: no hay benchmarks de MMLU, HumanEval o GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA, indexer DSA, capas looped con loop gates y capa MTP |
| Parametros totales | No disponible (el recuento del repo no esta verificado y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (segun recetas y benchmarks publicados) |
| Tipos de cuantizacion | NVFP4 (ModelOpt, W4A16_NVFP4, group-16, RTN, sin calibracion, activaciones BF16); pesos restantes en BF16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (60 shards, 428,4 GB) |

Detalle de la cuantizacion por componentes:

| Componente | Precision |
|---|---|
| Expertos enrutados (capas 3-78) y lineales densos (proyecciones MLA, expertos compartidos, MLP denso capas 0-2) | NVFP4 W4A16 |
| Embeddings, lm_head, router, norms, indexer DSA, loop gates, torre de vision | BF16 |
| Capa MTP (capa 78, decodificacion especulativa) | NVFP4, incluida en los pesos principales |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con atencion MLA (multi-head latent attention) y un indexer DSA (sparse attention) en principio disenado para atencion dispersa; la model card advierte que los kernels de atencion dispersa del PR #77220 no funcionan en DGX Spark y requieren el mod `glm54-sm12x`, que ademas corrige la cuantizacion por capa de las capas looped y de la capa MTP. Las capas 0-2 son MLP densas, mientras que las capas 3-78 contienen expertos enrutados y expertos compartidos. Existen capas "looped" (repetidas) controladas por loop gates, y una capa MTP en la posicion 78 para decodificacion especulativa. El checkpoint no incluye ni menciona detalles sobre corpus de entrenamiento, numero de tokens, composicion del dataset, ni si se aplico RLHF o DPO: esa informacion no esta disponible.

La unica informacion de entrenamiento disponible se refiere al proceso de cuantizacion: es un proceso de redondeo a lo mas cercano (RTN) por grupos de 16, sin calibracion, solo sobre pesos, con activaciones en BF16. El resultado es un checkpoint mixto donde la torre de vision (24 capas) permanece en BF16, igual que embeddings, lm_head, router, normas, indexer y loop gates. El MTP se cuantiza igual que el resto de lineales y se incluye en los shards principales, lo que exige el mod mencionado para funcionar correctamente en Spark. La model card no documenta si el modelo base fue entrenado con datos multimodales o si la torre de vision fue anadida despues.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 262.144 tokens y hasta 32 peticiones concurrentes compartiendo una unica KV cache.
- Comprension de imagenes: la torre de vision de 24 capas en BF16 acepta hasta 4 imagenes por peticion; la model card reporta respuestas correctas sobre formas geometricas, facturas, graficos de barras, texto pequeno en imagenes grandes y varias imagenes a la vez. No se ha ejecutado ningun benchmark de vision y el video no se ha probado.
- Razonamiento en matematicas y codigo: la model card reporta velocidades de decodificacion de 22,4 tok/s en matematicas y 20,7 tok/s en codigo (una peticion, 3 tokens MTP), lo que indica soporte para este tipo de tareas, aunque no se aportan metricas de calidad.
- Generacion de JSON estructurado: el tipo de texto donde se midio la velocidad mas alta (25,2 tok/s con 3 MTP), compatible con pipelines de extraccion de datos y tool calling.
- Uso de herramientas y function calling: la model card menciona que se probaron "short math, code and tool-call prompts", sin detallar esquema de herramientas ni tasas de exito.
- Decodificacion especulativa mediante MTP: 3 tokens MTP recomendados por defecto (21,5 tok/s de media en una peticion) frente a 12,3 tok/s con MTP desactivado; el barrido muestra que 4 tokens MTP da mas velocidad con un usuario (22,6 tok/s) pero degrada el throughput agregado con 4 u 8 usuarios.
- Capacidades multilingues: no disponibles. No se ha especificado la lista de idiomas ni hay evaluaciones por idioma.
- Capacidades de agente o razonamiento multi-paso: no documentadas de forma explicita, aunque el contexto de 262K y el soporte de JSON y tool-call son compatibles con ese uso.

## Casos de uso

- Atencion al cliente automatizada con memoria larga: con 262.144 tokens de contexto y KV cache de 264.371 tokens en 4-bit, el modelo puede mantener historiales extensos o bases de conocimiento inyectadas por sesion sin truncar; el coste de throughput agregado es de 62,2 tok/s con 32 usuarios simultaneos, 2,6 tok/s por usuario, adecuado para asistencia asincrona mas que para chat interactivo a alta concurrencia.
- Procesamiento de documentos con imagen en modalidad financiera o administrativa: la torre de vision acepta hasta 4 imagenes por peticion y, segun la model card, respondio correctamente a preguntas sobre una factura y un grafico de barras; un pipeline podria enviar capturas o escaneos junto con el texto de consulta y obtener JSON estructurado.
- Extraccion y validacion de JSON en etapas de ETL: es el tipo de texto con mayor velocidad de decodificacion (25,2 tok/s con 3 MTP) y la ventana de 262K permite procesar lotes de registros o documentos concatenados en una sola peticion.
- Asistente de programacion local sin salida a la nube: el checkpoint se sirve con vLLM en un cluster propio de 4 DGX Spark mediante la receta `glm-5.4-nvfp4-tp4-ring.yaml`; con 20,7 tok/s en codigo (una peticion), es util para autocompletado y explicacion de fragmentos en un entorno controlado.
- Analisis de contexto muy largo en investigacion: el tiempo hasta el primer token se degrada de 0,5-1,5 s con prompts cortos a ~12 s con 4K tokens y ~13 minutos con 257K tokens, por lo que el modelo es viable para tareas por lotes sobre documentos extensos (analisis de normativa, revision de codigo de repositorios, resumenes de contratos) que para consulta interactiva sobre ese mismo contexto.
- Prototipado multimodal sobre hardware Blackwell con presupuesto reducido: cuatro DGX Spark con RDMA 200G sin switch y ~102 GiB de pesos por nodo son una alternativa de menor coste frente a un nodo H100/B200 unico; la receta de vision `glm-5.4-nvfp4-tp4-ring-vision.yaml` ya activa el frontend Rust necesario.
- Servicio de inferencia con modo "thinking" o razonamiento multi-paso: no documentado como capacidad especifica; si el modelo base GLM-5.4 lo soporta, esta ficha no lo confirma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, MMMU u otros) en la informacion disponible. La model card lo dice explicitamente para vision ("no vision benchmark has been run"). Los unicos numeros publicados son mediciones de despliegue en 4x DGX Spark (GB10, 128 GB por nodo, TP4 sobre RDMA 200G sin switch) con 262.144 tokens de contexto. Latencia y throughput de una peticion por tipo de texto:

| Texto | 3 MTP tokens | 4 MTP tokens |
|---|---:|---:|
| Prosa | 17,8 tok/s | 17,3 tok/s |
| Codigo | 20,7 tok/s | 20,5 tok/s |
| Matematicas | 22,4 tok/s | 20,8 tok/s |
| JSON | 25,2 tok/s | 24,7 tok/s |
| Media | 21,5 tok/s | 20,8 tok/s |

Peticiones paralelas (prompts de ~510 tokens, 256 tokens de salida, arrancadas simultaneamente):

| Usuarios | Por usuario | Total | Primer token | Total con 4 MTP |
|---:|---:|---:|---:|---:|
| 1 | 13,9 tok/s | 12,8 tok/s | 1,6 s | 13,2 tok/s |
| 2 | 10,8 tok/s | 19,2 tok/s | 2,4 s | 18,5 tok/s |
| 4 | 7,4 tok/s | 25,8 tok/s | 3,9 s | 25,6 tok/s |
| 8 | 5,5 tok/s | 36,6 tok/s | 7,2 s | 32,5 tok/s |
| 16 | 3,7 tok/s | 47,1 tok/s | 12,8 s | 44,5 tok/s |
| 32 | 2,6 tok/s | 62,2 tok/s | 24,4 s | 57,8 tok/s |

Barrido de MTP (ejecuciones unicas, 128 tokens de salida): desactivado 12,3 tok/s con un usuario; 2 MTP 20,9 tok/s; 3 MTP (por defecto) 21,4 tok/s con un usuario y 24,8 tok/s con 4 usuarios; 4 MTP 22,6 tok/s con un usuario y 24,0 con 4 usuarios; 5 MTP 20,3 tok/s; 6 MTP 19,0 tok/s; 7 MTP 18,8 tok/s.

Otras metricas de servicio: primer token ~0,5-1,5 s con prompt corto, ~12 s con 4K tokens y ~13 minutos con 257K tokens; KV cache de 264.371 tokens en 4-bit (`nvfp4_ds_mla`) repartida entre los 4 nodos; ~102 GiB de pesos por nodo, con 4,0 GiB libres en el primer nodo con 32 usuarios (5,4 GiB o mas en los demas); arranque de ~6 minutos. La model card califica el conjunto como "proof of concept" y las mediciones de MTP con 128 tokens como sujetas a ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: ~102 GiB de pesos por nodo en el despliegue TP4 sobre 4x DGX Spark (128 GB por nodo), es decir, 428,4 GB de pesos en total; no se han publicado estimaciones para otras configuraciones.
- GPU recomendadas: DGX Spark (GB10, compute capability 12.1, arm64). El checkpoint es W4A16_NVFP4, por lo que el soporte nativo apunta a arquitecturas Blackwell (SM12x); no se documenta funcionamiento en A100, H100 ni en GPUs Ada.
- Cabe en GPU consumer: no disponible; ni las GPUs consumer actuales, ni las professional, aparecen en la receta publicada.
- Opciones de despliegue: vLLM con el PR #77220 (commit `f7cfc345`), imagen `devquasarai/vllm-glm54-dgx-spark:pr77220-f7cfc345-sm121`, recetas `glm-5.4-nvfp4-tp4-ring.yaml` y `glm-5.4-nvfp4-tp4-ring-vision.yaml` sobre `spark-vllm-docker`, mod obligatorio `glm54-sm12x`. Para vision se exige `VLLM_USE_RUST_FRONTEND=1`. No se menciona soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12,3-21,5 tok/s de decodificacion con un usuario segun MTP; hasta 62,2 tok/s agregados con 32 usuarios; primer token de 0,5 s a ~13 min segun longitud del prompt; arranque ~6 minutos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables dentro de la informacion proporcionada (sin parametros verificados, sin benchmarks de calidad y sin datos de licencia), por lo que no es posible elaborar una tabla comparativa fiable.

| Aspecto | Este checkpoint | Alternativas comparables |
|---|---|---|
| Parametros | No disponible | No disponible |
| Contexto | 262.144 tokens | No disponible |
| Calidad (benchmarks) | Sin datos publicados | No disponible |
| Licencia | No disponible | No disponible |
| Hardware minimo | 4x DGX Spark (GB10) | No disponible |

## Limitaciones y advertencias

- La informacion de licencia no esta disponible en la ficha; el uso comercial no puede confirmarse ni descartarse sin consultar el repositorio base `zai-org/GLM-5.4` y sus terminos.
- El modelo es un checkpoint cuantizado por un tercero (DevQuasar) con redondeo RTN sin calibracion: cabe esperar degradacion de calidad frente al BF16 original, y no se aportan evaluaciones que la cuantifiquen.
- GLM-5.4 no estaba soportado en vLLM main en el momento de la publicacion: requiere PR #77220 y la rama `glm54`, ademas del mod `glm54-sm12x` en Spark, lo que implica trazabilidad de versiones fragil para produccion.
- La model card califica el despliegue como prueba de concepto, con ejecuciones unicas y posibles efectos de ruido en el barrido de MTP.
- Con 32 usuarios el rendimiento por usuario cae a 2,6 tok/s y el primer token a 24,4 s; con 257K tokens de prompt el primer token tarda ~13 minutos, lo que descarta la interactividad en esos extremos.
- La memoria libre es ajustada: 4,0 GiB en el primer nodo con 32 usuarios.
- Capacidades de vision evaluadas solo de forma cualitativa, sin benchmark; el video no se ha probado.
- Idiomas soportados no especificados: no hay garantia de rendimiento en castellano.
- No hay informacion sobre sesgos, alineacion, tasas de alucinacion ni datos de entrenamiento; cualquier despliegue en produccion deberia validar esos aspectos por su cuenta.
- El repo pesa 871 GB frente a 428,4 GB del checkpoint util: la descarga incluye archivos adicionales no detallados en la model card.
- La model card delimita su alcance y lo califica como pruebo de concepto; no extrapolar los resultados a otros tipos de prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevQuasar/zai-org.GLM-5.4-BF16-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- PR de soporte en vLLM: https://github.com/vllm-project/vllm/pull/77220
- Recetas de despliegue: https://github.com/devquasar-ai/spark-vllm-recipes
- Receta texto (4x Spark, TP4, ring): https://github.com/devquasar-ai/spark-vllm-recipes/blob/main/recipes/4x-spark-cluster/glm-5.4-nvfp4-tp4-ring.yaml
- Receta vision: https://github.com/devquasar-ai/spark-vllm-recipes/blob/main/recipes/4x-spark-cluster/glm-5.4-nvfp4-tp4-ring-vision.yaml
- Imagen vLLM: https://hub.docker.com/r/devquasarai/vllm-glm54-dgx-spark
- Herramienta de lanzamiento: https://github.com/eugr/spark-vllm-docker
- Sitio del autor: https://devquasar.com
