# MATLOWAI/minimax-h3-nvfp4

## Resumen
MiniMax H3 NVFP4 es una cuantización post-entrenamiento en formato NVFP4 del modelo de difusión MiniMax H3 (variante FL2VA pruned) publicada por el usuario MATLOWAI para su uso en ComfyUI sobre GPU Blackwell. El archivo pesa 12,5 GB y almacena las 200 capas lineales de los 50 bloques (qkv, out, fc1 y fc2) en fp4 e2m1 con escalas de bloque fp8 e4m3 de 16 elementos y una escala fp32 por tensor; las capas de embedding, el refinador de tokens, las normas y las cabezas permanecen en bf16.

El objetivo no es reducir memoria, sino acelerar la inferencia: ocupa exactamente lo mismo que la variante W4A8 (4,54 bits por parámetro) pero ejecuta las GEMM de forma nativa en los tensor cores fp4 de Blackwell (sm120), logrando 0,84x de tiempo total a 29k tokens y 0,90x a 45k frente a W4A8 sobre una RTX PRO 6000. Es relevante ahora porque permite usar el stack de vídeo y audio de MiniMax H3 en ComfyUI sin nodos personalizados, aprovechando los metadatos `comfy_quant` por capa.

Al ser una cuantización, no cambia la arquitectura ni el entrenamiento del modelo base; el autor documenta además las mediciones de error por capa y una comparativa completa de regímenes de cuantización en un sitio de revisión externo.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (variante FL2VA pruned de MiniMax H3), 50 bloques con capas lineales qkv, out, fc1 y fc2; detalles internos del transformer no disponibles |
| Parámetros totales | No disponible (el repo pesa 12,5 GB en 4,54 bits por parámetro, lo que equivale aproximadamente a 22 mil millones de parámetros) |
| Parámetros activos | No disponible (no es MoE según la documentación) |
| Longitud de contexto | No disponible (se mencionan renders de 29k y 45k tokens) |
| Tipos de cuantización | NVFP4: fp4 e2m1 en pesos con escalas de bloque fp8 e4m3 de 16 elementos y escala fp32 por tensor; embeddings, refinador de tokens, normas y cabezas en bf16 |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license-agreement (licencia "other", enlazada a MiniMaxAI/MiniMax-H3) |
| Formato de pesos | Safetensors de archivo único con metadatos `comfy_quant` por capa (librería `diffusion-single-file`) |

## Arquitectura y entrenamiento
El modelo base es MiniMax H3 en su variante FL2VA pruned, un modelo de difusión con 50 bloques y 200 capas lineales cuantizables (cuatro por bloque). Esta publicación no reentrena el modelo: aplica cuantización post-entrenamiento de esas 200 lineales a NVFP4, manteniendo en bf16 el resto de componentes (embeddings, refinador de tokens, normas y cabezas). La cuantización se realizó el 19 de agosto de 2026 a partir de `diffusion_models/minimax_h3_fl2va_pruned_bf16.safetensors` del repositorio Comfy-Org/MiniMax-H3, revisión `3f57e8291d2ef846f9a074b1b76d2767db434abe`.

La innovación práctica es el uso nativo de los tensor cores fp4 de Blackwell (sm120) mediante los metadatos `comfy_quant` que ya incorpora ComfyUI, sin nodos personalizados. El autor documenta un error mediano de pesos del 9,4 % rms relativo frente a bf16 (7,3 % en el archivo W4A8 y 1,0 % en int8_convrot) y explora otros regímenes de cuantización (mid, nofc2, fc1, int8_convrot), concluyendo que dejar más capas en mayor precisión aumenta tamaño, tiempo y VRAM sin una ventaja de calidad medible de forma fiable. También probó escalas estáticas calibradas (`all_staticscale`), un resultado negativo que no se publica como pesos.

## Capacidades
- Generación de vídeo condicionada por texto y por imagen de primer/último fotograma (FL2VA) en el ecosistema ComfyUI.
- Generación de audio sincronizado con el vídeo, con pilas LoRA turbo (lightx2v) compatibles.
- Ejecución con kernels fp4 nativos en GPU Blackwell (sm120), con detección mediante el log `Native ops: nvfp4`.
- Carga directa con `UNETLoader` en ComfyUI estándar, sin nodos personalizados, usando los metadatos por capa del archivo.
- Inferencia en flujos de trabajo de H3 existentes junto al text encoder y los VAE de vídeo y audio de Comfy-Org.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe ni visión clásica; es un modelo de generación multimedia.

## Casos de uso
- Renderizado de vídeo corto en local sobre RTX 50-series: el modelo acelera las GEMM al ejecutarse en tensor cores fp4 nativos, con 0,84x de tiempo frente a W4A8 a 29k tokens en una RTX PRO 6000.
- Producción de vídeo con audio sincronizado: la variante FL2VA incluye generación de audio en el mismo grafo, útil para clips con narración o efectos.
- Prototipado de flujos ComfyUI: el archivo se integra con cualquier workflow de H3 apuntando `UNETLoader` a él, sin instalar nodos adicionales.
- Generación acelerada con LoRA turbo: la combinación con lightx2v turbo (12 pasos) mantiene la ventaja de velocidad (210 s frente a 239 s en W4A8, 0,88x).
- Evaluación comparativa de cuantizaciones: el repo incluye censos de error por capa y 59 brazos de medición que permiten analizar el impacto de NVFP4 frente a W4A8 o int8 en vídeo y audio.
- Investigación reproductible: los metadatos de construcción (archivo origen, fecha, modo de escala) facilitan auditar las diferencias entre cuantizaciones de la misma familia.

## Benchmarks y rendimiento

| Medición | NVFP4 (este archivo) | W4A8 | int8_convrot |
|---|---|---|---|
| Tamaño | 12,5 GB | 12,5 GB | 21,0 GB |
| Bits por parámetro | 4,54 | 4,54 | No disponible |
| Tiempo total (render, RTX PRO 6000) | 421,2 s | 458,5 s | 458,5 s |
| VRAM pico | 59,3 GB | No disponible | 82,5 GB |
| Error mediano de pesos (rms rel. vs bf16) | 9,4 % | 7,3 % | 1,0 % |
| PSNR de píxel | No disponible | No disponible | 14,76 |
| Acuerdo de flujo | No disponible | No disponible | 0,549 |
| Correlación de audio | 0,329-0,528 (rango de brazos fp4) | No disponible | 0,147 |

Otros regímenes probados en el mismo escenario y semilla: `mid` (14,7 GB, 432,2 s, 65,2 GB de VRAM), `nofc2` (18,0 GB, 450,8 s, 63,9 GB), `fc1` (29,1 GB, 525,6 s, 75,8 GB). El autor advierte explícitamente de que las métricas de distancia a la referencia no sirven para ordenar calidad dentro de esta familia: el checkpoint int8 tiene el mejor PSNR y flujo pero la peor correlación de audio.

## Requisitos de hardware
- GPU Blackwell obligatoria para kernels nativos: RTX 50-series o RTX PRO Blackwell (sm120).
- PyTorch compilado para CUDA 13.0 o superior, junto con ComfyUI y su dependencia comfy-kitchen actualizados.
- VRAM medida: 59,3 GB pico en la configuración completa; no cabe en GPU de consumo de 24 GB (como la RTX 4090 o RTX 5090), siendo necesaria una RTX PRO 6000 o similar con 60+ GB.
- En GPU no Blackwell, ComfyUI recurre a descomposición a matmul dequantizado, más lento que int8_convrot; el autor recomienda usar el archivo `int8_convrot` de Comfy-Org en ese caso.
- Throughput medido: render de 421,2 s (0,84x frente a W4A8 a 29k tokens, 0,90x a 45k) en RTX PRO 6000; con turbo LoRA de 12 pasos, 210 s (0,88x frente a 239 s en W4A8).
- Vía de descarga: colocar el `.safetensors` en `models/diffusion_models/minimax_h3/` junto al text encoder y los VAE de vídeo y audio de Comfy-Org.

## Comparativa con modelos similares

| Modelo | Tamaño | VRAM pico | Tiempo de render | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MATLOWAI/minimax-h3-nvfp4 | 12,5 GB | 59,3 GB | 421,2 s | minimax-h3-community-license-agreement | Repo HF (4.535 descargas, 4 me gusta) |
| Comfy-Org int8_convrot (H3) | 21,0 GB | 82,5 GB | 458,5 s | MiniMax H3 (community) | Repositorio Comfy-Org/MiniMax-H3 |
| MiniMax H3 pruned W4A8 | 12,5 GB | No disponible | 458,5 s | MiniMax H3 (community) | No disponible |
| MiniMax H3 FL2VA pruned bf16 (base) | No disponible | No disponible | No disponible | MiniMax H3 (community) | Comfy-Org/MiniMax-H3 |

La ventaja de este archivo frente a las alternativas de la misma familia es la velocidad en Blackwell con el mismo tamaño que W4A8; frente a int8_convrot reduce VRAM pico en unos 23 GB y es ligeramente más rápido, pero con mayor error de pesos.

## Limitaciones y advertencias
- Rendimiento óptimo restringido a GPU Blackwell; en otros equipos es más lento que int8_convrot por la caída a matmul dequantizado.
- Error mediano de pesos del 9,4 % rms relativo frente a bf16, superior al 7,3 % de W4A8 y al 1,0 % de int8; la calidad visual debe evaluarse manualmente.
- Los datos de medición muestran que las métricas de distancia no ordenan calidad de forma fiable dentro de la familia (el int8 obtiene el mejor PSNR pero la peor correlación de audio).
- Licencia comunitaria de MiniMax H3: incluye cláusula de notificación de modificación (ya cumplida por el autor) y cabe revisar restricciones de uso comercial en el enlace de licencia antes de producción.
- No es un modelo de propósito general: no maneja razonamiento, código ni tool calling; es un modelo de difusión para vídeo y audio.
- Los escalas estáticas calibr dió un resultado negativo en streaming (0,392 frente a 0,364 en rms relativo), por lo que la reproducibilidad exacta en inferencia en streaming no está resuelta.
- No se dispone de información sobre idiomas soportados ni sobre benchmarks estándar (MMLU, HumanEval, etc.), al no ser aplicables a un modelo de difusión.
- Los datos de rendimiento provienen de un único entorno (RTX PRO 6000) y pueden variar según el hardware y la versión de ComfyUI.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/MATLOWAI/minimax-h3-nvfp4
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Repositorio Comfy-Org/MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Sitio de revisión y comparativa (vídeo, píxel, flujo y audio): https://matlowai.github.io/ComfyUI-MAINodes/a6-review/
