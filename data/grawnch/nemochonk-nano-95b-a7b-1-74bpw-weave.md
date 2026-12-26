# Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave

## Resumen

NemoChonk-Nano-95B-A7B-1.74bpw-Weave es una cuantizacion de muy baja precision (1.74 bits por peso) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano), publicada por el usuario Grawnch el 18 de diciembre de 2026. El modelo base es un transformer hibrido con arquitectura MoE de 95.000 millones de parametros totales y 7.000 millones activos, disenado para tareas de image-text-to-text.

El checkpoint aplica el formato propietario Weave WV-v8.1 con cuantizacion QTIP-V3 sobre los 29 bloques MoE enrutados (512 expertos, top-10), columna NVFP4 en la espina dorsal hibrida y una torre de vision Pixtral cuantizada en SWZ8_G32. Su relevancia principal reside en que consigue reducir el modelo a 22,45 GiB de VRAM pico, lo que permite ejecutarlo integramente en una GPU de consumo de 24 GB (RTX 4090, RTX 3090) sin descarga de expertos a RAM, algo poco habitual en un modelo de 95B con capacidad multimodal.

El checkpoint incluye ademas un drafter especulativo MTP de profundidad 3 y un modulo IsoWreath-Parallel v2 para acelerar la decodificacion, y requiere el runtime wv_runtime >= v1.6.5 publicado por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con Gated DeltaProduct, Sparse MQA, 512-expert Shortcut MoE y 3 capas residuales |
| Parametros totales | 95 000 millones |
| Parametros activos | 7 000 millones (A7B) |
| Longitud de contexto | 8192 tokens (configuracion de KV Q8 mencionada); capacidad maxima del modelo base no disponible |
| Tipos de cuantizacion | QTIP-V3 (V3_FROB_G256, cb_mode=2, L=16, 1.7479 bpw) en MoE; NVFP4 en espina dorsal; SWZ8_G32 en lm_head y torre de vision; BF16 en embeddings |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi (12 idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (43 shards) + JSONs de configuracion |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina Gated DeltaProduct (GDP) con Sparse MQA y una MoE de tipo Shortcut con 512 expertos y seleccion top-10, repartida en 29 bloques enrutados y 3 capas residuales anchas. La parte multimodal se resuelve con una torre de vision Pixtral y un projector que alimentan la espina dorsal de texto. El checkpoint cuantizado mantiene la espina dorsal (GDP, Sparse MQA, FFNs compartidas y densas, router) en NVFP4, el lm_head en SWZ8_G32 y los expertos MoE en QTIP-V3 con trellis gaussiano de 256 entradas y orden L=16.

El proceso de cuantizacion combina PTQ con una fase de "Stage 2C Unseen-Shard Gentle Polish" que ajusta los pesos cuantizados sin acceso a los datos de calibracion originales. Respecto al tier WV-v8.0 de 1.74 bpw, la divergencia KL sobre 10 dominios baja de 0,199624 a 0,147945 (-25,89 %), con una mejora del -30,60 % en los 4 dominios CORE y del -23,83 % en los 6 dominios OOD. El checkpoint incluye ademas un drafter MTP nativo de profundidad 3 (0,57 GiB) y un modulo IsoWreath-Parallel v2 con un drafter paralelo de 5 capas en SWZ4_G32 y una shortlist de 64K para decodificacion especulativa. No se detallan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto multimodal: pipeline image-text-to-text con torre de vision Pixtral cuantizada en SWZ8_G32.
- Razonamiento y matematicas: dominio CORE "Math & Reasoning" evaluado con 2,1993 de PPL frente a 2,0880 del profesor.
- Generacion de codigo: Python (3,2820 PPL) y dominios OOD Rust y C++ evaluados.
- Soporte multilingue: 12 idiomas declarados (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi); se evalua prosa en chino y DE/ES/FR/JA.
- Tool calling y JSON: dominio OOD especifico de "JSON tool-call".
- Decodificacion especulativa nativa: MTP de profundidad 3 e IsoWreath-Parallel v2 integrados.
- Aceleracion por hardware: kernels CUDA, Vulkan y Metal; rutas especificas para Blackwell (sm_120a) y Apple Silicon.
- Modo thinking: no disponible.

## Casos de uso

- Asistente multimodal en GPU de consumo: con 22,45 GiB de VRAM pico cabe en una RTX 4090 o 3090, permitiendo responder consultas sobre imagenes (capturas, documentos, diagramas) en local.
- Generacion de codigo con tool calling: el checkpoint evalua un dominio de JSON tool-call y puede integrarse en pipelines donde el modelo invoque funciones externas.
- Chat multilingue en produccion: 12 idiomas soportados, con evaluacion OOD en chino y en DE/ES/FR/JA, adecuado para atencion al cliente internacional.
- Razonamiento matematico asistido: el dominio Math & Reasoning mantiene 90,20 % de Top-1 frente a logits del profesor, util para tutoria o validacion de problemas.
- Despliegue especulativo de baja latencia: el drafter MTP e IsoWreath-Parallel v2 alcanzan 244,8-334 tok/s en T=0.0 sobre sm_120a, util para aplicaciones interactivas sensibles a latencia.
- Servicio batch en multi-GPU de consumo: con BS=64 se miden 1.586,8 tok/s agregados, viable para procesado de documentos a escala media en un rig de dos GPUs (RTX 5060 Ti 16GB + RTX 3060 12GB).
- Analisis de imagenes tecnicas: la torre Pixtral (1,65 GiB, liberada tras codificar) permite describir diagramas o extraer texto de figuras.

## Benchmarks y rendimiento

| Dominio | Grupo | PPL profesor | PPL WV-v8.1 | KLD WV-v8.1 (ΔPPL %) | Top-1 | Top-5 |
|---|---|---:|---:|---:|---:|---:|
| WikiText-2 Test | CORE-4 | 8,2867 | 8,9862 | 0,1238 (+8,44 %) | 84,58 % | 98,12 % |
| C4 Validation | CORE-4 | 10,9274 | 11,6398 | 0,1033 (+6,52 %) | 83,58 % | 98,95 % |
| Math & Reasoning | CORE-4 | 2,0880 | 2,1993 | 0,1117 (+5,33 %) | 90,20 % | 99,22 % |
| Python Code | CORE-4 | 3,1577 | 3,2820 | 0,0827 (+3,94 %) | 88,25 % | 98,12 % |
| Chinese Prose (zh) | OOD-6 | 7,6440 | 8,5926 | 0,1410 (+12,41 %) | 84,14 % | 98,85 % |
| Multilingual Prose (DE/ES/FR/JA) | OOD-6 | 6,2395 | 6,8890 | 0,1331 (+10,41 %) | 83,43 % | 98,36 % |
| Rust Code | OOD-6 | 2,7574 | 3,1099 | 0,1932 (+12,78 %) | 85,97 % | 98,19 % |
| C++ Code | OOD-6 | no disponible | no disponible | no disponible | no disponible | no disponible |

Resumen agregado: KLD ALL-10 de 0,147945 (frente a 0,199624 en WV-v8.0, -25,89 %), CORE-4 -30,60 %, OOD-6 -23,83 %, Top-1 global 87,21 % y Top-5 98,53 % sobre 40.920 posiciones sin fuga de calibracion.

Rendimiento medido en Blackwell (sm_120a): prefill 4K+ a 14.467,3 tok/s; IsoWreath-Parallel T=0.0 a 244,8-334,0 tok/s; CUDA Graph raw B=1 a 243,66 tok/s; BS=64 a 1.586,8 tok/s agregados.

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM pico en inferencia: 22,45 GiB con n_cold_in_ram=0, --embed-in-ram, KV Q8 de 8192 tokens, estados GDP y MTP de profundidad 3; presupuesto de 22,50 GiB con 0 % de offload de expertos.
- GPU objetivo: una unica GPU de consumo de 24 GB (RTX 4090, RTX 3090) o Apple Silicon de 32 GB; tambien un rig de dos GPUs (RTX 5060 Ti 16GB + RTX 3060 12GB) con residencia total en GPU.
- Torre de vision: 1,65 GiB adicionales en VRAM durante la codificacion, liberados despues.
- Tamano en disco: 24,97 GiB en 43 shards safetensors mas drafters isowreath_par/ y dflash2/.
- Runtime requerido: wv_runtime >= v1.6.5 (binarios en Grawnch/wv-runtime-binaries), con soporte para CUDA, Vulkan y Metal.
- Throughput: prefill 14.467,3 tok/s; decodificacion especulativa 244,8-334,0 tok/s a T=0.0 en sm_120a; 243,66 tok/s raw B=1; 1.586,8 tok/s agregados en BS=64.
- Servidores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI): no disponibles; el modelo usa libreria custom y runtime propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | VRAM estimada |
|---|---|---|---|---|---|
| Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave | 95B totales / 7B activos | 8192 (config. KV) | mistral-5-ecosystem-open-weight-license | safetensors (Weave WV-v8.1) | 22,45 GiB |
| Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | safetensors | tier de 32 GB |
| Grawnch/NemoChonk-Nano-95B-A7B-3.01bpw-Weave | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | safetensors | tier de 40/48 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | safetensors | no disponible |

La comparativa de este tier frente a modelos MoE de terceros (Qwen, Llama, etc.) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion de 1,74 bits por peso: la divergencia KL frente al profesor implica degradacion medible (por ejemplo, +8,44 % de PPL en WikiText-2 y +12,78 % en Rust), mayor en dominios OOD que en los CORE.
- Dependencia de runtime propietario: requiere wv_runtime >= v1.6.5; no es compatible con pipelines estandar de vLLM, llama.cpp, Ollama o TGI segun la informacion disponible.
- Licencia de "ecosistema abierto" no estandar: es necesario revisar LICENSE.md (mistral-5-ecosystem-open-weight-license) antes de uso comercial; las condiciones no estan detalladas en la informacion.
- Riesgo de alucinacion: inherente a modelos de 95B/7B activos y acentuado en contextos donde la precision de cuantizacion causa divergencia frente al profesor.
- Ventana de contexto: la configuracion medida es de 8192 tokens; la capacidad maxima del modelo base no esta documentada.
- Evaluacion parcial: la model card esta truncada en el dominio C++ Code, por lo que no todas las cifras OOD-6 estan completas.
- Repositorio reciente y con pocas descargas (116), sin likes ni evaluaciones independientes de terceros; la validacion es responsabilidad del propio autor.
- Idiomas: aunque se declaran 12, la evaluacion OOD se limita a prosa en chino y en DE/ES/FR/JA; el rendimiento en ar, hi, ko, pt, it y ru no esta medido.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Binarios del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries
- Tier de 32 GB: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave
- Tier de 40/48 GB: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-3.01bpw-Weave
- Licencia: LICENSE.md en el repositorio del modelo (URL completa no disponible)
