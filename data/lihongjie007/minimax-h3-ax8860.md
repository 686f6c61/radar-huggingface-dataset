# lihongjie007/MiniMax-H3-AX8860

## Resumen

MiniMax-H3-AX8860 es un paquete de despliegue (bundle) para NPU AX8860 del modelo generativo multimodal MiniMax-H3, en su variante FL2VA de etapa única con Turbo de 4 pasos y atención DiT de flujo denso (Dense Stream). Lo publica el usuario lihongjie007 en Hugging Face bajo licencia MIT, con un tamaño de repositorio de 44,3 GB (el autor indica aproximadamente 53 GiB en la model card). No es un modelo entrenado desde cero por el autor, sino una adaptación y empaquetado de pesos y configuraciones para ejecución en hardware NPU Axera AX8860 en modo de lectura directa CMM (`H3_CMM_DIRECT=1`).

El paquete resuelve el problema de desplegar un modelo de generación de vídeo y audio de gran tamaño en un acelerador NPU con memoria limitada, eliminando pesos redundantes, recortando el text encoder a la tabla de embeddings y sirviendo las capas del LLM, ViT, refiner, DiT y VAE directamente desde el almacenamiento CMM. Incluye configuración de `diffusers`, tokenizer, processor, scheduler, codificadores AIR de vídeo y audio, y un payload DiT en FP8 con LoRA Turbo de 4 pasos y AdaLN offline de 5 segundos.

Es relevante ahora porque documenta un flujo completo de compilación en host y ejecución en placa con `axnn`/`npu-codebase`, incluyendo la advertencia de que la caché de compilación DSL no se distribuye y debe regenerarse en una máquina con el mismo commit del toolchain. El paquete no incluye datos de benchmarks ni métricas de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con atención Dense Stream, text encoder LLM + ViT, refiner y VAE de vídeo/audio; variante FL2VA de etapa única con Turbo de 4 pasos |
| Parametros totales | no disponible (la model card menciona 50 capas de LLM y ViT, y 2 safetensors placeholder de 82B en `release/FL2VA/`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens para el text encoder LLM; 2560 tokens máximos para el refiner; `SGLANG_AXERA_DIT_EMBED_TEXT_CAP=4096` para el DiT |
| Tipos de cuantizacion | FP8 por bloques (DiT), MXFP8 (VAE de vídeo Sol), BF16 (VAE de audio BigVGAN), FP32 (checkpoint de audio original, no incluido) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, `.st` (CMM directo), `.pt` (payload DiT), `.axmodel` (AIR/DSL compilado), configuraciones JSON de `diffusers` |

## Arquitectura y entrenamiento

El paquete corresponde a MiniMax-H3 en configuración FL2VA (generación de vídeo y audio a partir de texto/imagen, en una sola etapa) con un DiT de 50 bloques cuantizado en FP8 y un LoRA Turbo de 4 pasos que reduce el número de pasos de muestreo. La atención se implementa con `SGLANG_AXERA_DIT_ATTN_IMPL=dense_stream` y `SGLANG_AXERA_DIT_FINAL_LAYER=stream`, y se acompaña de un AdaLN offline de 5 segundos (`adaln-5s/`) para evitar cálculo en tiempo de ejecución. El text encoder combina un LLM de 50 capas (contexto de 8192 tokens) y un ViT, ambos servidos desde `cmm-weights/` en modo de lectura directa CMM; el archivo `te_pqs.safetensors` se ha recortado a la tabla de embeddings (`model.embed_tokens.weight` más `weight_scale`, 742,5 MiB) y claves placeholder de número de capas.

La decodificación de vídeo usa un Sol VAE en MXFP8 con forma latente `[37, 48, 84]` para 768p 16:9 y 5 segundos, y la de audio un BigVGAN en BF16 con 200, 400 y 600 pasos. Los codificadores AIR de vídeo (`video_enc_tile256_npu4.axmodel`) y audio (`audio_vae_encoder_npu1.axmodel`) se distribuyen precompilados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card solo describe el proceso de empaquetado y compilación, no el entrenamiento del modelo base.

## Capacidades

- Generación de vídeo a partir de texto e imagen en una sola etapa (FL2VA), con muestreo Turbo de 4 pasos.
- Generación de audio asociada al vídeo mediante BigVGAN en BF16.
- Codificación de texto con LLM de 50 capas y contexto de hasta 8192 tokens, más un ViT para entradas visuales.
- Refiner de hasta 2560 tokens para refinado de la generación.
- Ejecución en NPU AX8860 en modo de lectura directa CMM (`H3_CMM_DIRECT=1`), sin fallback a carga por host.
- Compilación previa en host de kernels DSL a `.compiled.axmodel` mediante `axnn.dsl`.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso; el paquete está orientado a inferencia generativa de vídeo y audio.

## Casos de uso

- Generación de vídeo corto 768p 16:9 de 5 segundos en placa AX8860: el paquete incluye el DiT FP8 con LoRA Turbo de 4 pasos y el Sol VAE MXFP8 con forma latente `[37, 48, 84]`, lo que permite producir clips de forma local sin depender de GPUs de gran memoria.
- Generación de audio sincronizado con vídeo: el BigVGAN BF16 con 200, 400 y 600 pasos y el codificador AIR de audio permiten sintetizar la pista de audio junto al vídeo en el mismo flujo de despliegue.
- Despliegue en entornos de borde o embebidos: al ejecutarse sobre NPU AX8860 con lectura directa CMM, el modelo puede integrarse en dispositivos con memoria limitada donde no cabe un checkpoint completo en RAM del host.
- Prototipado de pipelines de difusión en `diffusers`: el directorio `release/FL2VA/` incluye `model_index.json`, configuraciones de componentes, tokenizer, processor y scheduler, lo que facilita integrar el modelo en flujos de la librería `diffusers`.
- Evaluación de cuantización FP8 y MXFP8 en hardware NPU: el paquete separa pesos por precisión (DiT FP8, VAE vídeo MXFP8, VAE audio BF16), útil para medir impacto de cuantización en calidad y latencia.
- Reproducción de compilación DSL en host: los scripts de compilación de TE ViT, TE LLM, TE Refiner, DiT, Sol VAE y Audio VAE permiten generar la caché `.compiled.axmodel` en una máquina de desarrollo con el mismo commit de `npu-codebase`/`axnn` que la placa.
- Investigación sobre atención Dense Stream en DiT: la configuración `SGLANG_AXERA_DIT_ATTN_IMPL=dense_stream` y `SGLANG_AXERA_DIT_FINAL_LAYER=stream` permite estudiar el comportamiento de esta variante de atención en un modelo de 50 bloques.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU Axera AX8860 como hardware objetivo; el paquete está adaptado específicamente a esta placa y no se documenta soporte para GPU convencionales.
- Tamaño del repositorio: 44,3 GB en Hugging Face; la model card indica aproximadamente 53 GiB para el paquete completo, incluyendo `cmm-weights/` (23 GB), `dit_fp8block_4step_bypass/` (29 GB), `air/` (594 MB), `weights/` (743 MB) y `release/FL2VA/` (15 MB).
- Se requiere una máquina de desarrollo con `npu-codebase` y `axnn` en el mismo commit que la placa para compilar la caché DSL antes del despliegue; la placa debe ejecutar con `H3_ALLOW_BOARD_COMPILE=0`.
- Entorno de ejecución en placa: AArch64 `.venv`, driver y runtime AXCL, y las variables `RUN_MODE=BRUN`, `MINIMAX_H3_BRUN_CACHE`, `H3_CMM_DIRECT=1`, `H3_CMM_WEIGHT_DIR`, `SGLANG_AXERA_H3_TE`, `SGLANG_AXERA_DIT_FP8BLOCK`, `SGLANG_AXERA_H3_REFINER`, `SGLANG_AXERA_H3_SHARED_PT`, `SGLANG_AXERA_DIT_ATTN_IMPL=dense_stream`, `SGLANG_AXERA_DIT_FINAL_LAYER=stream`, `SGLANG_AXERA_DIT_EMBED_TEXT_CAP=4096` y `SGLANG_AXERA_H3_AUDIO_VAE`.
- Opciones de despliegue: flujo propio basado en `sglang_axera`, `sgl-kernel-axera`, `ax-kernels`, `axnn` y `torch_axera`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de parámetros que permitan una comparativa rigurosa con el modelo base `MiniMaxAI/MiniMax-H3` u otras alternativas de generación de vídeo en NPU. La única referencia explícita en la model card es el repositorio upstream `MiniMaxAI/MiniMax-H3`, del que este paquete deriva y del que elimina la necesidad de descargar pesos adicionales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax-H3-AX8860 (este paquete) | no disponible | 8192 (TE LLM), 2560 (refiner), 4096 (DiT) | MIT | Hugging Face, 44,3 GB |
| MiniMaxAI/MiniMax-H3 (upstream) | no disponible | no disponible | no disponible | Hugging Face (referenciado en la model card) |
| Alternativas de generación de vídeo en NPU | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El paquete solo admite el modo de lectura directa CMM (`H3_CMM_DIRECT=1`); no funciona con `H3_CMM_DIRECT=0` ni con carga intermediada por host.
- No incluye la caché `cache/` de `.compiled.axmodel`; si la caché generada en host no coincide en commit de `npu-codebase`/`axnn` con la placa, se produce un 100 % de cache miss y el error `BOARD-SIDE COMPILE FORBIDDEN`.
- La compilación en host debe ejecutarse con el mismo commit de `axnn` (incluido el estado `-dirty`) y las mismas funciones kernel que la placa, porque el hash de caché incluye versión, commit y AST de Python.
- En placa no debe mantenerse `TORCH_DEVICE_BACKEND_AUTOLOAD=0`, que sí se usa en el host.
- El paquete está orientado a AX8860; no se documenta compatibilidad con otras NPU ni con GPU.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni evaluación de calidad de la generación.
- La licencia MIT se aplica al paquete publicado, pero no se detallan restricciones adicionales de los pesos upstream de MiniMax-H3.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye pipeline declarado en Hugging Face ni datos de benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/lihongjie007/MiniMax-H3-AX8860
- Repositorio upstream referenciado en la model card: `MiniMaxAI/MiniMax-H3` (no se proporciona URL directa en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
