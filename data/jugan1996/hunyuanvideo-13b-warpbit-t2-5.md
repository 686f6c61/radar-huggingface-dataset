# Jugan1996/HunyuanVideo-13B-WarpBit-T2.5

## Resumen

HunyuanVideo-13B-WarpBit-T2.5 es una versión cuantizada del modelo de generación de vídeo texto-a-vídeo tencent/HunyuanVideo (13B parámetros, arquitectura MMDiT) publicada por el usuario Jugan1996. La cuantización utiliza WarpBit v0.6 en modo F2-X10 (2,50 bits por peso), un esquema 100 % data-free que comprime el transformer de aproximadamente 25 GiB en BF16 a 4,84 GiB en disco. El objetivo es ejecutar el modelo completo en GPUs de 8 GB de VRAM sin descarga de bloques a CPU.

La relevancia de esta ficha radica en que permite inferencia de un modelo de vídeo de 13B en hardware de consumo (por ejemplo, RTX 3060 12 GB o incluso GPUs de 8 GB), con un pico de VRAM medido de 7,11 GiB y una latencia de 15,31 s/paso en RTX 3060. La cuantización es compatible con NVIDIA (sm_80 a sm_120) y AMD ROCm/HIP (gfx1100 y gfx1201), y se integra con diffusers y ComfyUI.

El modelo está orientado a text-to-video y soporta los idiomas inglés y chino. La licencia se declara como "other", con los pesos base sujetos a la licencia upstream de Tencent y el runtime WarpBit bajo AGPL-3.0 con opción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MMDiT (Diffusion Transformer para vídeo) |
| Parámetros totales | 13B (modelo base HunyuanVideo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no aplica en text-to-video; resolución de ejemplo 768×448×33 fotogramas) |
| Tipos de cuantización | WarpBit F2-X10, 2,50 bits/peso, trellis de 1024 estados con codebook de 384 bytes |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | other (pesos upstream Tencent + runtime WarpBit AGPL-3.0/comercial) |
| Formato de pesos | safetensors en 2 shards (4,84 GiB en disco), compatible con diffusers |

## Arquitectura y entrenamiento

El modelo base HunyuanVideo emplea una arquitectura MMDiT (Multimodal Diffusion Transformer) de 13B parámetros para generación de vídeo a partir de texto. Esta versión no reentrena el modelo: aplica una cuantización post-entrenamiento sin datos ni destilación (zero-calibration, zero-distillation).

La técnica WarpBit F2-X10 pre-rota cada proyección lineal del MMDiT mediante F2-Chirp (H_128 D_F2 H_128) y codifica los pesos en un trellis de 1024 estados sin LUT, con un codebook de 384 bytes (VaultKey). Las capas AdaLN, time_in y proj_out se mantienen en BF16 sin pérdida. El runtime Full-Turbo combina matmul en Tensor Cores con acumulación FP16 y SageAttn INT8 en Triton sobre 60 de las 62 capas de atención de vídeo. La fidelidad medida frente a BF16 es de 0,999913 de coseno de velocidad (0,99437 frente a la variante H4).

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución de ejemplo 768×448 y 33 fotogramas.
- Inferencia en GPUs de 8 GB de VRAM sin offload a CPU (pico medido de 7,11 GiB).
- Compatibilidad con diffusers y ComfyUI.
- Soporte de atención optimizada SageAttn INT8 en Triton.
- Ejecución en NVIDIA (sm_80, sm_86, sm_89, sm_90, hasta sm_120) y AMD ROCm/HIP (gfx1100, gfx1201).
- Soporte multilingüe de prompts en inglés y chino.
- No dispone de tool calling, agentes ni modo de razonamiento (es un modelo de difusión de vídeo).

## Casos de uso

- Generación de vídeo en equipos de consumo: un desarrollador con una RTX 3060 12 GB o una GPU de 8 GB puede generar clips de 768×448×33 fotogramas sin offload, con 15,31 s/paso, lo que hace viable la experimentación local sin infraestructura en la nube.
- Prototipado de pipelines de vídeo en ComfyUI: al ser compatible con ComfyUI y diffusers, se integra en flujos de trabajo existentes para previsualizar prompts y ajustar parámetros antes de escalar a GPUs mayores.
- Investigación en cuantización de modelos de difusión: sirve como referencia reproducible para evaluar el impacto de la cuantización 2-bit en la fidelidad de velocidad (coseno 0,999913 frente a BF16) y en la latencia.
- Despliegue en estaciones de trabajo AMD: gracias al soporte ROCm/HIP verificado en RX 7900 XTX, W7900D y RX 9070 XT, permite generar vídeo en hardware AMD sin depender de CUDA.
- Generación de material audiovisual de bajo coste: para equipos pequeños que necesitan clips cortos de demostración o storyboards animados sin presupuesto de GPU de datacenter.
- Evaluación comparativa de esquemas de compresión: al publicar telemetría JSON y comparativas paired same-seed frente a v0.2 y H4, es útil para comparar WarpBit con GGUF Q4 en términos de VRAM y latencia.

## Benchmarks y rendimiento

Datos publicados en la model card (RTX 3060 12 GB, 768×448×33 fotogramas, sin offload):

| Métrica | BF16 original | WarpBit v0.2 T2.5 | WarpBit v0.6 F2-X10 Full-Turbo |
|---|---|---|---|
| Tamaño del transformer en disco | ~25,0 GiB | ~5,4 GiB | 4,84 GiB (2 shards, reducción 5,16×) |
| VRAM residente / pico | ~25,0 GiB (OOM) | ~5,5 GiB | 4,94 GiB / 7,11 GiB |
| Latencia por paso de denoising | OOM | 49,94 s/paso | 15,31 s/paso (3,26× frente a v0.2) |
| Coseno de velocidad (Turbo vs. BF16 / F2 vs. H4) | 1,0000 | — | 0,999913 (60/62 SageAttn) / 0,99437 |
| Codebook con clave (VaultKey 384 bytes) | — | — | Vault Native64 de 384 bytes |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo de generación de vídeo y no de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,94 GiB residente y 7,11 GiB de pico en resolución 768×448×33 fotogramas; apto para GPUs de 8 GB sin offload.
- GPU recomendadas: RTX 3060 12 GB (medido), GPUs NVIDIA con sm_80, sm_86, sm_89, sm_90 y hasta sm_120; AMD RX 7900 XTX, W7900D 48 GB (gfx1100) y RX 9070 XT (gfx1201) con ROCm/HIP.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB o más (pico de 7,11 GiB).
- Opciones de despliegue: diffusers, ComfyUI y el runtime WarpBit (compilación con `warpbit build` o `csrc/build_hip.sh` para HIP).
- Requisitos de software: Linux o WSL2, CUDA Toolkit (`nvcc`), PyTorch ≥ 2.3, Triton ≥ 3.0.
- Latencia y throughput: 15,31 s/paso de denoising en RTX 3060 12 GB con Full-Turbo; no se dispone de throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | VRAM pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HunyuanVideo-13B-WarpBit-T2.5 (este) | 13B | 768×448×33f | 7,11 GiB | other (upstream Tencent + runtime AGPL-3.0/comercial) | Hugging Face y ModelScope |
| tencent/HunyuanVideo (BF16) | 13B | 768×448×33f | ~25 GiB (OOM en 12 GB) | other | Hugging Face |
| Jugan1996/HunyuanVideo-13B-WarpBit-H4 | 13B | 768×448×33f | 10,10 GiB (6,72 GiB residente) | other | Hugging Face |
| GGUF Q4 de HunyuanVideo (referencia citada en la model card) | 13B | 768×448×33f | ~7,5–8,5 GiB solo pesos, con offload | other | no disponible en la información |

La comparativa se limita a variantes del mismo modelo base; no se han proporcionado datos de otros modelos de vídeo comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al heredar el modelo base, puede reflejar los sesgos de los datos de entrenamiento de HunyuanVideo.
- Riesgo de alucinación: no disponible; en generación de vídeo se manifiesta como incoherencias visuales o temporales, no medidas en la model card.
- Limitaciones de contexto o idioma: prompts soportados en inglés y chino; no se documenta soporte de otros idiomas.
- Restricciones de licencia: los pesos upstream son de Tencent con licencia "other"; el runtime WarpBit es AGPL-3.0 con licencia comercial separada. Es necesario revisar ambas antes de uso comercial en producción.
- Caveats para producción: el modelo está cuantizado a 2,50 bits/peso, por lo que puede haber pérdida de calidad visual no cuantificada más allá del coseno de velocidad; las métricas de rendimiento se midieron en una única GPU (RTX 3060 12 GB) y la verificación en AMD ROCm se documenta aparte en `docs/HARDWARE.md`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Requiere compilación del runtime WarpBit y no funciona con un simple `pip install` de diffusers sin el backend.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/HunyuanVideo-13B-WarpBit-T2.5
- Modelo base: https://huggingface.co/tencent/HunyuanVideo
- Variante H4: https://huggingface.co/Jugan1996/HunyuanVideo-13B-WarpBit-H4
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Telemetría v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Licencia comercial WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Documentación de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/HunyuanVideo-13B-WarpBit-T2.5
