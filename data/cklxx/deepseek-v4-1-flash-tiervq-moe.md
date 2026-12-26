# cklxx/DeepSeek-V4.1-Flash-TierVQ-MoE

## Resumen

DeepSeek-V4.1-Flash-TierVQ-MoE es una distribucion cuantizada de terceros del modelo DeepSeek-V4.1-Flash (552B parametros totales, arquitectura MoE con atencion MLA y codificador de vision), publicada por el usuario cklxx. Aplica una tecnica propia denominada TierVQ-MoE (`K=64 v3`) que divide los expertos de cada capa en un "hot tier" de 64 expertos residentes en MXFP4 nativo y un "cold tier" de 320 expertos comprimidos a 1.00 bit mediante cuantizacion vectorial Hadamard 8D (VQ de 256 entradas), reduciendo el backbone de 278,5 GiB (MXFP4) a 111,0 GiB de memoria estatica de ejecucion sin LRU ni acceso a NVMe.

El objetivo es hacer viable la inferencia local del modelo base en configuraciones que antes resultaban inviables por memoria: 2x H20 de 96 GB (donde el MXFP4 nativo da OOM) o una workstation con 128 GiB de memoria unificada. El repositorio es autocontenido (safetensors particionados, ~204,8 GB en disco, ~118 GiB segun el autor) e incluye pesos destilados offline, el borrador especulativo DSpark (`mtp.0..2`) y el codificador de vision.

Es relevante para desarrolladores que quieran desplegar un MoE de escala 552B en hardware de 2 GPU sin recurrir a offloading por capas, sacrificando parte del rendimiento bruto a cambio de una huella de memoria un 57-60% menor, con una perdida de calidad medida en MMLU-500 de unos 0,6-0,9 puntos frente a variantes de referencia del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA, codificador de vision y borrador especulativo MTP (DSpark); cuantizacion TierVQ-MoE (hot/cold tier) |
| Parametros totales | 552B (modelo base DeepSeek-V4.1-Flash); 384 expertos por capa (64 hot + 320 cold) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks internos usan 16K de KV cache) |
| Tipos de cuantizacion | MXFP4 (hot tier), MXFP8 nativo (componentes fusionados, shared_experts), BF16 (router, escalas), 1.00-bit Hadamard 8D-VQ con codebook de 256 entradas (cold tier) |
| Idiomas soportados | no disponible (el autor menciona pruebas en chino y prosa en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors particionados (shards) |
| Libreria de inferencia | tiervq-moe; motor ummInfer (C++/CUDA SM90) |
| Tamano en repositorio | 204,8 GB en disco; ~118 GiB de pack segun el autor; 111,0 GiB de memoria de ejecucion |
| Configuracion de cuantizacion | `hot_k=64`, `num_cold=320`, `cold_bits=1.0`, `vq_dim=8`, `n_codes=256`, `group_size=256`, `rotation=fwht-256` |
| Tabla external Engram | excluida intencionadamente (203 GB opcionales, mmap en CPU) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 552B parametros con atencion MLA (Multi-head Latent Attention) y 384 expertos por capa. Esta distribucion no entrena el backbone, sino que reestructura y destila pesos sobre el checkpoint MXFP4 original: cada capa FFN conserva 64 expertos en MXFP4 nativo seleccionados mediante un ranking multi-dominio de error exacto, y comprime los 320 expertos restantes a indices 8D-VQ de 1.00 bit (rotacion FWHT-256 y codebook esferico gaussiano universal de 2 KB) con escalas RMS por grupo (`group_size=256`) en BF16. Los pesos fusionados shared_experts y `attn.wo_b` se destilan con cuatro dominios (4-domain self-distillation) y se almacenan en MXFP8 nativo 32x32.

La innovacion clave es evitar mecanismos LRU o lectura desde NVMe: el cold tier se almacena como tensores contiguos por capa y se decodifica en la propia capa durante la inferencia, de modo que la memoria de ejecucion es estrictamente estatica (111 GiB). El repo tambien incluye el borrador especulativo DSpark (`mtp.0..2`, ~7,9 GB) que permite decodificacion especulativa con `k=5` y factor de aceleracion alfa de hasta 4,92x en tareas de codigo. No se proporcionan datos sobre tokens de entrenamiento del modelo base, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino (evaluado en pruebas de prosa y razonamiento en chino).
- Razonamiento multi-paso, con carga especifica de razonamiento en chino en los benchmarks del autor.
- Generacion de codigo, con aceleracion mediante decodificacion especulativa DSpark `k=5` (351,6 tok/s en 2x H20).
- Capacidad multimodal via codificador de vision incluido en el pack (~0,8 GB), aunque no se detallan tareas de vision evaluadas.
- Decodificacion especulativa nativa (`DSpark k=5`) integrada en el checkpoint.
- MoE con router (`ffn.gate.weight` en BF16) de precision consciente y 384 expertos por capa.
- Soporte de tool calling y agentes: no se menciona explicitamente en la informacion disponible.
- Tabla de recuperacion Engram opcional (externa, no incluida): almacenada en CPU vía mmap.

## Casos de uso

- Despliegue de un MoE de 552B en 2 GPU de 96 GB (2x H20): el caso de diseno principal; el MXFP4 nativo da OOM en 2x H20 (necesita 74,5 GiB por GPU en 4x H20) mientras esta version requiere 61,7 GiB por GPU.
- Workstation local con 128 GiB de memoria unificada: la huella de 111 GiB de ejecucion permite ejecutar el modelo sin GPU multi-nodo.
- Inferencia en produccion con throughput alto (4x H20): con TierVQ K=64 v3 la memoria por GPU baja a 32,6 GiB (-57%) y el throughput de codigo llega a 488,8 tok/s (alfa=4,92), el mayor de todas las configuraciones probadas.
- Generacion de codigo asistida con decodificacion especulativa DSpark: 351,6 tok/s en 2x H20, adecuado para autocompletado interactivo y agentes de codigo.
- Razonamiento en chino: 265,7 tok/s en 2x H20 y 324,5 tok/s en 4x H20 (+3,2% frente a MXFP4 nativo a 4 GPU), util para asistentes tecnicos en chino.
- Evaluacion e investigacion de compresion de MoE: el repositorio incluye codigo, paper y PR del motor, por lo que sirve como banco de pruebas reproducible de VQ en expertos MoE.
- Fine-tuning o destilacion secundaria sobre los pesos ya fusionados (shared_experts, wo_b) en MXFP8.

## Benchmarks y rendimiento

### Calidad (evaluacion del autor, memoria estatica, sin LRU)

| Modelo | Memoria | KL 4-Dom | WikiText-4K PPL | Wiki KL | Wiki Top-1 | MMLU-500 |
|---|---:|---:|---:|---:|---:|---:|
| Zero-Train Base (S2+G3, K=48) | 102,0 GiB | 0,4451 | 3,672 | 0,4836 | 78,55% | 70,5% |
| Equal-Compute Joint-4Dom (K=48) | 102,0 GiB | 0,2945 | 3,517 | 0,3986 | 80,97% | 73,80% |
| 4-Domain Specialists + Iso-CTS (K=48) | 102,0 GiB | 0,3100 | 3,487 | 0,3924 | 80,82% | 74,60% |
| Hybrid Iso-CTS (K=48) | 102,0 GiB | 0,2878 | 3,462 | 0,3870 | 80,87% | 76,20% |
| **TierVQ-MoE K=64 v3 (esta version)** | **111,0 GiB** | **0,2705** | **3,286** | **0,3308** | **82,41%** | **76,80%** |

### Rendimiento en silicio (ummInfer, 16K KV, CUDA Graph, DSpark k=5)

| Configuracion | VRAM/GPU | KV libre | Carga | Decode M=1 | Codigo | Razonamiento ZH | Prosa |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4x H20 MXFP4 nativo | 74,5 / 73,5 GiB | 85,9 GiB | 45,8 s | 169,3 tok/s | 532,0 tok/s | 314,3 tok/s | 294,2 tok/s |
| 2x H20 MXFP4 nativo | OOM (>96 GiB) | - | - | - | - | - | - |
| **2x H20 TierVQ K=64 v3** | **61,7 / 60,7 GiB** | **68,1 GiB** | **33,0 s** | **122,5 tok/s** | **351,6 tok/s** | **265,7 tok/s** | 172,4 tok/s |
| **4x H20 TierVQ K=64 v3** | **32,6 / 31,6 GiB** | **253,7 GiB** | **20,9 s** | **142,8 tok/s** | **488,8 tok/s** | **324,5 tok/s** | 206,1 tok/s |

## Requisitos de hardware

- VRAM de ejecucion: 111,0 GiB en total; 61,7 GiB por GPU en 2x H20 y 32,6 GiB por GPU en 4x H20.
- Configuraciones validadas: 2x H20 96 GB (61,7 / 60,7 GiB por GPU, 68,1 GiB de KV libre con contexto 16K) y 4x H20 (32,6 / 31,6 GiB por GPU, 253,7 GiB de KV libre).
- Workstation alternativa: 128 GiB de memoria unificada (el pack completo de ejecucion son 111 GiB).
- Configuracion nativa MXFP4: requiere 4x H20 (278,5 GiB); da OOM en 2x H20.
- Descarga: 204,8 GB en disco para los safetensors particionados.
- Engine: ummInfer (C++/CUDA SM90, PR modelo en thinkseek/ummInfer#9). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Throughput (DSpark k=5): hasta 488,8 tok/s de codigo en 4x H20 y 351,6 tok/s en 2x H20; decode M=1 entre 122,5 y 169,3 tok/s.
- Tiempo de carga: 20,9 s en 4x H20 y 33,0 s en 2x H20.
- Tabla Engram opcional: 203 GB adicionales en mmap CPU si se activa.

## Comparativa con modelos similares

| Modelo | Parametros | Memoria ejecucion | MMLU-500 | Contexto | Licencia |
|---|---|---:|---:|---|---|
| DeepSeek-V4.1-Flash MXFP4 (base) | 552B | 278,5 GiB (4x H20) | no disponible | no disponible | apache-2.0 (repo derivado) |
| TierVQ-MoE K=64 v3 (esta version) | 552B | 111,0 GiB | 76,80% | no disponible | apache-2.0 |
| Variante K=48 Joint-4Dom | 552B | 102,0 GiB | 73,80% | no disponible | apache-2.0 |
| Variante K=48 Hybrid Iso-CTS | 552B | 102,0 GiB | 76,20% | no disponible | apache-2.0 |

Las variantes K=48 son del mismo autor y proporcionan el contexto experimental; no se han encontrado comparaciones con otros modelos publicos de escala equivalente en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion cold tier a 1.00 bit provoca degradacion de calidad: por ejemplo, el MMLU-500 cae de 76,80% (K=64) frente a variantes de referencia del propio autor; no se aportan metricas frente al backbone MXFP4 original.
- El throughput por defecto (decode M=1) es un 28-38% menor que el del MXFP4 nativo en 4x H20 (122,5 vs 169,3 tok/s en M=1; en 4x H20 142,8 vs 169,3), aunque el modelo nativo no cabe en 2x H20.
- Licencia apache-2.0: los usos comerciales podrian estar permitidos, pero el modelo base DeepSeek-V4.1-Flash tiene su propia licencia y condiciones no listadas en esta ficha; conviene revisarlas antes de uso comercial.
- El pack excluye la tabla Engram opcional (203 GB); las tareas que dependan de ella no funcionaran sin enlazarla del checkpoint base.
- No hay datos publicados de idiomas soportados oficialmente; el rendimiento solo esta verificado en ingles y chino.
- Requiere un motor especifico (ummInfer con PR SM90) y no se confirma compatibilidad con los stack habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita el despliegue estandar.
- No se especifican sesgos conocidos, riesgos de alucinacion ni comportamiento con prompts adversarios.
- Solo 331 descargas y 1 like: comunidad muy reducida y ausencia de verificaciones independientes fuera de las del autor.
- Tamanos de contexto no documentados: los benchmarks usan 16K de KV cache y no se garantiza un contexto mayor sin medir el KV restante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cklxx/DeepSeek-V4.1-Flash-TierVQ-MoE
- Codigo, reproduccion y paper: https://github.com/cklxx/tiervq-moe
- PR del motor SM90 en ummInfer: https://github.com/thinkseek/ummInfer/pull/9
