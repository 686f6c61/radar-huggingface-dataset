# gizai/Qwen3-VL-4B-L35-Gizlang-Q8

## Resumen

Qwen3-VL-4B-L35-Gizlang-Q8 es un paquete de pesos preconvertidos en formato gizstack del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicado por el usuario gizai. No es un checkpoint estándar de inferencia de texto: se trata de un codificador de texto multimodal (text encoder) de 8 bits en formato de codebook con transformada de Hadamard, pensado para alimentar los modelos de generación de imagen FLUX.3 [klein] y Krea 2 Turbo dentro del stack propietario GizStack.

El paquete incluye las 35 primeras capas del transformer en formato Q8 (unos 3.949 millones de parámetros) más una torre de visión de 831 MB, con un tamaño total de repositorio de 5,2 GB. Su relevancia radica en que permite cargar una única carpeta compartida para servir dos modelos de difusión distintos sobre la misma GPU, con una aceleración declarada de 4,75× en la codificación de texto frente a ComfyUI (0,04 s frente a 0,19 s en una RTX 4080 SUPER).

Debe tenerse en cuenta que el formato gizstack no es compatible con vLLM, Transformers ni llama.cpp, y que los motores de inferencia `@giz/llm` y `@giz/ai-media` son binarios cerrados distribuidos bajo la GizStack Inference Free License, aunque el compilador, runtime y CLI son software libre en github.com/gizai/gizlang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (35 primeras capas como text encoder + torre de visión), formato gizstack con cuantización 8-bit codebook y Hadamard |
| Parametros totales | 3.949.167.360 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8 (8-bit codebook); el repositorio expone formatos como ramas, con `cb8` en `main` |
| Idiomas soportados | Inglés, chino, coreano, japonés, multilingüe |
| Licencia | Apache-2.0 (pesos); motores de inferencia bajo GizStack Inference Free License |
| Formato de pesos | gizstack (no estándar; no compatible con safetensors estándar, GGUF, NVFP4 ni FP8 de vLLM/Transformers/llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3-VL-4B-Instruct, un transformer multimodal de la familia Qwen3-VL con capacidad de visión. Este paquete concreto no ha sido entrenado desde cero: es una conversión del modelo base a formato gizstack, manteniendo las 35 primeras capas del transformer en cuantización Q8 con transformada de Hadamard y añadiendo la torre de visión de 831 MB. La pipeline declarada es `feature-extraction`, con etiquetas de text encoder y multimodal.

No se han publicado en la información disponible detalles sobre el dataset de entrenamiento original, número de tokens, ni si hubo fases de RLHF o DPO. La innovación técnica destacable de este paquete es la conversión sin coste en descarga (zero conversion on download) y la capacidad de servir un único codificador compartido para dos modelos de difusión (FLUX.3 [klein] con 32 capas y Krea 2 Turbo con 35 capas más torre de visión), con caché de embeddings de visión por SHA-256 para imágenes de referencia.

## Capacidades

- Codificación de texto multimodal para modelos de difusión (FLUX.3 [klein] y Krea 2 Turbo).
- Extracción de características (feature extraction) vía endpoint compatible con OpenAI `POST /v1/embeddings`.
- Procesamiento de imagen de referencia mediante torre de visión, con caché de embeddings por SHA-256.
- Soporte multilingüe declarado: inglés, chino, coreano, japonés y multilingüe.
- Integración en pipelines de generación y edición de imagen (text-to-image, multi-reference editing, inpaint, outpaint, character-sheet en Krea 2 Turbo).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento propias de este paquete.

## Casos de uso

- Generación de imagen con FLUX.3 [klein]: servir este codificador en un endpoint `POST /v1/embeddings` y consumirlo desde `giz image --model flux3-klein --encoder 127.0.0.1:8091` para text-to-image a 1024×1024 en 16 pasos, con una codificación de texto de 0,04 s en RTX 4080 SUPER.
- Edición con múltiples imágenes de referencia: usar la torre de visión y la caché SHA-256 de embeddings para ediciones multi-ref (1248×832, 1 o 2 referencias) en 4,25 s y 6,86 s respectivamente en RTX 4080 SUPER.
- Servidor compartido para dos modelos de difusión: cargar una sola instancia de `giz serve` con `--text flux3-klein=./qwen3-vl-4b-l35 --text krea2-turbo=./qwen3-vl-4b-l35` para evitar duplicar el codificador en memoria y compartir la misma carpeta de 5,2 GB.
- Despliegue en GPU de consumo de 8 GB: ejecutar FLUX.3 [klein] a 1024×1024 con streaming automático de VRAM/RAM en una RTX 4060 Laptop (8 GB) en 8,2–10,2 s en caliente, sin flag `--lowvram`.
- Generación y edición con Krea 2 Turbo: reutilizar el mismo codificador para Krea 2 Turbo (8 pasos, SVDQuant W4A4) en una RTX 4060 Laptop en 15–17 s en caliente.
- Pipelines de edición de personajes e inpaint/outpaint: emplear Krea 2 Turbo con este codificador para character-sheet, inpaint y outpaint en flujos de producción de imagen.
- Integración en entornos sin Python ni PyTorch: desplegar el stack Gizlang (CLI `@gizai/cli` o binario directo) en Linux, macOS o Windows para evitar dependencias de ComfyUI y del toolkit CUDA.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a comparativas de rendimiento del stack Gizlang frente a ComfyUI, no a benchmarks académicos de razonamiento o código del modelo base.

| Modelo / carga | Workload | Hardware | Gizlang (@giz/llm) | Baseline (misma GPU) | Mejora |
|---|---|---|---|---|---|
| FLUX.3 [klein] — Text Encoding | Qwen3-VL-4B Q8 (gizstack) | RTX 4080 SUPER (16 GB) | 0,04 s | ComfyUI: 0,19 s | 4,75× más rápido |
| FLUX.3 [klein] — Image Gen | 1024×1024, 16 steps | RTX 4080 SUPER (16 GB) | 1,95 s (cache) / 2,33 s (INT4) / 3,29 s (full) | ComfyUI: 3,31 s | 1,70× más rápido |
| FLUX.3 [klein] — Multi-Ref Edit | 1248×832, 1 ref / 2 refs (INT8) | RTX 4080 SUPER (16 GB) | 4,25 s / 6,86 s | ComfyUI: 6,63 s / 11,77 s | 1,56× / 1,72× más rápido |
| FLUX.3 [klein] (8 GB GPU) | 1024×1024 con streaming VRAM/RAM | RTX 4060 Laptop (8 GB) | 8,2–10,2 s en caliente | — | Sin OOM |
| Krea 2 Turbo | 1024×1024, 8 steps | RTX 4060 Laptop (8 GB) | 15–17 s en caliente | — | Comparte el codificador |
| Z-Image Turbo | 1024×1024, 8 steps | RTX 4060 Laptop (8 GB) | 9,0–9,5 s en caliente | — | 10,8 s en 16 GB |
| Ming-Image 0.2 Design | 1024×1024, 12 steps | GPU NVIDIA 8 GB+ | 3 s TE cold start | — | — |
| MiniMax-H3 (vídeo + audio) | 832×480, 124 frames, 6 steps | RTX 4070 Ti SUPER (16 GB) | 31,5 s | WanGP: 85 s | 2,70× más rápido |
| FastH3 Omni (Ref2VA) | 832×480, 107 frames, 1 ref | RTX 4090 / RTX 4070 Ti SUPER | 18,9 s / 29,3 s | — | — |
| LTX-2.5 Distilled | 832×480, 97 frames | RTX 4070 Ti SUPER / RTX 4060 | 16,9–17,3 s / 43–47 s | — | Streaming de bloques en 8 GB |

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 5,2 GB en disco; en inferencia requiere GPU NVIDIA, con funcionamiento verificado en 8 GB (RTX 4060 Laptop) mediante streaming automático de VRAM/RAM y en 16 GB (RTX 4080 SUPER, RTX 4070 Ti SUPER).
- GPU recomendadas: NVIDIA RTX 4060 Laptop (8 GB), RTX 4070 Ti SUPER (16 GB), RTX 4080 SUPER (16 GB), RTX 4090. No se documentan requisitos para A100 o H100.
- Cabe en GPU de consumo: sí, desde 8 GB con streaming automático; también en 16 GB sin necesidad de flags de bajo VRAM.
- Opciones de despliegue: exclusivamente GizStack mediante `giz serve` (binario cerrado `@giz/llm`), con CLI `@gizai/cli` (npm) o instalador directo para Linux, macOS y Windows. No es cargable en vLLM, Transformers ni llama.cpp.
- Latencia y throughput: codificación de texto en 0,04 s en RTX 4080 SUPER; generación de imagen completa 1,95–3,29 s según modo; en 8 GB, 8,2–10,2 s en caliente para FLUX.3 [klein].

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento / uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-L35-Gizlang-Q8 (este) | 3.949.167.360 (35 capas Q8 + torre visión 831 MB) | No disponible | Text encoder para FLUX.3 [klein] y Krea 2 Turbo; 0,04 s TE en RTX 4080 SUPER | Apache-2.0 (pesos); motores GizStack cerrados | Hugging Face, formato gizstack |
| Qwen/Qwen3-VL-4B-Instruct (base) | ~4B | No disponible en la información | Modelo multimodal instructivo completo | Apache-2.0 | Hugging Face, safetensors estándar |
| Ming-Image-0.2-Design-Text-GizStack | No disponible | No disponible | Text encoder para Ming-Image 0.2 Design; 3 s TE cold start | No disponible | Hugging Face, formato gizstack |
| Checkpoints estándar Qwen3-VL-4B en GGUF/FP8 | ~4B | No disponible | Cargables en llama.cpp/vLLM/Transformers | Apache-2.0 | Hugging Face y repositorios de cuantizaciones |

## Limitaciones y advertencias

- El formato gizstack no es un checkpoint estándar: no se carga en vLLM, Transformers ni llama.cpp, lo que limita su portabilidad fuera del stack GizStack.
- Los motores de inferencia `@giz/llm` y `@giz/ai-media` son binarios cerrados bajo la GizStack Inference Free License; solo el compilador, runtime, kernel IR y CLI son software libre.
- El paquete está recortado a las 35 primeras capas del transformer y se presenta como text encoder/feature extractor, no como modelo de chat o razonamiento completo; no debe esperarse de él comportamiento de Qwen3-VL-4B-Instruct íntegro.
- No se documentan sesgos conocidos, tasas de alucinación ni límites de contexto en la información disponible.
- Los benchmarks publicados miden latencia del stack Gizlang frente a ComfyUI, no calidad de generación ni precisión del modelo base; no hay datos de MMLU, HumanEval, GSM8K ni similares.
- Los modelos de difusión downstream (FLUX.3 [klein], Krea 2 Turbo) se descargan por separado bajo sus propias licencias; los modelos con acceso restringido como FLUX.3 requieren aceptar términos upstream y configurar `HF_TOKEN`.
- El repositorio tiene 120 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.
- La licencia Apache-2.0 cubre los pesos, pero el uso comercial del stack completo debe revisarse contra la GizStack Inference Free License.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gizai/Qwen3-VL-4B-L35-Gizlang-Q8
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Rama de formato cb8: https://huggingface.co/gizai/Qwen3-VL-4B-L35-Gizlang-Q8/tree/cb8
- Repositorio gizlang: https://github.com/gizai/gizlang
- Documentación de formatos gizstack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Licencia GizStack Inference Free License: https://gizstack.com/license#gizstack-inference
- Instalador GizStack: https://gizstack.com/install
- Plataforma giz.ai: https://giz.ai
- Modelo relacionado Ming-Image-0.2-Design-Text-GizStack: https://huggingface.co/gizai/Ming-Image-0.2-Design-Text-GizStack
