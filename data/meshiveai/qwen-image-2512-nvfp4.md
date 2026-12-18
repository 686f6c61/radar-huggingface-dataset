# MESHIVEAI/Qwen-Image-2512-NVFP4

## Resumen

Qwen-Image-2512-NVFP4 es una cuantización en formato NVFP4 del modelo de difusión texto-a-imagen Qwen-Image-2512, publicada por MESHIVEAI para su uso en ComfyUI sobre GPU NVIDIA Blackwell. El objetivo no es reducir el uso de VRAM, sino acelerar la inferencia aprovechando los tensor cores FP4: el archivo pesa 21,9 GB frente a los 20,4 GB de la versión oficial FP8 e4m3fn, y en una RTX 5090 reduce el tiempo de generación a 50 pasos de 76,6 s a 42,5 s (1,80× más rápido).

La cuantización aplica la receta NVFP4 oficial de Comfy-Org para Qwen-Image, manteniendo en BF16 los tres primeros y los tres últimos bloques, las normas, los embedders, la proyección de salida y el flujo de texto (`attn.add_*`). Se distribuye como archivo único `safetensors` compatible con la plantilla oficial de ComfyUI sin nodos personalizados, bajo licencia Apache-2.0.

Su relevancia radica en ser una alternativa lista para producción en GPUs Blackwell (RTX 50 y RTX PRO), con métricas de velocidad y calidad publicadas y reproducibles, aunque con una penalización medible de calidad frente a FP8 (LPIPS 0,437 frente a 0,248) y un deterioro severo en la renderización de texto en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (base Qwen-Image-2512); arquitectura interna no detallada en la información disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (bloques 3–56 en `attn.to_q/k/v/out` e `img_mlp`, con escalas E4M3 de 16 bloques y escala por tensor), FP8 e4m3fn (`img_mod`, `txt_mod`, `txt_mlp`), BF16 (bloques 0–2 y 57–59, `attn.add_*`, normas, embedders, `proj_out`) |
| Idiomas soportados | No disponibles (la model card evalúa texto renderizado en inglés, chino y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` de archivo único (`qwen_image_2512_nvfp4.safetensors`), metadatos de cuantización `_quantization_metadata` versión 1.0 |

## Arquitectura y entrenamiento

Se trata de una cuantización post-entrenamiento del modelo base Qwen-Image-2512, no de un modelo entrenado desde cero. La receta de cuantización parte de la configuración NVFP4 oficial de Comfy-Org para el Qwen-Image original, con una modificación: los bloques 0–2 y 57–59 se mantienen en BF16, lo que según el autor corrigió errores tipográficos en inglés observados en las pruebas. Los bloques intermedios (3–56) combinan NVFP4 en las proyecciones de atención y el MLP de imagen con FP8 e4m3fn en los módulos de modulación y el MLP de texto.

Las activaciones usan escalado dinámico por llamada de ComfyUI, sin `input_scale` estática. El autor documenta dos intentos fallidos: promover `attn.to_out.0` a FP8 rompe el modelo porque las salidas de atención presentan valores atípicos que el escalado FP8 por tensor no puede contener, y el redondeo MSE 4/6 por sí solo no produjo cambios visibles. No se detallan datos de entrenamiento del modelo base (número de tokens, composición del dataset ni uso de RLHF/DPO), ya que la model card se centra exclusivamente en el proceso de cuantización.

## Capacidades

- Generación de imágenes a partir de prompts de texto (pipeline `text-to-image`).
- Renderización de texto dentro de la imagen: inglés y chino con precisión prácticamente idéntica a FP8 (34/35 aciertos en NVFP4 frente a 35/35 en FP8); coreano con deterioro severo (0/10 frente a 2/10 en FP8 y 4/10 en BF16).
- Compatibilidad con LoRAs de aceleración Lightning de lightx2v (4 y 8 pasos).
- Integración directa en ComfyUI mediante la plantilla oficial Qwen-Image 2512, sin nodos personalizados.
- Ejecución en tensor cores FP4 de GPU Blackwell (compute capability 10+).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento, por tratarse de un modelo de difusión de imagen.

## Casos de uso

- Generación de imágenes en producción sobre RTX 5090: el modelo reduce el tiempo de una imagen a 50 pasos de 76,6 s (FP8) a 42,5 s, lo que permite iterar prompts en ciclos de menos de un minuto en una GPU de consumo de gama alta.
- Flujos de trabajo con LoRA Lightning en 4 pasos: 2,3 s por imagen en RTX 5090 (1,57× más rápido que FP8), adecuado para previsualizaciones rápidas y generación por lotes en pipelines de diseño.
- Creación de carteles, portadas y material gráfico con texto en inglés o chino: la precisión tipográfica en estos idiomas iguala a FP8 (34/35), por lo que es válido para rótulos y títulos generados automáticamente.
- Prototipado en ComfyUI: al ser un reemplazo directo de `qwen_image_2512_fp8_e4m3fn.safetensors` en la plantilla oficial, se puede integrar sin cambiar el grafo ni instalar extensiones.
- Servicios de generación de imagen en la nube con GPUs Blackwell: el menor tiempo por imagen aumenta el throughput por pod y reduce el coste por solicitud en despliegues con RTX PRO o RTX 50.
- Evaluación y benchmarking de cuantizaciones: el repositorio incluye scripts, CSVs y prompts para reproducir todas las cifras, útil para equipos que comparan precisión y velocidad entre BF16, FP8 y NVFP4.
- Generación de imágenes sin texto o con texto no coreano en entornos donde la velocidad prima sobre la fidelidad máxima: aceptable cuando la diferencia de LPIPS (0,437 frente a 0,248) no es crítica.

## Benchmarks y rendimiento

Velocidad medida en RTX 5090 (límite de 600 W, driver 580.105.08), ComfyUI 0.37.0, PyTorch 2.11.0+cu130, resolución 1328×1328, ajustes de la plantilla oficial; se excluye la carga del modelo y se promedian las ejecuciones 1–4:

| GPU | Precisión | 50 pasos, cfg 4 | Lightning 4 pasos | Lightning 8 pasos | VRAM pico (nvidia-smi) |
|---|---|---|---|---|---|
| RTX 5090 (32 GB) | BF16 (40,9 GB, offload a RAM) | 75,5 s | 8,6 s | 11,8 s | 31,3 GB |
| RTX 5090 (32 GB) | FP8 e4m3fn oficial (20,4 GB) | 76,6 s | 3,6 s | 6,7 s | 29,4 GB |
| RTX 5090 (32 GB) | NVFP4 (este repo, 21,9 GB) | 42,5 s (1,80× FP8) | 2,3 s (1,57× FP8) | 4,0 s (1,69× FP8) | 30,8 GB |

Calidad frente a la salida BF16 con 20 prompts reservados, misma semilla, resolución, pasos, text encoder y VAE:

| Precisión | LPIPS ↓ (media, 20 imágenes) | SSIM ↑ (media, 20 imágenes) |
|---|---|---|
| FP8 e4m3fn oficial | 0,248 | 0,749 |
| NVFP4 (este repo) | 0,437 | 0,610 |

Renderización de texto (9 prompts × 5 semillas = 45 imágenes por precisión, evaluadas por una persona; acierto si todas las palabras solicitadas están bien escritas):

| Precisión | Inglés + chino (35 imágenes) | Coreano (10 imágenes) |
|---|---|---|
| BF16 | 35 / 35 | 4 / 10 |
| FP8 e4m3fn oficial | 35 / 35 | 2 / 10 |
| NVFP4 (este repo) | 34 / 35 | 0 / 10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- GPU NVIDIA Blackwell (compute capability 10 o superior). En GPUs anteriores el archivo carga pero cae a dequantización y no aporta ganancia de velocidad.
- PyTorch compilado para CUDA 13 (`+cu130`) para usar la ruta de tensor cores FP4; probado con 2.11.0+cu130.
- ComfyUI 0.31 o superior; probado con 0.37.0.
- VRAM pico observada en RTX 5090: 30,8 GB con gestión dinámica de VRAM de ComfyUI activa (la tarjeta se llena; no es el mínimo necesario). El archivo pesa 21,9 GB.
- BF16 (40,9 GB) no cabe en 32 GB y requiere offload dinámico a RAM del sistema; FP8 ocupa 20,4 GB y NVFP4 21,9 GB.
- Despliegue: ComfyUI con la plantilla oficial Qwen-Image 2512; text encoder `qwen_2.5_vl_7b_fp8_scaled.safetensors` y VAE `qwen_image_vae.safetensors` de Comfy-Org/Qwen-Image_ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de imagen en este formato).
- Latencia: 42,5 s por imagen a 50 pasos y cfg 4; 2,3 s con Lightning 4 pasos; 4,0 s con Lightning 8 pasos (RTX 5090, 1328×1328).
- Throughput: no disponible de forma explícita; derivable de los tiempos por imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2512 NVFP4 (este repo) | No disponible | No disponible | 42,5 s / imagen (50 pasos, RTX 5090); LPIPS 0,437; SSIM 0,610 | Apache-2.0 | Hugging Face, 21,9 GB, formato `safetensors` para ComfyUI |
| Qwen-Image-2512 FP8 e4m3fn (oficial Comfy-Org) | No disponible | No disponible | 76,6 s / imagen (50 pasos, RTX 5090); LPIPS 0,248; SSIM 0,749 | Apache-2.0 | Hugging Face, 20,4 GB, formato `safetensors` para ComfyUI |
| Qwen-Image-2512 BF16 (base) | No disponible | No disponible | 75,5 s / imagen con offload a RAM (50 pasos, RTX 5090); referencia de calidad | Apache-2.0 | Hugging Face, 40,9 GB, formato `safetensors` |

La comparativa se limita a las tres precisiones del mismo modelo base documentadas en la model card; no se proporcionan datos de otros modelos de difusión texto-a-imagen comparables.

## Limitaciones y advertencias

- Pérdida de calidad medible frente a FP8: LPIPS 0,437 frente a 0,248 y SSIM 0,610 frente a 0,749 en 20 prompts reservados.
- Renderización de texto en coreano prácticamente nula: 0/10 aciertos en NVFP4, frente a 2/10 en FP8 y 4/10 en BF16; el autor recomienda usar BF16 o FP8 si se necesita texto en coreano.
- Un error tipográfico en inglés en 35 imágenes (variante británica "Harbour"), aunque en el resto el rendimiento es equivalente a FP8.
- Requiere GPU Blackwell (compute capability 10+); en GPUs anteriores no hay ganancia de velocidad.
- Requiere PyTorch con CUDA 13 y ComfyUI 0.31 o superior.
- El pico de VRAM observado (30,8 GB en RTX 5090) está cerca del límite de 32 GB de la tarjeta; no se documenta el mínimo real necesario.
- El modelo base ya presenta dificultades con texto en coreano incluso en BF16 (4/10), por lo que la limitación no es exclusiva de esta cuantización.
- No se documentan sesgos del modelo base, riesgos de alucinación visual ni restricciones adicionales de uso comercial más allá de la licencia Apache-2.0.
- Los datos de benchmarks de velocidad y calidad proceden del propio autor y no han sido replicados de forma independiente en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MESHIVEAI/Qwen-Image-2512-NVFP4
- Modelo base Qwen-Image-2512: https://huggingface.co/Qwen/Qwen-Image-2512
- Repositorio Comfy-Org Qwen-Image ComfyUI: https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI
- LoRAs Lightning de lightx2v: https://huggingface.co/lightx2v/Qwen-Image-2512-Lightning
- Herramienta comfy-dit-quantizer: https://github.com/bedovyy/comfy-dit-quantizer
- Pods de GPU en Meshive: https://meshive.ai/pods
- Documentación de Meshive para instalar modelos en ComfyUI: https://docs.meshive.ai/recipes/image-video-3d/comfyui-install-workflow-models/
