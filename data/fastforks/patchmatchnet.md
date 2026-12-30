# fastforks/patchmatchnet

## Resumen

PatchmatchNet es una red neuronal para reconstruccion 3D por estéreo multivista (multi-view stereo, MVS) que estima un mapa de profundidad de una vista de referencia a partir de varias vistas fuente con pose y calibracion conocidas y un rango de busqueda de profundidad. Fue publicado por Wang et al. en 2021 y su implementacion original vive en el repositorio `FangjinhuaWang/PatchmatchNet` (commit `8dc6cb4`).

Esta ficha corresponde al envoltorio `fastforks/patchmatchnet`, mantenido por el proyecto fastforks. No es un repositorio de pesos: la model card solo describe el modelo y el checkout descarga el checkpoint original del autor (`params_000007.ckpt`) verificandolo contra un SHA-256. El pipeline declarado en Hugging Face es `image-to-3d`.

La relevancia practica esta en el rendimiento: con los kernels optimizados de fastforks, el modelo procesa una entrada de 8x512x640 en 7,29 ms frente a 71,4 ms de la implementacion original en fp32 (aceleracion de 9,2x), con 212 MiB de memoria pico asignada. Es una arquitectura pensada para reconstruccion densa en tiempo real, no para generacion generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con FPN de features y tres etapas PatchMatch coarse-to-fine (inicializacion aleatoria, propagacion adaptativa, correlacion por grupos con pesos de vista por pixel y agregacion de coste espacial adaptativa) mas red de refinado de profundidad a resolucion completa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de HxW >= 5 con reescalado o padding interno, tamano de prueba habitual 8x512x640 (vistas x alto x ancho) |
| Tipos de cuantizacion | no disponible (la model card documenta ejecucion en fp16; no enumera cuantizaciones) |
| Idiomas soportados | no aplica (modelo de vision, sin componente de lenguaje) |
| Licencia | Codigo: MIT. Pesos: sin licencia propia declarada, MIT asumida por el autor del envoltorio; uso comercial permitido segun la model card |
| Formato de pesos | checkpoint `.ckpt` de PyTorch (descarga externa al repositorio de GitHub del autor) |

## Arquitectura y entrenamiento

PatchmatchNet aplica el algoritmo clasico PatchMatch de forma aprendida sobre un nivel piramidal de features extraidas con una FPN. El proceso se divide en tres etapas de resolucion creciente; en cada una se ejecutan inicializacion aleatoria de hipotesis de profundidad, propagacion adaptativa entre pixeles vecinos y correlacion por grupos con pesos de vista por pixel para agregar el coste de coincidencia de forma adaptativa en el espacio. Tras las etapas coarse-to-fine, una red de refinado opera a resolucion completa para producir el mapa de profundidad final. El modelo tambien devuelve una salida de `confidence` junto al mapa de `depth`.

Segun la model card, el checkpoint liberado (`checkpoints/params_000007.ckpt`) se entreno con el dataset DTU Robot Image Data Sets (MVS 2014). El articulo evalua el modelo zero-shot en Tanks and Temples y ETH3D. No se documentan en la informacion proporcionada datos sobre numero de tokens, composicion del dataset mas alla de DTU ni procesos de RLHF/DPO (no aplican a una red de reconstruccion).

## Capacidades

- Estimacion de profundidad densa por vista de referencia a partir de vistas fuente con pose y calibracion.
- Reconstruccion 3D multivista (multi-view stereo) a partir de conjuntos de imagenes.
- Estimacion de pose de camara cuando las entradas no estan poseidas (la model card indica que, sin pose, el modelo puede producir camaras y puntos 3D "donde el modelo los predice").
- Salida de mapas de `depth` y `confidence`.
- Funcionamiento zero-shot sobre datasets de escenas distintas del de entrenamiento (Tanks and Temples, ETH3D).
- Soporte de dos backends: `portable` y `kernels` (kernel-libs de fastforks).
- Compatible con `torch.compile`, exportacion a ONNX y ejecucion con TensorRT en fp16.

## Casos de uso

- Reconstruccion 3D de escenas en tiempo real: con 7,29 ms por conjunto de 8 vistas a 512x640 usando los kernels optimizados, es adecuado para pipelines que necesitan profundidad densa por frame en aplicaciones interactivas o roboticas.
- Escaneo 3D de objetos y espacios: dado un conjunto de fotos con calibracion (por ejemplo, capturas de un escaneo estructurado), el modelo genera mapas de profundidad que se fusionan en nubes de puntos o mallas.
- Digitalizacion de patrimonio arquitectonico: al evaluarse zero-shot en Tanks and Temples y ETH3D, puede usarse en escenas nuevas sin reentrenar, siempre que se disponga de poses.
- Sistemas de navegacion y percepcion robotica: la salida de profundidad y confianza permite construir mapas de ocupacion o evitar obstaculos en plataformas con GPU embebida tipo consumer.
- Procesado por lotes de alta resolucion en servidor: con TensorRT en fp16 a 1536x1024 el modelo tarda 13,1 ms por conjunto; util para pipelines offline de reconstruccion de fotogrametria.
- Investigacion en MVS: como linea base reproducible para comparar metodos de estéreo multivista sobre DTU, con la ventaja de que el checkpoint y los scripts de benchmark estan publicados.
- Integracion en pipelines de analisis de imagen: al exponerse como modulo de PyTorch exportable a ONNX, puede incorporarse en servicios de vision existentes sin reescribir el stack.

## Benchmarks y rendimiento

La model card publica mediciones de velocidad y memoria en una RTX 5060 Ti de 16 GB (sm_120), comparando la implementacion original (fp32 y fp16), el backend `portable`, el backend `kernels`, `torch.compile` y TensorRT.

| Modelo | Entrada | Original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico asignada (MiB) portable / kernels |
|---|---|---|---|---|---|---|
| `patchmatchnet` | 8x512x640 | 71,4 | 45,6 | 7,29 | 9,2x | 280 / 212 |

| Modelo | Entrada | Portable (ms) | torch.compile (ms) | TensorRT fp16 (ms) | Kernels (ms) |
|---|---|---|---|---|---|
| `patchmatchnet` | 1536x1024 | 200 | 175 | 51,0 | 19,0 |
| `patchmatchnet` | 8x512x640 | 45,6 | 39,2 | 13,1 | 7,29 |

| Modo | 480x640 | 720x1280 | 1080x1920 | 12 MP 3000x4000 |
|---|---|---|---|---|
| portable | 43,1 ms / 439 / 522 MiB | 154,4 ms / 1242 / 1534 MiB | 408,6 ms / 2753 / 3346 MiB | OOM |
| kernels | 9,2 ms / 253 / 328 MiB | 24,4 ms / 693 / 942 MiB | 56,7 ms / 1520 / 2016 MiB | 378,6 ms / 8628 / 11332 MiB |

Tiempos de arranque (load / primera llamada): 2,72 s / 0,85 s en original, 0,15 s / 0,76 s en portable y 0,26 s / 0,34 s en kernels (a 1536x1024 en los dos ultimos). La compilacion de `torch.compile` tarda 29,4 s en frio a 1536x1024 y 36,5 s a 8x512x640; el build de ONNX y motor TensorRT tarda 82,1 s y 128 s respectivamente.

En cuanto a precision sobre datasets publicos, la model card incluye una tabla de evaluacion con crops de 640x512 y las 7 vistas mas co-visibles como fuentes, con metricas AbsRel / delta1 sobre pixeles de ground truth (profundidad renderizada desde puntos de luz estructurada) y, para MVS calibrado, error en mm. No obstante, la tabla disponible en la informacion proporcionada esta truncada a partir de la fila del modelo y no se pueden leer sus valores; por tanto, las cifras de precision no se reportan aqui.

## Requisitos de hardware

- VRAM estimada: 280 MiB asignados (350 reservados) para 8x512x640 en portable; 212 / 268 MiB en kernels. A 1536x1024, 994 / 1184 MiB en portable, 558 / 624 MiB en kernels y 1073 / 1106 MiB con TensorRT.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA. El protocolo de medicion usa una RTX 5060 Ti de 16 GB (sm_120).
- Cabe sobradamente en GPU consumer: si, incluso en 8 GB, para resoluciones hasta 1080x1920 con el backend kernels (1520 MiB pico asignada).
- En 12 MP (3000x4000), el backend portable produce OOM y el backend kernels requiere 8628 MiB asignados (11332 reservados), es decir, una GPU de al menos 12-16 GB.
- Opciones de despliegue: PyTorch nativo (backends `portable` y `kernels` de fastforks), `torch.compile`, exportacion ONNX y TensorRT en fp16. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de reconstruccion).
- Latencia: 7,29 ms por conjunto de 8 vistas a 512x640 con kernels y 19,0 ms a 1536x1024; 13,1 ms y 51,0 ms con TensorRT. Throughput exacto en imagenes por segundo: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PatchmatchNet (este) | MVS aprendido con PatchMatch, CNN + FPN | no disponible | HxW >= 5, prueba 8x512x640 | Codigo MIT; pesos sin licencia propia (MIT asumida) | Pesos en GitHub del autor, envoltorio fastforks |
| DepthSplat | MVS neuronal | no disponible | 640x512 (segun protocolo de la model card) | no disponible | no disponible |
| MVSplat | MVS neuronal | no disponible | 640x512 | no disponible | no disponible |
| ReSplat | MVS neuronal | no disponible | 640x512 | no disponible | no disponible |
| MVSAnywhere | MVS neuronal | no disponible | 640x512 | no disponible | no disponible |

Los modelos comparables citados aparecen en la model card como lineas base de evaluacion de precision, pero no se dispone en la informacion proporcionada de sus parametros, licencias ni resultados numericos para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Requiere vistas con pose y calibracion para el modo estandar de MVS; sin ellas, la model card solo afirma que el modelo puede producir camaras y puntos 3D "donde el modelo los predice", sin garantias.
- El repositorio de Hugging Face no aloja pesos: cualquier despliegue depende de descargar `params_000007.ckpt` desde GitHub y verificar el SHA-256.
- La licencia de los pesos no esta declarada de forma separada por los autores; el envoltorio asume MIT a partir del codigo. El dataset DTU no especifica terminos de uso en la informacion disponible, lo que es un caveat para uso comercial.
- La tabla de precision sobre datasets publicos aparece truncada en la informacion proporcionada, por lo que no es posible verificar el rendimiento numerico del checkpoint.
- En resoluciones de 12 MP el backend portable agota memoria (OOM) y el backend kernels exige mas de 8 GiB asignados.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de mapas de profundidad incorrectos en zonas sin textura, oclusiones o superficies especulares, mitigado parcialmente por el mapa de confianza.
- Sesgos: no documentados en la informacion disponible; el entrenamiento con DTU limita la generalizacion a dominios muy distintos (escenas aereas, interiores de gran escala, etc.) sin validacion adicional.
- No se documentan parametros totales ni tamanos de cuantizacion, por lo que no es posible estimar coste de almacenamiento o de inferencia en cuantizaciones distintas de fp16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/patchmatchnet
- Codigo original (PatchmatchNet, Wang et al. 2021): https://github.com/FangjinhuaWang/PatchmatchNet (commit `8dc6cb4`)
- Checkpoint original: https://github.com/FangjinhuaWang/PatchmatchNet/raw/8dc6cb40bdb7053e856598b378425c76a9dcf5e0/checkpoints/params_000007.ckpt
- Licencia del codigo original: https://github.com/FangjinhuaWang/PatchmatchNet/blob/8dc6cb4/LICENSE
- Codigo del envoltorio fastforks: https://github.com/kleinicke/fastforks
- Ficha del modelo en fastforks (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/multiview/models/patchmatchnet/card.toml
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Protocolo de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
