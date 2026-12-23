# gizai/Qwen3-VL-4B-L35-Gizlang-Q8

## Resumen

Qwen3-VL-4B-L35-Gizlang-Q8 es una conversión cuantizada del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicada por el usuario gizai en Hugging Face. No se distribuye como un LLM de chat autónomo, sino como un codificador de condicionamiento (text encoder) truncado a 35 capas, pensado para alimentar pipelines de generación y edición de imágenes como FLUX.3 [klein] y Krea 2 Turbo. El repositorio ocupa 5,2 GB e incluye los pesos en formato safetensors con cuantización de 8 bits mediante codebook (cb8), más una torre de visión nativa de 830,7 MB.

El modelo base, Qwen3-VL-4B-Instruct, es un transformer multimodal de aproximadamente 3.949 millones de parámetros que procesa texto e imágenes y está entrenado para instrucciones en inglés, chino, coreano y japonés, entre otros idiomas. La conversión de gizai conserva las capas 0-34 del transformer y el codificador visual, de modo que una única instancia sirva tanto al codificador de texto de 32 capas de FLUX.3 [klein] como al de 35 capas con referencia visual de Krea 2 Turbo, expuesto mediante `POST /v1/embeddings` con caché SHA-256 de imágenes de referencia.

La relevancia de esta ficha radica en que documenta un artefacto de infraestructura para pipelines de difusión, no un modelo de propósito general: su licencia Apache-2.0 permite uso comercial, pero su formato propietario (Vok, `quant_method: gizstack`) lo hace incompatible con ComfyUI, diffusers, transformers, vLLM y llama.cpp, y exige el runtime `vok >= 0.4.6`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (texto + visión), truncado a 35 capas para condicionamiento |
| Parametros totales | 3.949.167.360 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits con codebook (cb8) en las capas 0-34; torre de visión nativa sin cuantizar |
| Idiomas soportados | Inglés, chino, coreano, japonés y multilingüe (según etiquetas del Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout Vok (`quant_method: gizstack` en config.json; `vok convert` escribe `vok`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL-4B-Instruct: un transformer multimodal con codificador de texto y torre de visión, entrenado con datos de texto e imagen en varios idiomas. La conversión de gizai no reentrena el modelo: aplica cuantización de 8 bits por codebook (`cb8`) a las primeras 35 capas del transformer y conserva intacta la torre de visión de 830,7 MB, resultando en un total de 5,20 GB (4,84 GiB), de los cuales 4,37 GB corresponden a las capas 0-34 y 4,77 MB a tokenizer y configuraciones.

El detalle técnico diferencial es el formato Vok: un layout de safetensors con cuantización por codebook y transformada de Hadamard (etiquetas `cb8`, `codebook`, `hadamard`), distribuido con el runtime `@vok/llm` y `@vok/ai-media` (ambos Apache-2.0). El modelo se sirve con `vok serve --text` y expone un endpoint compatible con `POST /v1/embeddings`, con caché de imágenes de referencia por SHA-256. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Extracción de características (feature extraction) y generación de embeddings multimodales de texto e imagen para pipelines de difusión.
- Codificación de prompts de texto para FLUX.3 [klein] (32 capas) y Krea 2 Turbo (35 capas) desde una única instancia compartida.
- Codificación de imágenes de referencia para edición multi-referencia (1 o 2 referencias) en FLUX.3 [klein] y edición/inpainting/outpainting en Krea 2 Turbo.
- Procesamiento multilingüe de prompts en inglés, chino, coreano y japonés.
- Servicio HTTP mediante `POST /v1/embeddings` con caché SHA-256 de imágenes de referencia.
- No es un LLM de chat: no genera texto libre ni soporta tool calling, agentes o razonamiento multi-paso en esta conversión.

## Casos de uso

- Generación de texto a imagen con FLUX.3 [klein]: el modelo actúa como codificador del prompt en un pipeline de difusión de 1024x1024 y 16 pasos; en RTX 4080 SUPER el encoding tarda 0,04 s, lo que reduce el cuello de botella de preprocesado frente a ComfyUI (0,19 s).
- Edición de imágenes con referencias: al codificar imágenes de referencia junto al prompt, permite tareas como cambiar el fondo de un retrato a una calle nevada de Tokio; en 1248x832 con dos referencias el pipeline completo tarda 6,86 s en RTX 4080 SUPER.
- Generación y edición en GPUs de 8 GB: el streaming automático de VRAM/RAM permite ejecutar FLUX.3 [klein] en una RTX 4060 Laptop con 8 GB en 8,2-10,2 s sin flags de lowvram, útil para prototipado en portátiles.
- Servidor compartido de condicionamiento: una sola instancia de 5,20 GB sirve simultáneamente a `flux3-klein` y `krea2-turbo` mediante `vok serve --text`, lo que simplifica despliegues con varios pipelines de imagen.
- Pipelines de edición con Krea 2 Turbo: con SVDQuant W4A4 y 8 pasos, el pipeline completo tarda 15-17 s en RTX 4060 Laptop, adecuado para flujos de inpainting y outpainting en entornos con recursos limitados.
- Integración en servicios HTTP de generación de imágenes: el endpoint `/v1/embeddings` con caché SHA-256 de referencias permite reutilizar embeddings de imágenes repetidas y reducir latencia en aplicaciones web de edición.

## Benchmarks y rendimiento

| Pipeline / etapa | Carga | Hardware | Vok (`@vok/ai-media`) | Baseline (misma GPU) | Notas |
|---|---|---|---|---|---|
| FLUX.3 [klein] — encoding de texto | Qwen3-VL-4B cb8 (este encoder) | RTX 4080 SUPER (16 GB) | 0,04 s | ComfyUI: 0,19 s | 4,75x más rápido en encoding de prompt |
| FLUX.3 [klein] — generación de imagen | 1024x1024, 16 pasos (step cache 0.3 / INT4 / full) | RTX 4080 SUPER (16 GB) | 1,95 s / 2,33 s / 3,29 s | ComfyUI: 3,31 s (16 pasos) | 1,70x más rápido (VAE: 0,226 s vs 0,30 s) |
| FLUX.3 [klein] — edición multi-referencia | 1248x832, 1 ref / 2 refs (INT8) | RTX 4080 SUPER (16 GB) | 4,25 s / 6,86 s (3,97 / 5,68 s con refresh 4) | ComfyUI: 6,63 s / 11,77 s | 1,56x / 1,72x más rápido |
| FLUX.3 [klein] en GPU de 8 GB | 1024x1024, streaming automático VRAM/RAM | RTX 4060 Laptop (8 GB) | 8,2-10,2 s en caliente | — | Sin OOM, sin `--lowvram` |
| Krea 2 Turbo (imagen y edición) | 1024x1024, 8 pasos (SVDQuant W4A4 + este encoder) | RTX 4060 Laptop (8 GB) | 15-17 s en caliente | — | Comparte la carpeta de 5,20 GB con FLUX.3 |

No se han publicado la similitud coseno de embeddings ni el PSNR de salida frente a BF16 Qwen3-VL-4B-Instruct.

## Requisitos de hardware

- VRAM mínima: 8 GB, con streaming automático de pesos entre VRAM y RAM junto a los pesos de difusión; residente en GPUs de 16 GB o más.
- GPU verificadas: NVIDIA Blackwell y Ada CUDA en Linux x86-64 (glibc 2.27+); RTX 4080 SUPER (16 GB) y RTX 4060 Laptop (8 GB) con mediciones end-to-end.
- Cabe en GPU de consumo: sí, en RTX 4060 Laptop de 8 GB y superiores, sin necesidad de flags de lowvram.
- Despliegue: exclusivamente mediante el runtime Vok (`vok >= 0.4.6`, perfiles `ai` con `@vok/llm` y `@vok/ai-media`); no es cargable por vLLM, llama.cpp, Ollama, TGI, ComfyUI, diffusers ni transformers.
- Latencia: encoding de texto en 0,04 s en RTX 4080 SUPER; generación completa de 1024x1024 en 1,95-3,29 s según configuración; 8,2-10,2 s en RTX 4060 Laptop.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-L35-Gizlang-Q8 (este) | 3.949 M (35 capas + visión) | No disponible | Encoding 0,04 s en RTX 4080 SUPER | Apache-2.0 | Hugging Face, runtime Vok |
| Qwen/Qwen3-VL-4B-Instruct (base) | ~4 B | No disponible | Referencia BF16; sin datos comparativos publicados | Apache-2.0 | Hugging Face, transformers/vLLM |
| Qwen3-VL-4B-L35-Vok-Q8 (vok-sh) | 3.949 M | No disponible | Mismas mediciones de pipeline (origen de la conversión) | Apache-2.0 | Hugging Face, runtime Vok |

## Limitaciones y advertencias

- No es un LLM de chat: está truncado a las 35 capas de condicionamiento requeridas por FLUX.3 [klein] y Krea 2 Turbo; no genera texto libre ni responde instrucciones.
- Formato propietario Vok: no se puede cargar con ComfyUI, diffusers, transformers, vLLM ni llama.cpp; requiere `vok >= 0.4.6` y el plugin `ai-media`.
- Fidelidad no verificada: no se han publicado la similitud coseno de embeddings ni el PSNR de salida frente a BF16 Qwen3-VL-4B-Instruct.
- No incluye pesos de difusión: los pesos de FLUX.3 [klein] y Krea 2 Turbo deben descargarse por separado de sus repositorios oficiales, con sus propias licencias y términos (FLUX.3 es un modelo con acceso restringido que requiere `HF_TOKEN`).
- El modelo base puede presentar sesgos heredados del entrenamiento multilingüe de Qwen3-VL; no hay evaluación de sesgos publicada para esta conversión.
- La cuantización cb8 introduce pérdida de precisión frente a BF16; el impacto cualitativo en la generación de imágenes no está cuantificado.
- El repositorio tiene 162 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3-VL-4B-L35-Gizlang-Q8
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Conversión de referencia (vok-sh): https://huggingface.co/vok-sh/Qwen3-VL-4B-L35-Vok-Q8
- Documentación del formato Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalación de Vok: https://vok.sh/install
- Paquetes de Vok: https://vok.sh/packages
- Releases de Vok: https://github.com/vok-sh/vok/releases/latest
- GizAI (sitio del autor): https://www.giz.ai/ai-video-generator/ y https://www.gizai.com/
