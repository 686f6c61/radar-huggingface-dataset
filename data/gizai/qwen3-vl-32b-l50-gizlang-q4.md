# gizai/Qwen3-VL-32B-L50-Gizlang-Q4

## Resumen

Qwen3-VL-32B-L50-Gizlang-Q4 es un paquete preconvertido del modelo multimodal Qwen/Qwen3-VL-32B-Instruct, publicado por gizai bajo el formato propietario gizstack. No se trata de un checkpoint estándar (no es GGUF, NVFP4 ni FP8), sino de una conversión optimizada para actuar como codificador de texto e imagen compartido en pipelines de generación de vídeo e imagen. El paquete ocupa 14,96 GB e incluye las primeras 50 capas del transformer en cuantización q4_k/q6_k junto con una torre de visión de 356 MB, lo que supone una reducción de 4,4 veces frente a los aproximadamente 66 GB del checkpoint BF16 original.

El modelo hereda la arquitectura multimodal Qwen3-VL de 32B parámetros de Alibaba, con capacidades de comprensión de texto e imagen a través de una torre de visión. En esta conversión, el objetivo no es la generación de texto interactiva, sino servir como servidor de condicionamiento multimodal de alto rendimiento para modelos de difusión como MiniMax-H3 (vídeo) y MiniMax-H3-Image (edición multi-referencia), evitando duplicar un codificador de 66 GB en múltiples GPU.

Es relevante porque demuestra un enfoque de despliegue nativo sin Python, sin PyTorch y sin ComfyUI, con motores de inferencia propios (`@giz/llm` y `@giz/ai-media`) que permiten ejecutar pipelines de generación en GPU de consumo con 8 GB de VRAM. La licencia del paquete es Apache-2.0, aunque los binarios de inferencia son de código cerrado bajo la GizStack Inference Free License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con torre de visión; conversión parcial de 50 capas |
| Parametros totales | 32B (modelo base Qwen3-VL-32B-Instruct); alcance del recuento sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | q4_k y q6_k (bloques GGUF Q4_K/Q6_K); vision tower en 356 MB |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | Apache-2.0 (paquete); binarios de inferencia bajo GizStack Inference Free License |
| Formato de pesos | gizstack (no compatible con vLLM, Transformers ni llama.cpp); safetensors en repo |
| Tamano del paquete | 14,96 GB (frente a ~66 GB BF16) |
| Pipeline | feature-extraction |
| Modelo base | Qwen/Qwen3-VL-32B-Instruct |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-32B-Instruct, un transformer multimodal de Alibaba con torre de visión para comprensión conjunta de texto e imagen. Esta conversión concreta no reentrena el modelo: aplica una cuantización selectiva q4_k/q6_k sobre las primeras 50 capas del transformer y conserva la torre de visión en 356 MB, reduciendo el peso total de ~66 GB a 14,96 GB. El resultado se empaqueta en el formato gizstack, con ramas por formato (`q4_k` en `main`) y compilación nativa mediante el compilador Gizlang.

La innovación técnica principal no está en el entrenamiento sino en el runtime: Gizlang compila diffusion transformers, VAE, flujo óptico y codificadores multimodales en un mismo motor nativo con gestión automática de memoria, sin necesidad de flags `--lowvram`. El motor expone un endpoint compatible con OpenAI `POST /v1/embeddings` y cachea embeddings de imágenes de referencia por SHA-256 en RAM del host. No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Extracción de features multimodales (texto e imagen) como codificador de condicionamiento para modelos de difusión.
- Comprensión de imagen a través de torre de visión (356 MB), incluyendo imágenes de referencia para edición multi-referencia.
- Soporte multilingüe en inglés, chino, coreano y japonés, además de categoría multilingual.
- Servidor compartido de condicionamiento multimodal vía API compatible con OpenAI (`/v1/embeddings`).
- Caché de embeddings de visión por SHA-256 para reutilización de imágenes de referencia.
- Integración con pipelines de generación de vídeo (MiniMax-H3) e imagen (MiniMax-H3-Image, FLUX.3, Z-Image Turbo, Krea 2 Turbo, Ming-Image 0.2).
- No se documenta soporte de tool calling, agentes ni modo thinking en esta conversión orientada a feature-extraction.

## Casos de uso

- Servidor de condicionamiento compartido para vídeo e imagen: un único proceso en el puerto 8091 sirve tanto a `h3` (vídeo) como a `h3-image` (edición), evitando cargar un codificador de 66 GB por GPU y reduciendo el uso de VRAM en despliegues multi-modelo.
- Generación de vídeo con audio en GPU de consumo: con MiniMax-H3 en RTX 4060 Laptop (8 GB) se logra un vídeo de 832×480 y 124 fotogramas en 113,7 s en caliente, gracias al streaming automático de capas del codificador.
- Edición de imagen multi-referencia: hasta 16 imágenes de referencia con MiniMax-H3-Image, usando la caché SHA-256 para evitar recomputar embeddings de referencias repetidas entre pasadas.
- Pipelines de generación de imagen de alta resolución: como codificador de texto para FLUX.3 [klein] a 1024×1024, con 0,04 s de codificación de texto en RTX 4080 SUPER frente a 0,19 s en ComfyUI.
- Prototipado de pipelines de difusión sin Python: equipos que quieren evitar PyTorch, ComfyUI y el toolkit CUDA pueden desplegar `giz serve` y `giz image`/`giz video` con un solo binario.
- Inferencia en entornos con VRAM limitada: el streaming automático permite ejecutar modelos que de otro modo harían OOM en tarjetas de 8 GB, útil para estaciones de trabajo modestas o portátiles.
- Servicio de embeddings para búsqueda o filtrado multimodal: el endpoint `/v1/embeddings` permite reutilizar el codificador para tareas de recuperación sobre texto e imagen, aunque su diseño apunta a condicionamiento de difusión.

## Benchmarks y rendimiento

Los datos publicados corresponden a benchmarks de pipeline completo (codificador + modelo de difusión), no a benchmarks académicos del modelo base. Se presentan a continuación tal cual los reporta el autor.

| Modelo / carga | Hardware | Gizlang | Baseline | Mejora |
|---|---|---|---|
| MiniMax-H3 vídeo+audio, 832×480, 124 frames, 6 steps | RTX 4070 Ti SUPER (16 GB) | 31,5 s (4,29 s/pass, 5,73 s VAE) | WanGP: 85 s | 2,70× |
| MiniMax-H3 vídeo+audio, 832×480, 124 frames | RTX 4060 Laptop (8 GB) | 113,7 s warm (125,2 s cold) | OOM | Ejecuta en 8 GB |
| FastH3 Omni (Ref2VA), 832×480, 107 frames, 8 passes | RTX 4090 / 4070 Ti SUPER | 18,9 s / 29,3 s | no disponible | 8-pass nativo |
| LTX-2.5 Distilled, 832×480, 97 frames | 4070 Ti SUPER / 4060 | 16,9–17,3 s / 43–47 s | no disponible | streaming 8 GB |
| FLUX.3 [klein] imagen, 1024×1024, 16 steps | RTX 4080 SUPER (16 GB) | 0,04 s TE · 1,95 s cache · 2,33 s INT4 | ComfyUI: 0,19 s TE · 3,31 s | 4,75× TE · 1,70× gen |
| FLUX.3 [klein] multi-ref edit, 1248×832 | RTX 4080 SUPER (16 GB) | 4,25 s / 6,86 s | ComfyUI: 6,63 s / 11,77 s | 1,56× / 1,72× |
| Z-Image Turbo, 1024×1024, 8 steps | RTX 4060 Laptop (8 GB) | 9,0–9,5 s warm | no disponible | 10,8 s warm en 16 GB |
| Krea 2 Turbo, 1024×1024, 8 steps (SVDQuant W4A4) | RTX 4060 Laptop (8 GB) | 15–17 s warm | no disponible | comparte TE Qwen3-VL-4B |
| Ming-Image 0.2 Design, 1024×1024, 12 steps | GPU NVIDIA 8 GB+ | 3 s TE cold start | no disponible | streaming INT4/INT8 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete pesa 14,96 GB, pero el streaming de capas permite ejecutarlo en GPUs de 8 GB (RTX 4060 Laptop) en pipelines completos; en 16 GB (RTX 4070 Ti SUPER, RTX 4080 SUPER) se obtiene el mejor rendimiento.
- GPU recomendadas: RTX 4080 SUPER y RTX 4070 Ti SUPER para cargas de imagen y vídeo con latencias bajas; RTX 4090 para FastH3 Omni; RTX 4060 Laptop como mínimo viable con streaming.
- Cabe en GPU de consumo: sí, desde 8 GB con streaming automático; sin streaming se recomienda 16 GB o más.
- Opciones de despliegue: exclusivamente GizStack mediante `giz serve` (CLI `@gizai/cli`) y motores `@giz/llm` y `@giz/ai-media`. No es compatible con vLLM, Transformers, llama.cpp, Ollama ni TGI.
- Latencia y throughput: codificación de texto de 0,04 s en RTX 4080 SUPER para FLUX.3; generación de vídeo de 832×480 y 124 fotogramas en 31,5 s en RTX 4070 Ti SUPER; 113,7 s en RTX 4060 Laptop.
- Descarga: `hf download gizai/Qwen3-VL-32B-L50-Gizlang-Q4` (14,96 GB), con ramas por formato (`--revision q4_k`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-32B-L50-Gizlang-Q4 | 32B (50 capas en q4_k/q6_k) | no disponible | gizstack | Apache-2.0 (paquete) | Solo GizStack |
| Qwen/Qwen3-VL-32B-Instruct (BF16) | 32B | no disponible | safetensors | Apache-2.0 | Transformers, vLLM |
| Qwen3-VL-4B (usado como TE en Krea 2 Turbo) | 4B | no disponible | safetensors/GGUF | Apache-2.0 | Múltiple |
| Codificadores de texto estándar para difusión (p. ej. T5, CLIP) | variable | no disponible | safetensors/GGUF | variable | Amplia |

La comparativa directa es limitada: el paquete gizstack no es intercambiable con checkpoints estándar y su valor reside en el runtime nativo y el streaming de memoria, no en una mejora del modelo base. Frente al BF16 original, ofrece 4,4× menos tamaño a costa de perder compatibilidad con el ecosistema Python.

## Limitaciones y advertencias

- Formato propietario: no carga en vLLM, Transformers ni llama.cpp; requiere el CLI `giz` y los binarios de GizStack.
- Los motores de inferencia `@giz/llm` y `@giz/ai-media` son binarios de código cerrado bajo la GizStack Inference Free License, aunque el compilador y el runtime Gizlang son open source.
- Es una conversión parcial (primeras 50 capas), no el modelo completo; su uso previsto es como codificador de condicionamiento, no como LLM conversacional.
- No se documentan benchmarks académicos del modelo base en esta ficha; los datos de rendimiento son de pipeline completo y del autor.
- Riesgo de alucinación y sesgos del modelo base Qwen3-VL no evaluados en esta conversión.
- Idiomas documentados limitados a en, zh, ko, ja y multilingual; el rendimiento en castellano no está verificado.
- La licencia Apache-2.0 cubre el paquete, pero los modelos de difusión downstream se descargan bajo sus propias licencias y términos territoriales.
- El recuento de parámetros no está verificado por la plataforma; no debe inferirse VRAM a partir de él.
- Fecha de creación del repositorio (2026-12-07) y bajo número de descargas (71) sugieren un proyecto reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3-VL-32B-L50-Gizlang-Q4
- Rama q4_k: https://huggingface.co/gizai/Qwen3-VL-32B-L50-Gizlang-Q4/tree/q4_k
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Documentación de formatos GizStack: https://gizstack.com/docs/platform/llm-formats
- Licencia GizStack Inference: https://gizstack.com/license#gizstack-inference
- Repositorio Gizlang: https://github.com/gizai/gizlang
- Instalación: https://gizstack.com/install
- Plataforma giz.ai: https://giz.ai
- Paquete relacionado Ming-Image 0.2 Design: https://huggingface.co/gizai/Ming-Image-0.2-Design-Text-GizStack
