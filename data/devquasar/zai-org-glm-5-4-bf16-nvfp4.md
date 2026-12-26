# DevQuasar/zai-org.GLM-5.4-BF16-NVFP4

## Resumen

DevQuasar/zai-org.GLM-5.4-BF16-NVFP4 es un checkpoint cuantizado en formato NVFP4 (ModelOpt) del modelo zai-org/GLM-5.4-BF16, publicado por el usuario DevQuasar el 25 de diciembre de 2026. El modelo base GLM-5.4 pertenece a la familia GLM de Z.ai (zai-org) y se distribuye para generacion de texto y conversacion, con arquitectura etiquetada como `glm_loop` en Hugging Face. El repositorio ocupa 442,6 GB repartidos en 60 shards en formato safetensors, lo que refleja que buena parte del modelo (embeddings, router, normas, indexador DSA, puertas de loop, torre de vision y capa MTP 78) permanece en BF16 mientras que el resto se cuantiza a NVFP4.

La relevancia de esta publicacion es eminentemente practica: no es un modelo nuevo, sino una receta de cuantizacion y despliegue para hacer correr un modelo de gran tamano en hardware Blackwell (SM12x), concretamente cuatro DGX Spark (GB10, 128 GB cada uno) en paralelo de tensores 4 unidos por un anillo RDMA de 200G sin switch. La model card advierte de que el soporte de GLM-5.4 no esta todavia en la rama principal de vLLM y que se requiere el PR #77220 (rama `glm54`), ademas de un mod especifico (`glm54-sm12x`) para corregir la lectura de los tensores `weight_scale` almacenados como `U8`. La licencia y los idiomas soportados no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `glm_loop` (transformer con capas en bucle, MLA en atencion y DSA); turre de vision y capa MTP 78 presentes |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE, aunque la model card menciona "routed experts" y "shared experts", lo que sugiere arquitectura MoE) |
| Longitud de contexto | 262.144 tokens (configurados en la receta de 4x DGX Spark) |
| Tipos de cuantizacion | NVFP4 group-16 RTN, weight-only (`W4A16_NVFP4`, sin calibrar, activaciones BF16); parte del modelo en BF16; KV cache 4-bit (`nvfp4_ds_mla`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (60 shards, 442,6 GB); metadatos ModelOpt en `config.json` y `hf_quant_config.json` |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base zai-org/GLM-5.4, etiquetada como `glm_loop`, con atencion MLA y un mecanismo DSA (indexador incluido). La cuantizacion se aplica con ModelOpt en precision mixta: los expertos enrutados (capas 3 a 77) y las linears densas (proyecciones MLA, expertos compartidos y capas MLP densas 0 a 2) se cuantizan a NVFP4 group-16 RTN en modo weight-only (`W4A16_NVFP4`, sin calibrar, activaciones en BF16), mientras que los embeddings y `lm_head`, el router, las normas, el indexador DSA, las puertas de loop, la torre de vision y la capa MTP 78 se mantienen en BF16. El mapa de capas de precision mixta se publica en `config.json` y `hf_quant_config.json`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Destaca un caveat tecnico importante: los tensores `weight_scale` estan almacenados con dtype `U8` en lugar de `F8_E4M3`; los bytes son correctos, pero vLLM los interpreta como numeros planos y produce salida incoherente, por lo que es obligatorio cargar el checkpoint con el mod `glm54-sm12x` (que los lee como FP8) o reetiquetar esos tensores manualmente. Ademas, la receta de despliegue es solo texto y no incluye decodificacion especulativa MTP.

## Capacidades

- Generacion de texto y conversacion multirrurno en el pipeline `text-generation`.
- Razonamiento en tareas cortas de matematicas, codigo y llamadas a herramientas: la model card indica que las respuestas a prompts cortos de matematicas, codigo y tool-call fueron correctas en pruebas manuales.
- Recuperacion de informacion en contexto largo: se encontraron las 3 hechos ocultos en prompts de 4K, 16K, 60K y 257K tokens.
- Arquitectura con torre de vision presente en BF16, lo que sugiere capacidad multimodal, aunque la receta de despliegue publicada es solo texto y no se detallan tareas de vision.
- Soporte de expertos enrutados y expertos compartidos (indicativo de arquitectura MoE), aunque no se especifican los parametros activos.
- Capa MTP (Multi-Token Prediction) presente en BF16, aunque la receta de despliegue no activa la decodificacion especulativa.
- No se detallan capacidades multilingues ni de tool calling/function calling mas alla de la mencion a prompts de tool-call.

## Casos de uso

- Despliegue de inferencia de gran modelo en un cluster de 4 DGX Spark: la receta `glm-5.4-nvfp4-tp4-ring.yaml` permite servir el modelo con tensor parallelism 4 sobre un anillo RDMA de 200G sin switch, pensado para entornos con hardware GB10 y no con GPUs de datacenter tradicionales.
- Procesamiento de documentos y analisis de contexto largo: con 262.144 tokens de contexto configurados y recuperacion verificada de hechos en prompts de hasta 257K tokens, es apto para tareas de resumen o preguntas sobre documentos extensos en una sola peticion.
- Prototipado de agentes y razonamiento multi-paso en laboratorio: la model card confirma respuestas correctas en prompts de tool-call, aunque sin datos de benchmark, por lo que es adecuado para pruebas exploratorias y no para produccion sin validacion previa.
- Asistencia de codigo y matematicas en entornos aislados: la receta ha demostrado respuestas correctas en prompts cortos de codigo y matematicas, lo que permite usarlo en validaciones internas de calidad.
- Investigacion sobre cuantizacion NVFP4 en Blackwell: el checkpoint y sus scripts sirven como referencia para estudiar cuantizacion weight-only W4A16 con ModelOpt en hardware SM12x, incluyendo la gestion de precision mixta y el parcheo de tensores `weight_scale`.
- Evaluacion de despliegue con vLLM sobre ARM64 y compute capability 12.1: la imagen `devquasarai/vllm-glm54-dgx-spark:pr77220-f7cfc345-sm121` permite validar la integracion del PR #77220 y del mod `glm54-sm12x` antes de que el soporte llegue a la rama principal.
- Benchmarking comparativo de latencia y throughput en configuraciones de contexto reducido: la receta incluye una opcion de 16K de contexto con 9,8 tok/s y ~615 tok/s de procesamiento de prompt y 2 peticiones simultaneas, util para medir rendimiento en escenarios de prompt corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha ejecutado ningun benchmark de calidad y que la receta es una prueba de concepto.

Datos de rendimiento medidos en diciembre de 2026 sobre la receta de 4x DGX Spark (TP4, anillo RDMA 200G):

| Metrica | Valor |
|---|---|
| Decode, una peticion | 8,5-9,0 tok/s |
| Time to first token, prompt corto | ~0,5-0,9 s |
| Time to first token, 4K tokens | ~10 s |
| Time to first token, 15K tokens | ~39 s |
| Time to first token, 257K tokens | ~12,5 min |
| Contexto configurado | 262.144 tokens, 1 peticion a la vez |
| KV cache | 268.580 tokens, 4-bit (`nvfp4_ds_mla`), repartida en 4 Sparks |
| Memoria por Spark | 100,4 GiB de pesos; 2,6 GiB libres en el primer nodo en el punto minimo, 3,3 GiB o mas en el resto |
| Arranque | ~6 minutos |
| Opcion de 16K de contexto | 9,8 tok/s decode, ~615 tok/s de procesamiento de prompt, 2 peticiones simultaneas |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa 442,6 GB en disco; en la receta TP4 se reparte en 100,4 GiB de pesos por Spark (4x DGX Spark, GB10, 128 GB cada uno).
- GPU recomendadas: hardware Blackwell SM12x; la receta publicada se ha medido en 4 DGX Spark (GB10) con tensor parallelism 4 y anillo RDMA de 200G sin switch.
- No cabe en GPU de consumo: el tamano del checkpoint (442,6 GB) y la memoria por nodo (100,4 GiB) impiden su ejecucion en GPUs consumer como RTX 4090.
- Opciones de despliegue: vLLM con la imagen `devquasarai/vllm-glm54-dgx-spark:pr77220-f7cfc345-sm121` (ARM64, compute capability 12.1) y el mod obligatorio `glm54-sm12x`; receta `glm-5.4-nvfp4-tp4-ring.yaml` para `spark-vllm-docker`. Es necesario el PR #77220 de vLLM (rama `glm54`), ya que GLM-5.4 no esta en la rama principal.
- Latencia y throughput estimados: 8,5-9,0 tok/s en decode y TTFT de ~0,5-0,9 s en prompt corto, ~10 s a 4K, ~39 s a 15K y ~12,5 min a 257K tokens; en la configuracion de 16K de contexto, 9,8 tok/s y ~615 tok/s de procesamiento de prompt con 2 peticiones concurrentes.
- Arranque: ~6 minutos. Sin decodificacion especulativa MTP en la receta publicada.
- Requiere el mod `glm54-sm12x` para leer los tensores `weight_scale` como FP8; sin el, vLLM produce salida incoherente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevQuasar/zai-org.GLM-5.4-BF16-NVFP4 (este) | No disponible | 262.144 tokens (receta) | 8,5-9,0 tok/s decode en 4x DGX Spark; sin benchmarks de calidad | No disponible | Hugging Face; requiere vLLM PR #77220 y mod `glm54-sm12x` |
| zai-org/GLM-5.4-BF16 (base) | No disponible | No disponible en la informacion | No disponible | No disponible | Hugging Face |
| zai-org/GLM-5.4 (base) | No disponible | No disponible en la informacion | No disponible | No disponible | Hugging Face |
| tonyd2wild/glm-5.4-int4-int8mix-4x-dgx-spark | No disponible | No disponible | No disponible | Apache-2.0 (segun la model card, kernels de atencion) | GitHub |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoria; los modelos comparables encontrados en la informacion proporcionada son variantes del mismo GLM-5.4 o recetas de despliegue sobre el mismo hardware.

## Limitaciones y advertencias

- Licencia no declarada en la informacion disponible: no se puede confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base zai-org/GLM-5.4-BF16 antes de cualquier uso en produccion.
- Riesgo de salida incoherente si se carga sin el mod `glm54-sm12x`: los tensores `weight_scale` estan almacenados como `U8` en lugar de `F8_E4M3`, y vLLM, al convertirlos como numeros planos, genera texto sin sentido. Es imprescindible usar el mod o reetiquetar los tensores.
- Soporte de vLLM no integrado en la rama principal: requiere el PR #77220 (rama `glm54`); el checkpoint no funcionara con versiones estandar de vLLM.
- La receta es una prueba de concepto sin benchmarks de calidad; las pruebas manuales se limitaron a prompts cortos de matematicas, codigo y tool-call, y a recuperacion de hechos en contexto largo.
- La receta publicada es solo texto, sin decodificacion especulativa MTP, pese a que el modelo incluye la capa MTP 78 en BF16; el rendimiento puede mejorar cuando se active.
- Contexto configurado de 262.144 tokens con una sola peticion concurrente en la receta principal; la concurrencia solo se permite en la configuracion reducida de 16K.
- TTFT muy alto en contextos largos: ~12,5 minutos a 257K tokens, lo que hace inviable el uso interactivo en esos tamanos de prompt.
- Margen de memoria minimo en el primer nodo (2,6 GiB libres en el punto mas bajo), lo que deja poco espacio para picos o para cargas adicionales.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni calidad comparada con el modelo base; todo ello requiere evaluacion propia.
- Requiere hardware Blackwell SM12x (DGX Spark GB10); no se ha validado en GPUs de datacenter tipo A100 o H100 en la informacion disponible.
- Los kernels de atencion para Spark del mod provienen de `tonyd2wild/glm-5.4-int4-int8mix-4x-dgx-spark` (Apache-2.0), lo que introduce una dependencia externa a mantener.

## Enlaces

- Hugging Face: https://huggingface.co/DevQuasar/zai-org.GLM-5.4-BF16-NVFP4
- Modelo base (BF16): https://huggingface.co/zai-org/GLM-5.4-BF16
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- PR de vLLM #77220 (rama `glm54`): https://github.com/vllm-project/vllm/pull/77220
- Mod `glm54-sm12x`: https://github.com/devquasar-ai/spark-vllm-recipes/tree/main/mods/glm54-sm12x
- Receta `glm-5.4-nvfp4-tp4-ring.yaml`: https://github.com/devquasar-ai/spark-vllm-recipes/blob/main/recipes/4x-spark-cluster/glm-5.4-nvfp4-tp4-ring.yaml
- Repositorio `spark-vllm-recipes`: https://github.com/devquasar-ai/spark-vllm-recipes
- `spark-vllm-docker`: https://github.com/eugr/spark-vllm-docker
- Imagen Docker: https://hub.docker.com/r/devquasarai/vllm-glm54-dgx-spark
- Kernels de atencion para DGX Spark: https://github.com/tonyd2wild/glm-5.4-int4-int8mix-4x-dgx-spark
- Sitio del autor: https://devquasar.com
