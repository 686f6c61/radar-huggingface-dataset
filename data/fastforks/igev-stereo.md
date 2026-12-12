# fastforks/igev-stereo

## Resumen

IGEV-Stereo es un modelo de estimación de disparidad estéreo (stereo matching) publicado por Xu et al. en 2023 (CVPR), empaquetado y distribuido aquí por el proyecto fastforks. Resuelve el problema clásico de visión por computador de, dada una pareja de imágenes rectificadas izquierda/derecha, producir un mapa de disparidad por píxel que permite reconstruir profundidad. Su innovación principal es el *iterative geometry encoding volume* (IGEV): un volumen de correlación de grupo regularizado en 3D que se refina mediante actualizaciones ConvGRU en 32 iteraciones.

El repositorio de Hugging Face es únicamente una model card: no aloja pesos. El proyecto fastforks se encarga de descargar los pesos originales de los autores desde enlaces de Google Drive y verificarlos contra hashes SHA-256 registrados. Se ofrecen cinco variantes de pesos, una por dataset de referencia (ETH3D, KITTI 2012, KITTI 2015, Middlebury y SceneFlow), lo que permite elegir el checkpoint afinado para el dominio de despliegue.

Es relevante para quienes necesitan un *baseline* estéreo denso de alta calidad con código PyTorch, kernels CUDA optimizados y soporte de exportación a ONNX/TensorRT. No es un modelo de lenguaje: no tiene parámetros en el sentido de un LLM, ni contexto de tokens, ni capacidades generativas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IGEV-Stereo: volumen de correlación de grupo regularizado en 3D + refinamiento iterativo con ConvGRU (32 iteraciones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada H x W >= 32, múltiplo de 32) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels), TensorRT fp16 |
| Idiomas soportados | no aplica (procesa imágenes) |
| Licencia | Código MIT; pesos sin licencia separada declarada por los autores (marcado como "other", ver model card) |
| Formato de pesos | `.pth` (PyTorch); exportable a ONNX y TensorRT |

## Arquitectura y entrenamiento

IGEV-Stereo combina un extractor de características convolucional con un volumen de correlación de grupo (group-wise correlation) que se regulariza mediante convoluciones 3D. Sobre ese volumen se aplica un ConvGRU que realiza 32 iteraciones de refinamiento de la disparidad, actualizando de forma iterativa el mapa de disparidad y las hidden states. Esta combinación de volumen 3D regularizado más refinamiento recurrente es la aportación central frente a arquitecturas previas como RAFT-Stereo o CREStereo.

El entrenamiento se realizó sobre el dataset Freiburg SceneFlow (FlyingThings3D, Driving y Monkaa). Los pesos distribuidos por fastforks son los checkpoints afinados por los autores para cada benchmark: ETH3D, KITTI 2012, KITTI 2015, Middlebury y SceneFlow. No se dispone de información sobre número exacto de tokens/pasos, composición detallada del dataset ni uso de técnicas de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Estimación de disparidad estéreo densa a partir de una pareja de imágenes rectificadas izquierda/derecha.
- Salida de mapa de disparidad en píxeles de la vista izquierda, convertible a profundidad con la matriz de calibración.
- Cinco checkpoints especializados por dominio: ETH3D, KITTI 2012, KITTI 2015, Middlebury y SceneFlow.
- Entrada de tamaño arbitrario H x W >= 32, con padding automático a múltiplo de 32.
- Backends `portable` (PyTorch puro, fp16) y `kernels` (kernels CUDA optimizados).
- Exportación a ONNX y TensorRT para despliegue de baja latencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Reconstrucción 3D y nubes de puntos: a partir del mapa de disparidad y la calibración de la cámara estéreo se obtiene profundidad por píxel, útil en pipelines de fotogrametría y gemelos digitales.
- Robótica móvil y navegación: percepción de profundidad en tiempo real con pares estéreo a 720x1280 en ~178 ms con backend `kernels`, adecuado para planificación de trayectorias en robots con GPU embebida.
- Vehículos autónomos y ADAS: el checkpoint KITTI 2015 está afinado para escenas de conducción, permitiendo detección de obstáculos y distancia a vehículos.
- Inspección industrial y metrología: el checkpoint ETH3D ofrece disparidad de alta precisión en escenas controladas, útil para medición dimensional.
- Realidad aumentada y VR: generación de mapas de profundidad por frame para oclusión y *reprojection* en aplicaciones de visión estéreo.
- Drones y agricultura de precisión: estimación de distancia a cultivos u obstáculos con pares estéreo de bajo coste, usando fp16 en GPU consumer.
- Investigación en visión: *baseline* reproducible con hashes verificados para comparar nuevos métodos de stereo matching.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (EPE, D1, etc.) en la información disponible. Sí se incluyen datos de latencia y memoria medidos por fastforks en una RTX 5060 Ti de 16 GB:

| Escenario | Backend | Tiempo | Memoria pico (MiB alloc / reserved) |
|---|---|---|---|
| Middlebury 2014 half, 994x1482 | original fp32 | 1518 ms | 1789 / 1936 |
| Middlebury 2014 half, 994x1482 | portable fp16 | 941 ms | 1237 / 1492 |
| Middlebury 2014 half, 994x1482 | kernels | 288 ms | 1113 / 1374 |
| Middlebury 2014 half, 994x1482 | torch.compile | 527 ms | 807 / 1052 |
| Middlebury 2014 half, 994x1482 | TensorRT fp16 | 339 ms | 1350 / 1370 |
| 480x640 | kernels | 70.2 ms | 263 / 372 |
| 720x1280 | kernels | 177.6 ms | 698 / 1000 |
| 1080x1920 | kernels | 391.1 ms | 1506 / 2044 |
| 12 MP (3000x4000) | kernels | 2328.3 ms | 6315 / 8190 |

El backend `kernels` ofrece una aceleración de 3,3x frente al original fp32 y 2,6x frente a `portable`. La compilación con TensorRT requiere ~213 s de preparación (ONNX + engine build).

## Requisitos de hardware

- VRAM estimada: ~1,1-1,4 GiB a 994x1482 con backend `kernels`; ~6,3-8,2 GiB a 12 MP (3000x4000); ~10,3 GiB pico asignado (14 GiB reservado) a 3000x4000 en modo portable fp16.
- GPU recomendadas: RTX 5060 Ti 16 GB (medido), RTX 4090, A100, H100 para resoluciones altas o lotes grandes.
- Cabe en GPU consumer: sí, en cualquier GPU con >= 8 GB para resoluciones medias; >= 16 GB para 12 MP.
- Opciones de despliegue: PyTorch (backend `portable`), kernels CUDA propios (backend `kernels`), torch.compile, ONNX Runtime, TensorRT.
- Latencia: ~70 ms a 480x640, ~178 ms a 720x1280, ~391 ms a 1080x1920 con `kernels` en RTX 5060 Ti 16 GB.
- Carga del modelo: 0,15-0,47 s según backend; primera llamada 0,29-2,56 s.

## Comparativa con modelos similares

| Modelo | Tipo | Año | Contexto de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IGEV-Stereo (este) | Stereo matching iterativo (ConvGRU, 32 iteraciones) | 2023 | H x W >= 32, múltiplo de 32 | Código MIT; pesos "other" | HF (model card) + GitHub autores + fastforks |
| RAFT-Stereo | Stereo matching recurrente (RAFT adaptado) | 2021 | Resolución variable | MIT (código) | GitHub |
| CREStereo | Stereo matching con cascada y *adaptive group correlation* | 2022 | Resolución variable | MIT (código) | GitHub |
| FoundationStereo | Stereo matching basado en *foundation model* | 2025 | Resolución variable | no disponible | GitHub |

No se dispone de comparación numérica de precisión (EPE/D1) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Requiere imágenes rectificadas: la disparidad resultante asume rectificación previa; sin ella los resultados no son válidos.
- Solo estéreo: no procesa mono, no estima pose, no es un modelo multimodal.
- Los pesos no están alojados en Hugging Face; se descargan desde Google Drive de los autores, lo que introduce dependencia de enlaces externos y riesgo de indisponibilidad.
- La licencia de los pesos no está declarada explícitamente por los autores; fastforks asume MIT a partir del código, pero esa suposición debe verificarse antes de uso comercial.
- El checkpoint debe coincidir con el dominio: usar KITTI en escenas interiores o Middlebury en conducción degrada la precisión.
- Resoluciones muy altas incrementan el consumo de memoria de forma cuadrática; 12 MP requiere ~6-8 GiB con kernels y ~10-14 GiB en portable.
- No se han publicado métricas de precisión (EPE, D1) en la información disponible, por lo que la calidad debe validarse en el dominio propio.
- Riesgo de artefactos en regiones oclusivas, superficies sin textura o cambios de iluminación entre vistas.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/igev-stereo
- Código original de los autores: https://github.com/gangweix/IGEV (commit `4a3d937aab78`)
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernels
- Card de configuración (hashes completos): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/igev_stereo/card.toml
- Evidencia de licencia: https://github.com/gangweix/IGEV/blob/4a3d937aab788b3ff3ed49b7b5c81340ab46a5eb/README.md#L17
- Pesos ETH3D: https://drive.usercontent.google.com/download?export=download&confirm=t&id=19wL74xlvwCVsS0ZbotYDJ7B7K_BCpYzi
- Pesos KITTI 2012: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1RpymdFO9sjtwDdjHk-PzSwb7h-qPbpis
- Pesos KITTI 2015: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1VG47N7gPzkg-FIhge0XHtlOVHDVmMdek
- Pesos Middlebury: https://drive.usercontent.google.com/download?export=download&confirm=t&id=12VFCIo6hiVbaTfpk2xOP_olQVTjQbl-B
- Pesos SceneFlow: https://drive.usercontent.google.com/download?export=download&confirm=t&id=16e9NR_RfzFdYT5mPaGwpjccplCi82C2e
