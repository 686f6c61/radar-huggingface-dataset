# litert-community/real-esrgan-x4v3-litert

## Resumen

Real-ESRGAN General x4v3 LiteRT es una reescritura del modelo de superresolucion Real-ESRGAN `realesr-general-x4v3` (arquitectura SRVGGNetCompact, aproximadamente 1,2 millones de parametros) publicada por el proyecto litert-community en formato `.tflite` nativo para GPU. Realiza un aumento de escala x4 de imagenes del mundo real: recibe parches de 128x128 pixeles y devuelve 512x512, con pesos en FP16 que ocupan 3,5 MB. Es relevante porque la conversion habitual de esta red no es aceptada por los delegados GPU de LiteRT: PReLU se baja a `GREATER`+`SELECT`+`MUL` y PixelShuffle a un reshape de mas de cuatro dimensiones. Esta version reescribe ambas operaciones para lograr residencia completa en GPU.

La reescritura sustituye PReLU por `relu(x) - a*relu(-x)` y PixelShuffle por una convolucion transpuesta one-hot con stride 4 seguida de convolucion 2D, de modo que el grafo no contiene GATHER, SELECT, TopK, Cast ni tensores de mas de cuatro dimensiones. El resultado se ha verificado en un Pixel 8a con 211/211 nodos en el acelerador GPU de LiteRT CompiledModel y una correlacion de aproximadamente 0,995 frente a la referencia CPU/PyTorch.

El modelo tambien se ejecuta sin reconversion en la NPU Hexagon de Qualcomm mediante compilacion en dispositivo y cacheo del artefacto resultante, lo que reduce la latencia de inferencia a unos 10 ms por parche frente a 14 ms en la GPU Adreno de un Galaxy S26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SRVGGNetCompact (CNN pura, reescrita para LiteRT) |
| Parametros totales | ~1,2 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; entrada fija de 128x128) |
| Tipos de cuantizacion | FP16 (sin cuantizacion int8; la card indica que no es necesaria para NPU) |
| Idiomas soportados | No disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | `.tflite` (LiteRT / TFLite, FP16) |

## Arquitectura y entrenamiento

El modelo es una red convolucional compacta SRVGGNetCompact con alrededor de 1,2 millones de parametros, disenada para superresolucion x4. La adaptacion para LiteRT redefine dos operaciones incompatibles con el delegado GPU: PReLU se implementa como combinacion de ReLU, multiplicacion y resta con coeficiente por canal, y PixelShuffle(4) se implementa con una convolucion transpuesta one-hot de stride 4 (ZeroStuffConvT) equivalente a un zero-stuffing con vecino mas cercano seguido de convolucion 2D. La correlacion entre el grafo reescrito y el original es de 1,000000.

Los pesos originales de `realesr-general-x4v3` fueron entrenados por los autores de Real-ESRGAN sobre conjuntos publicos de superresolucion (DIV2K, Flickr2K y OST) junto con un pipeline de degradacion sintetica de alto orden. Esta version no modifica los pesos: solo reescribe el grafo de operaciones para permitir la ejecucion completa en GPU. No se ha utilizadoinformacion adicional ni datos privados, y el modelo no detecta ni reconoce caras, identidades u otros atributos personales; unicamente reconstruye pixeles.

## Capacidades

- Superresolucion x4 de imagenes del mundo real en un unico paso (128x128 a 512x512).
- Entrada NHWC (1x128x128x3) RGB en rango 0-1; salida NCHW (1x3x512x512) RGB en rango 0-1.
- Residencia total en GPU en LiteRT CompiledModel (211/211 nodos) y en el delegado OpenCL clasico de TFLite (210/210 nodos).
- Ejecucion en NPU Hexagon de Qualcomm (v73, v75, v79, v81 segun chipset) con compilacion en dispositivo y cacheado del artefacto compilado.
- Entrada de imagen por mosaicos: las imagenes grandes se procesan dividiendolas en parches de 128x128.
- No soporta texto, codigo, tool calling, agentes ni modalidades distintas de imagen a imagen.
- No detecta ni procesa atributos personales (caras, identidades).

## Casos de uso

- Restauracion de fotografias de baja resolucion en aplicaciones moviles: el modelo procesa parches de 128x128 en aproximadamente 10 ms en NPU, lo que permite reconstruir una imagen de 1024x1024 en poco mas de un segundo con una unica pasada.
- Mejora de miniaturas y vistas previas en galerias locales: al ejecutarse completamente en GPU y necesitar solo 3,5 MB de pesos, puede integrarse como paso opcional al mostrar imagenes almacenadas a baja resolucion.
- Superresolucion en pipelines de preprocesado para modelos de vision: ampliar recortes pequenos antes de pasarlos a un detector o clasificador aumenta la resolucion efectiva de la region de interes sin subir la carga de red en el dispositivo.
- Mejora de frames de video capturados con camaras de baja resolucion: al ser un modelo por imagen sin dependencia temporal, se aplica frame a frame con los mosaicos correspondientes.
- Reconversion de contenido en navegador o escritorio mediante LiteRT: la misma rutina de Python con `ai_edge_litert.interpreter` sirve para tareas por lotes en escritorio sin cambios en el grafo.
- despliegue en dispositivos embebidos Android con NPU Qualcomm: la compilacion en dispositivo y el cacheo del artefacto permiten cargar el modelo en 102 ms tras el primer arranque, con latencia de 10,26 ms por parche.

## Benchmarks y rendimiento

Rendimiento medido por el autor. No se publican metricas de calidad de reconstruccion (PSNR, SSIM, LPIPS) en la informacion disponible.

LiteRT CompiledModel en Pixel 8a (Tensor G3, Android 16):

| Runtime | Backend | Nodos en GPU |
|---|---|---|
| LiteRT `CompiledModel` (`LITERT_CL`) | GPU | 211 / 211 |
| TFLite `benchmark_model` (`TfLiteGpuDelegateV2`, OpenCL) | GPU | 210 / 210 |
| TFLite `benchmark_model` (XNNPACK, 4 hilos) | CPU | No aplica |

Samsung Galaxy S26 (Snapdragon 8 Elite Gen 5, SM8850, Hexagon v81), LiteRT CompiledModel 2.2.0, 5 ejecuciones de calentamiento y 50 cronometradas:

| Unidad de computo | Inferencia (mediana / minima) | Carga | Start headroom |
|---|---|---|---|
| NPU (Hexagon), primera ejecucion | 10,12 ms / 10,04 ms | 2906 ms | 0,58 |
| NPU (Hexagon), cacheada | 10,26 ms / 10,07 ms | 102 ms | 0,59 |
| GPU (Adreno) | 14,07 ms / 13,59 ms | 407 ms | 0,59 |

La NPU es aproximadamente 1,4 veces mas rapida en inferencia y 4,0 veces mas rapida en carga tras la primera compilacion.

## Requisitos de hardware

- Pesos de 3,5 MB en FP16; el modelo cabe en la memoria de practicamente cualquier GPU movil o de escritorio.
- Backends soportados: LiteRT CompiledModel con acelerador GPU (`LITERT_CL`), delegado OpenCL `TfLiteGpuDelegateV2`, XNNPACK en CPU y NPU Hexagon de Qualcomm (runtime `libLiteRtDispatch_Qualcomm.so`, `libLiteRtCompilerPlugin_Qualcomm.so` y librerias QAIRT `libQnnHtp.so`, `libQnnSystem.so`, `libQnnHtpV81Stub.so`, `libQnnHtpV81Skel.so`, `libQnnHtpPrepare.so`, `libQnnIr.so`, `libQnnSaver.so`).
- NPU compatible por version de Hexagon: SM8550 (v73), SM8650 (v75), SM8750 (v79) y SM8850 (v81).
- Ninguna de las librerias de NPU se distribuye desde el repositorio; proceden de los assets de `google-ai-edge/LiteRT` y del SDK QAIRT de Qualcomm.
- Latencia por parche: 10,26 ms en NPU Hexagon v81 (Galaxy S26) y 14,07 ms en GPU Adreno. Carga del modelo: 102 ms cacheada en NPU, 407 ms en GPU.
- Google recomienda medir con la herramienta `benchmark_model` de LiteRT/TFLite (`ai.google.dev/edge/litert/models/measurement`).

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| real-esrgan-x4v3-litert (este) | ~1,2 M | x4 (128 a 512) | `.tflite` FP16, GPU/NPU movil | BSD-3-Clause | Grafo reescrito para residencia GPU; 3,5 MB |
| realesr-general-x4v3 original (Real-ESRGAN) | ~1,2 M | x4 | PyTorch (`.pth`) | BSD-3-Clause | Mismo modelo base; operaciones PReLU/PixelShuffle sin adaptar a delegados GPU |
| realesr-general-x4v3 onnx | ~1,2 M | x4 | ONNX | BSD-3-Clause | Conversion estandar; no disponible en la informacion proporcionada |

Los datos de otros formatos y de rendimiento comparado fuera de este LiteRT no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo amplia pixeles: no detecta ni reconoce caras, identidades ni atributos personales, y no debe emplearse para identificacion.
- Riesgo de artefactos o alucinacion de detalle: como toda red de superresolucion generativa, puede inventar texturas plausibles que no estaban en la imagen original.
- Entrada fija de 128x128: cualquier imagen mayor debe dividirse en mosaicos sin datos de contexto entre parches, lo que puede producir discontinuidades en las fronteras.
- Discrepancia de layout: la entrada es NHWC y la salida NCHW; hay que transponer antes de interpretar la imagen resultante.
- El rango de valores es 0-1 y se recomienda recortar la salida a [0, 1] antes de convertir a entero de 8 bits.
- El modelo es solo de imagen; no ofrece generacion de texto, codigo, tool calling, agentes ni multilingueismo.
- Licencia BSD-3-Clause: permite uso comercial con obligacion de incluir el aviso de copyright, la lista de condiciones y la clausula de exencion.
- Para la NPU Hexagon hay que aportar las librerias de Qualcomm y de LiteRT no incluidas en el repositorio y elegir el binario segun la version de Hexagon del dispositivo; si coincide mal puede fallar la compilacion en el dispositivo.
- El coste de primera compilacion en NPU es alto (2906 ms en el dispositivo probado); solo es amortizable con carga cacheada.
- No se han publicado metricas de calidad de reconstruccion (PSNR, SSIM), por lo que no hay una referencia objetiva de fidelidad del detalle generado.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/real-esrgan-x4v3-litert
- Ejemplos de LiteRT (aplicacion Android y script de conversion `litert_torch`, `compiled_model_api/super_resolution`): https://github.com/google-ai-edge/litert-samples
- LiteRT (releases con `litert_npu_runtime_libraries_jit.zip`): https://github.com/google-ai-edge/LiteRT/releases
- Herramienta de medicion LiteRT/TFLite: https://ai.google.dev/edge/litert/models/measurement
- Repositorio original de Real-ESRGAN: no disponible en la informacion proporcionada.
