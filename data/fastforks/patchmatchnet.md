# fastforks/patchmatchnet

## Resumen

PatchmatchNet es una red neuronal para reconstruccion 3D multi-vista (multi-view stereo, MVS) publicada originalmente por Wang et al. en 2021 (CVPR). Dado un conjunto de imagenes de una misma escena con poses y calibracion de camara conocidas, junto con un rango de busqueda de profundidad, el modelo estima mapas de profundidad de la vista de referencia combinando PatchMatch aprendido con correlacion de costes y agregacion adaptativa sobre caracteristicas FPN. El repositorio `fastforks/patchmatchnet` no contiene pesos propios: es una model card que documenta la descarga de los pesos originales de los autores y su verificacion por SHA-256.

La relevancia actual del modelo reside en su eficiencia: frente a enfoques MVS basados en cost volumes 3D densos, PatchmatchNet reduce el consumo de memoria mediante tres etapas coarse-to-fine de PatchMatch (inicializacion aleatoria, propagacion adaptativa y agregacion de coste espacial adaptativa por grupos) sobre caracteristicas FPN, seguidas de una red de refinamiento a resolucion completa. El paquete `fastforks` anade backends `portable` y `kernels` (C++/CUDA) que aceleran la inferencia hasta 7,4x respecto al codigo original en fp32.

El checkpoint liberado (`params_000007.ckpt`) fue entrenado en el dataset DTU Robot Image Data Sets (MVS 2014) y evaluado zero-shot en Tanks and Temples y ETH3D en el paper original. El modelo esta pensado para reconstruccion 3D, estimacion de poses y generacion de nubes de puntos a partir de imagenes, no para generacion de texto ni tareas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con PatchMatch aprendido coarse-to-fine (3 etapas) sobre caracteristicas FPN + red de refinamiento de profundidad a resolucion completa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16 (soportados por el runtime); no se documentan cuantizaciones int8/int4 |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | codigo MIT; pesos sin licencia explicita (MIT asumida por el autor de la card); dataset DTU con terminos no declarados |
| Formato de pesos | checkpoint PyTorch (`.ckpt`), descargado desde el repositorio del autor original |
| Entrada | varias imagenes de una escena; H x W >= 5, redimensionado/padding interno |
| Salidas | mapas de `depth` y `confidence`; camaras y puntos 3D cuando el modelo los predice |
| Backends | `portable` (PyTorch) y `kernels` (C++/CUDA) |
| Version | `patchmatchnet@1` (SHA-256 `477b056c6235`...) |

## Arquitectura y entrenamiento

PatchmatchNet combina una red neuronal con el algoritmo clasico PatchMatch en un esquema coarse-to-fine de tres etapas. En cada etapa se realiza inicializacion aleatoria de hipotesis de profundidad, propagacion adaptativa aprendida y agregacion de coste espacial adaptativa por grupos, usando correlacion de caracteristicas FPN con pesos de vista por pixel. La salida de la etapa mas gruesa se usa como inicializacion de la siguiente, y una red de refinamiento a resolucion completa pule el mapa de profundidad final. Esta formulacion evita el cost volume 3D denso de enfoques como MVSNet y reduce el consumo de memoria.

El checkpoint publicado se entrena en el dataset DTU Robot Image Data Sets (MVS 2014) y el paper evalua el modelo zero-shot en Tanks and Temples y ETH3D. No se documentan en la informacion disponible detalles sobre numero de tokens, composicion exacta del dataset, ni uso de RLHF/DPO (no aplica a un modelo de vision). El paquete `fastforks` incluye kernels CUDA especificos para las operaciones de PatchMatch y agregacion, con un modo `portable` en PyTorch puro como referencia.

## Capacidades

- Reconstruccion 3D multi-vista a partir de imagenes con poses y calibracion conocidas (MVS calibrado).
- Estimacion de profundidad por vista de referencia con rango de busqueda configurable.
- Generacion de mapas de confianza asociados a la profundidad estimada.
- Estimacion de poses de camara y nubes de puntos 3D cuando el modelo los predice (escenarios no calibrados).
- Procesamiento de resoluciones arbitrarias (H x W >= 5) con redimensionado/padding interno.
- Ejecucion en fp32 y fp16; fp16 falla en el codigo original (`LinAlgError: linalg.inv`) pero funciona en el backend `portable`.
- Aceleracion via kernels CUDA propios y via TensorRT/ONNX (hasta 51 ms frente a 201 ms del backend portable en 1536x1024).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision 3D.

## Casos de uso

- Digitalizacion 3D de objetos y escenas: a partir de un conjunto de fotografias con poses conocidas, el modelo genera mapas de profundidad que se fusionan en una nube de puntos para escaneo 3D de bajo coste en patrimonio, e-commerce o prototipado. Es adecuado por su bajo consumo de memoria frente a MVS densos.
- Inspeccion industrial y metrologia: con camaras calibradas y un rango de profundidad acotado (por ejemplo 425-935 mm en la evaluacion DTU), el modelo mide profundidad con error MAE de aproximadamente 7 mm, util para control de calidad dimensional.
- Robotica y navegacion: reconstruccion de profundidad en tiempo real desde configuraciones multi-camara; el backend `kernels` procesa 720x1280 en 24,4 ms (unos 41 FPS) con 693 MiB asignados, compatible con GPUs de gama media.
- Realidad aumentada y captura volumetrica: generacion de mapas de profundidad densos por fotograma para insertar objetos virtuales con oclusion correcta, usando la salida de confianza para filtrar pixeles poco fiables.
- Post-procesado de fotogrametria: refinamiento de mallas o nubes de puntos existentes mediante la estimacion de profundidad multi-vista, aprovechando la inicializacion coarse-to-fine para escenas con textura moderada.
- Investigacion en MVS: linea base reproducible con pesos verificados por SHA-256 y protocolo de evaluacion documentado, util para comparar nuevas tecnicas de PatchMatch aprendido.
- Despliegue en produccion con TensorRT: el modelo se exporta a ONNX y se compila a engine TensorRT fp16 (51 ms en 1536x1024), lo que permite integrarlo en pipelines de captura 3D con latencia acotada.

## Benchmarks y rendimiento

Precision en DTU (recortes 640x512, 7 vistas fuente co-visibles, GT renderizado desde puntos de luz estructurada):

| Variante | Dataset | fp32 original | fp16 original | portable | portable fp32 | kernels |
|---|---|---|---|---|---|---|
| `patchmatchnet` | DTU scans 1, 9, 24, 33, 75 | AbsRel 0,0087 / delta1 99,52 % / MAE 7,03 mm | falla (LinAlgError) | 0,0087 / 99,52 % / 7,08 mm | 0,0087 / 99,52 % / 7,08 mm | 0,0087 / 99,52 % / 7,08 mm |

Rendimiento y memoria (RTX 5060 Ti 16 GB, sm_120; tiempo / memoria pico asignada / reservada en MiB):

| Entrada | portable | kernels | TensorRT fp16 | compile |
|---|---|---|---|---|
| 1536x1024 (sintetico) | 201 ms / 1039 / 1212 | 29,5 ms / 648 / 772 | 51,0 ms / 1073 / 1106 | 175 ms / 1798 / 1888 |
| 480x640 | 43,1 ms / 439 / 522 | 9,2 ms / 253 / 328 | no disponible | no disponible |
| 720x1280 | 154,4 ms / 1242 / 1534 | 24,4 ms / 693 / 942 | no disponible | no disponible |
| 1080x1920 | 408,6 ms / 2753 / 3346 | 56,7 ms / 1520 / 2016 | no disponible | no disponible |
| 12 MP 3000x4000 | OOM | 378,6 ms / 8628 / 11332 | no disponible | no disponible |

Aceleracion de kernels frente a portable: 6,8x en 1536x1024; frente al original fp32: 7,4x. Carga del modelo: 0,04 s (original), 0,16 s (portable), 0,17 s (kernels); primera llamada: 0,92 s / 0,86 s / 0,56 s respectivamente.

## Requisitos de hardware

- VRAM estimada: desde ~250 MiB (480x640, kernels) hasta ~8,6 GiB asignados (12 MP, kernels); el backend portable agota memoria en 12 MP en una GPU de 16 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks), RTX 4090, A100, H100 para resoluciones altas o lotes grandes.
- Cabe en GPU consumer: si, desde GPUs de 8 GB para resoluciones medias con el backend `kernels`; el backend `portable` requiere mas memoria (OOM en 12 MP con 16 GB).
- Opciones de despliegue: PyTorch (portable), kernels CUDA propios de `fastforks`, exportacion ONNX + TensorRT fp16, y `torch.compile`.
- Latencia y throughput: 9,2 ms a 480x640 y 24,4 ms a 720x1280 con kernels (aproximadamente 109 y 41 FPS respectivamente); 51 ms a 1536x1024 con TensorRT fp16.
- Preparacion: compilacion en frio de `torch.compile` 29,4 s; construccion de ONNX + engine TensorRT 82,1 s.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada / contexto | Precision DTU (AbsRel) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PatchmatchNet (fastforks) | MVS aprendido, PatchMatch coarse-to-fine | no disponible | imagenes H x W >= 5 | 0,0087 | codigo MIT; pesos sin licencia explicita | Hugging Face (card) + GitHub autor |
| MVSNet | MVS basado en cost volume 3D denso | no disponible | imagenes multi-vista | no disponible en la informacion | no disponible | no disponible |
| MVSAnywhere | MVS generalista | no disponible | imagenes multi-vista | no disponible en la informacion | no disponible | no disponible |

La model card menciona MVSAnywhere como referencia de comparacion en el protocolo de evaluacion, pero no se proporcionan sus resultados numericos en la informacion disponible. No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Requiere poses y calibracion de camara para el modo MVS calibrado; en escenarios no calibrados la calidad depende de la estimacion de poses.
- Necesita un rango de busqueda de profundidad acotado; fuera de ese rango la precision cae.
- El checkpoint esta entrenado unicamente en DTU; el paper lo evalua zero-shot en Tanks and Temples y ETH3D, pero no se documentan resultados numericos en la informacion disponible.
- fp16 falla en el codigo original (`LinAlgError: linalg.inv`); usar el backend `portable` o `kernels` para fp16.
- El backend `portable` agota memoria en imagenes de 12 MP con 16 GB de VRAM; usar `kernels` para resoluciones altas.
- Licencia de pesos ambigua: el codigo es MIT, pero los pesos se distribuyen sin licencia propia y el dataset DTU no declara terminos de uso; verificar antes de uso comercial.
- Riesgo de alucinacion en el sentido de profundidades incorrectas en regiones sin textura, oclusiones o superficies reflectantes; la salida `confidence` debe usarse para filtrar.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingues.
- Solo 13 descargas y 0 likes en Hugging Face en la fecha de actualizacion; ecosistema pequeno y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/patchmatchnet
- Codigo del paquete fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Codigo original de PatchmatchNet: https://github.com/FangjinhuaWang/PatchmatchNet (commit `8dc6cb4`)
- Licencia del codigo original: https://github.com/FangjinhuaWang/PatchmatchNet/blob/8dc6cb4/LICENSE
- Checkpoint de pesos: https://github.com/FangjinhuaWang/PatchmatchNet/raw/8dc6cb40bdb7053e856598b378425c76a9dcf5e0/checkpoints/params_000007.ckpt
- Definicion de la variante (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/multiview/models/patchmatchnet/card.toml
- Protocolo de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
