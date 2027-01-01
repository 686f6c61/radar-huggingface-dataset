# akamotaco/DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw-StrixFold

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw-StrixFold es un paquete de artefactos complementarios (companion pack) publicado por el usuario akamotaco para ejecutar el checkpoint cuantizado DeepSeek-V4.1-Flash-1214 en formato FITQ 2.0 a 3,25 bits por peso (bpw) sobre dos nodos de AMD Strix Halo (gfx1151). No es un modelo nuevo: es un conjunto de ficheros de drafter MTP (DSpark), torre de vision ViT en BF16 y sidecars opcionales "Unbound v2" que permiten una inferencia 100 % FITQ 2.0 en TP=2 sin kernels FP8 activos, sin lanzamientos Triton y sin GPU NVIDIA/CUDA.

El objetivo es habilitar la ejecucion local de un modelo base de gran tamano (originalmente DeepSeek-V4.1-Flash-1214, del que no se detallan parametros en la informacion disponible) en hardware de consumo de gama alta basado en APU AMD Ryzen AI Max+ 395 con 128 GB de LPDDR5X. El repo ocupa 20,2 GB y la licencia declarada es MIT.

Su relevancia radica en que demuestra un camino reproducible de despliegue sobre ROCm/HIP (kernel nativo gfx1151) con decodificacion especulativa MTP, cuantizacion agresiva a 3,25 bpw y soporte de vision, con metricas de rendimiento publicadas en un cluster de dos equipos Beelink GTR9 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el modelo base; el paquete incluye drafter MTP DSpark, torre de vision ViT de 32 capas (BF16) y sidecars FITQ 2.0 |
| Parametros totales | No disponible |
| Parametros activos | No disponible (se infieren expertos enrutados y shared_experts por las entradas del sidecar, sin cifras publicadas) |
| Longitud de contexto | 524 000 tokens (524K ctx) con pool de 1M y 4 streams segun la configuracion verificada |
| Tipos de cuantizacion | FITQ 2.0: fq2 (2,00 bpw) para expertos enrutados MTP y fq4 (4,00 bpw) para lineales de atencion/shared/main_proj; 3,25 bpw en el checkpoint base; W8A8 en la torre de vision en StrixFold |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors, ficheros .bin propietarios de rank-cache FITQ 2.0, SHA256SUMS para verificacion |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base DeepSeek-V4.1-Flash-1214 (no se indica si es transformer denso, MoE o hibrido, ni sus datos de entrenamiento, tokens, composicion del dataset o si uso RLHF/DPO). Lo que si se documenta es la arquitectura del paquete companion: un drafter MTP (Multi-Token Prediction) llamado DSpark con tres modulos mtp.{0,1,2} cuyos expertos enrutados se cuantizan a fq2 (2,00 bpw) y cuyos 34 lineales de atencion/shared/main_proj se cuantizan a fq4 (4,00 bpw), ademas de normas, gates y cabeceras Markov/confidence. La torre de vision es un ViT de 32 capas en BF16.

El sidecar opcional Unbound v2 aplica cuantizacion Two-Sided Kronecker LDLQ con beta=2000 sobre wo_b, shared_experts.w2, expertos enrutados (29x64) y gate.bias, mediante 568 parches in-place sin VRAM adicional. La cuantizacion FITQ 2.0 se apoya en un runtime nativo HIP con 202 kernels, sin Triton ni FP8 activos.

## Capacidades

- Generacion de texto y decodificacion especulativa MTP (DSpark) para acelerar la generacion autoregresiva.
- Soporte de vision mediante torre ViT de 32 capas en BF16, con gate_bias_vl y modo text_image activado.
- Razonamiento de multiples pasos presumiblemente heredado del modelo base (no verificado en la ficha).
- Capacidad multilingue no confirmada (idiomas soportados no disponibles).
- No se documenta tool calling, function calling ni agentes en la informacion proporcionada.
- Ejecucion en hardware AMD ROCm/HIP (gfx1151) sin dependencia de CUDA.
- Modo "Unbound v2" (variante sin censura segun el modelo de origen nokeepai/DeepSeek-V4.1-Flash-1214-Unbound) aplicable mediante sidecar opcional.

## Casos de uso

- Despliegue local en estaciones de trabajo AMD Strix Halo: el paquete permite cargar un modelo cuantizado a 3,25 bpw en dos APU Ryzen AI Max+ 395 (128 GB cada una) mediante TP=2 y ROCm, evitando GPUs NVIDIA.
- Inferencia con vision en entornos sin CUDA: la torre ViT BF16 incluida (636 MiB en GPU con W8A8) habilita tareas de text_image sobre el mismo stack HIP.
- Generacion de codigo de baja latencia: las metricas publicadas reportan 86,7 tok/s en modo code con decodificacion MTP de un solo stream, adecuado para autocompletado interactivo.
- Servicio multi-usuario ligero: el modo Par4 alcanza 83,3 tok/s agregados con 4 streams, util para laboratorios pequenos o prototipos internos.
- Investigacion sobre cuantizacion extrema: el paquete y su engine StrixFoldQ sirven para estudiar el compromiso calidad/velocidad de FITQ 2.0 (fq2/fq4) y sidecars LDLQ Kronecker.
- Reproduccion de experimentos de decodificacion especulativa MTP: el drafter DSpark y los comandos de repack permiten experimentar con speculative decoding de forma reproducible en hardware consumer.
- Fine-tuning o evaluacion de variantes sin censura: el sidecar Unbound v2 facilita comparar el modelo base con la variante unbound sin re-cuantizar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las metricas de inferencia medidas por el autor en 2 x Beelink GTR9 Pro (Ryzen AI Max+ 395 / Radeon 8060S gfx1151, 128 GB LPDDR5X, USB4-over-RDMA 80G, 524K ctx, 4 streams, PREFILL_CHUNK=8192, Vision ON):

| Metrica | Valor |
|---|---|
| Cold Prefill (120 W) | 2 318,7 tok/s (9K) · 2 353,0 tok/s (19,4K) · 2 380,2 tok/s (48,2K) |
| Cold Prefill (140 W boost) | 2 456,1 tok/s (19,4K) · 2 503,5 tok/s (48,2K) |
| Decode 1 stream (DSpark MTP, 120 W) | 71,8-72,8 tok/s general · 86,7 tok/s codigo |
| Decode 4 streams (Par4, DSpark MTP, 120 W) | 83,3 tok/s agregado |
| Pesos en memoria por nodo | 108,09 GiB |
| Runtime | 202 kernels HIP nativos, 0 Triton, 0 FP8, 0 spills VGPR/scratch |
| Sidecar Unbound v2 | 568/568 parches in-place, 0 MiB VRAM extra |

## Requisitos de hardware

- Memoria: dos nodos con 128 GB de LPDDR5X cada uno (Ryzen AI Max+ 395, Radeon 8060S gfx1151); los pesos cargan 108,09 GiB por nodo en la configuracion verificada.
- GPU: exclusivamente AMD Strix Halo (gfx1151) con ROCm/HIP. No se requiere NVIDIA ni CUDA. No se documenta soporte en tarjetas discretas consumer como RTX 4090.
- Repositorio companion: 20,2 GB total; el pack base sin sidecars Unbound ocupa unos 4,7 GiB y los sidecars Unbound anaden 2 x 5,03 GiB.
- Despliegue: engine StrixFoldQ (rama feat/dsv41-fitq2, tag fitq-2.0) sobre ROCm; se necesita build_fitq2_cache.py para generar rank-caches TP=2. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Red: interconexion USB4-over-RDMA a 80G entre nodos.
- Latencia y throughput: ver tabla de benchmarks (71,8-72,8 tok/s decode 1 stream; 2 318-2 503 tok/s prefill segun tamano y potencia).

## Comparativa con modelos similares

| Modelo | Categoria | Cuantizacion / bpw | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original, deepseek-ai) | Modelo base | No disponible | No disponible | No disponible | Hugging Face |
| AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw | Cuantizacion FITQ 2.0 | 3,25 bpw | No disponible | No disponible | Hugging Face |
| nokeepai/DeepSeek-V4.1-Flash-1214-Unbound | Variante sin censura | No disponible | No disponible | No disponible | Hugging Face |
| Este paquete (StrixFold) | Companion pack de artefactos | MTP fq2/fq4, sidecar 3,25 bpw | 524K (configurada) | MIT | Hugging Face + GitHub |

No se dispone de datos suficientes sobre modelos comparables de otros autores ni cifras de parametros y contexto para establecer una comparativa numerica fiable.

## Limitaciones y advertencias

- Los datos de benchmarks, parametros y entrenamiento del modelo base no se han publicado en la ficha; cualquier evaluacion de calidad del modelo debe remitirse al checkpoint original.
- El rendimiento reportado depende de configuraciones muy especificas (dos equipos Strix Halo con interconexion RDMA, PROMPT_CACHE_GIB=1.0, PREFILL_CHUNK=8192); no se garantiza en otros entornos.
- La cuantizacion a 3,25 bpw (con expertos MTP en 2,00 bpw) implica perdida de calidad significativa frente al modelo en BF16; no hay datos sobre la degradacion en tareas concretas.
- La variante Unbound v2 se describe como "uncensored source", lo que puede implicar contenidos no filtrados y riesgos regulatorios segun el pais.
- Sesgos conocidos: no hay informacion explicita en la ficha; heredados del modelo base.
- Riesgo de alucinacion propio de modelos de lenguaje de gran escala, agravado por la cuantizacion agresiva, sin evaluacion publicada.
- Requisitos muy especificos: solo hardware AMD gfx1151 (Strix Halo) con ROCm; no hay soporte documentado para GPUs NVIDIA ni para entornos cloud convencionales.
- La licencia MIT debe verificarse contra las condiciones del modelo base DeepSeek-V4.1-Flash-1214 y del unbound, que no se detallan en la informacion disponible.
- Cero descargas y un solo like en el momento de la consulta: no existe validacion comunitaria independiente del paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/akamotaco/DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw-StrixFold
- Engine StrixFoldQ: https://github.com/akamotaco/StrixFoldQ/tree/feat/dsv41-fitq2
- Checkpoint base cuantizado: https://huggingface.co/AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante unbound: https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
