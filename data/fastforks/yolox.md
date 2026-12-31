# fastforks/yolox

## Resumen

`fastforks/yolox` es una integración del detector de objetos YOLOX original de Megvii (Ge et al., 2021) dentro del framework fastforks. Se trata de un detector one-stage anchor-free con arquitectura completamente convolucional (backbone CSPDarknet, cuello PAFPN y cabeza desacoplada) disponible en cinco variantes: tiny, S, M, L y X. El repositorio no aloja pesos: actúa como model card y descarga los checkpoints oficiales de Megvii verificándolos por SHA-256.

El modelo resuelve detección de objetos e instancia (cajas, etiquetas, puntuaciones y máscaras) sobre imágenes RGB de cualquier resolución H×W ≥ 32, con reescalado interno a 640×640 (416×416 en tiny). Su relevancia radica en la optimización del runtime: la implementación portable y el backend de kernels aceleran la inferencia entre 1,9x y 8,9x respecto a la implementación original, con picos de memoria que van de 22 MiB (tiny) a 246 MiB (X) a 800×1344 en fp16.

Los checkpoints se entrenaron sobre COCO 2017 (80 clases) durante 300 epochs desde cero, sin preentrenamiento en ImageNet, y se distribuyen bajo licencia Apache-2.0 con uso comercial permitido según la evidencia recogida en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN one-stage anchor-free (CSPDarknet + PAFPN + cabeza desacoplada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada H×W ≥ 32, múltiplo de 32) |
| Tipos de cuantizacion | fp16 (usado en pruebas); no se detallan otras |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `.pth` (PyTorch); exportable a ONNX y TensorRT según la model card |

## Arquitectura y entrenamiento

YOLOX es un detector one-stage anchor-free con convoluciones en toda la red: backbone CSPDarknet, cuello PAFPN y cabeza desacoplada que predice, por cada celda de los mapas de stride 8/16/32, una caja (centro y tamaño), un objectness y una puntuación por clase; la puntuación final de la celda es objectness × mejor clase, con NMS por clase. El módulo `module()` portable devuelve cajas decodificadas, scores y etiquetas por celda antes de NMS. Se soportan dos backends: `portable` y `kernels` (este último desde `fastforks/kernel-libs`).

Los pesos son los checkpoints oficiales de Megvii entrenados sobre COCO 2017 (train, anotaciones de instancia) durante 300 epochs desde cero, sin preentrenamiento en ImageNet (Ge et al. 2021, sección 2.1). El código está vendorizado desde el repositorio original en el commit `6ddff4824372`, sin dependencia del paquete `yolox`. No se documenta RLHF/DPO ni otros ajustes posteriores al entrenamiento supervisado.

## Capacidades

- Detección de objetos con salida de cajas, etiquetas y puntuaciones por celda.
- Segmentación de instancias (máscaras) según los tags del repositorio.
- Clasificación de 80 clases COCO.
- Entrada de imagen RGB única de cualquier tamaño H×W ≥ 32 (padding a múltiplo de 32).
- NMS por clase sobre las predicciones decodificadas.
- Soporte de dos backends intercambiables: portable y kernels.
- Exportación a ONNX y TensorRT (fp16).
- Compatibilidad con `torch.compile` para aceleración adicional.
- No dispone de tool calling, agentes, capacidades multilingües ni modo thinking.

## Casos de uso

- Videovigilancia en tiempo real: `yolox-s` o `yolox-tiny` a 800×1344 con backend kernels alcanzan 1,51 ms y 1,10 ms por frame respectivamente, lo que permite procesar decenas de cámaras por GPU con picos de memoria de 52–27 MiB.
- Detección en imágenes de alta resolución (hasta 3000×4000): la model card verifica que todas las variantes caben en menos de 1 GiB (0,5–0,7 GiB) con fp16, adecuado para inspección industrial o análisis de satélite.
- Sistemas embebidos y edge: `yolox-tiny` con 22 MiB de pico a 800×1344 y exportación ONNX/TensorRT (0,561 ms por inferencia) permite despliegue en GPUs de bajo consumo o Jetson.
- Pipelines de visión en servidor con vLLM-like batching no aplica, pero sí despliegue con ONNX Runtime o TensorRT: el backend kernels reduce hasta 8,9x el tiempo de inferencia respecto a la implementación original de Megvii.
- Automatización de control de calidad en líneas de producción: `yolox-m` a 2,12 ms por imagen con kernels permite inspeccionar más de 400 imágenes por segundo por GPU.
- Detección en vehículo autónomo o robótica: la latencia de 3,73 ms de `yolox-l` a 800×1344 con kernels encaja en bucles de percepción a 10–30 Hz.
- Segmentación de instancias para análisis de escena: el pipeline devuelve máscaras por instancia junto a las cajas, útil para conteo y seguimiento.

## Benchmarks y rendimiento

La model card publica datos de velocidad y memoria (no de precisión mAP), evaluados en una RTX 5060 Ti 16 GB con fp16.

Detección sintética a 800×1344 (tiempo en ms, memoria en MiB pico):

| Modelo | Original | Portable | Kernels | Speed-up vs original | Memoria portable | Memoria kernels |
|---|---|---|---|---|---|---|
| `yolox-tiny` | 9,79 | 5,20 | 1,10 | 8,9x | 22 / 56 | 27 / 118 |
| `yolox-s` | 10,4 | 5,30 | 1,51 | 6,8x | 46 / 60 | 52 / 100 |
| `yolox-m` | 12,4 | 6,18 | 2,12 | 5,8x | 87 / 112 | 90 / 194 |
| `yolox-l` | 15,1 | 7,96 | 3,73 | 4,0x | 151 / 170 | 151 / 232 |
| `yolox-x` | 17,2 | 11,3 | 5,96 | 2,9x | 246 / 280 | 243 / 340 |

Con `torch.compile` y TensorRT fp16 (mismo input 800×1344):

| Modelo | Portable | compile | TensorRT fp16 | Kernels | Preparación TensorRT |
|---|---|---|---|---|---|
| `yolox-tiny` | 5,20 ms | 2,87 ms | 0,561 ms | 1,10 ms | 23,7 s |
| `yolox-s` | 5,30 ms | 2,95 ms | 1,02 ms | 1,51 ms | 17,2 s |
| `yolox-m` | 6,18 ms | 3,70 ms | 2,03 ms | 2,12 ms | 20,1 s |
| `yolox-l` | 7,96 ms | 6,15 ms | 3,10 ms | 3,73 ms | 21,2 s |
| `yolox-x` | 11,3 ms | 11,3 ms | 5,28 ms | 5,96 ms | 24,1 s |

Resolución máxima verificada (3000×4000, portable fp16): pico de memoria de 0,5 GiB en tiny, s y m; 0,6 GiB en l; 0,7 GiB en x. No se han publicado resultados de benchmarks de precisión (mAP, AP50) en la información disponible.

## Requisitos de hardware

- VRAM muy reducida: entre 22 MiB (tiny) y 246 MiB (X) de pico asignado a 800×1344 en portable fp16; hasta ~280 MiB reservados.
- Cabe en cualquier GPU consumer, incluso de gama baja: los datos reportados usan una RTX 5060 Ti 16 GB, pero los picos de memoria son compatibles con GPUs de 4–8 GB sin problema.
- A 3000×4000 el pico llega a 0,7 GiB (yolox-x), aún apto para GPUs consumer de 8 GB.
- Backends de despliegue: portable (PyTorch), kernels (fastforks/kernel-libs), `torch.compile`, ONNX y TensorRT fp16.
- No está integrado en vLLM, llama.cpp ni Ollama por ser un detector de visión, no un LM.
- Latencia por imagen (800×1344, kernels): 1,10 ms (tiny), 1,51 ms (s), 2,12 ms (m), 3,73 ms (l), 5,96 ms (x). Con TensorRT fp16 la mejor marca es 0,561 ms (tiny).
- Tiempos de carga: 0,15–0,47 s en portable según variante; primera llamada entre 0,13 y 0,45 s.
- Compilación TensorRT: 17,2–24,1 s por modelo en la prueba reportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/yolox` | no disponible | imagen H×W ≥ 32 (640×640 / tiny 416×416) | 1,10–5,96 ms a 800×1344 (kernels) | Apache-2.0 | HF (card) + pesos en Megvii GitHub |
| YOLOX original (Megvii) | no disponible | imagen 640×640 | 9,79–17,2 ms a 800×1344 | Apache-2.0 | GitHub Megvii |
| YOLOv8 (Ultralytics) | no disponible | imagen 640×640 | no disponible en esta búsqueda | AGPL-3.0 / comercial Ultralytics | paquete `ultralytics` |
| Detectron2 (Faster R-CNN) | no disponible | imagen variable | no disponible en esta búsqueda | Apache-2.0 | Facebook AI / MMCV |

## Limitaciones y advertencias

- Solo 80 clases COCO; no hay clases específicas de dominio (personas, vehículos, objetos comunes). Para clases personalizadas hace falta reentrenamiento.
- No se publican métricas de precisión (mAP) en la información proporcionada; no se puede evaluar la calidad de detección frente a alternativas sin consultar los papers originales.
- Tier experimental: la model card marca el modelo como "experimental".
- El repositorio no contiene pesos: requiere descarga desde GitHub de Megvii con verificación SHA-256; en entornos sin salida a internet la instalación falla.
- Nota de licencia: la model card indica que ciertos strings de código original son "research-use package" y recomienda revisarlos antes de otros usos, aunque la licencia principal declarada es Apache-2.0 con uso comercial permitido en la tabla de variantes.
- El tamaño mínimo de entrada es 32×32 con padding a múltiplo de 32; entradas no conformes pueden dar errores o resultados degradados.
- Al ser un detector de visión no soporta idiomas, tool calling, ni razonamiento multi-paso.
- Las pruebas de rendimiento usan una RTX 5060 Ti 16 GB; las cifras pueden variar en otras GPUs, especialmente TensorRT (dependiente de la arquitectura).
- Los archivos de peso originales están alojados en GitHub de Megvii (release 0.1.1rc0); cambios futuros en esos enlaces romperían la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/yolox
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Card TOML: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/detection/models/yolox/card.toml
- Kernels: https://huggingface.co/fastforks/kernel-libs
- YOLOX original: https://github.com/Megvii-BaseDetection/YOLOX (commit `6ddff4824372`)
- Release de pesos: https://github.com/Megvii-BaseDetection/YOLOX/releases/tag/0.1.1rc0
- Licencia original: https://github.com/Megvii-BaseDetection/YOLOX/blob/6ddff4824372906469a7fae2dc3206c7aa4bbaee/LICENSE
