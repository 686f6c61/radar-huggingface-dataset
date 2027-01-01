# fastforks/anysplat

## Resumen

AnySplat es un modelo de reconstruccion 3D feed-forward que genera Gaussian splats a partir de imagenes sin pose ni calibracion previa. Lo desarrolla el equipo de InternRobotics (Jiang et al., 2025) y en este repositorio lo empaqueta el proyecto fastforks como integracion de inferencia. El modelo resuelve el problema clasico de la reconstruccion multi-vista, que normalmente requiere estimar primero las poses de camara con SfM y calibrar las intrinsecas, y lo hace en un unico paso hacia delante.

La arquitectura parte de un backbone VGGT afinado (agregador multi-vista, cabeza de camaras y cabeza de profundidad) al que se anade una cabeza DPT que predice por pixel parametros gaussianos (opacidad, escala, rotacion y armoticos esfericos de grado 4), fundidos por voxel en una sola escena. El resultado se exporta como nube de Gaussian splats (`.ply`) junto con profundidades, confianza, puntos 3D, intrinsecas y matrices camara-mundo.

Es relevante ahora porque el repositorio de fastforks no aloja pesos: descarga los del autor original y los verifica con SHA-256, y ofrece backends optimizados (portable y kernels CUDA) que, segun sus mediciones en una RTX 5060 Ti de 16 GB, reducen el tiempo de inferencia de 2365 ms a 343 ms para una entrada de 8 vistas a 512x640. La licencia es CC-BY-NC-4.0, por lo que el uso comercial no esta permitido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo VGGT (backbone VGGT-1B afinado con agregador multi-vista) + cabeza DPT para Gaussian splats; no es MoE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de hasta N vistas; estandar de referencia 8 x 512 x 640) |
| Tipos de cuantizacion | fp32 y fp16 (TensorRT se evalua en fp16); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (modelo de vision, no de lenguaje) |
| Licencia | Pesos: CC-BY-NC-4.0 (uso comercial no permitido). Codigo: MIT AND LicenseRef-VGGT |
| Formato de pesos | safetensors (`model.safetensors`, SHA-256 prefijo `1c4de2ba5a29`) |
| Entrada | Varias imagenes de una escena (con pose/calibracion o sin ellas); H x W >= 1 con redimensionado interno |
| Salidas | `depth`, `confidence`, `world_points`, `intrinsics`, `cam_to_world`, `gaussians` |
| Backends | `portable` y `kernels` (CUDA) |
| Libreria | `fastforks`; pipeline `image-to-3d` |
| Hardware de referencia | RTX 5060 Ti 16 GB (sm_120) |

## Arquitectura y entrenamiento

AnySplat se construye sobre VGGT-1B, un transformer multi-vista, y anade una cabeza de prediccion de Gaussian splats 3D basada en DPT. El agregador VGGT, la cabeza de camaras y la cabeza de profundidad se afinan conjuntamente, de modo que el modelo estima poses y profundidades de forma implicita para todas las vistas. La cabeza DPT produce, por pixel, los parametros de una gaussiana (opacidad, escala, rotacion y cuatro bandas de armoticos esfericos), y esas gaussianas se fusionan por voxel en una unica escena que se puede guardar como archivo PLY.

El entrenamiento, segun el articulo (arXiv 2505.23716), emplea una mezcla de conjuntos multi-vista publicos; el repositorio incluye configuraciones para CO3Dv2, DL3DV y ScanNet++. La inicializacion parte de VGGT-1B. No se han publicado en la informacion disponible detalles sobre RLHF/DPO, numero exacto de tokens ni composicion precisa del dataset.

Dos notas de licencia importantes: el codigo y el checkpoint originales de AnySplat son MIT, pero el VGGT copiado en `net/` esta bajo la VGGT License (uso comercial permitido); por otra parte, el checkpoint se afino desde VGGT-1B, cuyos pesos propios son CC-BY-NC-4.0, y en este repositorio de fastforks los pesos descargados se distribuyen como CC-BY-NC-4.0 sin uso comercial. La cabeza gaussiana original (`vggt_dpt_gs_head.py`) conserva una cabecera Naver CC BY-NC-SA de DUSt3R aunque la clase usada es codigo nuevo; fastforks reimplementa esa cabeza (`GSHead` en `model.py`) y no incluye archivos con esa cabecera.

## Capacidades

- Reconstruccion 3D feed-forward de Gaussian splats a partir de imagenes sin pose ni calibracion.
- Estimacion de poses de camara (`cam_to_world`) e intrinsecas (`intrinsics`).
- Prediccion por pixel de profundidad (`depth`), mapa de confianza (`confidence`) y puntos 3D (`world_points`).
- Exportacion de escenas como PLY (`result.save("scene.ply")`).
- Soporte para entrada con poses/calibradas (MVS clasico) y sin ellas (unposed).
- Redimensionado/padding interno de entradas de cualquier H x W >= 1.
- Backend CUDA con kernels propios para acelerar la inferencia.
- Exportacion a ONNX/TensorRT y compatibilidad con `torch.compile` para despliegue de baja latencia.
- No dispone de generacion de texto, tool calling, agentes, ni capacidades multilingues o de audio: es un modelo puramente de vision 3D.

## Casos de uso

- Captura 3D con movil: un usuario toma entre 8 y 24 fotos de un objeto o habitacion y AnySplat reconstruye Gaussian splats sin pedirle poses, lo que simplifica cualquier app de digitalizacion de productos.
- Reconstruccion en tiempo real/edge: con la ruta `kernels` a 343 ms para 8x512x640 y unos 3.9 GiB pico, cabe en GPUs de consumo como la RTX 5060 Ti 16 GB, lo que permite pipelines interactivos en equipos de escritorio.
- E-commerce y catalogos 3D: digitalizar articulos con una vuelta de fotos y exportar `.ply` para renderizacion web o configuradores 3D, aprovechando el bajo tiempo de arranque (1.54 s en `kernels`).
- Investigacion en vision multi-vista: servir como punto de partida o linea base para MVS y reconstruccion sin poses, con configuraciones ya incluidas para CO3Dv2, DL3DV y ScanNet++.
- Prototipado de AR/VR y gemelos digitales: generar escenas de interior a partir de fotos sin calibracion y alimentar visores o motores de render con Gaussian splatting.
- Estandarizacion de entradas grandes: el modelo admite imagenes de hasta 3000x4000 en fp16 dentro de 6.5 GiB pico en `portable`, util para documentacion de patrimonio o inspeccion industrial con resolucion alta.
- Comparativas de metodos MVS: el repositorio incluye protocolos de evaluacion frente a PatchMatchNet, DepthSplat, MVSplat, ReSplat y MVSAnywhere, util como banco de pruebas interno.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento (tiempo y memoria), no de metricas de calidad como MMLU o HumanEval, que no aplican; la model card menciona evaluaciones de accuracy (AbsRel, delta1 y AUC de error de pose frente a COLMAP) en datos publicos, pero los valores numericos no aparecen en la informacion proporcionada.

### Multi-vista sintetico (8x512x640)

| Modelo | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleracion vs original | Aceleracion vs portable | Memoria pico original (MiB) | Portable (MiB) | Kernels (MiB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| anysplat | 2365 | 948 | 629 | 343 | 2.8x | 1.8x | 9122 / 9656 | 4372 / 4596 | 3955 / 4154 |

### Arranque y primera llamada (336x518)

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---:|---:|---:|---:|---:|---:|
| anysplat | 8.38 | 1.44 | 1.54 | 2.21 | 0.87 | 0.55 |

### `torch.compile` y TensorRT (fp16)

| Modelo | Entrada | Portable (ms) | Compile (ms) | TensorRT (ms) | Kernels (ms) | Preparacion compile (s) | Preparacion ONNX+engine (s) | Memoria pico portable (MiB) | Compile (MiB) | Kernels (MiB) | TensorRT (MiB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| anysplat | 336x518 | 491 | 427 | 314 | 269 | 80.3 | 215 | 4045 / 5094 | 4137 / 4694 | 3630 / 3812 | 7629 / 7674 |
| anysplat | 8x512x640 | 629 | 560 | 405 | 343 | 106 | 193 | 4372 / 4596 | 5212 / 5392 | 3955 / 4154 | 5013 / 5022 |

Nota: TensorRT en 8x512x640 corresponde a un modulo exportado completo con 8 vistas.

## Requisitos de hardware

- VRAM estimada: alrededor de 4-4.6 GiB pico (asignada/reservada) en `portable` y `kernels` para 8x512x640; unos 9.1-9.7 GiB en el codigo original fp32. Para entradas de hasta 3000x4000 el pico es de 6.5 GiB asignados y 9.4 GiB reservados en `portable` fp16.
- GPU recomendadas: RTX 5060 Ti 16 GB es el hardware medido por el autor; cualquier GPU CUDA moderna con al menos 8-10 GiB de VRAM permite ejecutar la ruta `portable`. Para TensorRT conviene 10-12 GiB por el overhead del motor (7629 / 7674 MiB pico en 336x518).
- Consumer GPU: si cabe en tarjetas de 16 GiB como la RTX 5060 Ti; para el backend `kernels` se requiere CUDA compatible con sm_120 u otra arquitectura soportada por los kernels de fastforks.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (CUDA, en `huggingface.co/fastforks/kernel-libs`), exportacion ONNX + TensorRT, `torch.compile`. No se mencionan vLLM, llama.cpp ni TGI porque es un modelo de vision 3D, no de lenguaje.
- Latencia: 629 ms (portable), 560 ms (`torch.compile`), 405 ms (TensorRT), 343 ms (`kernels`) para 8x512x640. Para 336x518: 491 / 427 / 314 / 269 ms.
- Coste de preparacion: compilacion ~80-106 s; exportacion ONNX + build de motor TensorRT ~193-215 s.
- Tiempo de carga: 8.38 s (original), 1.44 s (`portable`), 1.54 s (`kernels`).

## Comparativa con modelos similares

| Modelo | Enfoque | Entrada | Pose requerida | Licencia | Notas |
|---|---|---|---|---|---|
| AnySplat | VGGT + DPT, Gaussian splats feed-forward | Multi-vista sin pose ni calibracion | No | Pesos CC-BY-NC-4.0 | Este modelo; 343-629 ms en 8x512x640 |
| TripoSR | Reconstruccion de malla a partir de una sola imagen | 1 imagen | No | no disponible | Mencionado como referencia single-image en la model card |
| MVSplat | MVS feed-forward con Gaussian splats | Multi-vista | Si (poses/calibracion) | no disponible | Usado como baseline en la evaluacion del repo |
| DepthSplat | MVS feed-forward con profundidad | Multi-vista | Si | no disponible | Usado como baseline |
| PatchMatchNet | MVS clasico | Multi-vista | Si | no disponible | Baseline clasico |
| ReSplat | Reconstruccion Gaussian splat | Multi-vista | Si | no disponible | Baseline |
| MVSAnywhere | MVS sin restriccion de rango de profundidad | Multi-vista | Si | no disponible | Baseline; deriva el rango de las lineas base |

## Limitaciones y advertencias

- Licencia: los pesos distribuidos en fastforks son CC-BY-NC-4.0, por lo que no se permite el uso comercial. Aunque el codigo original de AnySplat y su checkpoint se publicaron como MIT, el checkpoint deriva de VGGT-1B (CC-BY-NC-4.0), lo que condiciona su reutilizacion.
- Calidad de reconstruccion: los valores concretos de AbsRel, delta1 y AUC de pose no aparecen en la informacion disponible; conviene medirlos en el caso de uso antes de llevarlo a produccion.
- Dependencia del numero de vistas: el protocolo de evaluacion usa las 7 vistas mas co-visibles o 8/24 fotos repartidas; con muchas vistas el coste computacional crece y la calidad no esta cuantificada en esta ficha.
- Rendimiento de TensorRT: el motor aumenta mucho la memoria pico en 336x518 (7629 / 7674 MiB); en GPUs con menos de 12 GiB puede no caber.
- Backend `kernels`: requiere CUDA compatible y los binarios de `fastforks/kernel-libs`; en arquitecturas distintas a sm_120 no hay garantias de funcionamiento.
- Riesgo de alucinacion geometrica: como todo modelo feed-forward, puede predecir profundidades o poses inconsistentes en escenas con poca textura, oclusiones severas o movimiento, sin que la confianza predicha lo detecte de forma fiable.
- Idiomas y texto: no aplica; el modelo no procesa lenguaje.
- Estado: el propio repositorio marca el modelo como "Tier: experimental", por lo que no es adecuado como unica fuente de verdad en pipelines de produccion sin validacion adicional.
- No se dispone de informacion sobre sesgos, numero de parametros, ni detalles de la mezcla exacta del dataset de entrenamiento.

## Enlaces

- Hugging Face (este repo, solo model card): https://huggingface.co/fastforks/anysplat
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels de fastforks: https://huggingface.co/fastforks/kernel-libs
- Codigo original (InternRobotics/AnySplat, commit 5f5e208): https://github.com/InternRobotics/AnySplat
- Repositorio de pesos del autor: https://huggingface.co/lhjiang/anysplat
- Pesos directos (`model.safetensors`): https://huggingface.co/lhjiang/anysplat/resolve/d2e8c343672646041ad4ea518184968f94362f01/model.safetensors
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/multiview/models/anysplat/card.toml
- Benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Articulo (arXiv 2505.23716): https://arxiv.org/abs/2505.23716
