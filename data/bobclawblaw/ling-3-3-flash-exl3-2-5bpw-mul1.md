# BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-mul1

## Resumen

Ling-3.3-flash-EXL3-2.5bpw-mul1 es una cuantizacion de 2,5 bits por peso (bpw) del modelo `inclusionAI/Ling-3.3-flash`, publicada por el usuario BobClawblaw en Hugging Face. El modelo base es un MoE hibrido de 550.000 millones de parametros totales con torre de vision Qwen3-MoE-ViT, atencion KDA + MLA + BailingCSAIndexer, 512 expertos por capa (capas 4 a 71) y licencia MIT. Esta version concreta reduce los expertos enrutados a EXL3 2,5 bpw con codebook `mul1` (K=2.5) mientras conserva el backbone denso en FP8 E4M3 original (bloques de 128), embeddings, `lm_head` y torre de vision en BF16 sin perdida.

El checkpoint esta pensado para ejecutarse con decodificacion especulativa emparejado con el drafter oficial `inclusionAI/Ling-3.3-flash-dspark`, y esta empaquetado como un unico repositorio de 178,12 GiB (191,2 GB en el hub, 142 shards safetensors) valido tanto para CUDA SM12.1 (2x o 4x NVIDIA DGX Spark con RoCE 200 GbE, contextos de 256K) como para Metal en Apple M5 Ultra de 512 GB (contexto de 1M). Su relevancia ahora es practica: permite desplegar un MoE multimodal de 550B en hardware de escritorio o nodos pequenos de DGX Spark sin recurrir a un cluster de GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con KDA + MLA + BailingCSAIndexer y torre de vision Qwen3-MoE-ViT (`bailing_moe_v3_vl`) |
| Parametros totales | 550B (modelo base); 546B en expertos MoE enrutados en capas 4 a 71, 512 expertos por capa |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (Metal / M5 Ultra); 256K tokens en los dossiers verificados con DGX Spark |
| Tipos de cuantizacion | EXL3 2,5 bpw `mul1` (K=2.5) en expertos enrutados; FP8 E4M3 block-128 en backbone denso; BF16 sin perdida en embeddings, `lm_head` y vision |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (142 shards, 160 ficheros en total) |

## Arquitectura y entrenamiento

El modelo base `inclusionAI/Ling-3.3-flash` combina capas densas (capas 0 a 3) con un bloque MoE de 512 expertos por capa en las capas 4 a 71, acompanado de expertos compartidos, proyecciones de atencion KDA, MLA y BailingCSAIndexer, y una torre de vision Qwen3-MoE-ViT. La model card del checkpoint cuantizado no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion del repositorio es el esquema de cuantizacion mixta: los 546B de expertos enrutados se cuantizan a EXL3 2,5 bpw con codebook `mul1`, mientras el backbone oficial FP8 se mantiene literalmente para preservar la calidad. En CUDA SM12.1 el backbone FP8 se ejecuta de forma nativa; en Metal (`TF_LING_BACKBONE=bf16`) se descomprime a BF16 exacto en la carga. El checkpoint se publica con la revision de pesos fijada por SHA (`9df8bfde36be90fb848caa194cc0f3ae4c53f1cf`) y esta disenado para utilizarse con decodificacion especulativa mediante el drafter BF16 oficial `inclusionAI/Ling-3.3-flash-dspark`, tambien con licencia MIT.

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text (pipeline declarado `image-text-to-text`).
- Razonamiento de multiples pasos con contexto de hasta 1M tokens en Metal y 256K en los despliegues DGX Spark verificados.
- Procesamiento de imagenes mediante la torre de vision Qwen3-MoE-ViT incluida en el checkpoint.
- Decodificacion especulativa con el drafter DSpark oficial para reducir latencia en generacion autoregresiva.
- Ejecucion de un unico checkpoint en CUDA (2x o 4x DGX Spark con RoCE) y en Metal (Apple M5 Ultra), sin re-descargar pesos por plataforma.
- Capacidades de tool calling / function calling: no se indica de forma explicita en la informacion disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento sobre documentos extensos: con ventana de 1M tokens en M5 Ultra o 256K en DGX Spark, el modelo permite analizar corpus completos (informes, libros tecnicos, expedientes) en una sola pasada sin chunking agresivo.
- Asistentes multimodales en local: la torre de vision incluida y el pipeline `image-text-to-text` permiten construir asistentes que describen, resumen o responden preguntas sobre capturas y diagramas sin salir de infraestructura propia.
- Inferencia en nodos de escritorio: el empaquetado para 2x y 4x DGX Spark (128 GB cada uno) facilita desplegar un MoE de 550B en laboratorios o pequenos equipos con hardware relativamente asequible.
- Investigacion sobre cuantizacion: siendo un punto de referencia EXL3 2,5 bpw con backbone FP8, sirve para comparar perdida de calidad frente a FP8 sin cuantizar, FITQ 2,0 o variantes dense4bpw del mismo modelo base.
- Generacion de codigo asistida con decodificacion especulativa: el pairing con DSpark reduce latencia por token, lo que lo hace util en bucles iterativos de edicion de codigo o agentes cortos.
- Evaluacion reproducible con harness: la model card publica dossiers y recetas reproducibles (recipe-harness, 10-Question Logic Gate), utiles para validar infraestructura Metal/CUDA antes de pasar a produccion.
- Prototipado de agentes conversacionales multi-turno: soporta interacciones de chat y contextos largos, adecuado para construir prototipos de agentes en un unico nodo.

## Benchmarks y rendimiento

La model card del cuantizado no publica resultados MMLU, HumanEval ni GSM8K. Los unicos datos de rendimiento verificados son los throughput del hermano dense4bpw y los dossiers de qualificacion. Tabla de condiciones verificadas:

| Entorno | Contexto | Cache | Notas |
|---|---|---|---|
| 4x NVIDIA DGX Spark 128 GB (CUDA SM12.1, TP=4/EP=4) | 256K | 16 GiB | RoCE 200 GbE, dossier `20261228-020819-logic` |
| 2x NVIDIA DGX Spark 128 GB (CUDA SM12.1, TP=2) | 256K | 16 GiB | RoCE 200 GbE, dossier `20261228-034442-logic` |
| 1x Apple M5 Ultra 512 GB (Metal 4 NAX) | 1M | no disponible | dossier `20261226-063631-logic` |

Throughput publicado para el sibling `BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-dense4bpw`: 53,2 / 23,1 tok/s en M5 Ultra y 37,6 / 18,9 tok/s en 2x Spark. Para este checkpoint `mul1` no aparecen cifras de tok/s en la model card.

## Requisitos de hardware

- Tamano del repositorio: 191,2 GB (178,12 GiB, 142 shards safetensors).
- VRAM/RAM necesaria: aproximadamente los 178,12 GiB del checkpoint mas overhead; el autor valida configuraciones de 2x y 4x NVIDIA DGX Spark 128 GB y Apple M5 Ultra 512 GB.
- No cabe en GPUs de consumo (RTX 4090 24 GB, RTX 5090 32 GB) en configuracion completa; se requiere infraestructura de clase DGX Spark o Apple Silicon de gama alta.
- Opciones de despliegue verificadas: engine TensorFold con ramas CUDA (`feat/ling33-cuda-4xspark-perf`) y Metal; no hay referencias a vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Entornos de interconexion: RoCE 200 GbE para DGX Spark; TB5 RDMA para el baseline oficial FP8 en 2x M5 Ultra 512 GB.
- Latencia/throughput especificos de este checkpoint: no disponibles; los del hermano dense4bpw se citan en la seccion anterior.
- Decodificacion especulativa: requiere el drafter oficial `inclusionAI/Ling-3.3-flash-dspark` en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-mul1` | 550B (base) | 1M (Metal) / 256K (Spark) | EXL3 2,5 bpw + FP8 backbone | MIT | Hugging Face, 233 descargas |
| `BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-dense4bpw` | 550B (base) | no disponible | EXL3 2,5 bpw + dense 4 bpw | MIT | Hugging Face, 171,26 GiB |
| `BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw` | 550B (base) | no disponible | FITQ 2,0 2,5 bpw (`fq2p5`) | MIT | Hugging Face |
| `inclusionAI/Ling-3.3-flash` (FP8 oficial) | 550B | no disponible | FP8 lossless | MIT | Hugging Face |

Alternativas de otros autores de la misma categoria y tamano: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de tercero (`BobClawblaw`) sobre el modelo oficial `inclusionAI/Ling-3.3-flash`; conviene validar la fidelidad frente a FP8 oficial antes de produccion, especialmente con el pequeño descuento de calidad de EXL3 2,5 bpw.
- Solo se documentan resultados de qualificacion en 2x/4x DGX Spark y Apple M5 Ultra; no hay datos para otras configuraciones.
- El contexto de 1M solo se valida en M5 Ultra; en DGX Spark los dossiers verificados usan 256K.
- La cuantizacion a 2,5 bpw en expertos enrutados introduce perdida de calidad frente al FP8 sin cuantizar; el baseline oficial FP8 + DSpark esta publicado para comparacion.
- Requiere software especifico: engine TensorFold (custom_code) y `bailing_moe_v3_vl`; no hay soporte declarado en vLLM, llama.cpp ni Ollama.
- Las etiquetas de la model card mencionan speculative-decoding con DSpark; usar el drafter oficial para evitar degradacion.
- La licencia MIT del checkpoint permite uso comercial, pero el modelo base es de inclusionAI; verificar el cumplimiento de ambas fichas.
- Idiomas soportados no disponibles: no esta documentado el rendimiento multilingue.
- Riesgo de alucinacion propio de modelos generativos de gran escala; no hay datos de eval en esta ficha para cuantificarlo.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-mul1
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter oficial: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Sibling dense4bpw: https://huggingface.co/BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-dense4bpw
- Sibling FITQ 2,5 bpw: https://huggingface.co/BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw
- Sibling FITQ 2,5 bpw + dense4bpw: https://huggingface.co/BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw
- Hub de la familia Ling-3.3-flash: https://recipes.c21r.com/models/ling-3-3-flash/
- Dossier 4x DGX Spark: https://recipes.c21r.com/target/ling-33-flash-exl3-2p5bpw-dspark-4x-dgx-spark-roce/20261228-020819-logic/
- Dossier 2x DGX Spark: https://recipes.c21r.com/target/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/20261228-034442-logic/
- Dossier 1x M5 Ultra: https://recipes.c21r.com/target/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/20261226-063631-logic/
- Baseline oficial FP8 + DSpark: https://recipes.c21r.com/target/ling-33-flash-fp8-dspark-2x-m5-ultra-rdma/
- Receta GitHub 2x/4x DGX Spark: https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-2x-dgx-sparks
- Receta GitHub M5 Ultra: https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-m5-ultra
- Engine TensorFold rama CUDA: https://github.com/cantkow/TensorFold/tree/feat/ling33-cuda-4xspark-perf
- PR CUDA #12050: https://github.com/ashhart/TensorFold/pull/12050
- PR Metal #12052: https://github.com/ashhart/TensorFold/pull/12052
- 10-Question Logic Gate: https://recipes.c21r.com/logic/ling-33-flash-exl3-2p5bpw-dspark-4x-dgx-spark-roce/
- Demos WebGL2: https://recipes.c21r.com/modalities/demos/
