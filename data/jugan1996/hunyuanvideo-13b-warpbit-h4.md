# Jugan1996/HunyuanVideo-13B-WarpBit-H4

## Resumen

HunyuanVideo-13B-WarpBit-H4 es una versión cuantizada a 4 bits del backbone MMDiT de 13B parámetros de tencent/HunyuanVideo, un modelo de generación de vídeo texto-a-vídeo. Lo publica el usuario Jugan1996 aplicando la técnica de cuantización WarpBit v0.6 en su variante H4-Chirp (4.125 bits por peso), que reduce el transformer de aproximadamente 25 GiB en BF16 a 6.66 GiB en disco.

El objetivo es permitir la inferencia completa de HunyuanVideo a 768x448 con 33 frames sin offloading de bloques a CPU en una única GPU de consumo de 12 GB, como una RTX 3060, con una latencia de 46.66 s por paso de denoising. La cuantización es 100% data-free, sin calibración ni destilación, y mantiene en BF16 sin pérdida las capas sensibles a la trayectoria temporal (time_in, vector_in, txt_in, img_in, modulación AdaLN y final_layer) para evitar parpadeo entre frames, deriva de color o bombeo de exposición.

Es relevante porque los modelos de vídeo de 13B en BF16 o FP8 no caben en GPUs de 12-24 GB sin offloading, y esta variante ofrece una alternativa práctica para hardware de consumo, con soporte tanto para CUDA (NVIDIA sm_80 a sm_120) como para ROCm/HIP en AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (video DiT) con cuantización WarpBit H4-Chirp |
| Parametros totales | 13B (backbone transformer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 simétrico por grupos de 128 con pre-rotación ortogonal F2-Chirp (4.125 b/w); capas temporales en BF16 sin pérdida |
| Idiomas soportados | en, zh |
| Licencia | other (upstream custom de tencent/HunyuanVideo; runtime AGPL-3.0 / comercial de WarpBit) |
| Formato de pesos | safetensors (2 shards, 6.66 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base es el backbone MMDiT de 13B parámetros de tencent/HunyuanVideo, un transformer de difusión para vídeo. La cuantización H4-Chirp aplica una pre-rotación ortogonal F2-Chirp (H_128 D_F2 H_128) antes de la cuantización INT4 simétrica por grupos de 128 con criterio MSE-óptimo sobre las proyecciones lineales del MMDiT, organizando los pesos en tiles Warp-Major para Tensor Cores. El proceso es 100% data-free: no requiere calibración ni destilación.

Las capas sensibles a la trayectoria temporal (time_in, vector_in, txt_in, img_in, modulación AdaLN y final_layer) se mantienen en BF16 sin pérdida. Los codificadores de texto (LLaVA-Llama3 y CLIP-L) y el VAE 3D se cargan sin cuantizar desde el repositorio upstream tencent/HunyuanVideo. El runtime WarpBit fusiona la pre-rotación F2-Chirp y la multiplicación INT4 en CUDA, y ofrece un modo Full-Turbo (FP16-acc + Triton INT8 SageAttn) para denoising rápido, disponible en el repositorio hermano T2.5.

## Capacidades

- Generación de vídeo texto-a-vídeo a 768x448 con 33 frames.
- Inferencia completa sin offloading de bloques a CPU en GPUs de 12 GB.
- Ejecución nativa en CUDA (NVIDIA sm_80, sm_86, sm_89, sm_90, hasta sm_120) y en ROCm/HIP (AMD gfx1100 y gfx1201).
- Integración con diffusers y ComfyUI según las etiquetas del repositorio.
- Soporte multilingüe de prompts en inglés y chino.
- Modo Full-Turbo opcional mediante el repositorio T2.5 (15.31 s/paso, 7.11 GiB de VRAM pico).
- No dispone de tool calling, agentes ni razonamiento multi-paso: es un modelo de difusión para vídeo.

## Casos de uso

- Generación de vídeo en equipos de consumo: crear clips de 768x448x33f en una RTX 3060 de 12 GB sin offloading, gracias a los 6.72 GiB residentes y 10.10 GiB pico del checkpoint.
- Prototipado rápido de ideas creativas: validar prompts y composiciones en local antes de escalar a GPUs de datacenter con el modelo BF16 completo.
- Pipelines de ComfyUI en estaciones de trabajo modestas: sustituir el checkpoint BF16 por esta variante cuantizada para mantener el flujo de trabajo sin cambiar de hardware.
- Investigación sobre cuantización de modelos de difusión: comparar la fidelidad de H4-Chirp frente a BF16 en métricas de suavidad de movimiento e iluminación con la misma semilla.
- Despliegue en hardware AMD: ejecutar el mismo checkpoint en RX 7900 XTX, W7900D o RX 9070 XT mediante el build HIP de WarpBit.
- Evaluación de coste-calidad en producción: usar la variante T2.5 (15.31 s/paso) para iteraciones rápidas y H4-Chirp (46.66 s/paso) para la renderización final con mayor fidelidad.

## Benchmarks y rendimiento

| Metrica (768x448x33f, sin offload) | BF16 original | WarpBit v0.6 H4-Chirp |
|---|---|---|
| Tamano del transformer en disco | ~25.0 GiB | 6.66 GiB (3.75x menor) |
| Precision efectiva | 16.0 b/w (BF16) | 4.125 b/w H4-Chirp + BF16 sin perdida en AdaLN/time/patch/proj_out |
| VRAM residente / pico | ~25.0 GiB (OOM en 12-24 GB) | 6.72 GiB / 10.10 GiB (3.72x menor) |
| Latencia por paso de denoising | OOM | 46.66 s/paso (frente a 49.94 s/paso de v0.2 T2.5) |

No se han publicado resultados de benchmarks cualitativos (FVD, CLIP score, etc.) en la informacion disponible. La model card incluye una comparativa visual emparejada con la misma semilla entre v0.2 T2.5, v0.6 F2-X10 (4.94 GiB) y v0.6 H4-Chirp (6.72 GiB).

## Requisitos de hardware

- VRAM estimada: 6.72 GiB residente y 10.10 GiB pico para el backbone cuantizado; los codificadores de texto y el VAE 3D se cargan aparte sin cuantizar.
- GPU mínima verificada: NVIDIA RTX 3060 12 GB (sm_86), con 46.66 s/paso.
- GPUs NVIDIA soportadas: sm_80, sm_86, sm_89, sm_90 y hasta sm_120 (Ampere, Ada, Hopper, Blackwell).
- GPUs AMD verificadas: RX 7900 XTX y W7900D 48 GB (gfx1100), RX 9070 XT (gfx1201).
- Cabe en GPU de consumo de 12 GB; no cabe en GPUs de 8 GB en la variante H4-Chirp (la variante T2.5 ocupa 7.11 GiB pico y está pensada para 8 GB).
- Despliegue: runtime WarpBit (build CUDA o HIP), integración con diffusers y ComfyUI. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Requisitos de software: Linux o WSL2, CUDA Toolkit (nvcc), PyTorch >= 2.3, diffusers.
- Throughput: 46.66 s/paso en RTX 3060 12 GB; 15.31 s/paso en la variante T2.5 Full-Turbo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HunyuanVideo-13B-WarpBit-H4 | 13B (4.125 b/w) | no disponible | 46.66 s/paso en RTX 3060 12 GB | other (upstream custom + runtime AGPL-3.0/comercial) | Hugging Face y ModelScope |
| tencent/HunyuanVideo (BF16) | 13B | no disponible | OOM en 12-24 GB | custom de Tencent | Hugging Face |
| Jugan1996/HunyuanVideo-13B-WarpBit-T2.5 | 13B cuantizado | no disponible | 15.31 s/paso, 7.11 GiB pico, cos 0.999913 vs BF16 | other | Hugging Face |
| WarpBit v0.6 F2-X10 | 13B cuantizado | no disponible | 4.94 GiB en disco | other | Hugging Face |

## Limitaciones y advertencias

- La cuantización INT4 introduce pérdida de fidelidad frente a BF16, aunque la model card afirma preservar la suavidad de movimiento y la iluminación; no hay métricas cuantitativas publicadas.
- Las capas temporales se mantienen en BF16 precisamente porque su cuantización provoca parpadeo entre frames, deriva de color y bombeo de exposición.
- La licencia es "other": los pesos derivan de tencent/HunyuanVideo con su licencia personalizada, y el runtime WarpBit tiene licencia AGPL-3.0 con opción comercial. Es necesario revisar ambas antes de uso comercial.
- El modelo solo procesa prompts en inglés y chino.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026: es un proyecto reciente sin validación comunitaria extensa.
- Los codificadores de texto (LLaVA-Llama3, CLIP-L) y el VAE 3D no están cuantizados y consumen VRAM adicional fuera de los 10.10 GiB pico del backbone.
- El soporte ROCm está verificado en kernels y extremo a extremo, pero las mediciones de rendimiento y las previsualizaciones visuales se realizaron en la GPU NVIDIA indicada.
- No se han publicado resultados de benchmarks estándar (FVD, CLIP score) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/HunyuanVideo-13B-WarpBit-H4
- Modelo base: https://huggingface.co/tencent/HunyuanVideo
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial de WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetría v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Documentación de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/HunyuanVideo-13B-WarpBit-H4
- Variante T2.5: https://huggingface.co/Jugan1996/HunyuanVideo-13B-WarpBit-T2.5
