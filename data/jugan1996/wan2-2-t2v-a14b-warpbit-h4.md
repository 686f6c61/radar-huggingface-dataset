# Jugan1996/Wan2.2-T2V-A14B-WarpBit-H4

## Resumen

Wan2.2-T2V-A14B-WarpBit-H4 es una versión cuantizada del modelo de generación de vídeo texto-a-vídeo Wan2.2-T2V-A14B de Wan-AI, publicada por el usuario Jugan1996. Se trata de un modelo de difusión con arquitectura DiT (Diffusion Transformer) y topología MoE de doble experto: un experto de ruido alto y otro de ruido bajo, cada uno de 14B parámetros, con un total de 27B parámetros.

La aportación principal es la cuantización WarpBit v0.6 en formato H4-Chirp, que comprime cada experto de aproximadamente 27 GiB en BF16 a 7,20 GiB en disco y 7,25 GiB residentes en VRAM, con un pico de 10,79 GiB. Esto permite ejecutar el modelo completo en una única GPU de consumo de 12 GB, como una RTX 3060, sin descarga por bloques a CPU durante el proceso de denoising.

Es relevante porque los modelos de generación de vídeo de gran tamaño suelen requerir GPUs de 40-80 GB. Esta cuantización sin calibración ni destilación (100% data-free) reduce el requisito de VRAM en un factor de 3,72 veces, manteniendo las capas sensibles a la trayectoria de denoising en BF16 sin pérdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con MoE de doble experto (high-noise + low-noise) |
| Parametros totales | 27B (14B por experto) |
| Parametros activos | 14B por fase de denoising (un experto activo cada vez) |
| Longitud de contexto | No disponible (modelo texto-a-vídeo, no LLM) |
| Tipos de cuantizacion | WarpBit v0.6 H4-Chirp, 4.125 bits por peso (INT4 simétrico por grupos de 128), capas sensibles en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 (pesos); runtime WarpBit con licencia AGPL-3.0 / comercial |
| Formato de pesos | Safetensors (repo de 30,9 GB), compatible con diffusers y ComfyUI |

## Arquitectura y entrenamiento

El modelo base, Wan2.2-T2V-A14B, emplea una arquitectura de difusión basada en transformer (DiT) con dos expertos MoE: `transformer` (experto de ruido alto) y `transformer_2` (experto de ruido bajo). El traspaso entre ambos ocurre en un `boundary_ratio` de 0,875. Cada experto tiene 14B parámetros, lo que suma 27B en total.

La cuantización WarpBit H4-Chirp aplica una pre-rotación a cada capa lineal mediante F2-Chirp (`H_128 D_F2 H_128`), seguida de cuantización INT4 simétrica con grupos de 128 y criterio MSE-optimal, empaquetada en tiles Warp-Major para Tensor Cores. El proceso es 100% data-free: no requiere calibración ni destilación. Las capas sensibles a la trayectoria de denoising (`time_embedding`, `condition_embedder`, `scale_shift_table`, `patch_embedding`, `proj_out`) se mantienen en BF16 sin pérdida para preservar la transición entre expertos. El codificador de texto UMT5-XXL y el VAE 3D de Wan no se cuantizan y se cargan desde el modelo original.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución de 832x480 y 33 fotogramas en las pruebas publicadas.
- Pipeline de difusión de doble experto con traspaso automático en `boundary_ratio=0.875`.
- Soporte multilingüe en inglés y chino para las instrucciones de texto.
- Compatible con diffusers (`WanPipeline`) y ComfyUI.
- Ejecución en GPUs NVIDIA con arquitecturas sm_80 a sm_120 (Ampere, Ada, Hopper, Blackwell) y en GPUs AMD ROCm/HIP (gfx1100, gfx1201).
- Modo de bajo VRAM: cada experto cabe residente en 12 GB sin descarga por bloques a CPU.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente, al ser un modelo de generación de vídeo.

## Casos de uso

- Generación de vídeo en equipos de consumo: un desarrollador con una RTX 3060 de 12 GB puede generar clips de 832x480x33f con el modelo completo, ya que cada experto ocupa 7,25 GiB residentes y el pico es de 10,79 GiB, sin necesidad de GPU profesional.
- Prototipado rápido de pipelines texto-a-vídeo: el modelo se integra en diffusers (`WanPipeline`) y ComfyUI, lo que permite iterar sobre prompts y parámetros de muestreo sin montar infraestructura de 40 GB.
- Evaluación de cuantizaciones en investigación: al ser una compresión data-free con capas BF16 preservadas, sirve como referencia para medir el impacto de INT4 en modelos de difusión de vídeo comparando con el BF16 original.
- Despliegue en estaciones de trabajo con GPU AMD: el checkpoint funciona nativamente en ROCm/HIP (verificado en RX 7900 XTX y RX 9070 XT), lo que permite usarlo en entornos sin NVIDIA.
- Generación de material audiovisual en idioma chino o inglés: el codificador UMT5-XXL sin cuantizar soporta instrucciones en ambos idiomas.
- Servicios de generación de vídeo con presupuesto de VRAM limitado: el traspaso único entre expertos a `boundary_ratio=0.875` evita el thrashing de PCIe que provocaría el FP8 o un GGUF Q4 con descarga por bloques.

## Benchmarks y rendimiento

| Metrica (832x480x33f) | BF16 original | WarpBit v0.6 H4-Chirp |
|---|---|---|
| Huella en disco (transformer + transformer_2) | ~54,0 GiB (~27,0 GiB/experto) | 14,40 GiB total (7,20 GiB/experto) |
| Precision efectiva | 16,0 b/w (BF16) | 4,125 b/w H4-Chirp + BF16 en capas sensibles |
| VRAM residente / pico | ~27,0 GiB/experto (OOM en 12-24 GB) | 7,25 GiB/experto / 10,79 GiB pico |
| Latencia por pasada (atención BF16) | OOM | 68,69 s/pasada (sin offload por bloques) |

No se han publicado resultados de benchmarks de calidad visual (FVD, CLIP score, etc.) en la informacion disponible. El autor incluye una comparación visual emparejada con la misma semilla entre versiones v0.2 T2.5, v0.6 F2-X10 y v0.6 H4-Chirp, pero sin métricas numéricas de calidad.

## Requisitos de hardware

- VRAM estimada: 7,25 GiB residentes por experto y 10,79 GiB de pico en la configuración H4-Chirp; el modelo completo en BF16 requiere ~27 GiB por experto.
- GPU recomendadas: RTX 3060 12 GB (verificada por el autor), GPUs NVIDIA sm_80 a sm_120 (Ampere, Ada, Hopper, Blackwell) y AMD ROCm/HIP gfx1100 y gfx1201 (RX 7900 XTX, W7900D, RX 9070 XT).
- Cabe en GPU de consumo: sí, en cualquier NVIDIA con 12 GB o más de VRAM.
- Opciones de despliegue: diffusers (`WanPipeline`), ComfyUI y el runtime WarpBit (compilación CUDA con `nvcc` o HIP con `bash csrc/build_hip.sh`). Requiere Linux o WSL2, CUDA Toolkit, PyTorch >= 2.3.
- Latencia y throughput: 68,69 s por pasada en RTX 3060 12 GB con atención BF16 y sin offload por bloques. El autor remite a la variante T2.5 para 26,87 s por pasada (2,56 veces más rápida) con 4,57 GiB por experto.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM por experto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-T2V-A14B (BF16) | 27B (14B x 2) | ~27,0 GiB | 16 b/w | Apache-2.0 | Hugging Face (Wan-AI) |
| Wan2.2-T2V-A14B-WarpBit-H4 | 27B (14B x 2) | 7,25 GiB (pico 10,79 GiB) | 4,125 b/w | Apache-2.0 (pesos) | Hugging Face (Jugan1996) |
| Wan2.2-T2V-A14B-WarpBit-T2.5 | 27B (14B x 2) | 4,57 GiB | No disponible | Apache-2.0 (pesos) | Hugging Face (Jugan1996) |
| FP8 del modelo base | 27B (14B x 2) | ~14 GiB | 8 b/w | Apache-2.0 | No disponible como checkpoint publicado |

La variante T2.5 del mismo autor es más agresiva en compresión (4,57 GiB por experto, 26,87 s por pasada) pero con menor precisión efectiva; H4-Chirp prioriza la fidelidad preservando capas BF16. El FP8 mencionado en la model card no llega a caber en 12 GB para un solo experto y obliga a streaming por PCIe.

## Limitaciones y advertencias

- La cuantización INT4 introduce pérdida de calidad frente al BF16 original; el autor no publica métricas objetivas de calidad visual (FVD, CLIP score) para cuantificarla.
- El runtime WarpBit tiene licencia AGPL-3.0 con opción comercial separada; el uso de los pesos es Apache-2.0, pero el runtime puede imponer obligaciones adicionales en producción.
- Los pesos cuantizados son específicos de WarpBit: no funcionan en vLLM, llama.cpp ni TGI, y requieren el runtime WarpBit o integración compatible con diffusers.
- El codificador de texto UMT5-XXL y el VAE 3D no están cuantizados y deben cargarse desde el modelo base, lo que añade VRAM y disco fuera de los 7,25 GiB por experto.
- Las mediciones de latencia y las previsualizaciones se realizaron en una RTX 3060 12 GB; el rendimiento en GPUs AMD ROCm está verificado a nivel de kernel pero no se publican cifras de throughput por tarjeta.
- Solo se soportan instrucciones en inglés y chino; no hay datos sobre otros idiomas.
- El repositorio tiene 129 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es limitada.
- No se dispone de información sobre sesgos del modelo base ni sobre restricciones de contenido en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Wan2.2-T2V-A14B-WarpBit-H4
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Variante T2.5: https://huggingface.co/Jugan1996/Wan2.2-T2V-A14B-WarpBit-T2.5
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetría de resultados v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Documentación de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/Wan2.2-T2V-A14B-WarpBit-H4
