# MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha

## Resumen

`MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha` es una cuantización de tercera parte del modelo de generación sincronizada de audio y vídeo MiniMax-H3 (`MiniMaxAI/MiniMax-H3`), publicada por el usuario MATLOWAI el 19 de diciembre de 2026. El checkpoint denominado técnicamente "Alpha v0.5b" comprime el DiT de MiniMax-H3 desde los 40,23 GB en BF16 hasta 9,14 GB (3,64 bits por peso efectivos), una reducción del 77,3 %, manteniendo la ruta de cómputo en W4A8/W8A8 puro sobre tensores FP8/INT8.

La propuesta técnica se apoya en dos piezas: una retícula Barnes-Wall de 16 dimensiones ($\Lambda_{16}$) combinada con el formato nativo FP4 `E2M1` (etiquetas `e8-lattice`, `lambda16`, `e2m1`), y una rotación coherente INT8 (`int8-convrot`) junto con descomposición H-SVD y cuantización LDLQ. El objetivo declarado es que el pipeline completo de vídeo más audio a 720p quepa en GPUs de consumo de 16 GB (12,14 GiB de VRAM pico asignada en 720p) sin degradar la coherencia visual ni la inteligibilidad del habla a 32 kHz.

El modelo es relevante ahora porque la generación conjunta de vídeo y audio con modelos de difusión de decenas de miles de millones de parámetros estaba fuera del alcance de hardware de consumo, y este release demuestra que una cuantización geométrica bien construida supera en velocidad a GGUF Q4_K_M (1,47× más rápido en total, 1,49× en régimen sostenido por paso) sobre la misma GPU Blackwell de 450 W. El repositorio incluye todo el código de cuantización, kernels y loader en ComfyUI, y conserva el histórico de versiones intermedias en `deprecated/`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (difusión transformer) del modelo base MiniMax-H3, con VAE de vídeo INT8 ConvRot y VAE de audio FP32; cuantización de terceros con retícula Barnes-Wall $\Lambda_{16}$, E2M1 y H-SVD/LDLQ |
| Parámetros totales | No disponible (el DiT en BF16 ocupa 40,23 GB; el número de parámetros no se indica explícitamente) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de difusión de vídeo; no hay ventana de contexto de texto) |
| Tipos de cuantización | W4A8 y W8A8 puros; E2M1 FP4 sobre retícula E8/$\Lambda_{16}$; INT8 con rotación coherente (`int8-convrot`); 3,64 bpw efectivos |
| Idiomas soportados | No disponible en la model card; el modelo base declara capacidades multilingües no detalladas |
| Licencia | `minimax-h3-community-license-agreement` (licencia de comunidad de MiniMax-H3, con archivo `LICENSE` en el repo) |
| Formato de pesos | `safetensors` (checkpoint raíz `minimax_h3_alpha_v05b_clean_audio.safetensors`, 9,14 GB / 8,51 GiB) |
| Tarea (`pipeline_tag`) | `image-text-to-video` con audio sincronizado |
| Tamaño del repositorio | 57,3 GB (incluye histórico de versiones, código y previsualizaciones) |
| Descargas / likes | 698 descargas, 1 like (a 31 de diciembre de 2026) |
| Fecha de creación / actualización | 19 de diciembre de 2026 / 31 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un transformer de difusión (DiT) que genera vídeo y audio de forma sincronizada desde una entrada de imagen y texto. Este repositorio no reentrena el modelo: aplica un pipeline de cuantización post-entrenamiento a los pesos del DiT. La innovación central es el uso de una retícula Barnes-Wall de 16 dimensiones ($\Lambda_{16}$), derivada de la retícula $E_8$, intersectada con el formato nativo FP4 `E2M1` de las GPU Blackwell, para cuantizar grupos de pesos con más resolución geométrica que un simple escalar de 2 bits. Sobre esa base se añade una rotación coherente INT8 (`int8-convrot`), una descomposición H-SVD de los pesos y cuantización LDLQ (Lattice Decomposed Lloyd Quantization).

El resultado es un cómputo W4A8 puro (pesos de 4 bits, activaciones INT8/FP8) que aprovecha los tensor cores de FP8/INT8, en lugar de la descompresión a BF16 que exige GGUF Q4_K_M. La model card reporta `max |E2M1 cast err| == 0.00000000` y un SHA-256 de verificación del checkpoint principal (`448ca2ec56134126b50a987ad13f6cfda939b485634bf558e8e57f88e29b9de8`). No se indica si los VAE se cuantizan con el mismo esquema: el vídeo usa `minimax_h3_video_vae_int8_convrot.safetensors` y el audio `minimax_h3_audio_vae_fp32.safetensors`, ambos de ComfyUI (`comfy_kitchen`). La atención usa `comfy_kitchen.sol_attn` con `GuardedSpark 25%`.

## Capacidades

- Generación de vídeo a partir de imagen y texto, con audio sincronizado (vídeo + audio 32 kHz estéreo en el mismo paso de muestreo).
- Generación de voz inteligible a 32 kHz, según las previsualizaciones del repo (comparativa 2×2 con BF16 como verdad de referencia).
- Soporte de resolución 1344×768 y secuencias de 73 fotogramas a 24 fps en los benchmarks publicados (el repo menciona también 720p).
- Compatibilidad con ComfyUI mediante el nodo `MAINodes_H3AlphaV03Loader` del repo `ComfyUI-MAINodes`.
- Kernels Triton para SM120 (Blackwell) y fallback vectorizado en GPU para arquitecturas no Blackwell.
- Inferencia eficiente en CUDA con cálculo W4A8/W8A8 sobre tensor cores FP8/INT8.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni razonamiento de texto: es un modelo de difusión de vídeo-audio, no un LLM.
- No se documentan idiomas concretos de los prompts ni de la síntesis de voz.

## Casos de uso

- Generación de clips cortos en estación de trabajo con RTX 4090, RTX 5090 o RTX PRO 6000: el checkpoint cabe en 16 GB de VRAM (12,14 GiB pico a 720p), lo que permite ejecutar el pipeline completo localmente sin GPU de centro de datos.
- Prototipado de flujos de vídeo con audio para contenido de redes sociales: la salida de 1344×768 × 73 fotogramas a 24 fps cubre clips cortos con voz sincronizada, adecuada para validación de ideas antes de renderizar a más resolución.
- Integración en ComfyUI para pipelines de edición creativa: el loader personalizado permite conectar el modelo a nodos de imagen, prompt y VAE existentes, sustituyendo el footprint de 40 GB BF16 o 21 GB INT8 del modelo base.
- Investigación en cuantización: el repositorio incluye el código completo de kernels, cuantizador y loader, además de todas las versiones intermedias en `deprecated/`, lo que lo convierte en una referencia reproducible para estudiar retículas Barnes-Wall y esquemas W4A8.
- Benchmarking comparativo de hardware: la model card publica un shootout sobre la misma GPU (RTX PRO 6000 de 450 W) con BF16, INT8 ConvRot y GGUF Q4_K_M, útil para evaluar el impacto de cuantizaciones geométricas frente a cuantizaciones escalares.
- Educación y demos visuales de difusión con audio: las previsualizaciones comparativas (plain 2-bit RTN frente a 2,25-bit E8 frente a $\Lambda_{16}$) muestran el efecto de la geometría de la retícula con DINOv2 como métrica (0,0115 vs 0,8655), un recurso docente concreto.
- Sustitución de GGUF Q4_K_M en producción local: con 1,47× menos tiempo total y 1,49× más rápido en paso sostenido que GGUF sobre la misma GPU, es una alternativa directa cuando se necesita velocidad sin salir de 16 GB.

## Benchmarks y rendimiento

Resultados publicados por el autor en la misma GPU NVIDIA RTX PRO 6000 Blackwell Workstation (SM120, 450 W), semilla 1337, 20 pasos Euler (`simple` scheduler), 1344×768 × 73 fotogramas a 24 fps con audio 32 kHz estéreo.

| Métrica | BF16 (40,23 GB) | INT8 ConvRot (20,97 GB) | GGUF Q4_K_M (11,56 GB) | Alpha v0.5b $\Lambda_{16}$ (9,14 GB) |
|---|---|---|---|---|
| Ruta de cómputo | BF16 (A16) | INT8 → A8 (tensor cores INT8) | Q4_K_M → A16 | $\Lambda_{16}$ + INT8 → A8 puro (FP8/INT8 TC) |
| Tamaño en disco / bpw | 40,23 GB / 16,00 bpw | 20,97 GB / 8,34 bpw | 11,56 GB / 4,60 bpw | 9,14 GB / 3,64 bpw |
| Tiempo total 20 pasos | 84,82 s (1,000×) | 52,87 s (1,604×) | 92,52 s (0,917×) | 62,82 s (1,350× vs BF16; 1,473× vs GGUF) |
| Tiempo por paso (caliente) | 4,211 s/paso | 2,606 s/paso | 4,595 s/paso | 3,083 s/paso (1,490× más rápido que GGUF) |
| VRAM pico asignada / reservada | 40,89 / 41,35 GiB | 22,89 / 23,33 GiB | 14,07 GiB (dato parcial, tabla truncada en la model card) | No disponible en la model card (sí 12,14 GiB a 720p) |

Métrica de calidad visual citada en la model card (escena "Greenhouse Penguin", semilla 17502): DINOv2 de 0,0115 para 2-bit RTN escalar frente a 0,8655 para la retícula E8/$\Lambda_{16}$ frente a BF16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FVD, CLIPSim) en la información disponible.

## Requisitos de hardware

- El checkpoint principal pesa 9,14 GB en safetensors; la VRAM pico asignada en el benchmark (1344×768 × 73 fotogramas, 720p) es de 12,14 GiB, por lo que encaja en GPUs de 16 GB de consumo.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (la utilizada en los benchmarks), y en general GPU con SM120 para aprovechar los kernels Triton; se indica además un fallback vectorizado en GPU para arquitecturas no Blackwell, aunque no se detallan las arquitecturas soportadas.
- Cabe en GPUs de consumo de 16 GB (serie RTX 4080, RTX 5080, RTX 4090 de 24 GB); no es requisito una A100 u H100, pero no se documentan tiempos sobre GPU no Blackwell.
- Opciones de despliegue: ComfyUI con el nodo `MAINodes_H3AlphaV03Loader` del repo `ComfyUI-MAINodes`; VAE de vídeo `minimax_h3_video_vae_int8_convrot.safetensors` y VAE de audio `minimax_h3_audio_vae_fp32.safetensors` de `comfy_kitchen`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables por ser un modelo de difusión).
- Latencia y throughput: 62,82 s totales para 20 pasos y 3,083 s por paso sostenido en RTX PRO 6000 de 450 W a 1344×768 × 73 fotogramas con audio sincronizado. No se documentan latencias en otras GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño en disco / bpw | Tiempo total (20 pasos, misma GPU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha` | Cuantización W4A8 $\Lambda_{16}$ de MiniMax-H3 | 9,14 GB / 3,64 bpw | 62,82 s | `minimax-h3-community-license-agreement` | Hugging Face, repo de terceros |
| `MiniMaxAI/MiniMax-H3` (BF16) | Modelo base sin cuantizar | 40,23 GB / 16,00 bpw | 84,82 s | `minimax-h3-community-license-agreement` | Hugging Face, repo oficial |
| MiniMax-H3 INT8 ConvRot (ComfyUI stock) | Cuantización INT8 del mismo modelo | 20,97 GB / 8,34 bpw | 52,87 s | Licencia del modelo base | Integrado en ComfyUI (`comfy_kitchen`) |
| MiniMax-H3 GGUF Q4_K_M | Cuantización escalar 4-bit de terceros | 11,56 GB / 4,60 bpw | 92,52 s | Licencia del modelo base | Distribuciones GGUF comunitarias |

No se dispone de comparativas frente a otros modelos de generación conjunta de vídeo y audio con datos separados por parámetros, contexto y licencia; los cuatro modelos comparados son variantes del mismo MiniMax-H3.

## Limitaciones y advertencias

- Es una cuantización de terceros, no oficial de MiniMax; el autor la etiqueta como "Alpha" (versión 0.5b), por lo que la calidad puede variar entre revisiones y no hay garantía de soporte.
- La ficha del modelo no detalla el número de parámetros totales del DiT, los idiomas soportados ni la longitud de contexto (no aplicable en un modelo de difusión), lo que dificulta la comparación estricta con otras variantes.
- Se desconocen métricas estándar de calidad de vídeo (FVD, CLIPSim) y de audio (MOS, WER); solo se publica una métrica DINOv2 sobre una escena concreta.
- El esquema explosivo W4A8 solo está optimizado con kernels Triton para SM120 (Blackwell); en GPU no Blackwell funciona el fallback vectorizado, pero no se reportan tiempos ni verificación de calidad en esa ruta.
- La licencia `minimax-h3-community-license-agreement` impone términos comunitarios de MiniMax: hay que revisar en `LICENSE` las restricciones de uso comercial y de redistribución antes de desplegar en producción.
- El repositorio incluye versiones obsoletas y código en `deprecated/` y `code/` con el cacheador completo (57,3 GB); descargar solo el checkpoint raíz y los VAE necesarios.
- El pipeline está diseñado para ComfyUI y el nodo `MAINodes_H3AlphaV03Loader`; no hay soporte documentado para servidores de inferencia alternativos (vLLM, diffusers custom pipeline), lo que añade dependencia de mantenimiento del repo del autor.
- Al ser un modelo de difusión, no ofrece razonamiento, tool calling, agentes ni generación de texto; cualquier caso de uso debe encajar en imagen/texto → vídeo con audio.
- No se documenta el comportamiento del modelo con prompts largos ni con audio de entrada: la ventana de contexto no aplica y no se especifica límite de longitud de prompt.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Loader para ComfyUI (`ComfyUI-MAINodes`): https://github.com/matlowai/ComfyUI-MAINodes
- Checkpoint principal: https://huggingface.co/MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha/resolve/main/minimax_h3_alpha_v05b_clean_audio.safetensors
- Metodología completa: https://huggingface.co/MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha/blob/main/METHODOLOGY.md
- Versiones obsoletas: https://huggingface.co/MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha/tree/main/deprecated
- Licencia: https://huggingface.co/MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha/blob/main/LICENSE
- Vídeo de comparativa 2×2 (BF16, INT8, GGUF, Alpha v0.5b): https://huggingface.co/MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha/resolve/main/previews/same_card_450w_bf16_int8_gguf_lambda16_2x2_discord.mp4
- Vídeo de comparativa 1×3 (INT8, GGUF, $\Lambda_{16}$): https://huggingface.co/MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha/resolve/main/previews/same_card_450w_int8_vs_gguf_vs_lambda16_1x3_discord.mp4
- Vídeo 1×2 (2-bit RTN frente a 2,25-bit E8): https://huggingface.co/MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha/resolve/main/previews/plain_2bit_vs_225bit_e8_lattice_1x2_discord.mp4
- Vídeo 1×3 (INT8, 2-bit RTN, 2,25-bit E8): https://huggingface.co/MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha/resolve/main/previews/int8_vs_plain_2bit_vs_225bit_e8_lattice_1x3_discord.mp4
- Vídeo 1×3 (INT8, 2-bit RTN, 2,25-bit $\Lambda_{16}$): https://huggingface.co/MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha/resolve/main/previews/int8_vs_plain_2bit_vs_225bit_lambda16_1x3_discord.mp4
- Contact sheet de 5 brazos: https://huggingface.co/MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha/resolve/main/previews/visual_2bit_vs_225bit_lattice_5arm_contact.png
