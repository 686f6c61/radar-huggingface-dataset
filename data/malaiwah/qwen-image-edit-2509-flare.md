# malaiwah/Qwen-Image-Edit-2509-FLARE

## Resumen

Qwen-Image-Edit-2509-FLARE es un paquete de núcleos de inferencia ("cores") precompilados para el runtime oficial Hyperflare (`flare`), publicado por el usuario malaiwah, que sirve el modelo de edición de imágenes Qwen-Image-Edit-2509 de Qwen sobre GPU NVIDIA Blackwell (arquitectura SM120). No es un modelo nuevo: es una distribución optimizada del checkpoint base `Qwen/Qwen-Image-Edit-2509` (commit `d3968ef930e841f4c73640fb8afa3b306a78167e`, licencia Apache-2.0) empaquetada con grafos CUDA sin sincronizaciones de host y dos ramas de precisión de pesos.

La relevancia del paquete es práctica: expone una API compatible con OpenAI para edición composicional de 1, 2 y 3 imágenes (`POST /v1/images/edits`) y generación texto-a-imagen (`POST /v1/images/generations`), y demuestra que el pipeline completo —codificador vision-language Qwen2.5-VL-7B, transformer de difusión QwenImageTransformer2DModel de 20B y VAE— cabe en 23,21 GiB de VRAM con cuantización NVFP4, lo que permite ejecutarlo en una RTX 5090 de 32 GB.

El pipeline combina condicionamiento visual multi-imagen con mRoPE 3-D sobre etiquetas "Picture 1..3", codificación de latentes de referencia con AutoencoderKLQwenImage y denoising por flow-matching con `true_cfg_scale` (por defecto 4,0, rango 1,0–10,0) a 28 pasos sobre seis resoluciones de salida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (QwenImageTransformer2DModel, 20B) con condicionamiento vision-language Qwen2.5-VL-7B (mRoPE 3-D) y VAE AutoencoderKLQwenImage |
| Parámetros totales | 28B en total (7B Qwen2.5-VL + 20B QwenImageDiT + VAE) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (condicionamiento de hasta 3 imágenes de referencia por petición) |
| Tipos de cuantización | BF16 (rama `gb202`) y NVFP4 W4A16 blockscaled `b12x` para Qwen2.5-VL y QwenImageDiT con ViT/VAE en BF16 (rama `gb202-compact`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen-Image-Edit-2509) |
| Formato de pesos | cores `flare` (runtime Hyperflare, binario `flare` 457614a1); safetensors/GGUF no disponible |

## Arquitectura y entrenamiento

El modelo base es un editor de imágenes de Qwen que combina un codificador vision-language Qwen2.5-VL-7B, encargado de interpretar hasta tres imágenes de entrada más el prompt de texto, con un transformer de difusión de 20B (`QwenImageTransformer2DModel`) que realiza denoising por flow-matching en dos pasadas de `true_cfg_scale`. La codificación de latentes de referencia se hace con `AutoencoderKLQwenImage` con emparejamiento de aspecto, y la salida se decodifica a RGB uint8. El paquete FLARE añade grafos CUDA sin sincronización de host y una rama cuantizada en NVFP4 blockscaled (`b12x`, W4A16) para reducir el peso almacenado de 52,82 GiB a 16,80 GiB.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. Tampoco se documenta la técnica de cuantización NVFP4 ni el proceso de calibración. Ambos cores están firmados por el publicador `malaiwah` con la clave `a27fb5f0ad61e2016e0ff4d78c4952ceaae655a77a950c1f6cf7de50e257a2f1`.

## Capacidades

- Edición composicional de imágenes con 1, 2 o 3 imágenes de entrada mediante `POST /v1/images/edits`, con etiquetas "Picture 1..3" para referenciar cada imagen en el prompt.
- Generación texto-a-imagen mediante `POST /v1/images/generations`.
- Seis resoluciones de salida alineadas a 32: 1024x1024, 1248x832, 832x1248, 1280x768, 768x1280 y 768x768.
- Control de la fuerza de condicionamiento mediante `true_cfg_scale` (por defecto 4,0, rango 1,0–10,0), pasos de inferencia y semilla (`seed`).
- Salida en RGB uint8, devuelta en base64 dentro de la respuesta compatible con OpenAI (`b64_json`).
- Carga multimodal de imágenes por partes `image[]` en peticiones multipart.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking; no disponible.

## Casos de uso

- **Composición de producto**: combinar una foto de producto (Picture 1), un fondo de escena (Picture 2) y un accesorio (Picture 3) en una sola imagen editada, usando el prompt para dirigir la fusión; el modelo está diseñado específicamente para este caso de 3 imágenes.
- **Retoque de marketing**: partir de una imagen base y una referencia de estilo para generar variantes con el mismo atractivo visual, manteniendo la coherencia mediante latentes de referencia.
- **Generación de fondos para catálogos**: sustituir el fondo de una foto de sujeto por una escena de referencia, con control de resolución entre las seis opciones disponibles.
- **Prototipado de diseño**: combinar iconos, texturas o logotipos de hasta tres fuentes en una composición, útil para maquetas rápidas antes de pasar a producción.
- **Edición de imagen en un servicio con API OpenAI-compatible**: integrar el core detrás de un endpoint existente que espere `POST /v1/images/edits`, evitando reescribir el cliente.
- **Despliegue en estación de trabajo con RTX 5090**: usar la rama `gb202-compact` en NVFP4 para servir el pipeline de 28B en 23,21 GiB, apto para pruebas y demostraciones con una sola GPU.
- **Servicio de mayor fidelidad en RTX PRO 6000**: usar la rama `gb202` en BF16 cuando se priorice la fidelidad frente a la latencia y se disponga de 96 GB de VRAM.

## Benchmarks y rendimiento

La model card publica una comparativa con el pipeline oficial `diffusers.QwenImageEditPlusPipeline` (BF16 con `enable_model_cpu_offload()`) en RTX PRO 6000 SM120, `1024x1024`, 28 pasos y `true_cfg_scale = 4.0`:

| Carga | Imágenes | Diffusers BF16 (CPU-offload) | Flare `gb202` (BF16) | Flare `gb202-compact` (NVFP4) | Fidelidad BF16 vs NVFP4 |
|---|---:|---:|---:|---:|---|
| Edición de estilo 1 imagen | 1 | 77,26 s | 68,03 s (1,14x) | 92,07 s (0,84x) | 24,24 dB (11,92 u8 MAE) |
| Composición sujeto + escena | 2 | 78,42 s | 78,74 s (1,00x) | 102,82 s (0,76x) | 23,58 dB (8,95 u8 MAE) |
| Composición sujeto + escena + accesorio | 3 | 117,87 s | 94,71 s (1,24x) | 118,47 s (0,99x) | 16,24 dB (26,06 u8 MAE) |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de tiempos y fidelidad anteriores son la única referencia cuantitativa.

## Requisitos de hardware

- **VRAM en carga**: 58,27 GiB (59.668 MiB) en reposo y pico con la rama `gb202` en BF16; 23,21 GiB (23.768 MiB) en reposo y pico con la rama `gb202-compact` en NVFP4.
- **Tamaño almacenado**: 52,82 GiB (`gb202`) y 16,80 GiB (`gb202-compact`); el repositorio completo ocupa 73,3 GB.
- **GPU recomendadas**: NVIDIA RTX PRO 6000 Blackwell (96 GB, SM120) para la rama BF16; NVIDIA RTX 5090 (32 GB, SM120) para la rama NVFP4.
- **GPU consumer**: la rama NVFP4 cabe en una RTX 5090 de 32 GB; no cabe en GPUs de 24 GB ni inferiores.
- **Restricción de arquitectura**: solo SM120 (Blackwell `gb202`), un solo GPU (`tp=1`). No hay soporte documentado para A100, H100 ni RTX 4090.
- **Opciones de despliegue**: binario oficial `flare` de `NVIDIA/hyperflare-inference` (`flare run ./directorio --gpus 0 --port 8000`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, coherente con que el artefacto son cores `flare` y no pesos estándar.
- **Latencia**: 68,03 s (BF16, 1 imagen), 78,74 s (BF16, 2 imágenes) y 94,71 s (BF16, 3 imágenes) a 1024x1024 y 28 pasos en RTX PRO 6000; 92,07 s, 102,82 s y 118,47 s respectivamente en NVFP4. El throughput no se especifica.
- **Descarga y firma**: es necesario añadir la clave del publicador con `flare trust add` antes de ejecutar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / imágenes | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-Edit-2509-FLARE (`gb202`) | 28B (7B VLM + 20B DiT + VAE) | Hasta 3 imágenes por petición | 68,03–94,71 s (1024x1024, 28 pasos) | Apache-2.0 | Solo SM120, runtime `flare` |
| Qwen-Image-Edit-2509-FLARE (`gb202-compact`) | 28B (NVFP4) | Hasta 3 imágenes por petición | 92,07–118,47 s (1024x1024, 28 pasos) | Apache-2.0 | Solo SM120, runtime `flare` |
| `Qwen/Qwen-Image-Edit-2509` (base) | 28B | Edición multi-imagen (según la card del modelo base) | no disponible en esta ficha | Apache-2.0 | Pesos estándar, compatible con `diffusers` |
| `diffusers.QwenImageEditPlusPipeline` (BF16, CPU-offload) | 28B | Hasta 3 imágenes | 77,26–117,87 s (1024x1024, 28 pasos) | Apache-2.0 (heredada) | Disponible vía `diffusers` |

## Limitaciones y advertencias

- **Máximo de 3 imágenes** de referencia por petición (`VISION_MAX_IMAGES = 3`); no se puede exceder en una sola llamada.
- **Resoluciones cerradas**: solo seis tamaños alineados a 32; no hay salida a resolución arbitraria documentada.
- **Hardware exclusivo**: los cores requieren SM120 (Blackwell `gb202`) y un solo GPU (`tp=1`). No funcionan en A100, H100 ni RTX 4090.
- **Degradación de fidelidad en NVFP4 con 3 imágenes**: 16,24 dB y 26,06 u8 MAE frente a BF16, con una caída notable respecto a los 24,24 dB y 11,92 u8 MAE de 1 imagen.
- **Licencia Apache-2.0** heredada del modelo base; no se documentan restricciones adicionales del paquete FLARE, pero tampoco una garantía explícita del publicador sobre el uso comercial.
- **Artefacto firmado por un publicador individual** (`malaiwah`) con 0 descargas y 0 likes en el momento de la consulta; es un paquete recién creado, sin validación comunitaria.
- **Sin información sobre sesgos, alucinación visual ni idiomas soportados** en la model card; tampoco sobre datos de entrenamiento del modelo base.
- **Dependencia de un runtime específico** (`flare`, binario 457614a1): no hay ruta de despliegue documentada con vLLM, TGI, llama.cpp u Ollama.
- **Cambios en el prompt o `true_cfg_scale`** fuera del rango 1,0–10,0 no están soportados según la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/malaiwah/Qwen-Image-Edit-2509-FLARE
- Ejemplos y comparativas: https://huggingface.co/malaiwah/Qwen-Image-Edit-2509-FLARE/tree/main/examples
- Clave del publicador: https://huggingface.co/malaiwah/Qwen-Image-Edit-2509-FLARE/raw/gb202/publisher.json
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
