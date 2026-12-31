# fastforks/romav1

## Resumen

RoMa (Romav1) es un modelo de correspondencia densa de características (dense feature matching) entre dos imágenes de cualquier punto de vista, publicado originalmente por Edstedt, Sun, Bökman, Wadenbäck y Felsberg en CVPR 2024. El paquete `fastforks/romav1` es una tarjeta de modelo de terceros: no aloja pesos propios, sino que describe y verifica los pesos originales de RoMa y DINOv2 ViT-L/14 mediante SHA-256, y aporta un backend de ejecución optimizado orientado a CUDA y PyTorch.

El modelo combina un DINOv2 ViT-L/14 congelado y un VGG19-BN para describir dos imágenes de una misma escena, aplica un proceso gaussiano sobre las características gruesas de DINOv2 y un clasificador transformer para obtener una deformación (warp) aproximada, y refina el resultado con refinadores convolucionales de correlación local a pasos (stride) 16, 8 y 4, hasta un paso 1. Para cada píxel de la primera imagen devuelve su posición en la segunda y una probabilidad de visibilidad (certainty).

Es relevante para desarrolladores de visión por computador porque ofrece un matcher denso con resultados competitivos en pose relativa (AUC@20 de 86,3 en MegaDepth-1500) y una implementación práctica con backend `kernels` que acelera la inferencia de 378 ms a 110 ms (3,4x) en una RTX 5060 Ti de 16 GB, además de una licencia permisiva (MIT y Apache-2.0) que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-L/14 congelado + VGG19-BN + proceso gaussiano + transformer + refinadores convolucionales (CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada H x W >= 32, relleno a múltiplo de 32, probado hasta 3000x4000 |
| Tipos de cuantizacion | fp16, fp32 en el benchmark; no se listan formatos GGUF o int8 |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Código MIT; pesos `roma_outdoor.pth` MIT AND Apache-2.0; DINOv2 ViT-L/14 Apache-2.0; uso comercial permitido (con note de modelo "see-model-card") |
| Formato de pesos | `.pth` (PyTorch); no alojados en el repo, se descargan desde enlaces del autor |
| Tarea | image-to-image, matching denso |
| Salidas | `warp` (x, y en píxeles por píxel de la primera imagen), `certainty` (probabilidad de visibilidad) |
| Backends | `portable`, `kernels` |
| Biblioteca | `fastforks` |
| Entrada | dos imágenes RGB de una misma escena |

## Arquitectura y entrenamiento

RoMa (Edstedt et al., CVPR 2024) usa dos codificadores congelados: un DINOv2 ViT-L/14 para características gruesas y un VGG19-BN como codificador de imagen. Sobre las características gruesas de DINOv2 se aplica un proceso gaussiano que, junto con un clasificador transformer, produce un warp grueso. Después, refinadores convolucionales con correlación local a strides 16, 8 y 4 afinan la correspondencia hasta resolución 1, primero a un tamaño cuadrado grueso y luego a un tamaño fino. La salida es un mapa denso de flujo (warp) y una certeza por píxel.

El entrenamiento se realizó sobre MegaDepth (roma_outdoor), colecciones de fotografías de Internet con profundidad estimada mediante SfM/MVS. El DINOv2 ViT-L/14 congelado fue preentrenado por Meta en LVD-142M, un dataset no publicado. El repo `fastforks/romav1` no entrena ni modifica los pesos: solo verifica los archivos originales contra hashes SHA-256 (`c7a45c80d41a` para `roma_outdoor.pth`, `d5383ea8f487` para `dinov2_vitl14_pretrain.pth`) y ofrece backends de ejecución; en el backend `kernels` las optimizaciones CUDA reducen el tiempo de 378 ms a 110 ms en 768x1024.

## Capacidades

- Correspondencia densa de imágenes: devuelve para cada píxel de la primera imagen su posición (x, y) en la segunda.
- Estimación de visibilidad: salida `certainty` por píxel indicando si es visible en ambas imágenes.
- Tolerancia a cambios de punto de vista: diseñado para obtener warp entre imágenes de cualquier ángulo de la misma escena.
- Entrada de tamaño arbitrario: H x W >= 32, relleno automático a múltiplo de 32; probado hasta 3000x4000 (12 MP).
- Ejecución en GPU: backend `kernels` con kernels CUDA para PyTorch y backend `portable`.
- No soporta tool calling, agentes, texto ni audio; es un modelo puramente de visión image-to-image.
- Integrable en pipelines de estructura desde movimiento (SfM) según la documentación de fastforks.

## Casos de uso

- Reconstrucción 3D y SfM: utilizar `warp` y `certainty` como correspondencias densas para estimar poses de cámara y triangular nubes de puntos en un pipeline como COLMAP o el SfM de fastforks.
- Emparejamiento de fotografías aéreas o satelitales: alinear pares de imágenes con puntos de vista distintos usando el warp denso y filtrar por `certainty`, útil en ortofotografía y seguimiento de cambios.
- Registro de imágenes médicas o de microscopía: obtener el campo de desplazamiento píxel a píxel entre dos capturas de la misma muestra para alinearlas antes de la comparación.
- Estabilización y coincidencia de vídeo: calcular correspondencias entre fotogramas para estimar movimiento global y mantener la coherencia visual de secuencias.
- Verificación visual en comercio electrónico: comparar la foto de producto recibida con la del catálogo mediante warp y certeza, detectando discrepancias o manipulaciones.
- Fusión y panorámicas (stitching): usar el warp denso entre pares adyacentes para calcular homografías o warps de mezcla en montajes de imagen.
- Benchmark de matchers: ejecutar la evaluación de pose relativa en MegaDepth-1500 usando el backend `kernels` (110 ms por par a 768x1024) para comparar con LightGlue, LoFTR, DeDoDe o XFeat.

## Benchmarks y rendimiento

Pose relativa en MegaDepth-1500 (AUC@5 / @10 / @20 grados, 5000 correspondencias muestreadas por certeza, RANSAC con umbral 0,5 px):

| Variante | Conjunto | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|---|
| romav1 | MegaDepth-1500 (todas las parejas) | – | 62,6 / 76,6 / 86,3 | 62,6 / 76,6 / 86,4 | – | 62,4 / 76,4 / 86,2 |
| romav1 | MegaDepth-1500 (cada 10ª pareja) | 67,6 / 80,1 / 88,2 | 66,4 / 79,5 / 88,1 | 68,2 / 80,8 / 88,8 | 66,5 / 79,7 / 88,0 | 67,5 / 80,0 / 88 |

Velocidad y memoria (sintético, 768x1024, RTX 5060 Ti 16 GB, sm_120):

| Backend | Tiempo (ms) | Memoria pico asignada / reservada (MiB) | Aceleración |
|---|---|---|---|
| Original fp32 | – | 3887 / 4094 | – |
| Original | 386 | 3887 / 4094 | 1,0x |
| Portable | 378 | 1395 / 1538 | 1,0x |
| Kernels | 110 | 1266 / 1358 | 3,4x vs portable, 3,5x vs original |
| torch.compile (portable) | 247 | 1348 / 1476 | compilación en frío: 698 s |
| TensorRT | API pública no disponible | – | – |

Tamaños fijos (tiempo ms / pico asignado / reservado MiB):

| Modo | 480x640 | 1080x1920 |
|---|---|---|
| Portable | 377,7 / 1598 / 1884 | 371,6 / 1638 / 1936 |
| Kernels | 201,9 / 1601 / 1888 | 202,7 / 1641 / 1940 |

Arranque y primera llamada: carga 6,28 s (original), 0,72 s (portable), 0,70 s (kernels); primera llamada 2,57 s (original), 0,82 s (portable), 0,46 s (kernels).

## Requisitos de hardware

- VRAM estimada: en fp16, ~1,4 GiB de memoria asignada y ~1,5 GiB reservada para 768x1024 en backend `portable`; ~1,3 GiB asignada en `kernels`. Para 3000x4000 (12 MP) se midieron 1,9 GiB pico asignado y 2,2 GiB reservado en portable fp16.
- GPU recomendada: RTX 5060 Ti 16 GB (hardware de referencia, sm_120). Cualquier GPU NVIDIA con soporte CUDA reciente y al menos ~4 GB de VRAM debería poder ejecutar el modelo, aunque no hay mediciones publicadas en otros modelos.
- Cabe en GPU de consumo: sí, con ~4 GB de VRAM o más; dentro de la gama RTX 3060/4060/5060 en adelante.
- Opciones de despliegue: biblioteca `fastforks` (backend `portable` o `kernels` con kernels CUDA desde `fastforks/kernel-libs`), `torch.compile`, o el código original de Parskatt/RoMa. TensorRT no está disponible por API pública.
- Latencia y throughput: 110 ms por par a 768x1024 con `kernels`; 378 ms con `portable`; ~202 ms a 480x640 y 1080x1920 con `kernels`. Primera llamada 0,46 s con `kernels`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| RoMa (romav1) | Denso | no disponible (DINOv2 ViT-L/14 + VGG19-BN) | warp + certainty por píxel | MIT / Apache-2.0 | AUC@20 86,3 en MegaDepth-1500 |
| LightGlue | Disperso | no disponible | keypoints + índices emparejados | MIT (según el proyecto) | Evaluado en el mismo protocolo; no hay cifras en la información disponible |
| LoFTR | Denso | no disponible | correspondencias densas | Apache-2.0 (según el proyecto) | Evaluado en el mismo protocolo; no hay cifras en la información disponible |
| DeDoDe | Disperso | no disponible | keypoints + matches | no disponible | Evaluado en el mismo protocolo; no hay cifras en la información disponible |
| XFeat | Disperso | no disponible | keypoints + matches | no disponible | Evaluado en el mismo protocolo; no hay cifras en la información disponible |

La tarjeta menciona que LightGlue, LoFTR, DeDoDe y XFeat se usaron como matchers dispersos de comparación en MegaDepth-1500, pero no incluye sus valores numéricos.

## Limitaciones y advertencias

- No se han publicado sesgos conocidos ni evaluaciones de robustez fuera de los datasets de la tarjeta.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí de correspondencias erróneas: el warp puede contener píxeles mal emparejados; se recomienda filtrar con el umbral de `certainty` y RANSAC.
- Entrada mínima de 32x32 píxeles; el rendimiento puede degradarse en imágenes de muy baja resolución o texturas repetitivas.
- No hay soporte de texto ni de idiomas; no es un modelo de lenguaje.
- El repo `fastforks/romav1` no aloja pesos: si los enlaces del autor caen, el modelo no es ejecutable hasta restaurarlos.
- Licencia: código MIT y pesos `roma_outdoor.pth` MIT AND Apache-2.0 con uso comercial permitido, pero la tarjeta indica "research-use package" y recomienda revisar las condiciones antes de otros usos. DINOv2 ViT-L/14 es Apache-2.0 de Meta.
- Tier "experimental": no es un modelo de producción estable; usar con validación propia.
- Los datos de entrenamiento (MegaDepth) son fotografías de Internet, con posibles sesgos de escenas exteriores y dominancia de arquitectura/terreno.
- Las mediciones de velocidad se hicieron en una RTX 5060 Ti 16 GB; no hay datos publicados para otras GPU.
- TensorRT no es accesible mediante API pública; `torch.compile` tiene una compilación en frío de 698 s.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/romav1
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernel-libs
- Código original RoMa: https://github.com/Parskatt/RoMa (commit `77f8d6880352`)
- Licencia RoMa: https://github.com/Parskatt/RoMa/blob/77f8d68803526dcddfd9b7a46bc76125bdc25f15/README.md#license
- Card TOML con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/matching/models/romav1/card.toml
- Benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos `roma_outdoor.pth`: https://github.com/Parskatt/storage/releases/download/roma/roma_outdoor.pth
- Pesos DINOv2 ViT-L/14: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitl14/dinov2_vitl14_pretrain.pth
- Documentación SfM: https://fastforks.md/sfm.md (referencia `../sfm.md` de la tarjeta)
- Paper RoMa (CVPR 2024): no se incluye enlace en la información disponible
