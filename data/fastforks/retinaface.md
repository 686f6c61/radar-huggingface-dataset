# fastforks/retinaface

## Resumen

RetinaFace es un detector de caras de una sola etapa que, además de las cajas delimitadoras, predice cinco puntos clave faciales (ojos, nariz y comisuras de la boca). Este repositorio de `fastforks` empaqueta la implementación de `facexlib` / `Pytorch_Retinaface` (Deng et al., CVPR 2020) como un módulo portátil sin dependencias de `facexlib` ni `torchvision`, con dos variantes de backbone: MobileNet-0.25 y ResNet-50.

El modelo resuelve la detección y localización facial en imágenes de tamaño arbitrario (sin redimensionado previo), lo que lo convierte en el detector habitual de las pipelines de restauración facial CodeFormer y GFPGAN. Su relevancia actual radica en que se ofrece como un componente autocontenido con kernels optimizados y benchmarks reproducibles, manteniendo la precisión del código original.

Es importante señalar que este repositorio es únicamente una model card: no aloja pesos. `fastforks` descarga los pesos de los autores originales y los verifica mediante SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de una etapa: backbone ResNet-50 o MobileNet-0.25, FPN, módulos de contexto SSH y cabezas por ancla (cara, caja, landmarks) en mapas de stride 8/16/32 |
| Parametros totales | No disponible (dos variantes: MobileNet-0.25 y ResNet-50; número exacto no publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de cualquier H x W >= 32, con padding a múltiplo de 32) |
| Tipos de cuantizacion | fp32 y fp16 (soportado con torch.compile y TensorRT en fp16) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | MIT (código y pesos; el paquete original se registra como research-use, revisar antes de otros usos) |
| Formato de pesos | Checkpoints `.pth` (PyTorch) de los autores originales, no alojados en este repo |

Variantes disponibles:

| Variante | Pesos (enlace autor) | SHA-256 (12 hex) | Licencia pesos | Uso comercial |
|---|---|---|---|---|
| `retinaface-mobilenet0.25@1` | `detection_mobilenet0.25_Final.pth` | `2979b33ffafd` | MIT | Sí |
| `retinaface-resnet50@1` | `detection_Resnet50_Final.pth` | `6d1de9c2944f` | MIT | Sí |

## Arquitectura y entrenamiento

RetinaFace es un detector single-stage basado en una red troncal convolucional (ResNet-50 o MobileNet-0.25) seguida de una Feature Pyramid Network (FPN), módulos de contexto SSH (Single Stage Headless) y cabezas independientes por ancla para clasificación de cara, regresión de caja y regresión de landmarks, operando sobre mapas de características con strides 8, 16 y 32. El modelo procesa la imagen completa a su tamaño original (sin redimensionar, como hace `facexlib` por defecto con `use_origin_size=True`), de modo que la entrada puede ser cualquier H x W >= 32 con padding a múltiplo de 32.

El entrenamiento se realizó sobre WIDER FACE (32.000 imágenes, 394.000 caras etiquetadas) con las anotaciones de cinco landmarks de RetinaFace; el backbone ResNet-50 parte de pesos de clasificación de ImageNet. No se especifica en la información disponible el número exacto de tokens ni detalles de RLHF/DPO (no aplica a un detector). La innovación técnica destacable en este empaquetado es la portabilidad: `module()` expone los mapas crudos de las cabezas (la decodificación de anclas y el NMS quedan fuera), con backends `portable` y `kernels` optimizados.

## Capacidades

- Detección de caras en imágenes de tamaño arbitrario (cualquier H x W >= 32, con padding a múltiplo de 32).
- Predicción de caja delimitadora y puntuación de confianza por cara.
- Predicción de cinco puntos clave faciales (ojos, nariz, comisuras de la boca) con puntuaciones de confianza.
- Salidas: `keypoints`, `keypoint_scores`, `boxes`, `scores`.
- Entrada: una imagen RGB y una caja por persona.
- Backends: `portable` y `kernels` (este último con kernels CUDA optimizados).
- Soporte de `torch.compile` y exportación a TensorRT (fp16).
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües (es un modelo puramente de visión).

## Casos de uso

- Pipelines de restauración facial (CodeFormer / GFPGAN): RetinaFace actúa como detector previo que localiza las caras y sus landmarks, alimentando el recorte alineado que necesita el modelo de restauración.
- Anonimización y privacidad en vídeo: detección de caras en frames de vídeo para aplicar desenfoque o pixelado antes de publicar material, usando la variante MobileNet-0.25 por su baja latencia.
- Análisis de audiencia y métricas de aforo: conteo y localización de caras en imágenes de eventos o retails, aprovechando la salida de cajas y puntuaciones.
- Control de calidad en aplicaciones de foto: verificación de que existe una cara bien encuadrada y con landmarks visibles antes de aplicar filtros o recortes automáticos.
- Etiquetado automático de datasets: generación de anotaciones preliminares de caras y landmarks sobre grandes volúmenes de imágenes para su posterior revisión humana.
- Sistemas de alineación facial para reconocimiento: los cinco landmarks permiten calcular la transformación afín para alinear la cara antes de pasarla a un modelo de reconocimiento o verificación.
- Procesamiento en tiempo real en GPU de consumo: la variante MobileNet-0.25 procesa 1080x1920 en 2,74 ms con el backend `kernels`, apta para flujos de vídeo a alta tasa de fotogramas.

## Benchmarks y rendimiento

Precisión en WIDER FACE val (cada 4ª imagen, 807 imágenes; umbral de score 0,02 y NMS IoU 0,45; AP a IoU 0,5 en easy / medium / hard):

| Variante | Original fp32 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|
| `retinaface-resnet50` | 0,954 / 0,939 / 0,841 | 0,954 / 0,939 / 0,840 | 0,954 / 0,940 / 0,841 | 0,954 / 0,939 / 0,840 |
| `retinaface-mobilenet0.25` | 0,905 / 0,882 / 0,741 | 0,905 / 0,882 / 0,740 | 0,905 / 0,882 / 0,741 | 0,905 / 0,883 / 0,741 |

Velocidad y memoria (pose sintético, 1080x1920, RTX 5060 Ti 16 GB):

| Modelo | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB alloc/reserved) |
|---|---|---|---|---|---|---|
| `retinaface-mobilenet0.25` | 75,9 | 77,4 | 3,44 | 2,74 | 27,7x | 86 / 108 |
| `retinaface-resnet50` | 81,0 | 79,4 | 24,3 | 11,7 | 6,8x | 405 / 504 |

`torch.compile` y TensorRT (1080x1920):

| Modelo | Portable (ms) | Compile (ms) | TensorRT fp16 (ms, solo red) | Kernels (ms) |
|---|---|---|---|---|
| `retinaface-mobilenet0.25` | 3,44 | 2,16 | 0,982 | 2,74 |
| `retinaface-resnet50` | 24,3 | 16,5 | 9,10 | 11,7 |

Tamaño de entrada máximo probado (portable, fp16, RTX 5060 Ti 16 GB): 3000x4000 con 0,5 GiB pico asignado para MobileNet-0.25 y 1,6 GiB pico asignado (1,8 reservado) para ResNet-50.

## Requisitos de hardware

- VRAM estimada: 86 MiB (MobileNet-0.25) y 405 MiB (ResNet-50) en memoria pico asignada para 1080x1920 en fp16; hasta 0,5 GiB y 1,6 GiB respectivamente para imágenes de 3000x4000.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; los benchmarks se midieron en RTX 5060 Ti 16 GB (sm_120). No se publican datos para A100, H100 u otras.
- Cabe en GPU de consumo: sí, ambas variantes caben ampliamente en GPUs de consumo (el pico asignado es inferior a 0,5 GiB en resolución 1080x1920 para MobileNet-0.25 y de ~0,4 GiB para ResNet-50).
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (kernels CUDA de fastforks), `torch.compile` y exportación a ONNX + TensorRT. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un detector de visión).
- Latencia y throughput: 2,74 ms (MobileNet-0.25, kernels) y 11,7 ms (ResNet-50, kernels) por imagen 1080x1920 en RTX 5060 Ti. Tiempos de carga: 0,71 s (portable) y 1,49-1,55 s (kernels); primera llamada: 0,06-0,10 s (kernels) y 0,11-0,68 s (portable).

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Contexto/entrada | Precisión WIDER FACE (easy/medium/hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RetinaFace (fastforks) MobileNet-0.25 | Detector de caras + 5 landmarks | MobileNet-0.25 | Cualquier H x W >= 32 | 0,905 / 0,882 / 0,741 | MIT | Pesos en facexlib releases |
| RetinaFace (fastforks) ResNet-50 | Detector de caras + 5 landmarks | ResNet-50 | Cualquier H x W >= 32 | 0,954 / 0,939 / 0,841 | MIT | Pesos en facexlib releases |
| Otras alternativas (p. ej. MTCNN, SCRFD, YOLO-face) | Detectores de caras | No disponible | No disponible | No disponible en la información proporcionada | No disponible | No disponible |

No se han publicado en la información disponible datos de benchmarks comparativos frente a otros detectores de caras como MTCNN, SCRFD o YOLO-face; la única comparación disponible es contra el código original de RetinaFace (paridad de precisión y aceleración de velocidad).

## Limitaciones y advertencias

- Este repositorio no contiene pesos: es solo una model card y requiere descargar los checkpoints de los enlaces de los autores y verificar el SHA-256.
- El paquete original (`facexlib`) se registra como research-use; aunque la licencia del código y los pesos es MIT, conviene revisar las cadenas de licencia originales antes de usos distintos.
- Riesgo de falsos positivos y negativos en caras pequeñas, ocluidas o en condiciones de baja iluminación; la precisión cae notablemente en el subconjunto hard de WIDER FACE (0,741 en MobileNet-0.25).
- La decodificación de anclas y el NMS quedan fuera del módulo `module()`, por lo que el usuario debe implementarlos o usar la pipeline completa.
- No es un modelo generativo: no tiene capacidades de texto, tool calling ni agentes; su uso está limitado a visión.
- Los benchmarks de velocidad se midieron exclusivamente en una RTX 5060 Ti 16 GB; el rendimiento en otras GPUs puede variar.
- El modelo está entrenado principalmente con caras humanas frontales o semi-frontales; no se documenta comportamiento en perfiles extremos ni en otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/retinaface
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Kernels de fastforks: https://huggingface.co/fastforks/kernels
- Código original facexlib (commit `260620ae9399`): https://github.com/xinntao/facexlib
- Pesos MobileNet-0.25: https://github.com/xinntao/facexlib/releases/download/v0.1.0/detection_mobilenet0.25_Final.pth
- Pesos ResNet-50: https://github.com/xinntao/facexlib/releases/download/v0.1.0/detection_Resnet50_Final.pth
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Card TOML con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/pose/models/retinaface/card.toml
- Evidencia de licencia: https://github.com/xinntao/facexlib/blob/260620ae93990a300f4b16448df9bb459f1caba9/README.md
