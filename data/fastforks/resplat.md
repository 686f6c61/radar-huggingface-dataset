# fastforks/resplat

## Resumen

ReSplat es un modelo de reconstruccion 3D feed-forward basado en Gaussian splatting, publicado originalmente por Xu et al. (2025) y redistribuido en este repositorio por fastforks como ficha de modelo sin pesos. Toma como entrada varias imagenes de una misma escena (con poses y calibracion conocidas o desconocidas) y produce mapas de profundidad, puntuaciones de confianza y un conjunto de Gaussianos 3D expresados en el sistema de coordenadas del mundo de las vistas de entrada. Combina la red de profundidad multivista de DepthSplat (volumen de coste con caracteristicas DINOv2) con un point transformer kNN que predice Gaussianos latentes con armonicos esfericos de grado 3.

La innovacion principal es un bucle de refinamiento recurrente: en cada paso se renderizan las vistas de entrada a partir de los Gaussianos actuales, se comparan con las imagenes originales (caracteristicas ResNet-18 y color) y se actualiza cada Gaussiano mediante un segundo point transformer. Esto permite mejorar iterativamente la geometria sin reentrenar la red base. El modelo se distribuye en dos variantes: `resplat-base-re10k` (entrenada en RealEstate10K, 256x256, 2 vistas) y `resplat-small-dl3dv` (entrenada en DL3DV-10K, 256x448, 8 vistas).

Este repositorio de Hugging Face es unicamente una model card: no aloja pesos. La herramienta fastforks descarga los pesos de los repositorios del autor original y los verifica contra hashes SHA-256. La relevancia actual reside en que ofrece reconstruccion 3D multivista de una sola pasada con refinamiento, con retrocompatibilidad de licencias (una variante comercial MIT y otra no comercial CC-BY-NC-4.0) y kernels CUDA optimizados para el backend `kernels`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de profundidad multivista (volumen de coste + DINOv2) + point transformer kNN + bucle de refinamiento recurrente con segundo point transformer; representacion de salida mediante Gaussian splatting (armonicos esfericos grado 3) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto); entrada de cualquier H x W >= 1, redimensionada o rellenada internamente |
| Tipos de cuantizacion | fp16 (precision de referencia en benchmarks); fp32 en la implementacion original cuando fp16 no es soportado o no es finito; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Mixta: codigo MIT; `resplat-small-dl3dv` MIT (uso comercial permitido); `resplat-base-re10k` CC-BY-NC-4.0 (no comercial) |
| Formato de pesos | `.pth` (PyTorch); salida en `.ply` para los Gaussianos (`result.save("scene.ply")`) |

## Arquitectura y entrenamiento

ReSplat sigue un diseno en dos etapas. La primera es una red de profundidad multivista heredada de DepthSplat que construye un volumen de coste a partir de caracteristicas extraidas con DINOv2 y estima profundidad por vista. Sobre esa base, un point transformer kNN predice Gaussianos latentes con armonicos esfericos de grado 3. La segunda etapa es un refinamiento recurrente: en cada iteracion se renderizan las vistas de entrada desde los Gaussianos actuales, se comparan con las imagenes originales usando caracteristicas de ResNet-18 y color, y un segundo point transformer actualiza todos los Gaussianos. El resultado incluye profundidad por vista, confianza y los Gaussianos en el sistema de coordenadas del mundo.

El entrenamiento se realizo sobre DL3DV-10K (escenas multivista reales) y RealEstate10K, con inicializaciones de profundidad monocular provenientes de Depth Anything V2 Small (Apache-2.0) para la variante small y Depth Anything V2 Base (CC-BY-NC-4.0) para la variante base. La rama monocula de `resplat-base-re10k` hereda la restriccion no comercial de Depth Anything V2 Base, mientras que `resplat-small-dl3dv` se apoya en la variante Small con licencia Apache-2.0, lo que permite uso comercial. El modelo admite entrada de cualquier resolucion (probado hasta 3000x4000) y ofrece dos backends: `portable` (PyTorch puro) y `kernels` (kernels CUDA optimizados).

## Capacidades

- Reconstruccion 3D multivista feed-forward a partir de varias imagenes de una misma escena.
- Estimacion de profundidad por vista con mapas de confianza asociados.
- Prediccion de camaras y puntos 3D cuando las imagenes no vienen con poses.
- Generacion de Gaussianos 3D con armonicos esfericos de grado 3, exportables a `.ply`.
- Refinamiento recurrente de la geometria mediante renderizado y comparacion con las vistas de entrada.
- Procesamiento de imagenes de resolucion arbitraria (cualquier H x W >= 1, con redimensionado o padding interno).
- Dos backends de ejecucion: `portable` (PyTorch) y `kernels` (CUDA optimizado).
- Soporte de `torch.compile` en las cabeceras de inicializacion y refinamiento de Gaussianos.
- Exportacion parcial a TensorRT para las cabeceras de Gaussianos (no es posible exportar el modelo completo).
- No dispone de capacidades de texto, tool calling, agentes ni multilingues: es un modelo puramente de vision 3D.

## Casos de uso

- Reconstruccion de escenas para realidad aumentada y virtual: a partir de un conjunto de fotos de una habitacion u objeto, el modelo genera Gaussianos 3D exportables a `.ply` que pueden cargarse en visores de splatting para experiencias inmersivas.
- Digitalizacion de patrimonio y arquitectura: con imagenes calibradas de un edificio o yacimiento, se obtienen mapas de profundidad y nubes de Gaussianos que sirven como base para modelos 3D documentales, aprovechando la entrada de hasta 3000x4000 pixeles.
- Generacion de activos 3D para videojuegos y simulacion: la variante `resplat-small-dl3dv` (licencia MIT) permite integrar la reconstruccion en pipelines comerciales de creacion de assets a partir de capturas fotograficas.
- Robotica y navegacion: la salida de profundidad con confianza y los Gaussianos en el marco del mundo facilitan la percepcion 3D en tiempo de inferencia (313 ms por frame a 480x640 con el backend `kernels` en una RTX 5060 Ti).
- Investigacion en vision 3D: el modelo sirve como baseline reproducible para experimentos de multi-view stereo, estimacion de poses y splatting feed-forward, con pesos verificados por SHA-256 y dos variantes de licencia.
- Prototipado rapido en estaciones de trabajo consumer: con 1,1 GiB de memoria pico en la variante small a 480x640 (backend `kernels`), cabe en GPUs de 16 GB y permite iterar sobre capturas propias sin infraestructura de datacenter.
- Evaluacion comparativa de backends: los benchmarks publicados (original vs `portable` vs `kernels`) permiten medir el impacto de la optimizacion CUDA en un hardware concreto antes de desplegar.

## Benchmarks y rendimiento

Rendimiento medido en una RTX 5060 Ti 16 GB (sm_120), entrada 480x640, fp16:

| Modelo | Backend | Tiempo (ms) | Aceleracion vs original | Memoria pico asignada / reservada (MiB) |
|---|---|---|---|---|
| `resplat-base-re10k` | original | 2521 | 1,0x | 10139 / 12684 |
| `resplat-base-re10k` | portable | 6868 | 0,37x | 4336 / 5596 |
| `resplat-base-re10k` | kernels | 1169 | 2,2x | 4348 / 5546 |
| `resplat-small-dl3dv` | original | 493 | 1,0x | 5148 / 5376 |
| `resplat-small-dl3dv` | portable | 1680 | 0,29x | 1103 / 1240 |
| `resplat-small-dl3dv` | kernels | 313 | 1,6x | 1089 / 1208 |

Carga y primera llamada (480x640):

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `resplat-base-re10k` | 2,26 | 0,90 | 3,30 | 2,74 | 7,76 | 1,98 |
| `resplat-small-dl3dv` | 16,80 | 0,72 | 3,88 | 10,69 | 2,51 | 2,84 |

`torch.compile` y TensorRT:

| Modelo | Entrada | portable | compile | TensorRT | kernels | Preparacion compile | Construccion ONNX + engine |
|---|---|---|---|---|---|---|---|
| `resplat-base-re10k` | 480x640 | 6868 ms | 7098 ms | falla (modelo completo no exportable) | 1169 ms | 12,6 s | no disponible |
| `resplat-base-re10k` | 256x256 | 1049 ms | no disponible | 1028 ms (solo cabeceras) | no disponible | no disponible | no disponible |
| `resplat-small-dl3dv` | 480x640 | 1680 ms | 1538 ms | API publica no disponible | 313 ms | 243 s | no disponible |
| `resplat-small-dl3dv` | 256x448 | 1361 ms | no disponible | 1362 ms (solo cabeceras) | no disponible | no disponible | no disponible |

Memoria maxima probada en portable fp16 en RTX 5060 Ti 16 GB: `resplat-base-re10k` a 3000x4000 alcanza 7,8 GiB asignados y 11,2 GiB reservados; `resplat-small-dl3dv` a la misma resolucion alcanza 5,9 GiB asignados y 7,0 GiB reservados.

## Requisitos de hardware

- VRAM estimada: `resplat-small-dl3dv` requiere 1,1 GiB pico a 480x640 con backend `kernels` y 5,9 GiB a 3000x4000 en portable fp16; `resplat-base-re10k` requiere 4,3 GiB a 480x640 y 7,8 GiB a 3000x4000.
- GPU recomendadas: RTX 5060 Ti 16 GB es el hardware de referencia de los benchmarks; cualquier GPU con al menos 8 GB de VRAM puede ejecutar la variante small a resoluciones moderadas; para la variante base a resolucion completa se recomiendan 16 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU consumer: si, ambas variantes caben en GPUs de 16 GB; la variante small funciona en GPUs de 8 GB con entradas de hasta 480x640.
- Opciones de despliegue: libreria `fastforks` (backends `portable` y `kernels`), PyTorch nativo, `torch.compile` para las cabeceras de Gaussianos y TensorRT parcial para las cabeceras (el modelo completo no es exportable a TensorRT). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 313 ms por inferencia a 480x640 para `resplat-small-dl3dv` con `kernels` (frente a 493 ms del original y 1680 ms de portable); 1169 ms para `resplat-base-re10k` con `kernels` (frente a 2521 ms del original y 6868 ms de portable). La primera llamada con `kernels` tarda 1,98-2,84 s; la compilacion con `torch.compile` tarda 12,6 s (base) o 243 s (small).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Enfoque | Licencia | Uso comercial |
|---|---|---|---|---|---|
| ReSplat (`small-dl3dv`) | no disponible | cualquier H x W >= 1 | Gaussian splatting feed-forward con refinamiento recurrente | MIT | si |
| ReSplat (`base-re10k`) | no disponible | cualquier H x W >= 1 | Gaussian splatting feed-forward con refinamiento recurrente | CC-BY-NC-4.0 | no |
| DepthSplat | no disponible | no disponible | Red de profundidad multivista con volumen de coste y DINOv2 (base de ReSplat) | no disponible | no disponible |
| Depth Anything V2 (Base/Small) | no disponible | no disponible | Profundidad monocular (inicializacion de la rama monocula de ReSplat) | CC-BY-NC-4.0 (Base) / Apache-2.0 (Small) | segun variante |

No se dispone de datos de benchmarks comparativos con otros modelos de reconstruccion 3D en la informacion proporcionada. Los unicos datos cuantitativos disponibles son los de velocidad y memoria frente a la implementacion original de ReSplat, no frente a modelos alternativos.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: es solo una model card; la descarga y verificacion de pesos la realiza la herramienta fastforks contra hashes SHA-256.
- La variante `resplat-base-re10k` tiene licencia CC-BY-NC-4.0 por herencia de Depth Anything V2 Base y no puede usarse comercialmente; solo `resplat-small-dl3dv` (MIT) permite uso comercial.
- El codigo original se distribuye como paquete de uso exclusivamente investigador; deben revisarse las cadenas de licencia antes de cualquier otro uso.
- El modelo completo no es exportable a TensorRT; solo las cabeceras de inicializacion y refinamiento de Gaussianos admiten exportacion parcial.
- El backend `portable` es considerablemente mas lento que el original (hasta 3,4x mas lento en `resplat-base-re10k` a 480x640) y que el backend `kernels`.
- La primera llamada con `torch.compile` en `resplat-small-dl3dv` requiere 243 s de preparacion, lo que penaliza despliegues con arranques frecuentes.
- Riesgo de artefactos geometricos en escenas con poca textura, superficies reflectantes o iluminacion cambiante entre vistas, inherente a los metodos de multi-view stereo y splatting.
- El modelo no procesa texto ni dispone de capacidades linguisticas, de tool calling ni de agentes; no debe evaluarse como un LLM.
- No se documentan sesgos especificos ni tasas de alucinacion; al ser un modelo de vision, el riesgo principal es la generacion de geometria plausible pero incorrecta en regiones no observadas.
- Los benchmarks de velocidad se han medido unicamente en una RTX 5060 Ti 16 GB (sm_120); el rendimiento en otras arquitecturas (A100, H100, RTX 4090) no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/resplat
- Pesos del autor original: https://huggingface.co/haofeixu/resplat
- Codigo original (cvg/resplat, commit cae7ddc): https://github.com/cvg/resplat
- Licencia del codigo original: https://github.com/cvg/resplat/blob/cae7ddc/LICENSE
- Model zoo del autor: https://github.com/cvg/resplat/blob/cae7ddc/MODEL_ZOO.md
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Ficha de variantes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/multiview/models/resplat/card.toml
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
