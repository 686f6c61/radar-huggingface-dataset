# BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw

## Resumen

Ling-3.3-flash-FITQ2-2.5bpw es una cuantizacion de 2,5 bits por peso del modelo inclusionAI/Ling-3.3-flash, un MoE multimodal de 550.000 millones de parametros totales con vision, publicado por el usuario BobClawblaw bajo licencia MIT. El checkpoint resultante ocupa 178,01 GiB en 142 shards safetensors y esta disenado para ejecutarse tanto en CUDA (2x o 4x NVIDIA DGX Spark) como en Apple Silicon (M5 Ultra de 512 GB).

La propuesta tecnica es mixta: los 546.000 millones de parametros de expertos enrutados (capas 4 a 71, 512 expertos por capa) se cuantizan a FITQ 2.0 2,5 bpw con trellis y manifiesto firmado, mientras que la columna vertebral densa (capas 0 a 3, proyecciones de atencion KDA/MLA/CSA, Indice BailingCSAIndexer y expertos compartidos) se conserva en FP8 E4M3 en bloques de 128, las embeddings, el lm_head y la torre de vision Qwen3-MoE-ViT quedan en BF16 sin perdida.

Su relevancia radica en que unifica un unico checkpoint de 178 GiB para plataformas CUDA y Metal, admitiendo ventanas de hasta 1M de tokens en M5 Ultra y 256K con 16 GiB de cache en DGX Spark, y se acompana del drafter oficial DSpark (MIT) para decodificacion especulativa. El modelo base emplea una arquitectura hibrida KDA + MLA + BailingCSAIndexer + MoE, con torre de vision y soporte de image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bailing MoE v3 VL: hibrida KDA + MLA + BailingCSAIndexer, 512 expertos MoE por capa (capas 4..71) y torre de vision Qwen3-MoE-ViT |
| Parametros totales | 550.000 millones en el modelo base; 59.878.644.592 reportados en metadatos del Hub para este checkpoint |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M de tokens en Apple M5 Ultra; 256K en 2x/4x DGX Spark |
| Tipos de cuantizacion | FITQ 2.0 2,5 bpw (`fq2p5`, trellis); backbone denso en FP8 E4M3 block-128; embeddings, lm_head y torre de vision en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (142 shards, 162 archivos, 191,1 GB de repo) |

## Arquitectura y entrenamiento

El modelo base Ling-3.3-flash combina atencion KDA, atencion MLA y BailingCSAIndexer dentro de una arquitectura MoE con 512 expertos por capa en las capas 4 a 71. La torre de vision Qwen3-MoE-ViT aporta capacidades multimodales de image-text-to-text. La cuantizacion FITQ 2.0 emplea una representacion trellis con un `fitq_manifest.json` firmado criptograficamente y se aplica exclusivamente a los expertos enrutados cuantizados desde el FP8 oficial sin perdida de inclusionAI (revision `dc830a57e4d0`).

La revision de pesos fijada es `82d36bfa6711343debc5cc8e326954f05d8c3560`. El checkpoint se alinea con el drafter oficial DSpark (`inclusionAI/Ling-3.3-flash-dspark`, licencia MIT) para decodificacion especulativa. En CUDA SM12.1 la columna vertebral FP8 se ejecuta de forma nativa con Tensor Core FITQ2 MMA en prefill sobre 2x o 4x DGX Spark con TP/EP y RoCE 200 GbE; en Metal, la variable `TF_LING_BACKBONE=bf16` provoca la descompresion exacta a BF16 del backbone FP8 en el momento de carga. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineamiento (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con soporte de modo thinking mediante etiquetas think en el modelo base.
- Comprension multimodal image-text-to-text: entrada de imagenes y texto combinados mediante la torre de vision Qwen3-MoE-ViT.
- Contexto largo: 1M de tokens en Apple M5 Ultra y 256K con 16 GiB de cache en DGX Spark.
- Decodificacion especulativa mediante el drafter oficial DSpark, que acelera la generacion.
- Capacidades de codigo y matematicas existentes por herencia del modelo base, sin datos especificos verificados en esta ficha.
- Ejecucion multiplataforma desde un unico checkpoint: CUDA SM12.1 y Apple Silicon Metal 4 NAX.
- Soporte de agentes y tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos y libros tecnicos: la ventana de hasta 1M de tokens en M5 Ultra permite cargar el documento completo sin troceado, manteniendo coherencia entre secciones lejanas.
- Atencion al cliente multimodal multi-turno: el pipeline image-text-to-text admite capturas de pantalla o fotos del usuario junto con texto, y los 256K de contexto en DGX Spark absorben historiales largos de conversacion.
- Procesamiento distribuido en cluster modesto: con 2x o 4x DGX Spark con RoCE 200 GbE se puede servir el modelo en produccion interna sin acceder a GPU de centro de datos de mayor gama.
- Despliegue en estacion de trabajo Apple Silicon: en un M5 Ultra de 512 GB se obtiene la configuracion de mayor contexto (1M) y el modelo completo cabe junto al drafter DSpark.
- Generacion asistida con baja latencia: el uso conjunto con el drafter oficial DSpark reduce el coste por token en tareas de generacion autoregresiva repetitiva como resumenes o clasificacion de grandes volumenes.
- Experimentacion e investigacion en cuantizacion: el checkpoint expone una combinacion de esquemas (FITQ 2,5 bpw + FP8 block-128 + BF16) que sirve como estudio comparativo frente a FP8 sin perdida y a variantes EXL3 del mismo modelo.
- Evaluacion de razonamiento multimodal en entornos acotados: los kits de prueba "10-Question Logic Gate" publicados por el autor ofrecen una comprobacion rapida de calidad de la cuantizacion antes de adoptarla en un pipeline.

## Benchmarks y rendimiento

Datos verificados por el autor dentro del repo (no se han publicado resultados de MMLU, HumanEval u otros benchmarks estandar en la informacion disponible):

| Metrica | 4x DGX Spark (TP=4/EP=4) | 2x DGX Spark (TP=2/EP=2) | 1x M5 Ultra 512 GB | FP8 oficial + DSpark (2x M5 Ultra RDMA) |
|---|---|---|---|---|
| Contexto admitido | 256K | 256K | 1M | no disponible |
| Cache | 16 GiB | no disponible | no disponible | no disponible |
| Throughput | no disponible | 456,5 tok/s en prefill 32K (hermano dense4bpw) | no disponible | no disponible |
| Precisión GSM8K | no disponible | no disponible | 50/50 (hermano dense4bpw) | no disponible |

El dato de 456,5 tok/s de prefill 32K y el 50/50 en GSM8K corresponden al checkpoint hermano `BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw`, no directamente a este repositorio.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 178,01 GiB de pesos, mas 16 GiB de cache en DGX Spark; el descargable completo del repo son 191,1 GB (142 shards).
- Configuraciones verificadas: 4x NVIDIA DGX Spark 128 GB (CUDA SM12.1, TP=4/EP=4, RoCE 200 GbE), 2x NVIDIA DGX Spark (TP=2/EP=2, RoCE 200 GbE) y 1x Apple M5 Ultra 512 GB con Metal 4 NAX.
- No cabe en GPU consumer: una RTX 4090 (24 GB) o similar no puede alojar 178 GiB de pesos, ni siquiera parcialmente con esta cuantizacion.
- Opciones de despliegue: TensorFold (fork del autor con soporte CUDA SM12.1 para DGX Spark y Metal para Apple Silicon), con recetas en GitHub. No se documenta vLLM, llama.cpp, Ollama ni TGI para este checkpoint en la informacion disponible.
- Latencia y throughput: sin valores publicados para este checkpoint concreto; el hermano dense4bpw declara 456,5 tok/s de prefill a 32K en 2x Spark.
- Se recomienda disponer del drafter oficial `inclusionAI/Ling-3.3-flash-dspark` (MIT) para activar decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-FITQ2-2.5bpw (este) | 550B base (59,88B en metadatos Hub) | 1M / 256K segun plataforma | FITQ 2,5 bpw + FP8 block-128 + BF16 | MIT | Hugging Face, 232 descargas |
| Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw | Mismo base | 1M / 256K | FITQ 2,5 bpw + secciones densas a 4 bpw | MIT | Hugging Face (hermano) |
| Ling-3.3-flash-EXL3-2.5bpw-mul1 | Mismo base | no disponible | EXL3 2,5 bpw | MIT | Hugging Face (hermano) |
| inclusionAI/Ling-3.3-flash (base FP8) | 550B totales | no disponible en esta ficha | FP8 sin perdida | MIT | Hugging Face (oficial) |

Los tres hermanos y el modelo base comparten licencia MIT y arquitectura; las diferencias son el esquema de cuantizacion y el perfil de precision del backbone. No se dispone de benchmarks comparativos oficiales entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion FITQ 2,5 bpw degrada la fidelidad de los expertos enrutados; el 50/50 en GSM8K del hermano dense4bpw apunta a que las variantes agresivas pueden perder exactitud en tareas matematicas duras.
- No se han publicado evaluaciones independientes de MMLU, HumanEval ni otros benchmarks para este checkpoint; la validacion del autor se limita a kits de "10-Question Logic Gate".
- Requiere infraestructura no convencional: 2x/4x DGX Spark o un M5 Ultra de 512 GB; no es viable en una GPU consumer.
- Depende de un motor especifico (TensorFold con soporte CUDA SM12.1 y Metal 4 NAX) y no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- El modelo incluye codigo custom (`custom_code`) en el Hub, lo que anade superficie de riesgo de suministro y obliga a auditar el codigo antes de ejecutarlo en produccion.
- No hay informacion sobre idiomas cubiertos, sesgos del modelo base ni tasa de alucinacion del mismo.
- La licencia MIT cubre el checkpoint y el modelo base, pero el uso comercial debe revisarse tambien contra la licencia del drafter DSpark y del modelo inclusionAI original.
- Los parametros activos del MoE no se publican en esta ficha; para planificar capacidad de inferencia conviene consultarlos en la ficha oficial del modelo base.
- El repo de 191,1 GB y la publicacion reciente (diciembre de 2026) implican un ecosistema joven: recetas, issues y soporte pueden cambiar con frecuencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter oficial DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Repo hermano dense4bpw: https://huggingface.co/BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw
- Repo hermano EXL3 2,5 bpw: https://huggingface.co/BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-mul1
- Repo hermano EXL3 2,5 bpw + dense4bpw: https://huggingface.co/BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-dense4bpw
- Hub de la familia Ling-3.3-flash: https://recipes.c21r.com/models/ling-3-3-flash/
- Demos WebGL2: https://recipes.c21r.com/modalities/demos/
- Demos 3D voxels: https://recipes.c21r.com/modalities/voxel/
- Juegos 3D Torchlight Depths: https://recipes.c21r.com/modalities/games/
- Dossier 4x DGX Spark: https://recipes.c21r.com/target/ling-33-flash-fitq2-2p5bpw-dspark-4x-dgx-spark-roce/20261228-023354-logic/
- Logic gate 4x DGX Spark: https://recipes.c21r.com/logic/ling-33-flash-fitq2-2p5bpw-dspark-4x-dgx-spark-roce/
- Receta GitHub 2x/4x DGX Spark: https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks
- Dossier 2x DGX Spark: https://recipes.c21r.com/target/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/20261228-030120-logic/
- Logic gate 2x DGX Spark: https://recipes.c21r.com/logic/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/
- Dossier M5 Ultra: https://recipes.c21r.com/target/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/20261226-111450-logic/
- Logic gate M5 Ultra: https://recipes.c21r.com/logic/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/
- Receta GitHub M5 Ultra: https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-m5-ultra
- Baseline FP8 oficial: https://recipes.c21r.com/target/ling-33-flash-fp8-2x-m5-ultra-rdma/
- Baseline FP8 + DSpark: https://recipes.c21r.com/target/ling-33-flash-fp8-dspark-2x-m5-ultra-rdma/
- Dossier FP8 + DSpark: https://recipes.c21r.com/target/ling-33-flash-fp8-dspark-2x-m5-ultra-rdma/20261225-221526-logic/
- Motor TensorFold (rama CUDA 4x Spark): https://github.com/cantkow/TensorFold/tree/feat/ling33-cuda-4xspark-perf
- TensorFold CUDA PR #12050: https://github.com/ashhart/TensorFold/pull/12050
- TensorFold Metal PR #12052: https://github.com/ashhart/TensorFold/pull/12052
