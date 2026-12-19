# Jugan1996/Qwen-Image-2512-WarpBit-H4

## Resumen

Qwen-Image-2512-WarpBit-H4 es una version cuantizada a 4.125 bits por peso del transformer de difusion Qwen-Image-2512 de Qwen (Alibaba), un backbone MMDiT de 20.000 millones de parametros con 60 bloques y dimension 3072. La publica el usuario Jugan1996 dentro del ecosistema WarpBit v0.6, un esquema de cuantizacion "zero-calibration" y "zero-distillation" que no requiere imagenes de calibracion ni destilacion para comprimir el modelo.

El objetivo es hacer viable la inferencia nativa a 1024x1024 en una unica GPU de 12 GB de VRAM: el transformer BF16 original ocupa 38,06 GiB, mientras que esta build H4-Chirp lo reduce a 9,95 GiB en disco (10,08 GiB residentes y 10,75 GiB de pico) con un factor de compresion de 3,78x. El pipeline es text-to-image, usa la libreria diffusers y conserva sin cuantizar el text encoder Qwen2.5-VL-7B y el VAE en BF16.

Es relevante porque permite ejecutar un modelo de generacion de imagen de 20B en GPUs de gama media como la RTX 3060 12 GB sin offload a CPU, manteniendo calidad visual cercana a BF16 segun las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (Diffusion Transformer), 60 bloques, dim=3072 |
| Parametros totales | 20B (backbone transformer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 simetrico por grupo de 128 (4.125 b/w efectivos, H4-Chirp) con capas sensibles en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 (pesos); runtime WarpBit con AGPL-3.0 / licencia comercial |
| Formato de pesos | safetensors (3 shards), compatible con diffusers y ComfyUI |

## Arquitectura y entrenamiento

El modelo base es Qwen-Image-2512, un diffusion transformer multimodal (MMDiT) de 20B con 60 bloques y dimension interna 3072. Esta build no modifica la topologia: no hay pruning ni cambios arquitectonicos, solo cuantizacion del backbone. El text encoder (Qwen2.5-VL-7B) y el VAE se mantienen en BF16 sin cuantizar, cargados desde el repositorio original.

La cuantizacion WarpBit H4-Chirp aplica una pre-rotacion ortogonal F2-Chirp (H_128 D_F2 H_128) a cada proyeccion lineal del DiT antes de cuantizar, lo que aplana los outliers de pesos de cola pesada. La transformacion se ejecuta en unos 3,5 microsegundos mediante un kernel CUDA solo de registros (sin memoria compartida). Despues se aplica cuantizacion INT4 simetrica MSE-optima por grupo de 128 en tiles Tensor Core Warp-Major. Las capas criticas para la trayectoria de difusion (img_in, txt_in, time_text_embed, modulacion AdaLN, norm_out, proj_out) se preservan en BF16 sin perdida. El proceso es 100% data-free: no usa imagenes de calibracion ni destilacion. Se combina con Full-Turbo (acumulacion FP16 y SageAttn INT8 en Triton).

## Capacidades

- Generacion text-to-image nativa a 1024x1024 con 30 pasos de denoising y CFG (true_cfg_scale=4.0).
- Renderizado de texto tipografico nitido y detalles faciales finos, segun las muestras del autor.
- Soporte bilingue ingles y chino en prompts.
- Compatible con diffusers (QwenImagePipeline) y ComfyUI.
- Ejecucion en GPU NVIDIA (sm_80/sm_86/sm_89/sm_90) y en AMD ROCm/HIP (verificado en RX 7900 XTX, W7900D y RX 9070 XT).
- Modo Full-Turbo con atencion SageAttn INT8 y acumulacion FP16.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de audio o video (es un modelo de imagen).

## Casos de uso

- Generacion de imagenes en estaciones de trabajo con GPU de 12 GB: el modelo cabe residente en 10,08 GiB, por lo que se puede generar a 1024x1024 sin offload a CPU en una RTX 3060 12 GB, algo inviable con el BF16 original.
- Prototipado de pipelines de difusion en entornos con VRAM limitada: al ser compatible con diffusers y ComfyUI, permite iterar sobre prompts y schedulers sin necesidad de GPUs de 24-80 GB.
- Generacion de material grafico con texto en ingles o chino: el modelo conserva capas de tipografia en BF16, adecuado para carteles, banners o mockups con rotulacion.
- Despliegue en infraestructura AMD: la build HIP permite servir el modelo en GPUs ROCm (RX 7900 XTX, W7900D, RX 9070 XT), util en entornos sin CUDA.
- Evaluacion de tecnicas de cuantizacion data-free: sirve como referencia reproducible para comparar H4-Chirp (4.125 b/w) frente a T2.5 F2-X10 (2.50 b/w) con la misma semilla.
- Generacion de imagenes en notebooks o servidores con un solo acelerador: el pico de 10,75 GiB deja margen en tarjetas de 12 GB para el text encoder y el VAE en BF16.
- Investigacion sobre artefactos de cuantizacion: el autor reporta un score FFT de rejilla de 16px de 2,44, comparable al suelo de BF16, lo que permite estudiar la ausencia de patrones de tablero de ajedrez.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 3060 12 GB, 1024x1024, 30 pasos, true_cfg_scale=4.0, sin offload de bloques:

| Metrica | BF16 original | WarpBit v0.6 H4-Chirp |
|---|---|---|
| Topologia | 20B MMDiT, 60 bloques, dim=3072 | Identica |
| Tamano en disco del transformer | 38,06 GiB | 9,95 GiB (3,82x menor) |
| Precision efectiva | 16,0 b/w (BF16) | 4,125 b/w H4-Chirp + BF16 en capas sensibles |
| VRAM residente / pico | 38,06 GiB (OOM en 12-24 GB) | 10,08 GiB / 10,75 GiB (3,78x menor) |
| Velocidad de denoising (CFG) | OOM | 10,85 s/paso (325,5 s para 30 pasos) |
| Score FFT de rejilla 16px | ~2,4 | 2,44 |
| Text encoder y VAE | BF16 | BF16 sin cuantizar |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 10,08 GiB residentes y 10,75 GiB de pico para el transformer cuantizado; el text encoder Qwen2.5-VL-7B y el VAE en BF16 anaden requisitos adicionales no cuantificados en la model card.
- GPU recomendadas: RTX 3060 12 GB (verificada por el autor), GPUs NVIDIA con sm_80/sm_86/sm_89/sm_90 y al menos 12 GB; en AMD, RX 7900 XTX, W7900D 48 GB (gfx1100) y RX 9070 XT (gfx1201).
- Cabe en GPU consumer de 12 GB; para 8 GB existe la variante T2.5 (6,40 GiB residentes, 7,00 GiB de pico).
- Opciones de despliegue: diffusers (QwenImagePipeline), ComfyUI, runtime WarpBit con kernel CUDA/HIP propio. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (son para LLM, no para difusion).
- Latencia y throughput: 10,85 s/paso con CFG en RTX 3060 12 GB (325,5 s para 30 pasos); la variante T2.5 reporta 4,45 s/paso en modo Full-Turbo.
- Requisitos de software: Linux o WSL2, CUDA Toolkit (nvcc), PyTorch >= 2.3, diffusers con QwenImagePipeline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-2512 BF16 (base) | 20B MMDiT | 1024x1024 nativo | Apache-2.0 | Hugging Face (Qwen) |
| Qwen-Image-2512-WarpBit-H4 (este) | 20B, 4.125 b/w | 1024x1024 nativo | Apache-2.0 (pesos) | Hugging Face, ModelScope |
| Qwen-Image-2512-WarpBit-T2.5 | 20B, 2.50 b/w | 1024x1024 nativo | Apache-2.0 (pesos) | Hugging Face |
| FP8 (~20 GiB) | 20B | 1024x1024 | no disponible | no disponible |

La comparativa con GGUF Q4 u otras alternativas de difusion de 20B no esta disponible con datos numericos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al heredar el modelo base Qwen-Image-2512, los sesgos del dataset de entrenamiento original pueden persistir.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar contenido incorrecto o incoherente con el prompt; no se reportan tasas de fallo.
- Limitaciones de idioma: solo ingles y chino; no hay soporte documentado de otros idiomas para prompts.
- Licencia: los pesos son Apache-2.0, pero el runtime WarpBit se distribuye bajo AGPL-3.0 con opcion de licencia comercial (COMMERCIAL_LICENSE.md); es necesario revisar las condiciones antes de uso comercial del runtime.
- Dependencia de kernels CUDA/HIP propios: requiere compilar el runtime WarpBit (nvcc o build_hip.sh), lo que anade complejidad de despliegue frente a diffusers puro.
- El text encoder y el VAE no estan cuantizados, por lo que el consumo total de VRAM en inferencia supera los 10,75 GiB del transformer.
- No se han publicado benchmarks estandar de calidad (FID, CLIP score) que permitan cuantificar la perdida frente a BF16 mas alla del score FFT y las comparaciones visuales del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen-Image-2512-WarpBit-H4
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2512
- Variante T2.5 para 8 GB: https://huggingface.co/Jugan1996/Qwen-Image-2512-WarpBit-T2.5
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetria raw JSON v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/Qwen-Image-2512-WarpBit-H4
