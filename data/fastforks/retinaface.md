# fastforks/retinaface

## Resumen

RetinaFace es un detector de rostros de una sola etapa que incorpora la regresión de cinco puntos clave faciales (ojos, nariz y comisuras de la boca) junto a las cajas delimitadoras y las puntuaciones de confianza. Este repositorio, mantenido por fastforks, empaqueta la implementación de facexlib 0.3.0 del modelo original de Deng et al. (CVPR 2020), que es el detector empleado en las tuberías de restauración facial CodeFormer y GFPGAN.

El modelo se ofrece en dos variantes de backbone, ResNet-50 y MobileNet-0.25, con una FPN de pirámide de rasgos, módulos de contexto SSH y cabezas independientes por ancla para rostro, caja y puntos clave sobre los mapas de stride 8, 16 y 32. Acepta la imagen completa a su tamaño original (sin redimensionado) con dimensiones mínimas de 32 píxeles en cada eje, redondeadas a múltiplos de 32.

La relevancia de este repositorio radica en su enfoque de distribución: la model card no aloja los pesos, sino que fastforks los descarga desde los enlaces oficiales de facexlib y verifica su integridad con SHA-256. Además, el paquete elimina la dependencia de facexlib y torchvision, ofreciendo dos backends (`portable` y `kernels`) con ganancias medidas de hasta 46,4x respecto al código original en una RTX 5060 Ti de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector single-stage: backbone ResNet-50 o MobileNet-0.25 + FPN + modulos SSH + cabezas por ancla (rostro, caja y landmarks) en stride 8/16/32 |
| Parametros totales | no disponible (dos variantes: ResNet-50 y MobileNet-0.25) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada H x W >= 32, redondeada a multiplo de 32; probado hasta 3000x4000) |
| Tipos de cuantizacion | fp16 y fp32; soporte de torch.compile y TensorRT (fp16) |
| Idiomas soportados | no disponible |
| Licencia | MIT (codigo y pesos de facexlib) |
| Formato de pesos | no disponible en la model card (los enlaces apuntan a `.pth` de PyTorch) |

## Arquitectura y entrenamiento

RetinaFace es un detector de una sola etapa con estructura de red piramidal. La columna vertebral extrae características en múltiples escalas que alimentan una FPN; sobre los mapas de stride 8, 16 y 32 se aplican módulos de contexto SSH y cabezas independientes por ancla que predicen presencia de rostro, coordenadas de caja y cinco puntos clave faciales. La implementación integrada adopta el comportamiento por defecto de facexlib (`use_origin_size=True`): la imagen se procesa a su resolución nativa sin redimensionar, y la decodificación de anclas y el NMS (supresión de no máximos) se delegan fuera del módulo portable.

El modelo se entrenó con el conjunto WIDER FACE, que contiene unas 32.000 imágenes y 394.000 rostros anotados con los cinco puntos clave de RetinaFace. El backbone ResNet-50 parte de pesos de clasificación ImageNet. La model card no describe el uso de RLHF ni DPO, dado que es un modelo discriminativo de visión y no un modelo generativo de lenguaje.

## Capacidades

- Detección de rostros con caja delimitadora y puntuación de confianza por cada cara detectada.
- Regresión de cinco puntos clave faciales (dos ojos, nariz y dos comisuras de la boca) con puntuación por punto clave.
- Procesamiento a tamaño original de la imagen, sin redimensionado, apto para entradas de alta resolución (hasta 3000x4000 probado).
- Salidas estructuradas: `keypoints`, `keypoint_scores`, `boxes`, `scores`.
- Integración en la tubería de restauración facial CodeFormer / GFPGAN como detector de rostros.
- Dos backends de ejecución: `portable` y `kernels`.
- Compatible con `torch.compile` y TensorRT (fp16).
- No soporta generacion de texto, razonamiento, codigo ni tool calling: es un modelo puramente de vision.

## Casos de uso

- Detección de rostros en aplicaciones de videollamada: el modelo procesa la imagen a su tamaño original y su variante MobileNet-0.25 tarda 3,6 ms en 480x640 (portable), adecuada para tiempo real en GPU de consumo.
- Pipeline de restauración facial: es el detector nativo de CodeFormer y GFPGAN, por lo que se emplea para localizar y alinear rostros antes de la restauración.
- Análisis biométrico y reconocimiento previo: los cinco puntos clave (ojos, nariz, boca) permiten alinear rostros para sistemas de reconocimiento o estimación de pose facial.
- Indexado de acervos fotográficos: detecta y localiza rostros en imágenes de alta resolución (hasta 3000x4000 con 1,6 GiB de memoria pico en ResNet-50) sin redimensionar.
- Anonimización de imágenes: las cajas y landmarks facilitan el recorte o desenfoque automático de rostros en bases de datos.
- Producción con TensorRT: la variante MobileNet-0.25 alcanza 0,982 ms en 1080x1920 (solo red) en RTX 5060 Ti, adecuada para sistemas de alta concurrencia.
- Investigación sobre detección facial: al reproducir exactamente el modelo de facexlib con SHA-256 verificado, sirve como base reproducible para comparativas de rendimiento.

## Benchmarks y rendimiento

Tiempos y memoria medidos en RTX 5060 Ti 16 GB (sm_120), entrada sintética 1080x1920:

| Variante | fp32 original (ms) | portable fp16 (ms) | kernels (ms) | Aceleracion kernels vs original | Memoria pico portable (MiB, alloc/reserv) |
|---|---|---|---|---|---|
| retinaface-mobilenet0.25 | 75,9 | 3,68 | 1,64 | 46,4x | 84 / 108 |
| retinaface-resnet50 | 81,0 | 22,6 | 10,2 | 7,8x | 301 / 382 |

Rendimiento fijo por resolucion (tiempo ms / memoria pico alloc / reserv en MiB):

| Variante | Modo | 480x640 | 1080x1920 |
|---|---|---|---|
| retinaface-mobilenet0.25 | portable | 3,6 / 15 / 28 | 3,6 / 86 / 118 |
| retinaface-mobilenet0.25 | kernels | 3,0 / 18 / 28 | 3,0 / 106 / 130 |
| retinaface-resnet50 | portable | 5,0 / 198 / 224 | 23,9 / 413 / 466 |
| retinaface-resnet50 | kernels | 3,2 / 195 / 224 | 11,2 / 386 / 482 |

Con torch.compile y TensorRT en 1080x1920: MobileNet-0.25 alcanza 2,16 ms con compile y 0,982 ms con TensorRT (solo red); ResNet-50 alcanza 16,5 ms con compile y 9,10 ms con TensorRT. El coste de preparacion es de 8,87 s (compile) y 53,5 s (ONNX + engine) para MobileNet-0.25; 9,56 s y 20,4 s para ResNet-50.

No se han publicado resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible. La seccion de accuracy de la model card aparece truncada en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en fp16: 0,5 GiB pico para MobileNet-0.25 y 1,6 GiB para ResNet-50 a 3000x4000; 86-108 MiB y 301-482 MiB respectivamente a 1080x1920.
- GPU de referencia: las mediciones se realizaron en una RTX 5060 Ti de 16 GB (sm_120).
- Cabe en GPU de consumo: si, ambas variantes caben holgadamente en cualquier GPU de consumo actual (por debajo de 2 GiB en el peor caso probado).
- Despliegue: dos backends propios de fastforks (`portable` y `kernels`), `torch.compile` y TensorRT (fp16); no se indica soporte de vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia: MobileNet-0.25 a 1080x1920 tarda 1,64 ms (kernels) y 0,982 ms (TensorRT red); ResNet-50 tarda 10,2 ms (kernels) y 9,10 ms (TensorRT red). Carga inicial entre 0,13 y 0,73 s segun variante y backend.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetinaFace (fastforks) | Detector facial + landmarks | ResNet-50 / MobileNet-0.25 | Tamaño original (>=32) | MIT | Pesos en facexlib, verificados con SHA-256 |
| RetinaFace (original, Deng et al.) | Detector facial + landmarks | ResNet-50 / MobileNet-0.25 | Tamaño original | MIT (facexlib) / investigacion | GitHub xinntao/facexlib |
| MTCNN | Detector facial + landmarks | CNN en cascada | Redimensionado | MIT | Implementaciones multiples |
| BlazeFace | Detector facial + 6 landmarks | MobileNet-like ligero | Redimensionado | Apache-2.0 (MediaPipe) | MediaPipe |

Datos comparativos de parametros, contexto o benchmarks de los modelos alternativos: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de vision: no procesa lenguaje, no genera texto ni codigo y no aplica a tareas de NLP.
- La model card advierte de que el paquete original es de uso de investigacion; conviene revisar los terminos antes de otros usos, aunque la licencia declarada sea MIT.
- No se alojan pesos en el repositorio de Hugging Face: dependes de los enlaces externos de facexlib y de la verificacion SHA-256.
- La seccion de accuracy sobre datasets publicos aparece truncada en la informacion disponible, por lo que no se pueden citar cifras de AP.
- La decodificacion de anclas y el NMS se realizan fuera del modulo `module()`: un uso incorrecto de ese modulo produce salidas crudas no interpretables.
- La licencia de los datos de entrenamiento (WIDER FACE) no se detalla en la model card; conviene comprobar restricciones si el caso de uso es sensible.
- Sesgos conocidos y riesgo de alucinacion no aplican o no estan documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/retinaface
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernel-libs
- Codigo original facexlib: https://github.com/xinntao/facexlib (commit `260620ae9399`)
- Pesos MobileNet-0.25: https://github.com/xinntao/facexlib/releases/download/v0.1.0/detection_mobilenet0.25_Final.pth
- Pesos ResNet-50: https://github.com/xinntao/facexlib/releases/download/v0.1.0/detection_Resnet50_Final.pth
- Benchmark y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero card.toml: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/pose/models/retinaface/card.toml
