# divinetribe/yolov8n-oiv7-coreml

## Resumen

YOLOv8n OIV7 CoreML es una conversión a CoreML del modelo de detección de objetos YOLOv8 nano de Ultralytics, reentrenado sobre el conjunto de datos Open Images V7. Lo publica el usuario divinetribe (nicedreamzapp) y su propósito es ofrecer un detector de 601 clases listo para ejecutarse en dispositivo (on-device) sobre iPhone, iPad y Macs con Apple Silicon, sin necesidad de realizar la conversión desde PyTorch. Es el mismo paquete `.mlpackage` que se distribuye dentro de la aplicación RealTime AI Camera de la App Store.

El interés principal reside en la amplitud de su vocabulario visual: 601 categorías frente a las 80 de COCO, lo que lo hace más adecuado para aplicaciones de cámara de propósito general. Al ser un modelo nano (la variante más pequeña de la familia YOLOv8), prioriza la latencia y el consumo sobre la precisión, con un tamaño de pesos de apenas 6,8 MB en formato CoreML y 7,2 MB en PyTorch.

La relevancia actual es práctica: no existía una build oficial de CoreML para YOLOv8 con Open Images V7 en Hugging Face, y este repositorio cubre ese hueco para desarrolladores iOS que necesitan integrar detección de objetos multiclase en pocos minutos. Incluye además notas detalladas de conversión que documentan los errores habituales del export naive de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 nano (CNN, detección de objetos de una etapa) |
| Parametros totales | no disponible (variante nano de YOLOv8; pesos de 6,8 MB en CoreML y 7,2 MB en PyTorch) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el `.mlpackage` se distribuye tal cual; CoreML aplica optimizaciones internas y compute units CPU/GPU/Neural Engine) |
| Idiomas soportados | en (etiquetas de clase en inglés) |
| Licencia | GPL-3.0 (con opción de licencia comercial dual según la model card) |
| Formato de pesos | CoreML (`.mlpackage`), PyTorch (`.pt`); reexportable a ONNX y TFLite |
| Clases detectables | 601 (Open Images V7) |
| Entrada / salida | tensor de salida `[1, 605, 8400]` en export naive (4 coords + 601 clases × 8400 anchors); con `nms=True` salida decodificada |
| Dataset de entrenamiento | google/open-images-v7 |
| Modelo base | Ultralytics/YOLOv8 |

## Arquitectura y entrenamiento

Se trata de YOLOv8 en su variante nano, una red convolucional de detección de objetos de una sola etapa que predice cajas delimitadoras y probabilidades de clase directamente sobre una rejilla de anchors. La arquitectura es la estándar de Ultralytics (backbone CSP con bloques C2f, cuello PAN-FPN y cabeza desacoplada), sin modificaciones estructurales respecto al modelo base; el cambio relevante es la cabeza de clasificación, ajustada a las 601 clases de Open Images V7 en lugar de las 80 de COCO.

El entrenamiento se realizó sobre el dataset Open Images V7, aunque la model card no detalla el número de imágenes, épocas, hiperparámetros ni si hubo aumentación específica. No se documentan fases de RLHF ni ajuste por preferencias, algo esperable en un detector. La innovación técnica destacable no está en el modelo sino en el proceso de conversión: el autor documenta que el export naive (`YOLO(...).export(format="coreml")`) genera un paquete que carga pero exige decodificar manualmente las cajas y ejecutar NMS en Swift, por lo que recomienda exportar con `nms=True` para obtener directamente `VNRecognizedObjectObservation` en Vision. También advierte sobre el desajuste entre el orden de índices de salida y las etiquetas, resuelto mediante `class_names.txt`.

## Capacidades

- Detección de objetos en imagen con 601 clases de Open Images V7 (desde Accordion hasta Zucchini).
- Salida de cajas delimitadoras con confianza por clase, integrable con `VNCoreMLRequest` de Vision.
- Inferencia on-device con aceleración por Apple Neural Engine, GPU (Metal Performance Shaders) y CPU.
- Ejecución en tiempo real: aproximadamente 10 FPS en iPhone 12 y 15+ FPS en iPhone 15 Pro/16.
- Gestión térmica: la frecuencia se autorregula según el estado térmico del dispositivo.
- Reexportación a otros formatos (ONNX, TFLite, CoreML) desde los pesos `.pt`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un detector visual.
- Capacidad multilingüe: no aplica; las etiquetas de clase están en inglés.

## Casos de uso

- Aplicaciones de cámara en tiempo real en iOS: integración directa del `.mlpackage` en Xcode para etiquetar la escena con 601 categorías, aprovechando el Neural Engine y el throttling térmico para sesiones prolongadas sin sobrecalentamiento.
- Accesibilidad visual: describir objetos del entorno a usuarios con discapacidad visual mediante la detección de clases específicas (Alpaca, Wrench, Woodpecker) que COCO no cubre.
- Inventario y catalogación de productos: la amplitud de 601 clases permite reconocer artículos cotidianos (Banana, Bottle, Bowl, Backpack) en flujos de escaneo desde el móvil sin backend.
- Moderación de contenido visual en el propio dispositivo: filtrar imágenes con categorías sensibles antes de subirlas a un servidor, preservando la privacidad al no enviar el frame original.
- Prototipado rápido de apps de visión: al no requerir paso de conversión, un desarrollador puede validar una idea de detección multiclase en una tarde y sustituir después por un modelo mayor (yolov8s/m/l) reexportado.
- Automatización de fotografía y edición: disparo automático o recorte inteligente cuando se detecta una clase concreta (por ejemplo, mascotas o vehículos) en la vista previa de la cámara.
- Investigación en edge computing: punto de partida para comparar latencia y precisión de detectores ligeros en hardware Apple frente a alternativas Android/Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, mAP@50, etc.) en la información disponible. La model card solo aporta métricas de velocidad medidas dentro de la app RealTime AI Camera:

| Dispositivo | SoC | FPS medios | Notas |
|---|---|---|---|
| iPhone X | A11 Bionic | ~7-8 | Sin optimización de Neural Engine para operadores recientes |
| iPhone 12 | A14 | ~10 | Neural Engine acelerado |
| iPhone 14 Pro | A16 | ~12-15 | Ruta totalmente optimizada |
| iPhone 15 Pro / 16 | A17 Pro / A18 | ~15+ | Generación más reciente |

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo ocupa 6,8 MB en disco y una fracción mínima de memoria unificada en dispositivos Apple.
- GPU recomendadas: no requiere GPU dedicada; se ejecuta en Apple Neural Engine, GPU integrada (Metal) y CPU de iPhone, iPad y Mac con Apple Silicon.
- Compatibilidad consumer: sí, en cualquier iPhone X o superior, iPad reciente y Macs con chip M-series. No está pensado para GPUs NVIDIA ni AMD.
- Opciones de despliegue: CoreML + Vision en Xcode (ruta principal); PyTorch/Ultralytics para inferencia en servidor; export a ONNX o TFLite para otras plataformas.
- Latencia y throughput: aproximadamente 10 FPS en iPhone 12 y más de 15 FPS en iPhone 15 Pro/16, con autorregulación térmica.
- Almacenamiento: repositorio de 0,0 GB según Hugging Face (pesos inferiores a 10 MB en total).

## Comparativa con modelos similares

| Modelo | Clases | Formato | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8n OIV7 CoreML (este) | 601 | CoreML, PyTorch | 6,8 / 7,2 MB | GPL-3.0 (comercial dual) | Hugging Face |
| YOLOv8n COCO (Ultralytics) | 80 | PyTorch, CoreML, ONNX | ~6 MB | AGPL-3.0 | Ultralytics / Hub |
| YOLOv8s OIV7 (Ultralytics) | 601 | PyTorch | mayor que nano | AGPL-3.0 | Ultralytics (sin build CoreML oficial) |
| MobileNet SSD (TF Lite) | 80-90 | TFLite | ~5-10 MB | Apache 2.0 | TensorFlow Hub |

La ventaja diferencial frente a las alternativas es la combinación de 601 clases, formato CoreML listo para producción y licencia dual que permite uso comercial. Frente a YOLOv8s o variantes mayores, este modelo sacrifica precisión por latencia y tamaño, lo que lo hace idóneo para tiempo real en móvil pero no para aplicaciones donde la exactitud de las cajas sea crítica.

## Limitaciones y advertencias

- Precisión limitada por ser la variante nano: en escenas con objetos pequeños, ocluidos o poco representados en Open Images V7, la detección puede fallar o confundir clases.
- Sesgos del dataset: Open Images V7 refleja la distribución y los sesgos de sus fuentes; clases raras o de regiones geográficas concretas pueden tener peor rendimiento.
- Riesgo de falsos positivos y negativos: no se publican métricas de mAP, por lo que no es posible calibrar umbrales de confianza a priori.
- Etiquetas solo en inglés: la integración requiere traducción propia si se necesita interfaz en castellano.
- Licencia GPL-3.0: el uso comercial requiere licencia dual del autor; distribuir el modelo dentro de una app propietaria sin cumplir la GPL puede ser problemático.
- Dependencia de hardware Apple: el `.mlpackage` no se ejecuta fuera del ecosistema CoreML; para otras plataformas hay que reexportar desde el `.pt`.
- Sin soporte de vídeo nativo ni tracking: la model card remite a código externo (`YOLOv8Processor.swift`) para gestión de frames, seguimiento y preprocesado Metal.
- Conversión delicada: el export naive de Ultralytics produce salidas que requieren decodificación manual; usar `nms=True` o validar el pipeline antes de producción.
- Sin datos de entrenamiento detallados: no se especifican épocas, aumentación ni composición exacta del dataset, lo que dificulta reproducir el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/yolov8n-oiv7-coreml
- Repositorio del autor: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Código fuente de la app: https://github.com/nicedreamzapp/RealTimeAICam
- Procesador de referencia en Swift: https://github.com/nicedreamzapp/RealTimeAICam/blob/main/YOLOv8Processor.swift
- App en la App Store: https://apps.apple.com/us/app/realtime-ai-cam/id6751230739
- Documentación de Open Images V7 en Ultralytics: https://docs.ultralytics.com/datasets/detect/open-images-v7/
- Modelo base YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Dataset Open Images V7: https://huggingface.co/datasets/google/open-images-v7
