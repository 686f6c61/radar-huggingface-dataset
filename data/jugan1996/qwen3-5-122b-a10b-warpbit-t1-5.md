# Jugan1996/Qwen3.5-122B-A10B-WarpBit-T1.5

## Resumen

Qwen3.5-122B-A10B-WarpBit-T1.5 es un checkpoint cuantizado del modelo MoE Qwen/Qwen3.5-122B-A10B (125B parametros totales, 256 expertos) publicado por el usuario Jugan1996. Aplica el formato de cuantizacion propietario WarpBit v0.6, que reduce el peso original en BF16 de 233,0 GiB a 27,75 GiB (una reduccion de 8,40x) sin datos de calibracion ni destilacion posterior.

El objetivo del checkpoint es permitir la ejecucion en una sola GPU de centro de datos de gama media (32-96 GB) sin offload, manteniendo el modelo MoE completo con sus 256 expertos enrutados. La cuantizacion combina una tasa efectiva de 1,75 bits por peso en los expertos MoE (1,50 b/w de carga util mas 0,25 b/w de metadatos) y 4,125 b/w en atencion, expertos compartidos y embeddings, mientras routers, normas, Conv1D, gates y MTP se mantienen en BF16/FP32 sin perdida.

Es relevante porque demuestra inferencia de un MoE de 125B en hardware consumer-prosumer y aceleradores no NVIDIA (Hygon DCU, AMD ROCm) con verificacion en silicio real, aunque el runtime necesario (WarpBit) es externo y tiene licencia AGPL-3.0 o comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), 48 capas, 256 expertos enrutados, top-8 |
| Parametros totales | 125B (modelo base); checkpoint cuantizado de 27,75 GiB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (se menciona soporte de 1M tokens en el runtime WarpInf-F2 para NIAH) |
| Tipos de cuantizacion | WarpBit v0.6 (warpbit_v6_moe_native): expertos MoE a 1,50 b/w, atencion/shared/embeddings a 4,125 b/w, routers/norms/gates/MTP en BF16/FP32 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (pesos); runtime WarpBit bajo AGPL-3.0 o licencia comercial |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-122B-A10B es un transformer MoE con 48 capas y 256 expertos enrutados con top-8. El checkpoint aplica cuantizacion nativa WarpBit v0.6 sin datos de calibracion ("100% Data-Free, Zero-Distillation"): los expertos MoE usan una pre-rotacion ortogonal F2-Chirp (Mod-01) y un "Gauge Key Vault" de 384 bytes con decodificacion Viterbi F2-FastReg-v3 en CUDA/HIP, con un SQNR de 8,87 dB. La atencion, los expertos compartidos y los embeddings usan WarpBit-H4 (4,125 b/w, F2-Chirp, SQNR 21,02 dB). Los routers, normas, Conv1D, gates y cabezas MTP permanecen en BF16/FP32.

La innovacion tecnica principal es el formato de bajo bit con decodificacion fusionada en kernels CUDA/HIP y la capacidad de ejecutar el MoE completo (256 expertos top-8) en una sola tarjeta. El runtime WarpBit incluye un modo WarpInf-F2 para escaneo de contexto de 1M tokens con 153 MiB de VRAM y 100 KB de SMEM. No se proporcionan datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.5-122B-A10B (capacidades heredadas del modelo original; la model card no las detalla).
- Generacion de codigo: la verificacion en AMD W7900D reporta salidas coherentes de codigo Python.
- Capacidades multilingues: la verificacion reporta salidas multilingues coherentes, aunque no se enumeran los idiomas soportados.
- Contexto largo: el runtime WarpInf-F2 soporta escaneo de 1M tokens con NIAH 5/5 (100%) en Hygon DCU.
- Tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de un MoE de 125B en una sola GPU de 40-48 GB: el checkpoint de 27,75 GiB cabe sin offload en A100-40GB, L40S 48GB, Radeon PRO W7900D 48GB o Hygon DCU BW 64GB, lo que permite servir el modelo completo en entornos con una unica tarjeta.
- Despliegue en hardware no NVIDIA: la verificacion nativa en Hygon DCU BW 64GB (gfx936, DTK 25.04/HIP 6.1) y AMD W7900D (gfx1100, ROCm 7.2.4) permite usar el modelo en infraestructura AMD o domestica china sin depender de CUDA.
- Experimentacion en investigacion con presupuesto de VRAM reducido: un investigador con una RTX PRO 6000 Blackwell 96GB o una A100-40GB puede ejecutar el modelo completo a 105 tok/s (CUDA Graph) o 38,6 tok/s (HIP Graph) para evaluar comportamiento de MoE a gran escala.
- Procesamiento de contexto largo: el modo WarpInf-F2 con escaneo de 1M tokens y 153 MiB de VRAM adicionales permite tareas de recuperacion en documentos extensos (NIAH verificado al 100%).
- Generacion de codigo en entornos con restricciones de memoria: las salidas de codigo Python verificadas en W7900D permiten usar el modelo como asistente de codigo en estaciones de trabajo con GPU AMD de 48 GB.
- Evaluacion de tecnicas de cuantizacion de bajo bit: el checkpoint sirve como referencia reproducible (PPL WikiText-2 de 7,18 en subconjunto no estandar de 16.352 tokens, ctx=512) para comparar formatos de cuantizacion en MoE.

## Benchmarks y rendimiento

| Metrica | NVIDIA A100-SXM4-40GB | Hygon DCU BW 64GB | AMD W7900D 48GB | RTX PRO 6000 Blackwell 96GB |
|---|---|---|---|---|
| VRAM residente / pico | 27,78 / 27,85 GiB | 27,77 / 27,84 GiB | 27,746 / 32,253 GiB | 26,92 / 29,76 GiB |
| MoE 48L 256E top-8 | 11,79 ms/tok | 24,83 ms/tok | 10,17 ms/tok | no disponible |
| LM-Head H4-Chirp | Tensor Core nativo | 0,7115 ms (552,8 GB/s) | 0,519 ms (758,2 GB/s) | no disponible |
| Decodificacion B=1 | no disponible | no disponible | 38,61 tok/s (HIP Graph) | 105,06 tok/s (CUDA Graph, mediana) |
| PPL WikiText-2 (16.352 tok, ctx=512, no estandar) | no disponible | no disponible | 7,1762 | 7,1861 |
| NIAH 1M contexto | no disponible | 5/5 (100%), 0,257 ms | no disponible | no disponible |
| NaN/Inf en 4.062 tensores | 0 | 0 | 0 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 27,75 GiB de pesos; residente en GPU entre 26,92 y 27,78 GiB segun plataforma; pico entre 27,84 y 32,25 GiB.
- GPU verificadas: NVIDIA A100-SXM4-40GB (sm_80, CUDA 13.0), NVIDIA RTX PRO 6000 Blackwell 96GB (sm_120), AMD Radeon PRO W7900D 48GB (gfx1100, ROCm 7.2.4), Hygon DCU BW 64GB (gfx936, DTK 25.04/HIP 6.1).
- GPU compatibles declaradas: Huawei Ascend 32GB HBM, NVIDIA A100 40/80GB, H100, L40S 48GB, AMD 55GB Developer, MI300X.
- Cabe en GPU consumer: no en RTX 4090 (24 GB); si en tarjetas de 32 GB o mas (RTX PRO 6000, W7900D, Ascend 32GB).
- Opciones de despliegue: runtime WarpBit (repositorio Lishu-Technologies/WarpBit, compilacion con `pip install --no-build-isolation -e .` y `warpbit build`, autodetecta CUDA o ROCm/HIP). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI pese a la etiqueta "vllm" en el repositorio.
- Latencia y throughput: 105,06 tok/s en RTX PRO 6000 (CUDA Graph, mediana, IQR 0,71), 58,29 tok/s Eager, 64,71 tok/s Lean; 38,61 tok/s en W7900D (HIP Graph), 30,47 tok/s Eager; MoE por token de 10,17 a 24,83 ms segun plataforma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-122B-A10B (base) | 125B MoE | no disponible | BF16 (233 GiB) | Apache-2.0 | Hugging Face |
| Qwen3.5-122B-A10B-WarpBit-T1.5 | 125B MoE (27,75 GiB) | no disponible | WarpBit v0.6 (1,75 b/w efectivo) | Apache-2.0 (pesos) + AGPL-3.0/comercial (runtime) | Hugging Face, ModelScope |
| Alternativas de cuantizacion estandar (GPTQ/AWQ) del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de expertos MoE a 1,50 b/w con SQNR de 8,87 dB implica una perdida de fidelidad notable en las capas de expertos; la PPL WikiText-2 reportada (7,18) se midio en un subconjunto no estandar de 16.352 tokens con contexto 512, por lo que no es comparable con evaluaciones estandar.
- El runtime necesario (WarpBit) tiene licencia AGPL-3.0 o comercial; el uso comercial del checkpoint requiere revisar la licencia del runtime, no solo la Apache-2.0 de los pesos.
- No se proporcionan datos sobre idiomas soportados, tool calling, modo thinking ni capacidades multimodales del modelo base.
- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan validar calidad frente al modelo base en BF16.
- El checkpoint tiene 66 descargas y 0 likes, sin validacion independiente de terceros; las verificaciones de silicio son del propio autor.
- El soporte de contexto de 1M tokens depende del modo WarpInf-F2 del runtime y solo se verifico en Hygon DCU; no se detalla el comportamiento en otras plataformas.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen3.5-122B-A10B-WarpBit-T1.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetria de verificacion (JSON): https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/verify_blackwell_g4_96g_3models.json
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/Qwen3.5-122B-A10B-WarpBit-T1.5
- Portal y licencias: https://github.lishudijun.com
- Contacto: founder@lishudijun.com
