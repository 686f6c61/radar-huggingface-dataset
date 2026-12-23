# AXERA-TECH/MiniMax-H3-Image-Video-AX8860-1215

## Resumen

MiniMax-H3-Image-Video-AX8860-1215 es un paquete de despliegue conjunto publicado por AXERA-TECH para ejecutar en la NPU AX8860 los modelos MiniMax-H3 (generacion de video, modos 4-step FL2VA y T2VA) y MiniMax-H3-Image (generacion y edicion de imagen, 6-step T2I y Edit). No es un modelo entrenado desde cero por AXERA, sino un bundle de pesos ya convertidos y cuantizados, configuraciones de release y codificadores AIR compilados, preparado para inferencia en placa con el runtime `axnn`/`npu-codebase` de AXERA.

El paquete ocupa 70,7 GB en el repositorio (unos 66 GiB de volumen efectivo distribuidos en 259 ficheros) y aplica una deduplicacion agresiva respecto a dos paquetes independientes: el codificador de texto Qwen3-VL (`te-0..49.safetensors`, `vit.safetensors`, `embed.safetensors`) es compartido entre las ramas de video e imagen, lo que ahorra unos 17 GiB, y se omite `weights/te_pqs.safetensors` (15 GiB) porque la tabla de embeddings ya va desnormalizada dentro de `embed.safetensors`.

Su relevancia es de nicho pero concreta: permite desplegar generacion multimodal (video con audio y edicion de imagen) sobre hardware NPU edge de AXERA con un unico proceso servidor que expone `/v1/videos` y `/v1/images/*`, sin arranque en frio al alternar entre tareas. La contrapartida es una dependencia fuerte del toolchain: el bundle no incluye la cache DSL precompilada, por lo que hay que compilar en un host con el mismo commit de `axnn` que la placa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion con DiT (50 bloques) + codificador de texto Qwen3-VL (ViT + LLM) + VAE de video/audio e imagen; pipeline de video FL2VA/T2VA a 4 pasos y de imagen T2I/Edit a 6 pasos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en el TE LLM (compilacion `--max-seq-len 8192`); `SGLANG_AXERA_DIT_EMBED_TEXT_CAP=4096` |
| Tipos de cuantizacion | MXFP8 (video VAE, `video-mxfp8`, DiT de imagen), FP8 por bloques (DiT de video, `dit_fp8block_4step_bypass`), BF16 (audio VAE), FP32 (audio VAE original `minimax_h3_audio_vae_fp32.safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (CMM direct-read), `.pt` (payload de video), `.axmodel` (codificadores AIR compilados) |

## Arquitectura y entrenamiento

El bundle empaqueta dos pipelines de difusion que comparten el mismo codificador de texto y vision Qwen3-VL. La rama de video usa un DiT de 50 bloques (`dit_fp8block_4step_bypass/blocks/block0..49.pt`) con pesos FP8 por bloques y un LoRA Turbo de 4 pasos, mas un refiner de texto (`refiner.safetensors`), un VAE de video MXFP8 (`minimax_h3_sol_vae_mxfp8.safetensors`) y un VAE de audio BF16 (`minimax_h3_audio_vae_fp32.safetensors`). La rama de imagen usa un DiT de 50 bloques en MXFP8 (`dit_image_pack/blocks/block0..49.safetensors`) con un refiner propio en `shared.safetensors`, un VAE de imagen (`cmm-weights/image-vae.safetensors`) y una tabla AdaLN de 6 pasos con 2 slots (`--adaln-slots 2`).

El detalle tecnico mas distintivo es el modo de ejecucion en NPU: el bundle esta congelado en modo Staged (CMM Arena congelada) mas CMM Direct (`H3_CMM_DIRECT=1`), y el autor indica explicitamente que no se admite la vuelta a `H3_CMM_DIRECT=0`. Los pesos se leen directamente desde memoria CMM (`cmm-weights/READY=1`), lo que evita copias intermedias. Los codificadores de entrada se entregan ya compilados como AIR: `video_enc_tile256_npu4.axmodel` (video, tile 256, 4 NPUs), `audio_vae_encoder_npu1.axmodel` (audio, 1 NPU) e `img_enc_tile256_npu4.axmodel` (imagen, tile 256, 4 NPUs). Los kernels de computo se generan con `axnn.dsl` y su cache depende del hash de la version y commit de `axnn` mas el AST de Python de cada kernel, por lo que el bundle no incluye `cache/brun/` ni `home/.cache/axdsl/` y exige recompilacion en un host limpio con el mismo commit que la placa. No se aportan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de video texto-a-video con audio (T2VA) y primer/ultimo fotograma a video con audio (FL2VA), en regimen de 4 pasos con LoRA Turbo.
- Generacion de imagen texto-a-imagen (T2I) en 6 pasos con tabla AdaLN fija de 2 slots.
- Edicion de imagen condicionada por imagen de referencia, mediante el codificador `img_enc_tile256_npu4.axmodel` y los buckets de referencia compilados en el ViT.
- Generacion de audio acoplada al video mediante VAE de audio dedicado y codificador de audio propio.
- Servicio HTTP unificado: un mismo proceso atiende `/v1/videos` y `/v1/images/*`, compartiendo pesos del TE y pool CMM, con cambio de tarea sin arranque en frio.
- Modos de despliegue parcial: solo video o solo imagen, reutilizando la parte compartida.
- Soporte de contexto de texto largo en el codificador (hasta 8192 tokens en la compilacion del TE LLM; tope de embedding de texto del DiT en 4096).
- No se documenta soporte de tool calling, function calling, modo agente ni capacidades multilingues especificas.

## Casos de uso

- Generacion de clips de video cortos con audio en dispositivos edge: el pipeline FL2VA/T2VA a 4 pasos con LoRA Turbo permite producir clips de unos 5 segundos (latent de audio de 207 pasos, con cache de 400 pasos) directamente sobre la NPU AX8860, sin GPU dedicada.
- Edicion de imagen en local para flujos de retoque: el pipeline de 6 pasos con AdaLN fija y el codificador de imagen de referencia permiten aplicar transformaciones guiadas por una imagen de entrada en el mismo dispositivo.
- Servicio multimodal unificado en un solo proceso: al exponer `/v1/videos` y `/v1/images/*` desde el mismo servidor con pesos TE compartidos, se evita duplicar 17 GiB de codificador y se elimina el coste de carga al alternar entre peticiones de imagen y video.
- Prototipado de pipelines de difusion en NPU: el bundle incluye las configuraciones de release (`release/FL2VA/`, `release/MiniMax-H3-Image/`), tokenizer, processor y scheduler, lo que permite reproducir el pipeline completo sin reempaquetar pesos ni compilar AIR.
- Evaluacion de cuantizacion MXFP8/FP8 en produccion: al separar pesos FP8 por bloques (video), MXFP8 (imagen y VAE de video) y BF16/FP32 (audio), sirve para medir el impacto de cada precision en calidad de salida sobre hardware AX8860.
- Integracion en flujos de generacion de contenido bajo licencia permisiva: la licencia MIT del paquete facilita su incorporacion en productos comerciales que generen video o imagen en dispositivos con NPU AXERA, siempre que se respete la dependencia del toolchain propietario de despliegue.
- Despliegue en placas con recursos limitados: los modos "solo video" o "solo imagen" permiten recortar el paquete a 22 GB (imagen) o 22 GB mas compartidos (video) en lugar de los 66 GiB completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: AXERA AX8860, con 4 NPUs usadas por los codificadores de video e imagen (`npu4`) y 1 NPU para el codificador de audio (`npu1`).
- Almacenamiento: 70,7 GB de repositorio; unos 66 GiB de volumen efectivo en placa, mas el espacio de la cache DSL precompilada generada en el host.
- Memoria: el modo Staged congela una arena CMM; el tamano exacto de la arena no se detalla en la informacion disponible.
- Host de compilacion: maquina de desarrollo con `npu-codebase`/`axnn` en un commit limpio e identico al de la placa, entorno con toolchain `axnn` activado (`source script/npu_dev`) y `torch` con backend AXERA.
- Entorno de placa: AArch64 con `.venv`, driver y librerias AXCL en la misma version que el host; no debe heredarse `TORCH_DEVICE_BACKEND_AUTOLOAD=0` del host.
- No aplica a GPU consumer (RTX 4090, etc.): el bundle esta orientado exclusivamente a NPU AX8860; no se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo indica que el cambio entre tareas de video e imagen es sin arranque en frio gracias al pool CMM congelado y a los pesos TE compartidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AXERA-TECH/MiniMax-H3-Image-Video-AX8860-1215 | no disponible | 8192 tokens en TE LLM | Sin benchmarks publicados | MIT | Hugging Face, 70,7 GB, 42 descargas |
| MiniMax-H3 (paquete de video independiente) | no disponible | no disponible | no disponible | no disponible | Referenciado por el autor como origen del que se deduplica el TE (ahorro de 17 GiB) |
| MiniMax-H3-Image (paquete de imagen independiente) | no disponible | no disponible | no disponible | no disponible | Referenciado por el autor como origen del que se deduplica el TE |
| Alternativas de difusion video/imagen en GPU (p. ej. familias abiertas tipo Wan, HunyuanVideo, FLUX) | no disponible | no disponible | no disponible | no disponible | No comparables directamente: este bundle es una conversion para NPU AX8860, no un modelo con pesos originales |

## Limitaciones y advertencias

- Dependencia estricta del toolchain: la cache DSL no se incluye; si el commit o el estado (`-dirty`) de `axnn` en el host no coincide con el de la placa, se produce cache miss y error `BOARD-SIDE COMPILE FORBIDDEN` con `H3_ALLOW_BOARD_COMPILE=0`.
- No hay vuelta atras en el modo de memoria: el runtime fija `SGLANG_AXERA_H3_STAGED=1` y `H3_CMM_DIRECT=1`, y el autor indica que no se admite `H3_CMM_DIRECT=0`.
- Acoplamiento a hardware: solo AX8860 con driver y librerias AXCL en version coincidente; no hay ruta documentada a GPU ni a otros aceleradores.
- Restricciones de compilacion: hay que recompilar los kernels en un host limpio; el bundle no es autocontenido para ejecucion directa en placa.
- Compatibilidad de versiones: se exige la misma version de `npu-codebase`/`axnn`, AArch64 `.venv` y AXCL entre host y placa; no se documenta matriz de compatibilidad.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre evaluaciones de sesgo, seguridad o fidelidad de las salidas generadas.
- Idiomas: no se especifican idiomas soportados; el codificador de texto es Qwen3-VL, pero el bundle no declara cobertura linguistica.
- Licencia: el paquete se publica como MIT, pero el uso en produccion depende ademas de las licencias de los modelos subyacentes MiniMax-H3 y MiniMax-H3-Image y del runtime AXERA, no detalladas en la informacion disponible.
- Ausencia de benchmarks: no hay metricas publicadas de calidad (FVD, FID, CLIP score, etc.) que permitan validar la fidelidad tras la cuantizacion MXFP8/FP8.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/MiniMax-H3-Image-Video-AX8860-1215
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
