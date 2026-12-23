# gizai/Qwen3-VL-32B-L50-Gizlang-Q4

## Resumen

Qwen3-VL-32B-L50-Gizlang-Q4 es una conversión cuantizada en formato Vok del modelo multimodal Qwen/Qwen3-VL-32B-Instruct, publicada por el usuario gizai. No es un modelo generativo de chat, sino un codificador de condicionamiento (feature-extraction encoder) truncado a 50 capas, pensado para servir como backend de embeddings a pipelines de generación de vídeo e imagen (MiniMax-H3 y MiniMax-H3-Image) a través de una API HTTP compatible con `POST /v1/embeddings`.

La conversión reduce el checkpoint original en BF16 (~66 GB) a 14,96 GB (13,93 GiB) mediante cuantización por bloques GGUF `q4_k`/`q6_k` en el formato de pesos Vok (`quant_method: gizstack` en el `config.json` publicado), conservando el vision tower nativo de 356,3 MB. El objetivo declarado es que un único proceso compartido de encoder pueda atender tanto generación de vídeo como edición multi-referencia de imagen con caché SHA-256 de imágenes de referencia en RAM del host.

Su relevancia práctica es acotada pero específica: permite ejecutar el encoder de condicionamiento de Qwen3-VL-32B en GPU de consumo de 16 GB (o incluso 8 GB con streaming desde RAM), algo inviable con el BF16 original. La contrapartida es una compatibilidad muy restringida: requiere el runtime Vok (>= 0.4.6) y no es cargable directamente en transformers, vLLM, llama.cpp, diffusers ni ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) truncado a 50 capas, con vision tower nativo de 356,3 MB |
| Parametros totales | No disponible (el repo indica que el recuento de parametros no esta verificado; el modelo base se denomina 32B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `q4_k` / `q6_k` (bloques GGUF Q4_K/Q6_K en layout Vok); etiqueta adicional `8-bit` en los tags del repo |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors con layout Vok (`quant_method: gizstack`; `vok convert` escribe `vok`) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3-VL-32B-Instruct, un modelo multimodal de la familia Qwen3-VL de Alibaba. Esta publicación no reentrena ni ajusta el modelo: aplica cuantización por bloques `q4_k`/`q6_k` sobre las capas 0-49 del transformer e integra el vision encoder nativo de 356,3 MB, todo ello reempaquetado en el formato de pesos Vok. El resultado ocupa 14,96 GB (14,60 GB de capas + 356,3 MB de vision encoder + 7,04 MB de tokenizer y configuraciones), frente a los ~66 GB del checkpoint BF16 original, una reducción de 4,4×.

La innovación técnica relevante no está en el modelo en sí, sino en el pipeline de despliegue: el encoder se sirve mediante `vok serve --text`, expone una API de embeddings con caché SHA-256 en RAM del host para imágenes de referencia y admite streaming de pesos desde RAM del sistema para operar con 8 GB de VRAM. El modelo está truncado a las 50 capas de condicionamiento que requieren los pipelines H3; no es un LLM de chat autónomo. No se han publicado detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, ya que la publicación es una conversión de un modelo existente.

## Capacidades

- Extracción de features y generación de embeddings multimodales (texto e imagen) para condicionamiento de modelos de difusión.
- Codificación de prompts de texto para generación de vídeo con audio (pipeline MiniMax-H3).
- Codificación de hasta 16 imágenes de referencia para edición multi-referencia de imagen (pipeline MiniMax-H3-Image).
- Servicio de embeddings vía HTTP (`POST /v1/embeddings`) con caché SHA-256 de imágenes de referencia en RAM del host.
- Soporte multilingüe declarado: inglés, chino, coreano, japonés y multilingüe.
- No soporta generación de texto conversacional, tool calling, razonamiento multi-paso ni modo thinking: el modelo está truncado a 50 capas y su rol es exclusivamente de encoder.

## Casos de uso

- Generación de vídeo texto-a-vídeo con audio: el encoder codifica el prompt y lo entrega al pipeline MiniMax-H3; con 14,96 GB de pesos cabe en una RTX 4070 Ti SUPER de 16 GB y produce un clip de 832×480 y 124 frames en 31,5 s según los datos del autor.
- Edición de imagen multi-referencia: el encoder procesa hasta 16 imágenes de referencia y el prompt de edición para MiniMax-H3-Image, aprovechando la caché SHA-256 en RAM para evitar recodificar referencias repetidas entre peticiones.
- Servicio compartido de condicionamiento en producción: un único proceso `vok serve --text` atiende simultáneamente los pipelines `h3` y `h3-image` en el puerto 8091, reduciendo el consumo de VRAM frente a mantener dos encoders separados.
- Despliegue en hardware de gama media: con streaming desde RAM del host (32 GB recomendados) el encoder opera en GPUs de 8 GB como una RTX 4060 Laptop, donde el pipeline completo tarda 113,7 s en caliente para el mismo clip de 832×480 y 124 frames.
- Investigación en pipelines de difusión: permite sustituir el encoder BF16 de 66 GB por una versión cuantizada de 14,96 GB para experimentar con condicionamiento multimodal en entornos con VRAM limitada.
- Integración en herramientas propias de generación multimedia: la API de embeddings HTTP permite conectar el encoder a cualquier orquestador que hable el protocolo de embeddings de Vok, sin necesidad de cargar el modelo en Python.

## Benchmarks y rendimiento

Los únicos datos publicados son tiempos end-to-end del pipeline completo con este encoder, medidos por el autor en Linux con CUDA:

| Pipeline | Carga | Hardware | Vok (`@vok/ai-media`) | Baseline (misma GPU) | Notas |
|---|---|---|---|---|---|
| MiniMax-H3 (vídeo + audio) | 832×480, 124 frames, 6 pasos (W4A8 + Turbo LoRA) | RTX 4070 Ti SUPER (16 GB) | 31,5 s (4,29 s/paso, 5,73 s VAE) | WanGP: 85 s (10,8 s/paso, ~13 s VAE) | 2,70× más rápido (mediana 40,5 s en frío) |
| MiniMax-H3 (vídeo + audio) | 832×480, 124 frames, 6 pasos | RTX 4060 Laptop (8 GB) | 113,7 s en caliente (125,2 s en frío) | OOM antes del streaming | Streaming automático en 8 GB de VRAM |

No se han publicado benchmarks de calidad del propio encoder (similitud coseno de embeddings ni PSNR de salida frente al BF16 de Qwen3-VL-32B-Instruct), ni latencias aisladas de codificación de prompt o imagen.

## Requisitos de hardware

- VRAM recomendada: 16 GB para servir el encoder residente en GPU.
- VRAM mínima: 8 GB con streaming de pesos desde RAM del host (se recomiendan 32 GB de RAM del sistema).
- GPU verificadas: RTX 4070 Ti SUPER (16 GB) y RTX 4060 Laptop (8 GB) en Linux x86-64 con CUDA (Blackwell y Ada).
- Plataformas: Linux x86-64 (glibc 2.27+) es la única verificada; Linux ARM64, Alpine/musl, macOS Apple Silicon e Intel y Windows x64 están en estado preview o parcial, sin pipelines de encoder probados.
- Despliegue: exclusivamente mediante el runtime Vok >= 0.4.6 (`vok serve --text`, plugins `@vok/llm` y `@vok/ai-media`). No es compatible con vLLM, llama.cpp, Ollama, TGI, transformers, diffusers ni ComfyUI.
- Throughput: en el pipeline completo, 4,29 s por paso en RTX 4070 Ti SUPER para 832×480 y 124 frames; no hay cifras aisladas del encoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-32B-L50-Gizlang-Q4 (este) | No disponible (base 32B, truncado a 50 capas) | No disponible | Safetensors layout Vok, `q4_k`/`q6_k`, 14,96 GB | Apache-2.0 | Solo runtime Vok |
| Qwen/Qwen3-VL-32B-Instruct (base) | 32B | No disponible en la informacion | BF16 safetensors, ~66 GB | Apache-2.0 | transformers, vLLM y ecosistema estándar |
| Qwen3-VL-32B-L50-Vok-Q4 (upstream de la conversion) | No disponible | No disponible | Safetensors layout Vok, `q4_k`/`q6_k` | Apache-2.0 | Solo runtime Vok |

La comparativa con alternativas de la misma categoría (encoders de condicionamiento para difusión) no está disponible en la información proporcionada. Frente al modelo base, la diferencia clave es el tamaño (14,96 GB frente a ~66 GB) y la compatibilidad (Vok frente al ecosistema estándar), a costa de truncar el modelo a 50 capas y perder la capacidad de chat.

## Limitaciones y advertencias

- No es un LLM de chat: está truncado a las 50 capas de condicionamiento de los pipelines H3 y solo sirve como encoder de features.
- Compatibilidad muy restringida: no se puede cargar en transformers, vLLM, llama.cpp, diffusers ni ComfyUI; requiere Vok >= 0.4.6.
- No se ha publicado la fidelidad de la cuantización: no hay similitud coseno de embeddings ni PSNR de salida frente al BF16 de Qwen3-VL-32B-Instruct.
- El recuento de parámetros del repo no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir de él.
- El alcance contiene solo el encoder Apache-2.0 de Qwen3-VL-32B; los pesos de difusión de MiniMax-H3 y MiniMax-H3-Image se descargan por separado bajo sus propias licencias y términos territoriales.
- El `config.json` publicado indica `quant_method: gizstack`, mientras que una conversión nueva con `vok convert` escribe `vok`; hay que tenerlo en cuenta al validar compatibilidad.
- Soporte de plataformas limitado: solo Linux x86-64 con CUDA está verificado; macOS, Windows y ARM64 están en preview sin probar en este encoder.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un encoder de condicionamiento, el riesgo se traslada a los pipelines de difusión aguas abajo.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3-VL-32B-L50-Gizlang-Q4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Rama `q4_k` del upstream: https://huggingface.co/vok-sh/Qwen3-VL-32B-L50-Vok-Q4/tree/q4_k
- Documentación del formato Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalación de Vok: https://vok.sh/install
- Releases de Vok: https://github.com/vok-sh/vok/releases/latest
- Paquetes de Vok: https://vok.sh/packages
- GizAI (sitio del autor): https://www.giz.ai/ai-video-generator/
- GIZAI.COM: https://www.gizai.com/
