# fastforks/loma

## Resumen

LoMa (Nordström, Edstedt et al. 2026) es un emparejador de características locales para visión por computador que combina un detector de puntos clave DaD, un descriptor DeDoDe y nueve capas de transformer al estilo de LightGlue. El modelo detecta 2048 puntos clave por imagen, los describe y refina mediante auto-atención rotatoria y atención cruzada antes de resolver la asignación con un dual-softmax. Devuelve los dos conjuntos de puntos clave, los pares de índices emparejados y sus puntuaciones.

El repositorio `fastforks/loma` de Hugging Face no aloja pesos: es únicamente una model card con enlaces a los ficheros originales de los autores y comprobaciones SHA-256. El paquete `fastforks` descarga los pesos y ofrece dos backends (`portable` y `kernels`), además de integración con el backend `kernels` de Hugging Face. La tarea declarada es `matching` (emparejamiento de imágenes) dentro del pipeline `image-to-image`, y el nivel del paquete es experimental.

Hay seis variantes (`loma-b`, `loma-b128`, `loma-b64`, `loma-g`, `loma-l`, `loma-r`), con pesos que van de unos cientos de MiB a pocos GiB de consumo pico en resoluciones de hasta 3000x4000 píxeles. Es relevante para desarrolladores que necesitan un matcher disperso preciso, rápido en GPU y con licencia permisiva (MIT y Apache-2.0) para reconstrucción 3D, SfM, SLAM visual o registro de imágenes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detector DaD (VGG11 por destilación) + descriptor DeDoDe (VGG en B64/B128; VGG + DINOv2 en B/L/G/R) + 9 capas transformer estilo LightGlue con auto-atención rotatoria y atención cruzada + dual-softmax |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen H x W >= 32, rellenada a múltiplo de 32 |
| Tipos de cuantización | BF16, FP32 (según pruebas del autor); no se documentan formatos GGUF/INT8 |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Código: MIT AND Apache-2.0; pesos: «see-model-card» (los autores no declaran licencia separada de pesos; el paquete asume MIT AND Apache-2.0) |
| Formato de pesos | `.pt` (loma_B.pt) y `.pth` (resto de variantes) |
| Variantes | `loma-b@1`, `loma-b128@1`, `loma-b64@1`, `loma-g@1`, `loma-l@1`, `loma-r@1` |
| Tarea / pipeline | `matching`, pipeline `image-to-image` |
| Backends | `portable`, `kernels` |
| Repositorio de código | `kleinicke/fastforks` (paquete `fastforks`); kernels en `fastforks/kernel-libs` |

## Arquitectura y entrenamiento

LoMa es un matcher disperso: DaD (un detector VGG11 entrenado mediante destilación, Edstedt et al. 2025) extrae 2048 puntos clave por imagen; un descriptor DeDoDe describe cada punto clave (VGG para B64 y B128; VGG más DINOv2 congelado para B, L, G y R); a continuación, nueve capas transformer al estilo LightGlue con auto-atención rotatoria (RoPE) y atención cruzada refinan las descripciones; finalmente, una capa de asignación dual-softmax empareja los puntos clave y produce puntuaciones de confianza. La salida son los dos conjuntos de puntos clave, los pares de índices y sus puntuaciones.

Los datos de entrenamiento provienen de MegaDepth (colecciones de fotos de internet con profundidad obtenida mediante SfM/MVS), con destilación para DaD sobre MegaDepth y DeDoDe-G sobre MegaDepth. Las variantes B, L, G y R incluyen DINOv2 congelado (entrenado con LVD-142M); B64 y B128 usan descriptores VGG. No se documenta el número exacto de tokens ni una fase de RLHF/DPO. En la información disponible no se especifican innovaciones técnicas adicionales más allá del uso de RoPE en la auto-atención y la asignación dual-softmax.

## Capacidades

- Emparejamiento disperso de imágenes: detecta 2048 puntos clave por imagen, los describe y devuelve los pares de índices emparejados con sus puntuaciones.
- Refinamiento contextual de descripciones mediante nueve capas transformer (auto-atención rotatoria y atención cruzada).
- Salida estructurada con `keypoints1`, `keypoints2`, `pairs` y `scores`.
- Resolución de entrada flexible: cualquier imagen RGB de una escena con H x W >= 32, rellenada a múltiplo de 32.
- Seis variantes con distintos descriptores (VGG y VGG+DINOv2) para equilibrar precisión y coste computacional.
- Soporte de dos backends de inferencia (`portable`, `kernels`) con aceleración CUDA.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, audio ni tool calling.

## Casos de uso

- Reconstrucción 3D mediante structure from motion: el modelo proporciona emparejamientos fiables entre pares de imágenes de una misma escena, que se integran en un pipeline de SfM (como el documentado en el propio repositorio) para estimar poses de cámara.
- Registro de imágenes en producción: permite alinear dos fotografías de una misma escena (por ejemplo, inspección de infraestructuras antes y después de una reparación) emparejando características locales robustas a cambios de iluminación.
- SLAM visual: en robots o vehículos, usar `loma-b64` o `loma-b128` como matcher rápido entre fotogramas consecutivos o entre la imagen actual y el mapa de puntos clave.
- Fotogrametría aérea: procesar pares de ortofotos de alta resolución (hasta 3000x4000 píxeles probados) para generar correspondencias que alimenten mosaicos y modelos digitales de terreno.
- Detección y localización de objetos: con `loma-g` o `loma-l`, emparejar un recorte de un objeto con imágenes de una base de datos visual para localizarlo.
- Pipeline de búsqueda de imágenes por similitud geométrica: usar los pares de puntos clave para verificar relaciones candidatas y descartar falsos positivos de un sistema de recuperación por embedding.
- Benchmark y validación de matchers: comparar los backends `portable`, `kernels`, `torch.compile` y TensorRT con las métricas de latencia y memoria publicadas (768x1024, ~48 ms con kernels para `loma-b64`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (como MAGSAC inliers o porcentajes de emparejamiento correcto) en la información disponible. Sí se aportan medidas de tiempo y memoria en emparejamiento sintético de 768x1024 y en resolución hasta 3000x4000.

### Emparejamiento sintético 768x1024

| Modelo | Tiempo original fp32 (ms) | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|
| `loma-b` | 1039 | 383 | 309 | 141 | 2,7x | 1542 / 1818 | 1041 / 1130 |
| `loma-b128` | 369 | 222 | 150 | 55,3 | 4,0x | 878 / 964 | 382 / 468 |
| `loma-b64` | 316 | 196 | 129 | 47,8 | 4,1x | 854 / 942 | 361 / 444 |
| `loma-g` | 1238 | 433 | 358 | 174 | 2,5x | 2219 / 2506 | 1379 / 1466 |
| `loma-l` | 1088 | 393 | 319 | 149 | 2,6x | 1678 / 1972 | 1109 / 1200 |
| `loma-r` | 1036 | 383 | 308 | 141 | 2,7x | 1542 / 1818 | 1041 / 1128 |

### Carga y primera llamada

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `loma-b` | 8,07 | 0,85 | 0,91 | 0,78 | 0,72 | 0,41 |
| `loma-b128` | 3,71 | 0,35 | 0,59 | 0,90 | 0,80 | 0,36 |
| `loma-b64` | 3,58 | 0,36 | 0,59 | 0,90 | 0,78 | 0,35 |
| `loma-g` | 9,92 | 0,96 | 1,00 | 0,86 | 0,72 | 0,41 |
| `loma-l` | 8,24 | 0,91 | 0,92 | 0,79 | 0,69 | 0,43 |
| `loma-r` | 8,02 | 0,93 | 0,90 | 0,78 | 0,71 | 0,41 |

### Memoria en resoluciones grandes (portable, bf16, RTX 5060 Ti 16 GB, 3000x4000)

| Modelo | Memoria pico asignada (GiB) | Memoria reservada (GiB) |
|---|---|---|
| `loma-b` | 2,4 | 3,6 |
| `loma-b128` | 1,1 | 1,4 |
| `loma-b64` | 1,1 | 1,4 |
| `loma-g` | 2,6 | 3,3 |
| `loma-l` | 2,1 | 2,8 |
| `loma-r` | 2,0 | 2,7 |

## Requisitos de hardware

- VRAM estimada: entre 0,4 y 1,4 GiB en 768x1024 con el backend `kernels`; entre 1,1 y 3,6 GiB en 3000x4000 con el backend `portable` (bf16).
- GPU recomendadas: el autor ha probado en una RTX 5060 Ti de 16 GB; por consumo cabe en cualquier GPU consumo con >= 4 GB de VRAM en resoluciones moderadas. Para 3000x4000 se recomienda una GPU con >= 8 GB.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/5060 y superiores; las variantes `b64` y `b128` son las más ligeras (3,6x a 4,1x de aceleración con kernels frente al fp32 original).
- Opciones de despliegue: paquete `fastforks` (backends `portable` y `kernels`), `torch.compile`, exportación a ONNX y TensorRT (fp16). No se documenta soporte para vLLM, llama.cpp u Ollama, por tratarse de un modelo de visión.
- Latencia estimada: 47,8–174 ms por par de imágenes 768x1024 con `kernels`; la carga del modelo oscila entre 0,35 y 1,00 s en `portable`/`kernels` frente a 3,58–9,92 s en la implementación original. No se documenta throughput (pares por segundo) en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / resolución | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoMa (este) | Matcher disperso (DaD + DeDoDe + transformer LightGlue) | H x W >= 32, probado hasta 3000x4000 | 47,8–174 ms en 768x1024 con kernels | MIT AND Apache-2.0 (pesos asumidos iguales) | Pesos en GitHub del autor; card en Hugging Face |
| LightGlue | Matcher disperso (SuperPoint, DISK, etc.) | Resolución variable | No disponible en esta búsqueda | MIT (según repositorio original, no consultado aquí) | Disponible público |
| DeDoDe | Detector y descriptor disperso | Resolución variable | No disponible en esta búsqueda | MIT (según licencia citada en la card) | Disponible público |
| DaD | Detector de puntos clave por destilación | Resolución variable | No disponible en esta búsqueda | MIT (según licencia citada en la card) | Disponible público |

## Limitaciones y advertencias

- El paquete está marcado como «experimental» por el autor; no se garantiza estabilidad de API.
- El repositorio de Hugging Face no contiene pesos: la descarga depende de enlaces externos y debe verificarse el SHA-256.
- La licencia de pesos no está declarada explícitamente por los autores; el paquete asume «MIT AND Apache-2.0» a partir del código. Antes de uso comercial conviene revisar `LICENSE`, `LICENSE-DAD`, `LICENSE-DEDODE` y `LICENSE-DINOv2`.
- Las variantes B, L, G y R incorporan DINOv2 congelado, por lo que heredan las condiciones de licencia de DINOv2.
- No se han publicado métricas de precisión de emparejamiento; no es posible comparar calidad con otros matchers con los datos disponibles.
- El modelo está entrenado con MegaDepth, por lo que puede degradarse en escenas no representadas (interiores, texturas repetitivas, cambios estacionales extremos).
- La entrada debe rellenarse a múltiplo de 32; imágenes muy grandes requieren más VRAM.
- No tiene capacidades de texto, idioma, tool calling ni razonamiento: no sirve para tareas lingüísticas.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/loma
- Código del paquete `fastforks`: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original de LoMa: https://github.com/davnords/loma （commit `ecc947d44ddc`）
- Licencia de LoMa: https://github.com/davnords/loma/blob/ecc947d44ddc9d50387e887bbedc743d65ffac00/README.md#license
- Licencia de DaD: https://github.com/Parskatt/dad/blob/41b9e86a1a3ae52128485cc1094aa4952ef489ba/LICENSE
- Licencia de DeDoDe: https://github.com/Parskatt/DeDoDe/blob/6d156183f4dc84cd704ae779eebc8350995c5b06/README.md#license
- Pesos `loma_B.pt`: https://github.com/davnords/storage/releases/download/loma/loma_B.pt
- Pesos `loma_B128.pth`: https://github.com/davnords/storage/releases/download/loma/loma_B128.pth
- Pesos `loma_B64.pth`: https://github.com/davnords/storage/releases/download/loma/loma_B64.pth
- Pesos `loma_G.pth`: https://github.com/davnords/storage/releases/download/loma/loma_G.pth
- Pesos `loma_L.pth`: https://github.com/davnords/storage/releases/download/loma/loma_L.pth
- Pesos `loma_R.pth`: https://github.com/davnords/storage/releases/download/loma/loma_R.pth
