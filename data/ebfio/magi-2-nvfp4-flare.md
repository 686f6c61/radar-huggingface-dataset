# ebfio/MAGI-2-NVFP4-FLARE

## Resumen
MAGI-2-NVFP4-FLARE es un núcleo de ejecución (runtime core) firmado en producción para el pipeline de difusión audio-vídeo MAGI-2, empaquetado específicamente para una única estación NVIDIA DGX Station GB300 (arquitectura SM103, 250,7 GiB de HBM3e más 496 GiB de LPDDR5X Grace sobre NVLink-C2C). Lo publica el usuario ebfio en Hugging Face y deriva del checkpoint cuantizado mesmertech/MAGI-2-NVFP4, que a su vez procede de sand-ai/MAGI-2.

El paquete no es un repositorio de pesos convencional: combina pesos preparados, kernels CUDA compilados para SM103 y 126 grafos de ejecución CUDA capturados, de modo que la inferencia se sirve sin Python, sin PyTorch y sin GPU complementaria. Incluye el pipeline completo de difusión vídeo-audio de 482B en NVFP4, junto con el codificador de texto/visión Qwen3.5-27B en FP8, el VAE 3D Wan2.2 y el decodificador de audio estéreo EAR-VAE a 44,1 kHz.

Su relevancia radica en que reduce a un solo Superchip GB300 un despliegue que originalmente requería 4 GPU SM120 en TP4, con 200,83 GiB de asignación fija en HBM3e y 119,70 GiB mapeados en memoria host Grace. No obstante, el formato es propietario del runtime Flare: Transformers, Diffusers, ComfyUI, vLLM y SGLang no pueden cargar estos archivos directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión audio-vídeo MAGI-2 (DiT con capas MoE, 36 capas DiT MoE) más codificador de texto/visión Qwen3.5-27B FP8, VAE 3D Wan2.2 y decodificador de audio EAR-VAE |
| Parametros totales | 482B (pipeline completo) |
| Parametros activos | No disponible (se indica que hay 36 capas DiT MoE, pero no el número de parámetros activos) |
| Longitud de contexto | Hasta 16.384 tokens de prompt; acondicionamiento de vídeo de referencia de hasta 60 s (750 fotogramas a 12,5 fps) |
| Tipos de cuantizacion | NVFP4 para el checkpoint base; FP8 para el codificador Qwen3.5-27B; kernels CUDA nativos SM103 y grafos CUDA capturados |
| Idiomas soportados | No disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (identificador HF: other) |
| Formato de pesos | Safetensors empaquetados en un runtime core Flare (68 archivos .safetensors core más 5 de metadatos, 73 archivos en total; shard máximo de 7,88 GB) |

## Arquitectura y entrenamiento
El núcleo ejecuta el pipeline de difusión MAGI-2 en formato NVFP4 sobre una única GPU GB300. La asignación fija en HBM3e es de 200,83 GiB (215.641.751.552 B), con 204,72 GiB cargados en tiempo de ejecución y 44,1 GiB libres (43,84 GiB de presupuesto de caché más 512 MiB de reserva). En memoria host Grace se mapean 119,70 GiB (128.528.809.984 B), que incluyen las 14 últimas de las 36 capas DiT MoE (con `--hbm-moe-layers 22`, transmitidas mediante ping-pong asíncrono de 2 ranuras sobre NVLink-C2C), el codificador Qwen3.5-27B FP8 y el codificador ViT.

El runtime incorpora 126 grafos CUDA capturados: 20 de `diffusion_denoise`, 96 de `diffusion_decode`, 7 de `diffusion_encode` y 3 de visión, con 225 módulos, 362 kernels, 121 asignaciones, ABI v6, `max_concurrency = 1` y 16 pasos Euler. Se documentan 12 puertas de paridad numérica SM103 superadas (12/12) con coseno entre 0,999985 y 1,000000. La codificación de vídeo recurre automáticamente a `libx264` por CPU (ffmpeg, BT.709, `-preset fast -crf 18`) porque SM103 dispone de NVDEC por hardware pero no de NVENC. No se proporcionan datos sobre el dataset de entrenamiento, número de tokens, composición ni procesos de RLHF o DPO del modelo original.

## Capacidades
- Generación de vídeo a partir de texto (text-to-video) con 96 variantes de salida: 12 resoluciones (clase 540p como 896x512, 512x896, 832x544, 544x832, 768x512, 512x768 y 640x640; clase 720p como 1280x720, 720x1280, 1088x832, 832x1088 y 960x960) por 4 duraciones (3 s, 5 s, 10 s y 15 s) por 2 frecuencias de fotogramas (12,5 fps y 25 fps).
- Generación de audio estéreo sincronizado a 44,1 kHz en FLAC mediante EAR-VAE.
- Vídeo a vídeo con imagen inicial (I2V mediante `first_frame`).
- Acondicionamiento multimodal con múltiples imágenes (`figure_1..figure_N`) y vídeo de referencia de hasta 60 s / 750 fotogramas (`video_1..video_K`), con controles opcionales `video_scale` e `image_scale`.
- Prompts de hasta 16.384 tokens (`encode_b1_t{256..16384}`).
- Ejecución determinista de baja latencia gracias a los grafos CUDA capturados (concurrencia máxima de 1).
- Inferencia sin dependencias de Python, PyTorch ni GPU auxiliar en el momento de servir.

## Casos de uso
- Generación de clips publicitarios y de redes sociales: el modelo puede producir piezas de 3, 5, 10 o 15 s en resoluciones 540p u 720p con audio estéreo sincronizado, lo que permite generar variantes verticales (720x1280) y horizontales (1280x720) en una sola pasada.
- Creación de vídeo a partir de imagen fija (I2V): mediante el control `first_frame` se animan fotografías o renders para prototipado de storyboards y demos de producto.
- Extensión o reestilización de material existente: el acondicionamiento con vídeo de referencia de hasta 60 s permite guiar la generación con secuencias previas, útil para mantener coherencia de estilo o continuidad entre planos.
- Producción de audio y vídeo conjuntos: al integrar EAR-VAE a 44,1 kHz, el pipeline genera locuciones musicales o efectos sincronizados sin un pase de audio independiente.
- Prototipado de flujos de trabajo para investigación en difusión vídeo-audio: el paquete expone 96 combinaciones de salida y controles de escala, lo que facilita barridos sistemáticos de resolución, duración y fps sobre hardware GB300.
- Evaluación de despliegues en un solo nodo: sirve como referencia reproducible (parches de receta, SHA256SUMS y firma Ed25519) para equipos que quieran validar inferencia de un pipeline de 482B en un único Superchip sin clúster multinodo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de paridad numérica SM103 (12/12 puertas superadas, coseno 0,999985-1,000000) y datos de huella de memoria, no resultados de calidad como VBench, FVD u otros.

## Requisitos de hardware
- GPU objetivo única: 1× NVIDIA DGX Station GB300 (SM103), con 250,7 GiB de HBM3e y 496 GiB de LPDDR5X Grace sobre NVLink-C2C; no requiere GPU complementaria.
- VRAM: asignación fija en HBM3e de 200,83 GiB (215.641.751.552 B), con 204,72 GiB cargados en tiempo de ejecución y 44,1 GiB libres.
- Memoria host: 119,70 GiB mapeados en Grace (`HOST_NUMA`), correspondientes a las 14 capas DiT MoE en streaming, al codificador Qwen3.5-27B FP8 y al ViT.
- No cabe en GPU de consumo: el requisito de 200,83 GiB de HBM3e excede cualquier RTX 4090 o familia RTX.
- Despliegue: exclusivamente mediante el binario `flare` (ELF ARM64 `aarch64` de 49,45 MB, sha256 `aff12d3be6031396ff9bf6c5fe2fc27dd6c41f83c92ae2609b83b97e43575e24`). No es compatible con vLLM, llama.cpp, Ollama, TGI, Transformers, Diffusers ni ComfyUI.
- Latencia y throughput: no disponibles. Se documenta `max_concurrency = 1`, 16 pasos Euler y 126 grafos CUDA capturados, sin cifras de tiempo por vídeo.
- Codificación de vídeo: fallback por CPU con `libx264` (ffmpeg) al no existir NVENC en SM103.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / capacidades | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ebfio/MAGI-2-NVFP4-FLARE (este) | 482B (pipeline) | Prompt hasta 16.384 tokens; 96 variantes de 3-15 s; audio 44,1 kHz | 1× GB300 SM103, 200,83 GiB HBM3e | MAGI Model Community License v1.0 | Runtime core Flare firmado, rama `gb300` de 279,92 GiB |
| mesmertech/MAGI-2-NVFP4 | 482B (pipeline) | Peso cuantizado NVFP4 base | No disponible | MAGI Model Community License v1.0 | Pesos safetensors ModelOpt NVFP4 |
| acronjob/MAGI-2-NVFP4-TP4-FLARE | 482B (pipeline) | Receta TP4 de 4 GPU | 4× SM120 en TP4 | No disponible | Runtime core Flare para TP4 |
| sand-ai/MAGI-2 | No disponible | Modelo original sin cuantizar | No disponible | No disponible | Checkpoint upstream |

## Limitaciones y advertencias
- Formato propietario: los archivos no se pueden cargar con Transformers, Diffusers, ComfyUI, vLLM ni SGLang; requieren el binario `flare` y hardware SM103.
- Hardware sumamente específico: solo funciona en DGX Station GB300; no hay ruta de ejecución en GPU consumer, A100 ni H100.
- Concurrencia limitada: `max_concurrency = 1`, lo que restringe el uso a un trabajo de generación simultáneo.
- Sin datos de idiomas soportados ni de sesgos conocidos en la información disponible.
- Riesgo de alucinación y fidelidad del prompt: no se publican evaluaciones de calidad ni de fidelidad texto-vídeo que permitan acotarlo.
- Licencia comunitaria MAGI (v1.0) con identificador `other`: hay que revisar los términos de uso comercial en el archivo LICENSE antes de desplegar.
- Sin NVENC: la codificación de vídeo se delega a CPU con libx264, lo que añade coste de tiempo en producciones largas.
- Dependencia de firma: el paquete está firmado por el editor `ebfio` (fingerprint Ed25519 `887f189c7ed191d1b50f2267a603473d3445f23f182717eb67e4a5b5b7c94857`); una verificación fallida impide el arranque.

## Enlaces
- Hugging Face: https://huggingface.co/ebfio/MAGI-2-NVFP4-FLARE
- Modelo base: https://huggingface.co/mesmertech/MAGI-2-NVFP4
- Checkpoint original: https://huggingface.co/sand-ai/MAGI-2
- Receta TP4 previa: https://huggingface.co/acronjob/MAGI-2-NVFP4-TP4-FLARE
- Repositorio de recetas: https://github.com/acronjob/hyperflare-diffusion-recipes/tree/magi2-nvfp4
- Licencia: https://huggingface.co/ebfio/MAGI-2-NVFP4-FLARE/blob/main/LICENSE
- Nota de atribución: https://huggingface.co/ebfio/MAGI-2-NVFP4-FLARE/blob/main/NOTICE
