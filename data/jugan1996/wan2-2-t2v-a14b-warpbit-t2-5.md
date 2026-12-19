# Jugan1996/Wan2.2-T2V-A14B-WarpBit-T2.5

## Resumen

Wan2.2-T2V-A14B-WarpBit-T2.5 es una version cuantizada del modelo de generacion de video texto-a-video Wan-AI/Wan2.2-T2V-A14B, publicada por el usuario Jugan1996. Se trata de un checkpoint de 27.000 millones de parametros totales organizado como dos expertos MoE de 14B cada uno (transformer y transformer_2), comprimido mediante la tecnica WarpBit v0.6 con cuantizacion de 2 bits por peso (2,50 b/w) y sin calibracion ni destilacion de datos.

El objetivo del modelo es reducir el peso en disco de aproximadamente 54,0 GiB en BF16 a 8,98 GiB totales (4,49 GiB por experto), con un pico de VRAM de 8,11 GiB, permitiendo ejecutar generacion de video texto-a-video en tarjetas graficas consumer de 12 GB como la RTX 3060. Incorpora aceleracion Full-Turbo con GEMM en Tensor Core con acumulacion FP16 y SageAttention INT8 en los 80 bloques de atencion, logrando 26,87 s por pasada frente a los 68,69 s de la variante H4.

Es relevante porque demuestra que es viable ejecutar un modelo DiT de video de 27B en hardware de gama media, con una similitud de coseno de velocidad de 0,999851 frente a BF16, y con soporte nativo para ROCm/HIP ademas de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con MoE de dos expertos (transformer y transformer_2), basada en Wan2.2 |
| Parametros totales | 27B (dos expertos de 14B) |
| Parametros activos | 14B por experto (MoE con dos expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit F2-X10 a 2,50 bits por peso (trellis de 1024 estados con codebook indexado por clave de 384 bytes) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 (pesos); runtime WarpBit bajo AGPL-3.0 / licencia comercial |
| Formato de pesos | safetensors (repo de 31,0 GB), compatible con diffusers |

## Arquitectura y entrenamiento

El modelo base Wan-AI/Wan2.2-T2V-A14B es un Diffusion Transformer (DiT) para generacion de video texto-a-video con arquitectura MoE compuesta por dos expertos de 14B parametros cada uno, sumando 27B totales. La cuantizacion aplicada en este checkpoint, denominada F2-X10, pre-rota ambos expertos con una transformacion F2-Chirp (H_128 D_F2 H_128) sin entrenamiento y los codifica sobre un trellis de 1024 estados con LUT cero e indexado por una clave de 384 bytes (VaultKey), a 2,50 bits por peso. Las capas AdaLN, scale_shift_table, patch_embedding y proj_out se mantienen en BF16 sin perdida.

El proceso de cuantizacion es 100% data-free (sin calibracion ni destilacion). El runtime WarpBit v0.6 anade Full-Turbo con GEMM en Tensor Core con acumulacion FP16 y SageAttention INT8 en los 80 bloques de atencion, alcanzando un coseno de velocidad de 0,999851 frente a BF16. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el uso de RLHF/DPO en el modelo base.

## Capacidades

- Generacion de video texto-a-video (pipeline text-to-video).
- Resolucion y duracion verificadas en la model card: 832x480 a 33 fotogramas.
- Soporte de dos expertos MoE con opcion de residencia dual (--dual-resident) en 12 GB de VRAM.
- Aceleracion Full-Turbo con SageAttention INT8 en los 80 bloques de atencion.
- Compatibilidad con diffusers (WanPipeline) y ComfyUI.
- Soporte nativo de CUDA (sm_80 a sm_120) y AMD ROCm/HIP (gfx1100, gfx1201).
- Idiomas: ingles y chino.
- No se menciona soporte de tool calling, agentes ni modos de razonamiento, al tratarse de un modelo generativo de video.

## Casos de uso

- Generacion de video en equipos consumer: el modelo permite crear clips de 832x480x33f en una RTX 3060 de 12 GB con 26,87 s por pasada, lo que habilita prototipado de video generativo sin acceso a GPUs de datacenter.
- Produccion de contenido audiovisual de bajo coste: al reducir el peso en disco a 8,98 GiB, se puede desplegar en estaciones de trabajo modestas para generar borradores de escenas a partir de prompts en ingles o chino.
- Investigacion en cuantizacion de modelos generativos: el checkpoint sirve como referencia reproducible de cuantizacion data-free a 2,50 b/w con coseno de velocidad de 0,999851 frente a BF16, util para validar tecnicas de compresion en DiT.
- Integracion en pipelines de ComfyUI: la compatibilidad declarada con ComfyUI permite incorporar el modelo a flujos de trabajo de generacion de video existentes sin reentrenamiento.
- Despliegue en hardware AMD: el soporte ROCm/HIP verificado en RX 7900 XTX, W7900D y RX 9070 XT permite usar el modelo en entornos sin GPUs NVIDIA.
- Generacion de video con residencia dual de expertos: la opcion --dual-resident mantiene ambos expertos de 14B en memoria simultaneamente en 12 GB, evitando el intercambio de expertos en aplicaciones de baja latencia.
- Evaluacion comparativa de cuantizaciones: permite comparar F2-X10 (4,49 GiB/experto) frente a H4-Chirp (7,25 GiB/experto) en el mismo hardware y con la misma semilla.

## Benchmarks y rendimiento

| Metrica (832x480x33f) | BF16 original | WarpBit H4 | WarpBit v0.6 F2-X10 Full-Turbo (este repo) |
|---|---|---|---|
| Tamano en disco (transformer + transformer_2) | ~54,0 GiB | 14,40 GiB | 8,98 GiB totales (4,49 GiB/experto, 6,0x de reduccion) |
| VRAM residente / pico | ~27,0 GiB/experto (OOM) | 7,25 / 10,79 GiB | 4,57 GiB/experto / 8,11 GiB pico |
| Latencia por pasada | OOM | 68,69 s/pasada | 26,87 s/pasada (2,56x mas rapido que H4) |
| Coseno de velocidad (Turbo vs. BF16 / F2 vs. H4) | 1,0000 | no disponible | 0,999851 (80/80 SageAttn) / 0,98404 |
| Codebook indexado por clave (VaultKey de 384 bytes) | no disponible | no disponible | Vault nativo de 384 bytes (vault_key_384b.json) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al tratarse de un modelo generativo de video.

## Requisitos de hardware

- VRAM estimada: 4,57 GiB residente por experto y 8,11 GiB pico en modo de un experto activo; ambos expertos caben simultaneamente en 12 GB con --dual-resident.
- GPU recomendadas: RTX 3060 12 GB (medicion real de la model card), GPUs NVIDIA sm_80/sm_86/sm_89/sm_90/sm_120 (Ampere, Ada, Hopper, Blackwell).
- Soporte AMD: ROCm/HIP verificado en RX 7900 XTX, W7900D 48 GB (gfx1100) y RX 9070 XT (gfx1201).
- Cabe en GPU consumer: si, en tarjetas de 10-12 GB o superiores.
- Opciones de despliegue: diffusers (WanPipeline), ComfyUI, runtime WarpBit v0.6 con kernels Triton y HIP.
- Requisitos de software: Linux o WSL2, CUDA Toolkit (nvcc), PyTorch >= 2.3, Triton >= 3.0.
- Latencia y throughput: 26,87 s por pasada en RTX 3060 12 GB a 832x480x33f en modo Full-Turbo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-T2V-A14B-WarpBit-T2.5 (este) | 27B (2x14B MoE) | no disponible | 26,87 s/pasada en RTX 3060 12 GB; coseno 0,999851 vs BF16 | Apache-2.0 (pesos) / AGPL-3.0 o comercial (runtime) | Hugging Face, ModelScope |
| Wan-AI/Wan2.2-T2V-A14B (BF16) | 27B (2x14B MoE) | no disponible | ~54,0 GiB en disco; ~27,0 GiB/experto VRAM (OOM en 12 GB) | Apache-2.0 | Hugging Face |
| Jugan1996/Wan2.2-T2V-A14B-WarpBit-H4 | 27B (2x14B MoE) | no disponible | 68,69 s/pasada; 7,25 GiB/experto residente, 10,79 GiB pico | Apache-2.0 (pesos) | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion visual y artefactos propios de la cuantizacion a 2,50 b/w; la model card reporta un coseno de velocidad de 0,999851 frente a BF16, pero no se aportan metricas de calidad perceptual (FVD, CLIP score).
- El runtime WarpBit se distribuye bajo AGPL-3.0 o licencia comercial, lo que puede restringir el uso comercial si no se adquiere la licencia comercial.
- La cuantizacion es data-free y sin destilacion, por lo que no hay garantia de que el comportamiento se mantenga en dominios fuera de los evaluados.
- Idiomas soportados limitados a ingles y chino; no se declara soporte de otros idiomas.
- No se dispone de informacion sobre longitud de contexto, sesgos conocidos ni datos de entrenamiento del modelo base.
- El soporte AMD ROCm esta verificado en kernels y telemetria, pero las mediciones de rendimiento y las previsualizaciones se realizaron en la GPU NVIDIA indicada.
- Requiere Linux o WSL2 y CUDA Toolkit; no se menciona soporte nativo en Windows.
- El checkpoint tiene 118 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Wan2.2-T2V-A14B-WarpBit-T2.5
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Variante H4: https://huggingface.co/Jugan1996/Wan2.2-T2V-A14B-WarpBit-H4
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetria v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Documentacion de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/Wan2.2-T2V-A14B-WarpBit-T2.5
