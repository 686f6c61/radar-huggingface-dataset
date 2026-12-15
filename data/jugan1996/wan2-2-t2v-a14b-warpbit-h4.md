# Jugan1996/Wan2.2-T2V-A14B-WarpBit-H4

## Resumen

Wan2.2-T2V-A14B-WarpBit-H4 es una version cuantizada a 4 bits del modelo de generacion de video texto-a-video Wan2.2-T2V-A14B, publicado por el usuario Jugan1996 sobre la base de Wan-AI/Wan2.2-T2V-A14B. El modelo base es un DiT (Diffusion Transformer) de arquitectura MoE con dos expertos de 14B parametros cada uno (27B en total): un experto de ruido alto y otro de ruido bajo que se relevan en el proceso de denoising a un ratio de frontera de 0,875.

La innovacion principal de esta variante es la cuantizacion WarpBit v0.6 con esquema H4-Chirp (4,125 bits por peso), que reduce el peso en disco de cada experto de aproximadamente 27,0 GiB en BF16 a 7,20 GiB, con un pico de VRAM de 10,79 GiB. Segun la model card, esto permite ejecutar cada fase de denoising completamente residente en una unica GPU NVIDIA RTX 3060 de 12 GB sin offload por bloques a CPU, con una latencia de 68,69 segundos por pasada a 832x480 y 33 fotogramas.

El modelo es relevante para desarrolladores que quieren generar video de alta calidad (heredada del Wan2.2 27B MoE) en hardware de consumo, algo inviable con los pesos BF16 originales (que requieren del orden de 27 GiB por experto). Se distribuye en formato diffusers y con soporte para ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de video, MoE con dos expertos (high-noise y low-noise) |
| Parametros totales | 27B (14B por experto) |
| Parametros activos | No disponible (dos expertos que se relevan en fases de denoising, no activacion por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | H4-Chirp 4,125 bits por peso (INT4 simetrico por grupos de 128); capas sensibles (time_embedding, condition_embedder, scale_shift_table, patch_embedding, proj_out) en BF16 sin perdida |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 (segun metadatos de Hugging Face); la model card menciona AGPL 3.0 / comercial para el runtime WarpBit |
| Formato de pesos | No disponible (repo diffusers, 30,9 GB en disco; pesos cuantizados de ambos expertos 14,40 GiB) |

## Arquitectura y entrenamiento

El modelo base Wan2.2-T2V-A14B es un Diffusion Transformer (DiT) de video con arquitectura MoE compuesta por dos expertos de 14B parametros: un experto de ruido alto y otro de ruido bajo, que se alternan en el proceso de denoising con un boundary_ratio de 0,875. El text encoder es UMT5-XXL y el VAE es un VAE 3D de Wan; ambos se mantienen sin cuantizar (BF16/FP16) y se cargan desde el repositorio upstream Wan-AI/Wan2.2-T2V-A14B.

La cuantizacion aplicada es 100% data-free y zero-calibration con el metodo WarpBit v0.6 H4-Chirp: pre-rotacion F2-Chirp (H_128 D_F2 H_128) de cada capa lineal de ambos expertos, seguida de cuantizacion simetrica INT4 optima en MSE por grupos de 128 en tiles Warp-Major para Tensor Cores. Las capas sensibles a la trayectoria del denoising se conservan en BF16 sin perdida para que la transicion entre el experto de ruido alto y el de ruido bajo sea continua. No se indica en la informacion disponible el numero de tokens de entrenamiento ni el dataset del modelo base.

## Capacidades

- Generacion de video texto-a-video a partir de descripciones textuales.
- Arquitectura MoE de dos expertos con relevo por fase de denoising (high-noise a low-noise).
- Text encoder UMT5-XXL sin cuantizar para condicionamiento textual.
- VAE 3D de Wan para codificacion/decodificacion de video.
- Soporte de inferencia en diffusers (WanPipeline) y en ComfyUI mediante nodo DiT.
- Ejecucion con VRAM reducida: 7,25 GiB residentes por experto, 10,79 GiB de pico.
- Idiomas de prompt: ingles y chino.
- No se documentan tool calling, function calling ni capacidades de agente (es un modelo generativo de video, no de texto conversacional).

## Casos de uso

- Generacion de video en hardware de consumo: el modelo permite generar clips de 832x480 y 33 fotogramas en una RTX 3060 de 12 GB sin offload a CPU, algo inviable con los pesos BF16 originales (27 GiB por experto). Es adecuado para creadores con GPUs de gama media.
- Prototipado de pipelines de video generativo en ComfyUI: el nodo DiT de WarpBit permite integrar el modelo en flujos de trabajo visuales de ComfyUI para iterar rapido sobre prompts, semillas y resoluciones sin necesidad de GPUs de datacenter.
- Investigacion sobre cuantizacion data-free: el repositorio sirve como caso de estudio reproducible de cuantizacion H4-Chirp sin calibracion ni destilacion, comparable con el BF16 original y con la variante T2.5 del mismo autor.
- Generacion de clips para redes sociales y publicidad: clips cortos de 33 fotogramas a 832x480 con prompts en ingles o chino, utiles para pruebas de concepto y contenido preliminar.
- Evaluacion comparativa de calidad de cuantizacion: la model card incluye comparativas emparejadas por semilla entre T2.5, F2-X10 y H4-Chirp, lo que permite evaluar el compromiso calidad/VRAM antes de adoptar la variante en produccion.
- Despliegue en entornos con VRAM limitada: con 10,79 GiB de pico, el modelo cabe en GPUs de 12 GB (RTX 3060, 4070, etc.) y permite pipelines multi-modelo donde el VAE y el text encoder comparten memoria.
- Generacion de video en idioma chino: a diferencia de muchos modelos texto-a-video orientados solo a ingles, soporta prompts en chino, relevante para mercados de habla china.

## Benchmarks y rendimiento

La model card proporciona metricas de eficiencia en lugar de benchmarks de calidad (no se publican MMLU, HumanEval ni similares, al no ser un modelo de lenguaje):

| Metrica (832x480x33f) | BF16 original | WarpBit v0.6 H4-Chirp |
|---|---|---|
| Huella en disco (transformer + transformer_2) | ~54,0 GiB (~27,0 GiB/experto) | 14,40 GiB total (7,20 GiB/experto, reduccion 3,75x) |
| Precision efectiva | 16,0 b/w (BF16) | 4,125 b/w H4-Chirp + AdaLN/time/patch/proj_out en BF16 |
| VRAM residente / pico | ~27,0 GiB/experto (OOM en 12-24 GB) | 7,25 GiB/experto / 10,79 GiB pico |
| Latencia por pasada (atencion BF16) | OOM | 68,69 s/pasada (sin offload por bloques a CPU) |
| Text encoder (UMT5-XXL) y VAE 3D | BF16 / FP16 | Sin cuantizar |

No se han publicado resultados de benchmarks de calidad (FVD, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,25 GiB residentes por experto y 10,79 GiB de pico, segun la model card.
- GPU recomendadas: RTX 3060 de 12 GB verificada por el autor; cualquier GPU con al menos 12 GB de VRAM (RTX 4070, 4070 Ti, 4080, etc.) deberia poder ejecutarlo.
- Cabe en GPU de consumo: si, en GPUs de 12 GB o mas; no cabe en GPUs de 8 GB segun los datos disponibles.
- Opciones de despliegue: diffusers (WanPipeline), ComfyUI (nodo DiT de WarpBit) y el runtime WarpBit v0.6 (GitHub de Lishu-Technologies). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de video).
- Latencia y throughput: 68,69 segundos por pasada a 832x480x33f en RTX 3060 12 GB con atencion BF16 y sin offload por bloques. Existe una variante T2.5 del mismo autor con 26,87 s/pasada (2,56x mas rapida) a 4,57 GiB/experto.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM por experto | Latencia (832x480x33f) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-T2V-A14B (BF16 original) | 27B (2x14B) | ~27,0 GiB | OOM en 12 GB | Apache 2.0 | Hugging Face (Wan-AI) |
| Wan2.2-T2V-A14B-WarpBit-H4 (este) | 27B (2x14B) | 7,25 GiB (pico 10,79 GiB) | 68,69 s/pasada | Apache 2.0 (metadatos HF); runtime AGPL 3.0 / comercial | Hugging Face, ModelScope |
| Wan2.2-T2V-A14B-WarpBit-T2.5 | 27B (2x14B) | 4,57 GiB | 26,87 s/pasada | No disponible | Hugging Face (Jugan1996) |

No se dispone de datos de otros modelos texto-a-video comparables (por ejemplo, variantes GGUF Q4 del mismo Wan2.2) en la informacion proporcionada; la model card solo menciona que FP8 (~14 GiB/experto) sigue desbordando GPUs de 12 GB.

## Limitaciones y advertencias

- La cuantizacion a 4,125 bits introduce perdida de precision frente al BF16 original; la model card no publica metricas de calidad objetivas (FVD, CLIP score) que cuantifiquen esa perdida.
- La licencia presenta ambiguedad: los metadatos de Hugging Face indican Apache 2.0, pero la model card muestra una insignia AGPL 3.0 / comercial referida al runtime WarpBit. Conviene verificar la licencia aplicable antes de uso comercial.
- El modelo hereda los sesgos y limitaciones del modelo base Wan2.2-T2V-A14B, que no se detallan en la informacion disponible.
- Riesgo de alucinacion visual y de incoherencia temporal propio de los modelos de difusion de video; no se documentan evaluaciones al respecto.
- Idiomas de prompt limitados a ingles y chino.
- El text encoder UMT5-XXL y el VAE 3D se cargan sin cuantizar desde el repositorio upstream, por lo que el consumo total de VRAM supera el pico de 10,79 GiB reportado para los transformers.
- El repositorio tiene 106 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- La fecha de creacion indicada (2026-12-09) es posterior a la fecha actual; conviene tratar los metadatos con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Wan2.2-T2V-A14B-WarpBit-H4
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Variante T2.5: https://huggingface.co/Jugan1996/Wan2.2-T2V-A14B-WarpBit-T2.5
- GitHub del runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Documentacion de arquitectura v6: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/ARCHITECTURE_V6.md
- Licencia comercial: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Nodo ComfyUI: https://github.com/Lishu-Technologies/WarpBit/tree/main/comfyui_warpbit
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/Wan2.2-T2V-A14B-WarpBit-H4
