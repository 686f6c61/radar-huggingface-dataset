# fastforks/mapanything

## Resumen

MapAnything es un modelo de reconstrucción 3D multivista desarrollado originalmente por Meta (Facebook Research) y empaquetado en este repositorio por fastforks. Dado un conjunto de imágenes de una misma escena, el modelo estima en una sola pasada hacia delante mapas de profundidad, direcciones de rayo, confianza, intrínsecos de cámara, poses cámara-mundo y un factor de escala métrica. Resuelve el problema de la reconstrucción 3D métrica a partir de imágenes no poseídas ni calibradas, una tarea clásica de visión por computador que tradicionalmente requería pipelines multi-etapa (SfM + MVS).

La arquitectura combina un extractor de características DINOv2 ViT-g/14 por vista con 16 bloques de atención alternantes (globales y por vista), un token de escala métrica, una cabeza DPT que predice rayos, profundidad, confianza y no-ambigüedad, y cabezas específicas de pose y escala. El modelo base es `facebook/map-anything-apache`, la variante entrenada únicamente con los subconjuntos de datos del paper cuyas licencias permiten uso comercial.

Este repositorio de fastforks no aloja pesos: es una model card que documenta la variante, verifica los pesos del autor mediante SHA-256 y ofrece dos backends de inferencia (`portable` y `kernels`) con mediciones detalladas de velocidad y memoria en una RTX 5060 Ti de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-g/14 por vista + 16 bloques de atencion alternantes (global / por vista) + cabeza DPT + cabezas de pose y escala |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada multivista de imagenes; H x W >= 1, redimensionado o padding interno) |
| Tipos de cuantizacion | fp16 (soportado); fp32 (por defecto en codigo original); TensorRT fp16 |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 (codigo y pesos de la variante apache) |
| Formato de pesos | safetensors (`model.safetensors`, SHA-256 `fa06c0fdccef...`) |

## Arquitectura y entrenamiento

El modelo procesa N vistas de una escena. Cada imagen pasa por un backbone DINOv2 ViT-g/14 que extrae características densas. Estas se combinan mediante 16 bloques de atención que alternan atención global entre vistas y atención intra-vista, junto con un token de escala métrica que permite recuperar escala absoluta. Una cabeza DPT produce cuatro salidas densas por vista: direcciones de rayo, profundidad a lo largo del rayo, confianza y mapa de no-ambigüedad. Cabezas adicionales predicen intrínsecos, poses cámara-mundo y el factor de escala métrica. El modelo acepta imágenes con o sin pose/calibración; en el segundo caso estima las cámaras.

La variante `map-anything-apache` se entrena sobre el subconjunto de los 13 datasets del paper cuyas licencias admiten uso comercial (la lista exacta figura en el paper de Keetha et al. 2025). El checkpoint CC-BY-NC `facebook/map-anything` no se empaqueta en este repositorio. La model card no detalla el número de tokens de entrenamiento ni si hubo etapas de RLHF/DPO (no aplicables a un modelo de visión). El repositorio de fastforks documenta dos backends de ejecución: `portable` (PyTorch estándar) y `kernels` (kernels CUDA optimizados), con soporte adicional de `torch.compile` y TensorRT.

## Capacidades

- Reconstrucción 3D multivista métrica en una sola pasada hacia delante a partir de imágenes no poseídas.
- Estimación de mapas de profundidad por vista (depth along the ray).
- Predicción de direcciones de rayo e intrínsecos de cámara.
- Estimación de poses cámara-mundo (`cam_to_world`).
- Predicción de nubes de puntos 3D en coordenadas de mundo (`world_points`).
- Mapas de confianza y de no-ambigüedad para filtrar predicciones poco fiables.
- Factor de escala métrica para obtener reconstrucciones con unidades absolutas.
- Entrada de solo imágenes: no admite las entradas geométricas opcionales del codigo original.
- Soporte de múltiples vistas simultáneas (protocolo de evaluación con 7 vistas co-visibles como fuentes).
- No es un modelo lingüístico: no soporta tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Digitalización 3D de interiores y objetos: a partir de un conjunto de fotografías de una habitación o un objeto, el modelo devuelve profundidad, poses y nube de puntos en escala métrica, suficiente para alimentar un visor 3D o un pipeline de modelado.
- Robótica móvil y navegación: integración en un robot con cámara monocular o estéreo para estimar poses y estructura de la escena en tiempo real (622-735 ms por frame en 12 MP con el backend `kernels` en una RTX 5060 Ti), útil para localización y mapeo.
- Reconstrucción de patrimonio y arquitectura: procesamiento por lotes de fotografías de edificios o yacimientos para generar mallas y nubes de puntos con escala real, sustituyendo pipelines SfM+MVS más lentos.
- Realidad aumentada y virtual: estimación de intrínsecos, poses y profundidad de la escena para anclar objetos virtuales de forma coherente con la geometría observada.
- Inspección industrial y metrología: la salida en milímetros (evaluada en el rango 425-935 mm del dataset DTU) permite medir piezas o detectar defectos dimensionales a partir de varias imágenes calibradas.
- Generación de datasets sintéticos y aumento de datos: uso del modelo para etiquetar automáticamente secuencias de vídeo con profundidad y poses, alimentando el entrenamiento de otros modelos de visión.
- Preprocesado para NeRF/Gaussian Splatting: las poses y la profundidad inicial estimadas por MapAnything sirven como inicialización para pipelines de reconstrucción neuronal.

## Benchmarks y rendimiento

Precisión en el dataset DTU (recortes 640x512, 7 vistas fuente, profundidad GT renderizada desde puntos de luz estructurada; AbsRel / delta1 en % tras escalado mediano por imagen, o error en mm con cámaras calibradas):

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|---|
| `mapanything-apache` | DTU scans 1, 9, 24, 33, 75, vista 24 + 7 fuentes, AbsRel / delta1 % | 0.0875 / 93 (dato truncado en la informacion disponible) | no disponible | no disponible | no disponible | no disponible |

Velocidad y memoria (RTX 5060 Ti 16 GB, sm_120, entrada sintetica 336x518):

| Metrica | Original fp32 | Original | Portable | Kernels |
|---|---|---|---|---|
| Tiempo (ms) | 2875 | 1967 | 637 | 525 |
| Aceleracion vs original | 1.0x | 1.46x | 4.5x | 5.5x |
| Memoria pico asignada / reservada (MiB) | 10227 / 10952 | no disponible | 3252 / 3652 | 3252 / 3652 |

Otras mediciones:

| Escenario | Portable | Compile | TensorRT fp16 | Kernels |
|---|---|---|---|---|
| 336x518 (ms) | 637 | 596 | 367 | 525 |
| Preparacion | - | 46.2 s (primera llamada en frio) | 137 s (ONNX + engine) | - |
| Memoria pico (MiB) | 3252 / 3652 | 3347 / 3792 | 6220 / 6248 | 3252 / 3652 |

Rendimiento a tamano fijo (tiempo ms / pico asignado / pico reservado MiB):

| Modo | 480x640 | 720x1280 | 1080x1920 | 12 MP (3000x4000) |
|---|---|---|---|---|
| Portable | 680.9 / 3914 / 5848 | 493.1 / 3635 / 5196 | 498.1 / 3846 / 5442 | 734.6 / 7240 / 9442 |
| Kernels | 569.7 / 3914 / 5846 | 415.3 / 3635 / 5196 | 419.9 / 3846 / 5442 | 622.3 / 7240 / 9440 |

Arranque y primera llamada (336x518): carga 6.12 s (original) / 1.53 s (portable) / 0.92 s (kernels); primera llamada 2.62 s / 1.03 s / 0.88 s.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.3-3.7 GiB pico asignado/reservado en fp16 a 336x518; sube a unos 7.2-9.4 GiB en 12 MP (3000x4000).
- GPU probada: RTX 5060 Ti 16 GB (sm_120). Cabe en GPUs de consumo con 8 GB o más para resoluciones moderadas; 16 GB recomendables para imágenes de alta resolución.
- GPUs profesionales recomendadas para producción: A100, H100, L40S, RTX 4090 (no se han publicado mediciones específicas en estas tarjetas).
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (kernels CUDA optimizados), `torch.compile` y TensorRT fp16. No se documenta soporte de vLLM, llama.cpp u Ollama (no aplicables a un modelo de visión de este tipo).
- Latencia: 367 ms con TensorRT fp16, 525 ms con kernels y 637 ms con portable a 336x518; en 12 MP, 622-735 ms.
- Throughput: no disponible de forma explícita; puede inferirse de las latencias anteriores.
- Memoria en TensorRT: mayor (6220 / 6248 MiB) por el motor y el runtime de PyTorch conviviendo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Pose/calibracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MapAnything (apache) | Reconstruccion multivista feed-forward | no disponible | Multiples imagenes | Con o sin pose | Apache-2.0 | Pesos en HF (facebook/map-anything-apache) |
| PatchMatchNet | MVS clasico basado en parches | no disponible | Multiples imagenes | Requiere camaras calibradas | no disponible | Codigo de investigacion |
| MVSAnywhere | MVS feed-forward | no disponible | Multiples imagenes | Requiere camaras | no disponible | Codigo de investigacion |

La informacion proporcionada solo menciona PatchMatchNet y MVSAnywhere como referencias del protocolo de evaluacion DTU (rango de profundidad 425-935 mm para PatchMatchNet, rango propio derivado de las lineas base para MVSAnywhere). No se dispone de sus cifras comparativas completas en esta ficha.

## Limitaciones y advertencias

- Solo acepta imagenes: las entradas geometricas opcionales del codigo original (por ejemplo, profundidad o poses previas) no estan soportadas en este empaquetado.
- La model card no lista los datasets exactos de entrenamiento de la variante apache; aunque los pesos son Apache-2.0, los terminos de los datos de entrenamiento no estan claros en el repositorio y conviene revisarlos antes de un uso comercial estricto.
- El checkpoint CC-BY-NC `facebook/map-anything` no se empaqueta; no debe confundirse con la variante apache.
- Rendimiento de precision solo parcialmente documentado (dato AbsRel/delta1 truncado en la informacion disponible); no hay cifras publicadas para otros datasets.
- Riesgo de alucinacion geometrica en regiones oclusas, texturas repetitivas o superficies sin textura, habitual en reconstruccion multivista.
- La calidad depende de la co-visibilidad entre vistas; el protocolo de evaluacion usa las 7 vistas mas co-visibles como fuentes.
- Sesgos de dominio: el entrenamiento se limita a los 13 datasets del paper, por lo que el rendimiento puede degradarse en dominios no representados (interiores muy distintos, escenas nocturnas, imagenes medicas, etc.).
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte que es un paquete de investigacion y recomienda revisar las cadenas de licencia antes de otros usos.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni conversacion; no debe evaluarse con benchmarks tipo MMLU o HumanEval.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/mapanything
- Pesos del autor: https://huggingface.co/facebook/map-anything-apache
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Codigo original: https://github.com/facebookresearch/map-anything (commit `3d10cf7`)
- Benchmarks detallados: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Ficha de variantes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/multiview/models/mapanything/card.toml
- Licencia original: https://github.com/facebookresearch/map-anything/blob/3d10cf7/LICENSE
- README del checkpoint apache: https://huggingface.co/facebook/map-anything-apache/blob/00f9c245bbcb60522d1ed7f9e9d88462c6e3f38a/README.md
