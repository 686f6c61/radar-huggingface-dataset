# ciruai/M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash

## Resumen

M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash es una cuantizacion de DeepSeek-V4.1-Flash-1214 (modelo base de DeepSeek, arquitectura mixture-of-experts) realizada por ciruai mediante el formato propietario CVQ-v2.3 (Ciru Vector Quantization). El objetivo es reducir el peso en memoria de los expertos MoE a 2,58 bits por peso efectivos (2,9805 bpw en banda activa) para que el modelo quepa en un unico Apple M5 Ultra de 256 GiB de memoria unificada, con hasta 512K-1M de contexto, o en dos equipos de 256 GiB mediante Thunderbolt 5 RDMA con tensor parallelism (TP=2).

La relevancia de esta ficha es acotada y muy especifica: el artefacto solo carga en el motor Ciru RCS sobre Apple Silicon (Metal 4.1). No es compatible con Transformers, MLX ni llama.cpp, por lo que no es un checkpoint utilizable en infraestructura GPU convencional. La cuantizacion combina trellis Hadamard (Slab-128, H=1024), LUT int8 empirica de 256 entradas, tasas mixtas por slab R en {4,5,6,7,8} con suelo R>=6 en bordes, lm_head W8 sin perdida, FP8 nativo en densas/atencion/indexer, MXFP4 nativo en las tres capas MTP y Engram mapeado desde disco (mmap).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (base DeepSeek-V4.1-Flash-1214); cuantizacion CVQ-v2.3 con trellis Hadamard Slab-128, H=1024 y LUT int8 empirica |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano a partir de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 512K en un M5 Ultra de 256 GiB; 1M mediante SwaWinPool; validado en RULER hasta 250K |
| Tipos de cuantizacion | CVQ-v2.3 a 2,5800 bpw efectivos en expertos (2,9805 bpw en banda activa), tasas mixtas R en {4,5,6,7,8}, lm_head W8 sin perdida, FP8 nativo, MXFP4 nativo en MTP |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en 48 shards (formato interno ciru_cvq_v23); 4.208 tensores; 369,35 GiB de descarga total |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214 (commit 8108c1f4), un transformer MoE de DeepSeek. Sobre el se aplica una cuantizacion vectorial propia: los pesos de los 40 bloques MoE se codifican con trellis Hadamard (Slab-128, H=1024), una LUT int8 empirica de 256 bytes (max_sigma=3,222) y tasas mixtas por slab entre 4 y 8 bits, con suelo de 6 bits en los bordes. Las capas densas, de atencion y el indexer permanecen en FP8 nativo; las tres capas MTP (multi-token prediction) se mantienen en MXFP4 nativo; el lm_head se guarda en W8 sin perdida. El modulo Engram (189,13 GiB) se deja en disco y se accede por mmap, de modo que no consume RAM cableada.

No se dispone de datos de entrenamiento del modelo base en la informacion proporcionada (tokens, composicion del dataset, RLHF/DPO). La informacion disponible se centra en la cualificacion de la cuantizacion: KL media de 0,0662 frente al MXFP4 nativo (0,0371 en decodificacion M=1; 0,00187-0,00344 en contexto largo de 8K-128K), variacion de perplejidad de -0,62% global (-3,08% en codigo, -3,27% en matematicas, -1,00% en chat/tool), 93,45% Top-1 y 99,80% Top-10 sobre 65.472 tokens retenidos.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo texto (pipeline text-generation).
- Codigo y matematicas: la model card reporta tareas ejecutables con paridad 1,00 (16/16) y velocidad de edicion de codigo de 219,7 tok/s.
- Tool calling / function calling: llamadas paralelas DSML verificadas 7/7 sin fugas.
- Recuperacion en contexto largo: 12/12 en RULER multi-needle a 16K, 64K, 128K y 250K (rep16 = 0,0000).
- Vision: shard de vision nativo con carga perezosa en Metal 4.1 (etiqueta multimodal en el repo).
- Prediccion multi-token (MTP) nativa en MXFP4.
- Cache de prefijos persistente en NVMe.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local de un MoE grande en un unico Mac: el modelo cabe en 172,2 GiB de pesos cableados y 196,6 GiB de RSS a 256K de contexto en un M5 Ultra de 256 GiB, lo que permite ejecutar el modelo sin GPU dedicada ni overrides de sysctl.
- Asistentes de codigo en estacion de trabajo: con 130,9-132,8 tok/s en tareas de codigo y 219,7 tok/s en edicion, es adecuado para autocompletado y refactorizacion interactiva en local.
- Agentes con tool calling: las llamadas paralelas DSML (7/7 sin fugas) y los 142,4-144,0 tok/s en JSON de herramientas lo hacen apto para orquestacion de agentes multi-paso.
- Analisis de documentos largos: 512K de contexto con 57,8 GiB de margen y recuperacion 12/12 en RULER hasta 250K permiten resumir y consultar repositorios o expedientes extensos.
- Servicio por lotes en dos Macs: con TP=2 sobre Thunderbolt 5 RDMA alcanza 1.269 tok/s a B=128 y 2.749 tok/s a B=768, util para procesamiento batch de generacion o evaluacion.
- Procesamiento multimodal local: el shard de vision nativo con carga perezosa permite describir imagenes o extraer informacion de capturas dentro del mismo motor.
- Cache de prefijos en disco: el cache persistente en NVMe acelera consultas repetidas sobre el mismo contexto, util en sistemas de preguntas y respuestas sobre documentacion fija.

## Benchmarks y rendimiento

| Metrica | MXFP4 nativo 1214 | CVQ-v2.3 (2,58 bpw) | Delta |
|---|---:|---:|---:|
| Pesos cableados texto/MoE/MTP | 285,83 GiB | 172,2 GiB | -39,8% |
| RSS a 256K / 512K en M5 Ultra 256 GiB | OOM en 512K | 196,6 / 198,2 GiB | Cabe en stock |
| Tiempo de carga (caliente / fria) | 80,5 s / 153,7 s | 8,1 s / 15,3 s | 5,2x-9,8x mas rapido |
| Decodificacion M=1 temp=0 | 58,38 tok/s | 58,56 tok/s | +0,3% |
| Media hibrida M=1 (temp=0 / temp=1) | 134,21 / 129,37 tok/s | 134,51 / 130,58 tok/s | +0,2% / +0,9% |
| Batch B=128 agregado (TP=1) | 740,2 tok/s | 753,2-805,0 tok/s | +5,3% |
| Prefill frio 16K / 64K / 128K | 6.059 / 6.187 / 6.186 tok/s | 5.964 / 6.105 / 6.083 tok/s | 98,5% |
| KL media vs oraculo | - | 0,0662 | - |
| Perplejidad global | - | -0,62% | - |
| RULER multi-needle | - | 12/12 | - |
| Tool calling DSML paralelo | - | 7/7 | - |

Escalado TP=2 sobre Thunderbolt 5 RDMA: 9.672 tok/s de prefill frio a 16K (1,60x frente a TP=1, TTFT de 1,69 s), 158,6 tok/s en matematicas, 265,8 tok/s en copia de contexto (1,36x) y 1,56x-1,70x en escalado por lotes. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: minimo un Apple M5 Ultra con 256 GiB de memoria unificada (TP=1); alternativa de dos Macs de 128-256 GiB con Thunderbolt 5 y macOS 27.2 o superior (TP=2, 97,33 / 92,52 GiB fijados por rango).
- Huella: 172,2 GiB de pesos cableados; 183,49 GiB fijados (196,64 GiB RSS) a 256K de contexto; 198,24 GiB RSS a 512K; 1M mediante SwaWinPool.
- Almacenamiento: 369,35 GiB de descarga en 48 shards; el Engram de 189,13 GiB permanece en SSD via mmap y requiere disco rapido.
- GPU: no aplica; el formato solo carga en Ciru RCS sobre Apple Silicon (Metal 4.1). No es compatible con CUDA, Transformers, MLX ni llama.cpp.
- Despliegue: exclusivamente Ciru RCS; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 58,56 tok/s en decodificacion M=1; 134,51 tok/s de media hibrida; hasta 805 tok/s a B=128 en TP=1; 1.269 tok/s a B=128 y 2.749 tok/s a B=768 en TP=2.

## Comparativa con modelos similares

| Modelo | Formato / precision | Peso en memoria | Contexto | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (MXFP4 nativo) | MXFP4 nativo | 285,83 GiB | Hasta 512K-1M | no disponible | Motor nativo de DeepSeek |
| M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash (este) | CVQ-v2.3, 2,58 bpw | 172,2 GiB | 512K-1M | MIT | Solo Ciru RCS en Apple Silicon |
| M5-Ultra-256-CVQ-GLM-5.3-Flash | CVQ | no disponible | no disponible | no disponible | Solo Ciru RCS en Apple Silicon |
| M5-Ultra-256-CVQ-Inkling-2-Small | CVQ | no disponible | no disponible | no disponible | Solo Ciru RCS en Apple Silicon |

No hay datos de benchmarks estandar para comparar el rendimiento de tareas frente a modelos de la misma categoria; la unica comparativa disponible es la cualificacion frente al MXFP4 nativo del modelo base.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos solo cargan en Ciru RCS sobre Apple M5/M6 con Metal 4.1; no funcionan en Transformers, MLX ni llama.cpp, lo que descarta su uso en infraestructura GPU o en pipelines estandar.
- Requisito de hardware muy especifico: minimo 256 GiB de memoria unificada en Apple Silicon; no cabe en GPUs de consumo.
- Dependencia de un motor y formato propietarios de ciruai, con riesgo de soporte y de continuidad del proyecto.
- El Engram (189,13 GiB) se lee desde disco via mmap: el rendimiento depende de la velocidad y la latencia del SSD.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son inherentes al modelo base y no se han medido en esta cuantizacion.
- Idiomas soportados: no disponible.
- Licencia MIT declarada en el repo; conviene verificar las condiciones de la licencia del modelo base DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- El recuento de parametros no esta verificado y no debe inferirse a partir del tamano de los pesos.
- Metricas de fidelidad de la cuantizacion (KL, perplejidad) son del autor; no hay evaluaciones independientes publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pagina de lanzamiento de CVQ: https://downloads.ciru.ai/cvq
- Guia de Ciru RCS: https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html
- Checkpoint hermano M5 Ultra 512 - CVQ-v2.3 - Amazon Ergo 1.1T: https://huggingface.co/ciruai/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T
- Checkpoint hermano M5 Ultra 256 - CVQ-v2.3 - Inkling-2-Small: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Small
- Checkpoint hermano M5 Ultra 256 - CVQ - GLM-5.3-Flash: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-GLM-5.3-Flash
- Checkpoint hermano M5 Ultra 256 - CVQ - Inkling 2 Mini: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Mini
