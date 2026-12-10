# leeyunjai/easydetect

## Resumen

easydetect es una familia de modelos de deteccion de objetos en tiempo real desarrollada por leeyunjai (themakerrobot), publicada bajo licencia Apache-2.0. Se distribuye como un paquete Python (`pip install easydetect`) que permite detectar, entrenar y exportar modelos con tres lineas de codigo, sin necesidad de PyTorch para la inferencia. La familia incluye cinco variantes de deteccion COCO (ed-n, ed-s, ed-m, ed-l, ed-x) construidas sobre backbones HGNetv2 con decodificadores de 3 a 6 capas, ademas de variantes para segmentacion (via MobileSAM), estimacion de pose (17 keypoints) y clasificacion de imagenes sobre el mismo backbone.

El modelo estrella, ed-s, alcanza 0.485 COCO mAP50-95 con solo 10 millones de parametros y predicciones end-to-end sin NMS (non-maximum suppression), lo que simplifica el despliegue en produccion. La relevancia actual del proyecto reside en su enfoque en eficiencia sobre hardware modesto: ed-s procesa una imagen a 640 px en 26 ms en una CPU Intel, 38 ms en una NPU Intel y 318 ms en una Raspberry Pi 4B con cuantizacion de 8 bits. Esto lo posiciona como una opcion practica para despliegues en el borde (edge computing) donde no hay GPU disponible.

El repositorio de Hugging Face ocupa 11.1 GB e incluye pesos en formato OpenVINO IR (`.xml` + `.bin`), ONNX y checkpoints PyTorch (`.pt`). La libreria se apoya en OpenVINO o ONNX Runtime para la inferencia, lo que permite ejecutar los modelos en CPU, GPU integrada o NPU sin dependencias de PyTorch. Ademas, el ecosistema incluye un hub con modelos preentrenados para mas de 200 datasets publicos (peces, cartas, trigo, residuos, celulas sanguineas, placas de circuito, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector DETR-like con backbone HGNetv2 y decodificador de 3-6 capas (end-to-end, sin NMS) |
| Parametros totales | 4M (ed-n), 10M (ed-s), 19M (ed-m), 31M (ed-l), 62M (ed-x) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | 8 bits (INT8) para Raspberry Pi; exportacion OpenVINO IR y ONNX; FP32/FP16 segun formato |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`), ONNX (`.onnx`), PyTorch checkpoint (`.pt`) |

## Arquitectura y entrenamiento

La familia easydetect sigue el paradigma DETR (Detection Transformer) con predicciones end-to-end, eliminando la necesidad de NMS y de anchor boxes. Cada variante combina un backbone convolucional HGNetv2 (B0 para ed-n y ed-s, B2 para ed-m, B4 para ed-l, B5 para ed-x) con un decodificador transformer de 3 a 6 capas. Los resultados reportados corresponden a COCO val2017 a 640 px, "as the D-FINE authors report it", lo que sugiere que la arquitectura y el entrenamiento estan inspirados en el trabajo D-FINE (arxiv:2410.13842).

El modelo se entrena desde el checkpoint PyTorch (`.pt`) incluido en cada carpeta, que sirve como punto de partida para `model.train(...)`. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de COCO para las variantes base. Las variantes del hub (mas de 200 datasets) se entrenan sobre datasets publicos especificos y se evaluan sobre las imagenes de validacion de cada dataset. No se especifica si se empleo RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision. La innovacion tecnica destacable es la eliminacion de NMS y la optimizacion para inferencia en CPU/NPU mediante OpenVINO, con soporte para cuantizacion INT8.

## Capacidades

- Deteccion de objetos en 80 clases COCO con predicciones end-to-end (sin NMS).
- Segmentacion de instancias mediante integracion con MobileSAM (`task="segment"`).
- Estimacion de pose con 17 keypoints corporales (`task="pose"`).
- Clasificacion de imagenes sobre el mismo backbone (modelos `-cls` del hub).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica (modelo de vision).
- Capacidad especial: inferencia en dispositivos Intel CPU, GPU y NPU via OpenVINO, y en Raspberry Pi via ONNX Runtime con cuantizacion INT8.
- Procesamiento de video en streaming (webcam) con `model.predict(0, stream=True, show=True)`.
- Entrenamiento y exportacion desde el propio paquete, sin necesidad de escribir codigo (easydetect lab).

## Casos de uso

- **Vigilancia y control de aforo en tiempo real**: ed-s a 640 px procesa 26 ms por imagen en CPU Intel, lo que permite analizar multiples camaras en un solo servidor sin GPU. La deteccion end-to-end sin NMS simplifica el pipeline y reduce la latencia.
- **Automatizacion industrial en el borde**: con ed-n (4M parametros) o ed-s desplegado en una Raspberry Pi 4B (318 ms a 320 px en INT8), se puede inspeccionar una cinta transportadora para detectar defectos o piezas faltantes sin infraestructura cloud.
- **Analisis de imagenes medicas o microscopicas**: los modelos del hub entrenados en datasets como celulas sanguineas permiten clasificar y detectar estructuras en muestras, con la ventaja de que el modelo se puede reentrenar con `model.train(...)` sobre datos propios.
- **Agricultura de precision**: el modelo del hub para espigas de trigo (gwhd) permite contar y detectar cabezas de trigo en imagenes de campo, util para estimar rendimiento. Se puede desplegar en un dron o dispositivo de campo con ONNX Runtime.
- **Comercio minorista y control de inventario**: deteccion de productos en estanterias o cajas, con modelos del hub para datasets especificos (piezas de ajedrez, peces de acuario, residuos). La clasificacion integrada permite etiquetar objetos ademas de localizarlos.
- **Robots moviles y navegacion**: la estimacion de pose (17 keypoints) y la segmentacion con MobileSAM permiten a un robot identificar personas y obstaculos, con inferencia en NPU Intel que deja la CPU libre para el control del robot.
- **Educacion y prototipado rapido**: easydetect lab permite etiquetar, entrenar y probar modelos en el navegador sin escribir codigo, lo que facilita su uso en aulas y en la validacion rapida de ideas antes de invertir en infraestructura.

## Benchmarks y rendimiento

Resultados COCO val2017 a 640 px, segun reporta el autor:

| Modelo | Backbone | Capas decodificador | Parametros | COCO mAP50-95 |
|---|---|---|---|---|
| ed-n | HGNetv2-B0 | 3 | 4M | 0.428 |
| ed-s | HGNetv2-B0 | 3 | 10M | 0.485 |
| ed-m | HGNetv2-B2 | 4 | 19M | 0.523 |
| ed-l | HGNetv2-B4 | 6 | 31M | 0.540 |
| ed-x | HGNetv2-B5 | 6 | 62M | 0.558 |

Latencia del pipeline completo a 640 px en Core Ultra 5 250K Plus con OpenVINO 2026.4:

| Dispositivo | ed-s | ed-l |
|---|---|---|
| CPU | 26 ms | 76 ms |
| NPU | 38 ms (CPU libre) | 74 ms |
| GPU (RTX 5090 via OpenCL) | 14 ms | 40 ms |

Raspberry Pi 4B: ed-s a 320 px en 8 bits: 318 ms.

## Requisitos de hardware

- **VRAM estimada**: no aplica para CPU/NPU; en GPU, ed-s (10M parametros) requiere menos de 1 GB de VRAM en FP16, y ed-x (62M) menos de 2 GB.
- **GPU recomendadas**: cualquier GPU con soporte OpenCL para OpenVINO (el autor reporta una RTX 5090); para entrenamiento, se recomienda una GPU con al menos 8 GB de VRAM.
- **Consumer GPU**: si, cabe en cualquier GPU consumer moderna (RTX 3060 o superior) e incluso en GPUs integradas Intel.
- **Opciones de despliegue**: OpenVINO (CPU, GPU, NPU Intel), ONNX Runtime (CPU, Raspberry Pi), paquete `easydetect` con `pip install easydetect`.
- **Latencia y throughput**: 26 ms por imagen en CPU Intel (ed-s, 640 px), 14 ms en GPU RTX 5090, 318 ms en Raspberry Pi 4B (320 px, INT8). El throughput en CPU ronda las 38 imagenes por segundo para ed-s.

## Comparativa con modelos similares

| Modelo | Parametros | mAP50-95 (COCO) | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| easydetect ed-s | 10M | 0.485 | 640 px | Apache-2.0 | Hugging Face, PyPI |
| easydetect ed-m | 19M | 0.523 | 640 px | Apache-2.0 | Hugging Face, PyPI |
| YOLOv8n (referencia) | ~3.2M | ~0.375 | 640 px | AGPL-3.0 | Ultralytics |
| YOLOv8s (referencia) | ~11.2M | ~0.449 | 640 px | AGPL-3.0 | Ultralytics |
| D-FINE-S (referencia) | ~10M | ~0.485 | 640 px | Apache-2.0 | GitHub |

Nota: los datos de YOLOv8 y D-FINE son valores de referencia ampliamente citados; el autor no proporciona una comparativa directa en la model card.

## Limitaciones y advertencias

- **Sesgos**: al entrenarse sobre COCO y datasets publicos, hereda los sesgos de esas fuentes (representacion desigual de clases, geografia y contextos). No se documentan evaluaciones de sesgo.
- **Riesgo de alucinacion**: en vision, se traduce en falsos positivos o detecciones espurias en escenas fuera de distribucion; la eliminacion de NMS puede agravar duplicados en objetos muy solapados (el paquete aplica un filtro IoU > 0.7 para mitigarlo).
- **Limitaciones de contexto o idioma**: no es un modelo de lenguaje; no procesa texto ni tiene ventana de contexto. La resolucion de entrada se limita a 640 px (o 320 px en configuraciones ligeras), lo que puede perder objetos muy pequenos.
- **Restricciones de licencia**: Apache-2.0 permite uso comercial sin obligacion de abrir el codigo, pero el usuario debe verificar las licencias de los datasets del hub (algunos pueden tener restricciones adicionales).
- **Caveats para produccion**: la inferencia requiere OpenVINO u ONNX Runtime; el rendimiento optimo depende de hardware Intel. La cuantizacion INT8 reduce precision. No se publican resultados de benchmarks en la informacion disponible mas alla de COCO mAP y latencias.

## Enlaces

- Hugging Face: https://huggingface.co/leeyunjai/easydetect
- Hub de modelos: https://huggingface.co/leeyunjai/easydetect-hub
- Web oficial: https://themakerrobot.github.io/easydetect/
- GitHub: https://github.com/themakerrobot/easydetect
- PyPI: https://pypi.org/project/easydetect/
- Space de demostracion: https://huggingface.co/spaces/leeyunjai/easydetect
- easydetect lab: https://themakerrobot.github.io/easydetect-lab/
- Paper D-FINE (referencia): https://arxiv.org/abs/2410.13842
- Documentacion de rendimiento: https://github.com/themakerrobot/easydetect/blob/main/docs/performance.md
