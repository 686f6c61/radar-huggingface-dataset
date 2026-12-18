# Jugan1996/Qwen3.8-Flash-Next-WarpBit-T2.0

## Resumen

Qwen3.8-Flash-Next-WarpBit-T2.0 es un checkpoint cuantizado de Qwen3.8-Flash-Next-FP8 (185B de parametros totales, arquitectura MoE con 512 expertos y top-10 activo) publicado por el usuario Jugan1996. La cuantizacion aplica WarpBit v0.6, un formato nativo de baja precision (2,25 bits por peso efectivos en los expertos MoE enrutados y 4,125 b/w en atencion, expertos compartidos, vision y embeddings) que reduce el peso en GPU de 172,8 GiB en FP8 a aproximadamente 36,29 GiB, con los embeddings PLE desplazados a CPU (26,82 GiB en shards mmap INT4-G32, sin consumo de VRAM).

El objetivo del modelo es habilitar la inferencia de un MoE de 185B en una unica tarjeta de centro de datos, sin offload parcial, con un proceso de cuantizacion declarado como data-free (sin datos de calibracion, sin GPTQ, sin destilacion KL post-hoc). El repositorio ocupa 67,8 GB en safetensors y se distribuye bajo licencia Apache 2.0, mientras que el runtime necesario (WarpBit) se ofrece bajo AGPL 3.0 con licencia comercial alternativa.

Su relevancia actual radica en la combinacion de un modelo base de gama alta con un esquema de compresion extremo verificado en hardware variado (Hygon DCU, AMD W7900D, NVIDIA RTX PRO 6000 Blackwell), lo que lo convierte en una opcion a evaluar para despliegues con restricciones severas de HBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (512 expertos, top-10 activo) con PLE (N-gram embeddings) y vision |
| Parametros totales | 185B |
| Parametros activos | No disponible (top-10 de 512 expertos; no se indica el numero exacto de parametros activos) |
| Longitud de contexto | No disponible de forma explicita; se menciona verificacion NIAH a 1M de contexto con WarpInf-F2 |
| Tipos de cuantizacion | WarpBit v0.6: 2,00 b/w payload (2,25 b/w efectivo) en expertos MoE; WarpBit-H4 4,125 b/w en atencion, expertos compartidos, vision y embeddings; BF16/FP32 sin perdida en routers, norms, conv1D, MTP; PLE en INT4-G32/G64 en CPU |
| Idiomas soportados | No disponible (la model card menciona salidas coherentes en ingles, multilingues y codigo Python) |
| Licencia | Apache 2.0 (pesos); runtime WarpBit bajo AGPL 3.0 o licencia comercial |
| Formato de pesos | safetensors (WarpBit v0.6, `warpbit_v6_moe_native`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next-FP8, un transformer MoE de 48 capas con 512 expertos enrutados y top-10 activo, acompanado de expertos compartidos, hiper-conexiones, routers, MTP (multi-token prediction) y un modulo de vision. La cuantizacion WarpBit v0.6 introduce varias tecnicas propietarias: pre-rotacion ortogonal `F2-Chirp` en los expertos MoE, un `Gauge Key Vault` nativo de 384 bytes con decodificacion Viterbi `F2-FastReg-v3` en CUDA/HIP, y un esquema `H4` de 4,125 b/w para las capas densas. Los embeddings PLE (128 shards de 2,5M x 160) se almacenan en disco en INT4-G32 y se consultan por mmap desde CPU, con 0,00 GiB de VRAM en GPU.

El proceso de cuantizacion se declara 100% data-free: no emplea datos de calibracion, GPTQ, Cholesky LDLQ ni destilacion KL post-hoc. La model card reporta paridad bit-exacta (coseno 1,0000) entre la implementacion de referencia y los kernels fusionados de MoE y LM-head, y valores de SQNR de 11,83 dB con coseno de forward SwiGLU de 0,911 en los expertos enrutados. No se proporcionan datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO), ya que esta ficha cubre unicamente el checkpoint cuantizado.

## Capacidades

- Generacion de texto autoregresiva con soporte de contexto largo (verificado NIAH a 1M de tokens con WarpInf-F2).
- Razonamiento multi-paso y modo de pensamiento (etiquetas think) heredados del modelo base Qwen3.8-Flash-Next.
- Generacion de codigo, con salidas verificadas en Python.
- Capacidades multilingues (la model card cita salidas coherentes en varios idiomas, sin listado detallado).
- Vision: el modulo de vision se conserva cuantizado en WarpBit-H4.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes: no disponible de forma explicita.
- MTP (multi-token prediction) conservado en BF16/FP32 sin perdida.
- Ejecucion en una sola GPU con decodificacion por grafos HIP nativos y kernels fusionados de MoE.

## Casos de uso

- Inferencia de un MoE de 185B en una unica GPU de 48-96 GB: el checkpoint de 36,29 GiB cabe sin offload en A100 40/80 GB, L40S 48 GB, H100 80 GB, RTX PRO 6000 96 GB, AMD W7900D 48 GB, MI300X y Hygon DCU BW 64 GB, lo que permite servir el modelo en nodos de un solo acelerador.
- Procesamiento de documentos largos y analisis de repositorios: el soporte verificado de 1M de contexto con NIAH 5/5 y un escaneo de 0,257 ms con 153 MiB de VRAM pico lo hace adecuado para tareas de recuperacion sobre corpus extensos.
- Generacion de codigo en pipelines de desarrollo: las pruebas en vivo reportan salidas coherentes en Python; puede integrarse en flujos de autocompletado o revision si se anade el runtime WarpBit al entorno.
- Asistencia conversacional multilingue: el modelo base conserva capacidades multilingues y el checkpoint mantiene la coherencia de salida en ingles y otros idiomas, con 25,64 tok/s en B=1 sobre W7900D.
- Despliegue en entornos con GPUs no NVIDIA: la verificacion nativa en Hygon DCU (`gfx936`) y AMD ROCm/HIP (`gfx1100`) permite usar el modelo en infraestructura domestica o alternativa sin recompilar a CUDA.
- Evaluacion de tecnicas de cuantizacion extrema: util como referencia para investigadores que comparan esquemas data-free de 2 bits frente a FP8 o BF16 en modelos MoE grandes.
- Prototipado de agentes con contexto largo: la combinacion de 1M de contexto y MTP en BF16 permite experimentar con razonamiento multi-paso si se anaden capas de orquestacion.

## Benchmarks y rendimiento

| Metrica | Valor medido | Hardware |
|---|---|---|
| Perplejidad WikiText-2 (16.352 tokens, ctx=512, no estandar) | 4,0141 | AMD W7900D 48 GB |
| MoE fusionado 48L 512E Top-10 (bits=4) | 14,31 ms/tok (0,2982 ms/capa) | Hygon DCU BW 64 GB |
| MoE fusionado Turbo-Max v5 | 9,31 ms/tok (0,2650 ms/capa) | AMD W7900D 48 GB |
| LM-Head H4-Chirp (248.320 x 2.560) | 0,5893 ms (556,2 GB/s) | Hygon DCU BW 64 GB |
| LM-Head H4-Chirp | 0,435 ms (754,3 GB/s) | AMD W7900D 48 GB |
| Lookup CPU-PLE (128 shards, dim=160, G32) | 3,308 ms/tok (16 n-gramos) | Hygon DCU BW 64 GB |
| NIAH 1M contexto | 5/5 (100%), 0,257 ms de escaneo, 153 MiB pico | Hygon DCU BW 64 GB |
| Generacion B=1 end-to-end | 25,64 tok/s (grafo HIP nativo), 18,15 tok/s eager | AMD W7900D 48 GB |
| Integridad de shards (227.612 tensores GPU) | 0 NaN/Inf | Hygon DCU BW 64 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son mediciones de sistema (latencia, throughput, perplejidad en un subconjunto no estandar) y no permiten comparar calidad con el modelo base FP8 o BF16.

## Requisitos de hardware

- VRAM estimada: 36,29 GiB para los pesos en GPU (35,96 GiB residentes en RTX PRO 6000, 35,326 GiB end-to-end en W7900D, 36,283 GiB residentes en Hygon DCU). Los embeddings PLE ocupan 26,82 GiB en disco y se consultan por mmap desde CPU con 0,00 GiB de VRAM adicional.
- GPUs recomendadas: NVIDIA A100 40/80 GB, L40S 48 GB, H100 80 GB, RTX PRO 6000 96 GB; AMD Radeon PRO W7900D 48 GB, MI300X; Hygon DCU BW 64 GB. Cabe en consumer GPU de 48 GB o superior; no cabe en RTX 4090 (24 GB).
- Opciones de despliegue: runtime WarpBit (repositorio Lishu-Technologies/WarpBit) con compilacion nativa CUDA (`csrc/build.sh`) o ROCm/HIP (`csrc/build_hip.sh`), e integracion con `transformers` (verificado con versiones 5.24.0 y 5.27.1). La etiqueta `vllm` aparece en los tags del repositorio, pero no se detalla la integracion.
- Latencia y throughput: 25,64 tok/s en B=1 con grafo HIP nativo y 18,15 tok/s en eager sobre W7900D; 14,31 ms/tok en el MoE fusionado sobre Hygon DCU. No se reportan cifras de batch mayor ni de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-WarpBit-T2.0 (este) | 185B (MoE 512E top-10) | 1M verificado en NIAH | WarpBit v0.6, ~2,25 b/w efectivo, 36,29 GiB GPU | Apache 2.0 (pesos) + runtime AGPL 3.0/comercial | Hugging Face, ModelScope |
| Qwen3.8-Flash-Next-FP8 (base) | 185B (MoE 512E top-10) | No disponible | FP8, 172,8 GiB | Apache 2.0 | Hugging Face |
| Qwen3.8-Flash-Next BF16 (base) | 185B (MoE 512E top-10) | No disponible | BF16, ~345 GiB | Apache 2.0 | No disponible en la informacion proporcionada |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,25 b/w efectivo introduce perdida de calidad: la model card reporta SQNR de 11,83 dB y coseno de forward SwiGLU de 0,911 en los expertos enrutados, valores que implican degradacion medible frente al modelo FP8 base.
- La unica metrica de calidad reportada es una perplejidad WikiText-2 de 4,0141 sobre 16.352 tokens con contexto 512, un protocolo no estandar que no permite comparacion directa con evaluaciones publicas.
- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo, alucinacion o seguridad.
- El runtime WarpBit se distribuye bajo AGPL 3.0; para uso comercial en produccion es necesaria la licencia comercial del proyecto. Los pesos son Apache 2.0, pero el modelo es inutilizable sin el runtime.
- La inferencia requiere compilacion nativa de kernels CUDA o HIP y versiones concretas de `transformers` (5.24.0/5.27.1) y PyTorch (2.14.1+cu130 en la verificacion Blackwell); no se garantiza compatibilidad con versiones anteriores.
- Los embeddings PLE residen en disco (26,82 GiB) y se consultan por mmap desde CPU, lo que anade 3,308 ms/tok de latencia y requiere almacenamiento rapido y acceso a CPU con ancho de banda suficiente.
- El checkpoint no cabe en GPUs de consumo de 24 GB; el minimo practico es 48 GB.
- La informacion sobre tool calling, agentes, idiomas soportados y contexto maximo oficial es incompleta en la model card.
- El proyecto esta asociado a un autor individual (Jugan1996) y a un runtime con licencia dual; conviene auditar los kernels antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen3.8-Flash-Next-WarpBit-T2.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetria de verificacion Blackwell: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/verify_blackwell_g4_96g_3models.json
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/Qwen3.8-Flash-Next-WarpBit-T2.0
- Portal y licencias empresariales: https://github.lishudijun.com
- Contacto: founder@lishudijun.com
