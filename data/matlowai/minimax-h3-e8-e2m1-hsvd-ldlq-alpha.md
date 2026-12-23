# MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha

## Resumen

MiniMax-H3 E8-E2M1-HSVD-LDLQ Alpha es una cuantización experimental del modelo base MiniMax-H3, un modelo de generación de vídeo con audio sincronizado (pipeline image-text-to-video) desarrollado por MiniMaxAI. La cuantización la firma MATLOWAI y reduce el checkpoint BF16 original de 40,23 GB a 9,14 GB (3,64 bits por peso efectivos), lo que permite ejecutar el modelo en GPUs de consumo de 16 GB.

El interés técnico está en el método: en lugar de una cuantización escalar uniforme, combina una retícula de Barnes-Wall Lambda-16 (16 dimensiones) con el formato nativo FP4 E2M1, descomposición SVD (H-SVD), factorización LDLQ y una capa de co-rotación INT8, con kernels Triton para arquitecturas Blackwell (SM120) y un fallback vectorizado en GPU para el resto. El resultado es un checkpoint W4A8/W8A8 que, según el autor, se ejecuta 1,47 veces más rápido que GGUF Q4_K_M en la misma GPU y mantiene coherencia visual y audio inteligible donde una cuantización escalar de 2 bits colapsa.

La relevancia inmediata es práctica: el modelo base en BF16 exige 40 GB de VRAM, y esta versión cabe en una RTX 4090 o similar con pico declarado de 12,14 GiB a 720p. Es una release alpha (v0.5b), con todo el código de cuantización, kernels y metodología publicados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) del modelo base MiniMax-H3, con cuantización híbrida Lambda-16 + INT8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (modelo de difusión, no de texto) |
| Tipos de cuantizacion | W4A8 (E2M1 sobre retícula Lambda-16) y W8A8 (INT8 co-rotado); 3,64 bpw efectivos |
| Idiomas soportados | no disponible (prompt de texto; idiomas del prompt no especificados) |
| Licencia | minimax-h3-community-license-agreement (other) |
| Formato de pesos | safetensors (checkpoint principal `minimax_h3_alpha_v05b_clean_audio.safetensors`, 9,14 GB / 8,51 GiB) |
| Tamaño del repositorio | 57,3 GB (incluye checkpoints intermedios en `deprecated/`, código y previews) |
| Modelo base | MiniMaxAI/MiniMax-H3 |
| Pipeline | image-text-to-video (vídeo con audio sincronizado) |
| Resolución de referencia | 1344×768, 73 frames, 24 fps, audio estéreo 32 kHz |

## Arquitectura y entrenamiento

La información disponible no describe el entrenamiento del modelo base MiniMax-H3 (tokens, composición del dataset, RLHF/DPO), solo el proceso de cuantización. El modelo base es un DiT de 40,23 GB en BF16 que genera vídeo y audio sincronizados a partir de imagen y texto.

La cuantización de MATLOWAI combina varias técnicas: proyección sobre la retícula Barnes-Wall Lambda-16 en bloques de 16 dimensiones, mapeo a FP4 E2M1 nativo (el autor reporta error máximo de casteo E2M1 de 0,00000000), descomposición SVD (H-SVD) y factorización LDLQ, más una capa de co-rotación INT8 para la parte W8A8. El cómputo se hace en path "Pure A8" con tensor cores FP8/INT8, sin de-cuantización a BF16 en tiempo de inferencia, a diferencia de GGUF Q4_K_M. Incluye kernels Triton específicos para SM120 (Blackwell) y un fallback vectorizado en GPU para GPUs no Blackwell. El repositorio publica el código completo de cuantización, kernels, loader y el documento `METHODOLOGY.md`.

## Capacidades

- Generación de vídeo a partir de imagen y texto (image-text-to-video) con audio sincronizado.
- Salida de audio estéreo a 32 kHz generada conjuntamente con el vídeo.
- Resolución de referencia 1344×768 a 24 fps, 73 frames en el benchmark del autor.
- Integración con ComfyUI mediante el nodo `MAINodes_H3AlphaV03Loader` del repositorio ComfyUI-MAINodes.
- Ejecución acelerada con kernels Triton en Blackwell (SM120) y fallback vectorizado en otras GPUs.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo de texto.

## Casos de uso

- Generación de clips cortos con audio para prototipado creativo: el checkpoint cabe en 16 GB de VRAM, lo que permite iterar localmente en una RTX 4090 sin depender de servicios en la nube.
- Producción de vídeo publicitario o de redes sociales a 1344×768 y 24 fps: 73 frames con audio sincronizado cubren clips de unos 3 segundos, ampliables por iteración.
- Integración en flujos ComfyUI existentes: el loader `MAINodes_H3AlphaV03Loader` permite sustituir el checkpoint BF16 por esta versión cuantizada en un grafo ya montado.
- Evaluación de técnicas de cuantización en difusión: el repositorio incluye todos los checkpoints intermedios (v0.1 a v0.5) y el código, útil para investigación reproducible sobre retículas y formatos FP4.
- Despliegue en estaciones de trabajo con GPU Blackwell (RTX PRO 6000): el path Pure A8 con kernels Triton SM120 ofrece 62,82 s por clip de 20 pasos frente a 92,52 s de GGUF Q4_K_M.
- Generación de audio y vídeo sincronizados para doblaje o animación de personajes: el modelo produce pista de audio estéreo 32 kHz junto al vídeo en una sola pasada.
- Benchmarking de infraestructura de inferencia: útil como carga de trabajo mixta (vídeo + audio) para medir throughput y VRAM en GPUs de consumo.

## Benchmarks y rendimiento

Mediciones del autor en la misma GPU NVIDIA RTX PRO 6000 Blackwell (450 W, SM120), semilla 1337, 20 pasos Euler, 1344×768 × 73 frames, audio 32 kHz:

| Metrica | BF16 (40,23 GB) | INT8 ConvRot (20,97 GB) | GGUF Q4_K_M (11,56 GB) | Alpha v0.5b Lambda-16 (9,14 GB) |
|---|---|---|---|---|
| Ruta de cómputo | BF16 (A16) | INT8 → A8 | Q4_K_M → A16 | Lambda-16 + INT8 → Pure A8 |
| Tamaño en disco / bpw | 40,23 GB / 16,00 bpw | 20,97 GB / 8,34 bpw | 11,56 GB / 4,60 bpw | 9,14 GB / 3,64 bpw |
| Tiempo total 20 pasos | 84,82 s (1,000×) | 52,87 s (1,604×) | 92,52 s (0,917×) | 62,82 s (1,350× vs BF16, 1,473× vs GGUF) |
| s/paso en caliente (s01..s19) | 4,211 s | 2,606 s | 4,595 s | 3,083 s (1,490× más rápido que GGUF) |
| Pico de VRAM asignada / reservada | 40,89 / 41,35 GiB | 22,89 / 23,33 GiB | 14,07 GiB (reservada no disponible) | 12,14 GiB asignada a 720p |

Comparación cualitativa adicional reportada por el autor (escena "Greenhouse Penguin", semilla 17502): con presupuesto de bits similar (2,25 bpw), la cuantización escalar RTN de 2 bits (5,79 GB) produce estática y zumbido, con DINOv2 de 0,0115, mientras que la retícula E8/Lambda-16 con E2M1 (6,25 GB / 7,57 GB) obtiene DINOv2 de 0,8655 frente a BF16 y habla inteligible a 32 kHz. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,14 GiB de pico asignado a 720p según el autor; el checkpoint pesa 9,14 GB (8,51 GiB).
- Cabe en GPU de consumo de 16 GB (el autor lo declara explícitamente); también en RTX 4090 (24 GB) con margen.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell (SM120) para el path acelerado con kernels Triton; en GPUs no Blackwell se usa el fallback vectorizado en GPU, con rendimiento no especificado.
- Despliegue: ComfyUI con el nodo `MAINodes_H3AlphaV03Loader` del repositorio ComfyUI-MAINodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo es de difusión, no de texto).
- Latencia y throughput medidos en RTX PRO 6000 Blackwell a 450 W: 62,82 s totales para 20 pasos a 1344×768 × 73f con audio; 3,083 s por paso en caliente.
- VAE necesarios: `minimax_h3_video_vae_int8_convrot.safetensors` y `minimax_h3_audio_vae_fp32.safetensors` (stock de ComfyUI).

## Comparativa con modelos similares

| Modelo | Tamaño | bpw efectivo | Cómputo | Tiempo 20 pasos (RTX PRO 6000) | Licencia |
|---|---|---|---|---|---|
| MiniMax-H3 BF16 | 40,23 GB | 16,00 | A16 | 84,82 s | minimax-h3-community-license-agreement |
| MiniMax-H3 INT8 ConvRot | 20,97 GB | 8,34 | INT8 → A8 | 52,87 s | minimax-h3-community-license-agreement |
| MiniMax-H3 GGUF Q4_K_M | 11,56 GB | 4,60 | Q4_K_M → A16 | 92,52 s | minimax-h3-community-license-agreement |
| Este modelo (Alpha v0.5b) | 9,14 GB | 3,64 | Lambda-16 + INT8 → Pure A8 | 62,82 s | minimax-h3-community-license-agreement |

No se dispone de datos de otros modelos de generación de vídeo con audio sincronizado en la información proporcionada para una comparativa cruzada.

## Limitaciones y advertencias

- Es una release alpha (v0.5b): el autor mantiene los checkpoints anteriores en `deprecated/`, lo que indica inestabilidad en el método.
- El rendimiento del path acelerado depende de kernels Triton para SM120 (Blackwell); en GPUs no Blackwell se usa un fallback vectorizado cuyo rendimiento no se ha publicado.
- Licencia `minimax-h3-community-license-agreement`: hay que revisar sus términos antes de cualquier uso comercial, ya que no es una licencia open source estándar.
- El modelo base es de difusión para vídeo y audio; no es un modelo de lenguaje y no sirve para tareas de texto, código o razonamiento.
- Riesgo de artefactos visuales y de audio propios de la cuantización agresiva (3,64 bpw), aunque el autor reporta coherencia alta frente a BF16 en sus pruebas cualitativas.
- Los benchmarks publicados son del propio autor, en una única GPU y con una sola configuración de resolución y pasos; no hay validación independiente.
- No se documentan sesgos, idiomas soportados en el prompt ni limitaciones de contexto.
- Los datos de DINOv2 (0,8655 frente a BF16) proceden de una única escena y semilla; no constituyen una evaluación general.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Loader ComfyUI: https://github.com/matlowai/ComfyUI-MAINodes
- Checkpoint principal: https://huggingface.co/MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha/resolve/main/minimax_h3_alpha_v05b_clean_audio.safetensors
- Metodología: `METHODOLOGY.md` en el repositorio de Hugging Face
- Código de cuantización y kernels: carpeta `code/` en el repositorio de Hugging Face
- Checkpoints intermedios: carpeta `deprecated/` en el repositorio de Hugging Face
- Vídeo comparativo 2×2 con BF16: https://huggingface.co/MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha/resolve/main/previews/same_card_450w_bf16_int8_gguf_lambda16_2x2_discord.mp4
- Vídeo comparativo 1×3 de cuantizaciones: https://huggingface.co/MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha/resolve/main/previews/same_card_450w_int8_vs_gguf_vs_lambda16_1x3_discord.mp4
