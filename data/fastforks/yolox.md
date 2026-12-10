# fastforks/yolox

## Resumen

YOLOX es un detector de objetos de una etapa (one-stage) y sin anclas (anchor-free) publicado por Megvii (Ge et al., 2021). Este repositorio, `fastforks/yolox`, no contiene pesos propios: es una model card que documenta la integración de los checkpoints oficiales de YOLOX (variantes tiny, S, M, L y X) en la librería fastforks, con verificación de integridad mediante SHA-256 y dos backends de ejecución (`portable` y `kernels`). La arquitectura es puramente convolucional: backbone CSPDarknet, cuello PAFPN y cabeza desacoplada que predice, por cada celda de los mapas de stride 8/16/32, una caja (centro y tamaño), una puntuación de objectness y una puntuación por clase.

El modelo resuelve detección de objetos sobre imágenes RGB con 80 clases del dataset COCO 2017, y la card menciona también salida de máscaras de instancia (instance segmentation). El interés actual de este repositorio no está en el modelo en sí (es una arquitectura de 2021), sino en la infraestructura que lo envuelve: kernels optimizados en CUDA, comparativas de latencia frente a torch.compile y TensorRT, y mediciones de memoria pico en una GPU consumer (RTX 5060 Ti de 16 GB). Es una pieza útil para quien quiera desplegar detección clásica con aceleración específica sin depender del paquete original de YOLOX.

El tamaño del repositorio es mínimo (12 descargas, 0 likes) y su estado se declara explícitamente como "experimental". La licencia del código y de los pesos es Apache-2.0, lo que permite uso comercial según la propia tabla de variantes de la card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN one-stage anchor-free: CSPDarknet (backbone) + PAFPN (cuello) + cabeza desacoplada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (la card solo documenta fp16 y fp32 en sus benchmarks) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (código y pesos, según la tabla de variantes) |
| Formato de pesos | `.pth` (PyTorch); los pesos no se alojan en el repo, se descargan desde los releases de Megvii |

## Arquitectura y entrenamiento

YOLOX sigue un diseño totalmente convolucional de una etapa. El backbone CSPDarknet extrae características multiescala; el cuello PAFPN las fusiona; y la cabeza desacoplada separa la predicción de clasificación de la de localización, algo que en YOLOX sustituye a la cabeza acoplada de versiones anteriores. Para cada celda de los mapas de stride 8, 16 y 32 se predicen centro y tamaño de caja, objectness y una puntuación por clase; la puntuación final de una celda es el producto de objectness por la mejor clase, y el postprocesado aplica NMS por clase. La entrada se ajusta a 640×640 (416×416 en la variante tiny); en la implementación de fastforks se admite cualquier resolución H×W ≥ 32, con padding a múltiplo de 32.

El entrenamiento documentado es el de los autores originales: COCO 2017 train con anotaciones de instancia, 300 épocas desde cero y sin preentrenamiento en ImageNet (Ge et al. 2021, sección 2.1). No se detalla en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un detector. La innovación técnica relevante de este repositorio concreto es la integración de kernels propios para el backend `kernels`, que según las mediciones de la card acelera la inferencia entre 2,3× y 5,5× respecto al código original y entre 1,5× y 2,9× respecto al backend `portable`.

## Capacidades

- Detección de objetos en imágenes RGB con 80 clases del dataset COCO.
- Salida de cajas delimitadoras, etiquetas de clase y puntuaciones de confianza por celda (antes de NMS).
- Salida de máscaras de instancia según la descripción de la card (instance segmentation), aunque la pipeline declarada es `object-detection`.
- Procesamiento de imágenes de resolución arbitraria (H×W ≥ 32, múltiplo de 32 tras padding), con pruebas documentadas hasta 3000×4000 píxeles.
- Dos backends de ejecución: `portable` (PyTorch) y `kernels` (kernels CUDA propios).
- Compatibilidad con exportación a ONNX y construcción de motores TensorRT (fp16) según los benchmarks de la card.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- **Vigilancia y análisis de vídeo en tiempo real**: la variante `yolox-tiny` con el backend `kernels` procesa una imagen de 800×1344 en 1,79 ms, lo que permite mantener decenas de FPS por stream en una GPU consumer y desplegar múltiples cámaras en un solo servidor.
- **Inspección industrial en línea de producción**: `yolox-s` o `yolox-m` con TensorRT fp16 alcanzan 1,02 ms y 2,03 ms por imagen respectivamente, suficiente para inspección a alta cadencia en cintas transportadoras.
- **Análisis de imágenes de alta resolución (satélite, drones, microscopía)**: la card documenta ejecución estable a 3000×4000 con menos de 1 GiB de memoria pico en todas las variantes, lo que permite procesar imágenes grandes sin trocear en exceso.
- **Sistemas embebidos y edge computing**: `yolox-tiny` ocupa 22 MiB de memoria pico asignada con el backend `portable`, un perfil adecuado para dispositivos con recursos limitados tras exportación a ONNX/TensorRT.
- **Preetiquetado en pipelines de anotación**: el detector puede generar cajas y puntuaciones preliminares sobre grandes volúmenes de imágenes para que anotadores humanos las revisen, reduciendo el coste de etiquetado.
- **Detección de personas y objetos en aplicaciones de movilidad o retail**: las 80 clases COCO cubren personas, vehículos y objetos cotidianos, lo que permite prototipar analítica de aforo o inventario sin entrenamiento adicional.
- **Módulo de percepción en robótica**: el bajo consumo de memoria y la latencia de milisegundos permiten integrar el detector en bucles de control donde el presupuesto temporal por frame es ajustado.

## Benchmarks y rendimiento

La información proporcionada no incluye métricas de precisión (mAP) sobre COCO; solo se documentan latencia, memoria y tiempos de arranque medidos en una RTX 5060 Ti de 16 GB (sm_120) con entrada 800×1344.

Detección sintética, tiempo en ms y memoria pico (MiB, asignada/reservada):

| Modelo | Original | Portable | Kernels | Aceleración kernels vs original | Memoria portable |
|---|---|---|---|---|---|
| yolox-l | 15,1 | 7,66 | 5,02 | 3,0× | 151 / 170 |
| yolox-m | 12,4 | 6,03 | 3,44 | 3,6× | 87 / 112 |
| yolox-s | 10,4 | 5,27 | 2,43 | 4,3× | 46 / 60 |
| yolox-tiny | 9,79 | 5,25 | 1,79 | 5,5× | 22 / 56 |
| yolox-x | 17,2 | 11,6 | 7,56 | 2,3× | 246 / 280 |

Comparativa con torch.compile y TensorRT (fp16, entrada 800×1344, tiempo en ms):

| Modelo | Portable | torch.compile | TensorRT fp16 | Kernels |
|---|---|---|---|---|
| yolox-l | 7,66 | 6,15 | 3,10 | 5,02 |
| yolox-m | 6,03 | 3,70 | 2,03 | 3,44 |
| yolox-s | 5,27 | 2,95 | 1,02 | 2,43 |
| yolox-tiny | 5,25 | 2,87 | 0,561 | 1,79 |
| yolox-x | 11,6 | 11,3 | 5,28 | 7,56 |

## Requisitos de hardware

- **VRAM estimada**: entre 22 MiB (`yolox-tiny`, backend portable) y 246 MiB (`yolox-x`, backend portable) de memoria pico asignada para entrada 800×1344; con 3000×4000 la card reporta entre 0,5 y 0,7 GiB pico según variante.
- **GPU recomendadas**: cualquier GPU NVIDIA con soporte CUDA; las mediciones se hicieron en una RTX 5060 Ti de 16 GB (sm_120). Para TensorRT se recomienda fp16.
- **GPU consumer**: todas las variantes caben holgadamente en GPUs consumer, incluidas las de gama baja con al menos 1-2 GB de VRAM.
- **Opciones de despliegue**: backends propios `portable` y `kernels` de fastforks; exportación a ONNX y motores TensorRT; integración con PyTorch (`torch.compile` documentado). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un detector.
- **Latencia**: desde 0,561 ms (`yolox-tiny` con TensorRT) hasta 5,28 ms (`yolox-x` con TensorRT) por imagen de 800×1344. El tiempo de carga del modelo oscila entre 0,15 s y 1,58 s según variante y backend; la primera llamada puede tardar hasta 1,35 s con el backend portable.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de precisión ni de comparativas con otros detectores (YOLOv8, YOLOv9, RT-DETR, Faster R-CNN), por lo que la comparación cuantitativa de rendimiento no está disponible. A nivel estructural:

| Aspecto | YOLOX (este repo) | Alternativas de la misma categoría |
|---|---|---|
| Paradigma | One-stage anchor-free | YOLOv8/YOLOv9 (anchor-free), RT-DETR (transformer), Faster R-CNN (two-stage) |
| Variantes | tiny, S, M, L, X | Depende del proyecto |
| Licencia | Apache-2.0 (código y pesos) | YOLOv8/YOLOv9: AGPL-3.0; RT-DETR: Apache-2.0 |
| Precisión COCO (mAP) | no disponible en la información | no disponible en la información |
| Aceleración específica | Kernels CUDA propios, TensorRT, torch.compile | Depende del framework |

## Limitaciones y advertencias

- **Estado experimental**: la propia card declara el tier "experimental"; no hay evidencia de validación en producción ni métricas de precisión publicadas en la información disponible.
- **Sin pesos en el repositorio**: el repo solo contiene la model card; los pesos se descargan de los releases de Megvii y se verifican por SHA-256, lo que introduce una dependencia externa.
- **Sesgos del dataset**: entrenado exclusivamente con COCO 2017, cuyas 80 clases y distribución geográfica y demográfica condicionan el rendimiento; el modelo puede fallar en categorías no representadas o en dominios visuales alejados de COCO.
- **Riesgo de falsos positivos y negativos**: como todo detector, la puntuación final depende del umbral de objectness y del NMS; no se documentan curvas de calibración en la información disponible.
- **Sin capacidades de lenguaje**: no admite instrucciones en lenguaje natural, tool calling ni razonamiento; cualquier uso conversacional requiere un modelo adicional.
- **Licencia**: Apache-2.0 permite uso comercial según la tabla de variantes, pero la card advierte que el paquete original es de "research-use" y recomienda revisar las cadenas de licencia antes de otros usos.
- **Resolución y padding**: la entrada debe ser múltiplo de 32; resoluciones muy grandes aumentan la memoria de forma no lineal y las pruebas solo cubren hasta 3000×4000.
- **Precisión numérica**: los benchmarks se hicieron en fp16; no se documenta el impacto de fp16 o int8 en la precisión de detección.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/yolox
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de YOLOX (Megvii): https://github.com/Megvii-BaseDetection/YOLOX
- Commit de referencia del código original: https://github.com/Megvii-BaseDetection/YOLOX/tree/6ddff4824372
- Licencia del código original: https://github.com/Megvii-BaseDetection/YOLOX/blob/6ddff4824372906469a7fae2dc3206c7aa4bbaee/LICENSE
- Release de pesos 0.1.1rc0: https://github.com/Megvii-BaseDetection/YOLOX/releases/tag/0.1.1rc0
- Pesos yolox-l: https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_l.pth
- Pesos yolox-m: https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_m.pth
- Pesos yolox-s: https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_s.pth
- Pesos yolox-tiny: https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_tiny.pth
- Pesos yolox-x: https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_x.pth
- Documentación de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero card.toml con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/detection/models/yolox/card.toml
