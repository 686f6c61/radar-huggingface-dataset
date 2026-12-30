# BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw

## Resumen

Ling-3.3-flash-FITQ2-2.5bpw es una version cuantizada a 2,5 bits por peso (formato FITQ 2.0, variante `fq2p5`) del modelo multimodal inclusionAI/Ling-3.3-flash. La sube el usuario BobClawblaw y combina un cuantizador propietario (FITQ, implementado en el motor TensorFold) con un checkpoint universal que sirve tanto para CUDA como para Metal de Apple. El modelo base es un MoE hibrido de 550.000 millones de parametros totales con torre de vision Qwen3-MoE-ViT, atencion KDA + MLA + BailingCSAIndexer y 512 expertos por capa, con licencia MIT.

La relevancia de esta ficha radica en que demuestra una ruta practica para ejecutar un modelo de 550B fuera de datacenters convencionales: cuantizando a 2,5 bpw los 546B de expertos enrutados y conservando el backbone en FP8 oficial, el checkpoint cabe en 178,01 GiB y se ha validado en 2x y 4x NVIDIA DGX Spark (CUDA SM12.1, TP/EP 2 y 4) y en 1x Apple M5 Ultra de 512 GB, con ventanas de contexto de 256K a 1M y decodificacion especulativa mediante el drafter DSpark.

El modelo cubre pipeline image-text-to-text, razonamiento, codigo y conversacion multi-turno, y se publica con pesos en safetensors (142 shards, 162 archivos) bajo licencia MIT heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: KDA + MLA + BailingCSAIndexer + 512 expertos por capa (72 capas), torre de vision Qwen3-MoE-ViT (`bailing_moe_v3_vl`) |
| Parametros totales | 550B (modelo base) / 59.878.644.592 en pesos completos del checkpoint segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 1M en M5 Ultra; 256K en 2x/4x DGX Spark (segun configuracion de receta) |
| Tipos de cuantizacion | FITQ 2.0 `fq2p5` 2,5 bpw (trellis, manifiesto firmado `fitq_manifest.json`) para expertos MoE enrutados; FP8 E4M3 block-128 para backbone denso, atencion y expertos compartidos; BF16 sin perdida para embeddings, `lm_head` y torre de vision |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (142 shards, 162 archivos, 178,01 GiB, repo 191,1 GB) |

## Arquitectura y entrenamiento

El modelo base Ling-3.3-flash es un transformer MoE hibrido con dos mecanismos de atencion combinados (KDA y MLA) mas un indice BailingCSAIndexer, y 512 expertos enrutados por capa a lo largo de las capas 4 a 71. Cuenta con una torre de vision Qwen3-MoE-ViT que habilita la entrada image-text-to-text. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Esta variante FITQ 2.5 bpw no reentrena el modelo: re-cuantiza los 546B de expertos enrutados desde el FP8 sin perdida oficial (`inclusionAI/Ling-3.3-flash` @ `dc830a57e4d0`) a un formato trellis de 2,5 bits por peso con manifiesto firmado criptograficamente. Las capas densas 0-3, las proyecciones de atencion KDA/MLA/CSA, el BailingCSAIndexer y los expertos compartidos se conservan en FP8 E4M3 block-128, y embeddings, `lm_head` y torre de vision permanecen en BF16 sin cuantizar. Un unico checkpoint de 178,01 GiB sirve para CUDA (que ejecuta el backbone FP8 de forma nativa con MMA Tensor Core FITQ2 en prefill) y para Metal (que descomprime el backbone FP8 a BF16 exacto en tiempo de carga con `TF_LING_BACKBONE=bf16`). La decodificacion especulativa se apoya en el drafter BF16 oficial `inclusionAI/Ling-3.3-flash-dspark`.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline `image-text-to-text`).
- Razonamiento multi-paso y modo de reflexion: las recetas publicadas evaluan un "Logic Gate" de 10 preguntas.
- Generacion de codigo y matemáticas (cubiertas por el perfil general del modelo base).
- Conversacion multi-turno con contexto largo: 256K en DGX Spark y 1M en M5 Ultra.
- Vision integrada mediante torre Qwen3-MoE-ViT (descripcion de imagenes, VQA, entrada mixta imagen-texto).
- Decodificacion especulativa compatible con el drafter DSpark (`inclusionAI/Ling-3.3-flash-dspark`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: usar la ventana de 256K-1M para procesar informes con graficos, capturas o escaneos en una sola pasada, evitando trocear el contexto y manteniendo coherencia entre secciones.
- Atencion al cliente multimodal multi-turno: conversaciones largas donde el usuario adjunta imagenes (productos, errores, documentos) y el modelo mantiene el hilo durante cientos de miles de tokens.
- Asistente de codigo en local sobre hardware de escritorio o nodos pequenos: ejecutar en 1x Apple M5 Ultra 512 GB o 2x DGX Spark para desarrollo con privacidad de datos, sin depender de API externa.
- Razonamiento y resolucion de problemas complejos: aprovechar el modo de reflexion y las pruebas Logic Gate para tareas de logica, planificacion o analisis financiero en entornos corporativos.
- Despliegue en cluster de escritorio (2x o 4x DGX Spark con RoCE 200 GbE): servir el modelo con paralelismo tensorial/expertos (TP=2/EP=2 o TP=4/EP=4) para equipos de investigacion que necesitan inferencia de un 550B sin infraestructura de datacenter.
- Banco de pruebas de cuantizacion FITQ frente al FP8 oficial: usar las recetas y dossiers publicados para medir degradacion de calidad y rendimiento frente al baseline sin perdida en 2x M5 Ultra con RDMA TB5.
- Demostraciones interactivas WebGL2/3D: la familia Ling-3.3-flash publica demos de voxels y juegos 3D que sirven como validacion cualitativa de la generacion multimodal.

## Benchmarks y rendimiento

El autor publica resultados de cualificacion ("Verified Qualification Results (recipe-harness)") que son metricas de ejecucion y validacion por plataforma, no puntuaciones estandar de benchmarks academicos:

| Metrica | 4x DGX Spark 128 GB (TP=4/EP=4) | 2x DGX Spark 128 GB (TP=2/EP=2) | 1x M5 Ultra 512 GB (Metal 4) | FP8 oficial + DSpark (2x M5 Ultra RDMA) |
|---|---|---|---|---|
| Contexto | 256K (+16 GiB cache) | 256K | 1M | no disponible |
| Motor | TensorFold `feat/ling33-cuda-4xspark-perf` (`a461b5467a`) | TensorFold `feat/ling33-cuda-4xspark-perf` (`a461b5467a`) | TensorFold PR #12052 (`38c2f49a2a`) | PR #11922 |
| Dossier | `20261228-023354-logic` | `20261228-030120-logic` | `20261226-111450-logic` | `20261225-221526-logic` |
| Logic Gate | enlazado (10 preguntas) | enlazado (10 preguntas) | enlazado (10 preguntas) | enlazado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Checkpoint de 178,01 GiB (repo 191,1 GB): requiere memoria unificada o VRAM agregada de al menos ~180-200 GiB para pesos, mas cache KV segun contexto.
- Plataformas validadas por el autor: 1x Apple M5 Ultra 512 GB (Metal 4 NAX, contexto 1M); 2x NVIDIA DGX Spark 128 GB (CUDA SM12.1, TP=2/EP=2, 256K); 4x NVIDIA DGX Spark 128 GB (CUDA SM12.1, TP=4/EP=4, 256K + 16 GiB cache).
- No cabe en GPU de consumo (RTX 4090 de 24 GB, 5090 de 32 GB o similares): el tamano del checkpoint lo descarta.
- El backbone FP8 reduce a la mitad el espacio de las capas densas y de atencion; el autor no publica desglose de VRAM por componente.
- Motor de ejecucion: TensorFold (ramas y PRs enlazadas en la model card). No se referencia soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput especificos por token: no disponibles; las recetas enlazadas contienen dossiers de ejecucion que pueden usarse para reproduccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-FITQ2-2.5bpw (este) | 550B totales (MoE, 512 expertos/capa) | 256K-1M | FITQ 2.0 2,5 bpw + FP8 backbone + BF16 | MIT | Hugging Face, 178,01 GiB |
| inclusionAI/Ling-3.3-flash (FP8 oficial) | 550B totales | no disponible | FP8 nativo + BF16 | MIT | Hugging Face, baseline sin perdida |
| BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-mul1 | 550B totales | no disponible | EXL3 2,5 bpw (`mul1`) | MIT | Hugging Face, hermano del mismo autor |
| inclusionAI/Ling-3.3-flash-dspark | drafter (tamano no disponible) | no disponible | BF16 | MIT | Hugging Face, drafter para especulacion |

No se dispone de datos de otros modelos comparables en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva: 2,5 bpw en los expertos enrutados introduce riesgo de degradacion de calidad frente al FP8 oficial; el autor publica dossiers comparativos, pero no metricas cuantitativas de perdida.
- Dependencia del motor TensorFold: el checkpoint usa `custom_code` y no se documenta soporte en vLLM, llama.cpp, Ollama, TGI ni en transformers estandar.
- Contexto reducido en DGX Spark (256K) frente a 1M en M5 Ultra; planificar el contexto segun plataforma.
- El modo Metal descomprime el backbone FP8 a BF16 en carga, lo que eleva el pico de memoria respecto al BACKBONE FP8 nativo en CUDA.
- Licencia MIT heredada del modelo base: sin restricciones comerciales conocidas en la informacion disponible; aun asi, la card no explicita politicas de uso aceptable adicionales.
- Sesgos, riesgo de alucinacion y comportamiento multilingue: no documentados en la informacion proporcionada; asumir comportamiento tipico de un LLM sin filtros adicionales.
- El tamano del repo (191,1 GB) y las 142 shards complican la descarga y el despliegue; verificar espacio en disco y ancho de banda de red.
- Los datos de parametros activos no se publican, por lo que no es posible estimar de forma fiable el coste por token sin medir en el propio hardware.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Hermano EXL3 2.5 bpw: https://huggingface.co/BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-mul1
- Hub de la familia Ling-3.3-flash: https://recipes.c21r.com/models/ling-3-3-flash/
- Demo WebGL2: https://recipes.c21r.com/modalities/demos/
- Demo 3D Voxels: https://recipes.c21r.com/modalities/voxel/
- Demos de juegos 3D: https://recipes.c21r.com/modalities/games/
- Dossier 4x DGX Spark (TP=4/EP=4): https://recipes.c21r.com/target/ling-33-flash-fitq2-2p5bpw-dspark-4x-dgx-spark-roce/20261228-023354-logic/
- Logic Gate 4x DGX Spark: https://recipes.c21r.com/logic/ling-33-flash-fitq2-2p5bpw-dspark-4x-dgx-spark-roce/
- Dossier 2x DGX Spark (TP=2/EP=2): https://recipes.c21r.com/target/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/20261228-030120-logic/
- Logic Gate 2x DGX Spark: https://recipes.c21r.com/logic/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/
- Dossier M5 Ultra 512 GB: https://recipes.c21r.com/target/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/20261226-111450-logic/
- Logic Gate M5 Ultra: https://recipes.c21r.com/logic/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/
- Baseline FP8 oficial: https://recipes.c21r.com/target/ling-33-flash-fp8-2x-m5-ultra-rdma/
- Baseline FP8 + DSpark: https://recipes.c21r.com/target/ling-33-flash-fp8-dspark-2x-m5-ultra-rdma/
- Receta GitHub 2x/4x DGX Spark: https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks
- Receta GitHub M5 Ultra: https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-m5-ultra
- Motor TensorFold, rama CUDA DGX Spark: https://github.com/cantkow/TensorFold/tree/feat/ling33-cuda-4xspark-perf
- TensorFold PR CUDA #12050: https://github.com/ashhart/TensorFold/pull/12050
- TensorFold PR Metal #12052: https://github.com/ashhart/TensorFold/pull/12052
