# litert-community/YOLACT-ResNet50-LiteRT

## Resumen

YOLACT-ResNet50-LiteRT es una conversión al formato LiteRT (`.tflite`) del modelo YOLACT-ResNet50 original de Daniel Bolya, publicado por la comunidad `litert-community`. YOLACT (ICCV 2019) es una arquitectura de segmentación de instancias en tiempo real que predice máscaras por objeto sobre imágenes COCO, combinando una red troncal ResNet50 con FPN, un módulo de prototipos (protonet) y cabezas de predicción de cajas y coeficientes de máscara. Esta versión empaqueta el grafo completo para ejecución íntegra en GPU mediante el delegado `CompiledModel` de LiteRT, sin fallback a CPU.

El interés de esta ficha radica en que traslada un modelo de segmentación de instancias de 2019 a despliegues móviles y de borde con aceleración por hardware heterogéneo (GPU Mali/Adreno, NPU Hexagon, WebGPU en navegador). El modelo pesa 125 MB, acepta entradas de 550x550 en NCHW y devuelve las salidas crudas de YOLACT (localizaciones, confidencias, coeficientes de máscara y prototipos), dejando el decodificado ligero (NMS y combinación lineal de máscaras) al host.

La relevancia actual viene de su licencia MIT, su tamaño contenido y las latencias medidas en dispositivos de consumo: 14,3 ms en NPU Hexagon v81 de un Galaxy S26, 38,4 ms en GPU del mismo dispositivo, 41 ms en Pixel 8a y 63,1 ms en WebGPU sobre un M4 Max. Es una opción práctica para prototipos de visión en Android y Raspberry Pi sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLACT-ResNet50 (CNN pura: ResNet50 + FPN + protonet + cabezas), sin convoluciones deformables |
| Parámetros totales | no disponible (pesos del checkpoint `yolact_resnet50_54_800000`; tamaño del artefacto 125 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 550x550) |
| Tipos de cuantización | no disponible (el repo indica `base_model_relation: quantized`, sin detallar el esquema) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.tflite` (LiteRT) más `priors.bin` (19248 priors SSD en float32) |

## Arquitectura y entrenamiento

YOLACT es una red de segmentación de instancias de una sola etapa. La troncal ResNet50 extrae características que se combinan mediante una FPN; a partir de ahí, dos cabezas predicen, por cada una de las 19248 anchors SSD, una caja (`loc`, 4 valores), una distribución de clase sobre 81 categorías COCO incluyendo fondo (`conf`) y 32 coeficientes de máscara (`mask`). En paralelo, el protonet genera 32 máscaras prototipo de 138x138 (`proto`). La máscara final de cada instancia se obtiene como combinación lineal de prototipos y coeficientes, seguida de sigmoid, recorte a la caja y umbralizado.

El entrenamiento corresponde al checkpoint original de YOLACT publicado por dbolya sobre COCO (`yolact_resnet50_54_800000`), sin que esta conversión añada reentrenamiento ni ajuste fino. La innovación de esta versión es puramente de despliegue: el grafo se convierte íntegramente al delegado GPU (138/138 nodos en un único partition, correlación 0,99999–1,0 frente a PyTorch en las cuatro salidas crudas). Para lograrlo se aplica un parche al stem de ResNet50, sustituyendo el `MaxPool2d(padding=1)` que se baja a un PADV2 con `-inf` (rechazado por Mali) por un padding a cero seguido de maxpool sin padding, exacto tras la ReLU. Además se desactiva el JIT de YOLACT (`use_jit=False`) para hacer trazable la FPN scriptada. En CPU la conversión es exacta frente a PyTorch (correlación 1,0).

## Capacidades

- Segmentación de instancias en tiempo real sobre imágenes RGB/BGR de 550x550, con máscaras por objeto y cajas delimitadoras.
- Detección de objetos en 80 clases COCO más fondo (81 canales de confianza softmax).
- Ejecución íntegra en GPU mediante el delegado `CompiledModel` de LiteRT, sin fallback a CPU.
- Aceleración por NPU Hexagon (QNN/HTP) en Snapdragon, con JIT en dispositivo.
- Ejecución en navegador mediante LiteRT.js y WebGPU.
- Ejecución en CPU con XNNPACK multihilo (Raspberry Pi 5, 4 hilos).
- Decodificado en host de cajas (SSD decode con varianzas 0.1/0.2), NMS por clase y máscaras por combinación lineal.
- No soporta tool calling, agentes, texto, audio ni razonamiento multi-paso: es exclusivamente un modelo de visión.

## Casos de uso

- Segmentación de instancias en apps Android: integración mediante `CompiledModel` con acelerador GPU para separar objetos en tiempo real en la cámara, aprovechando los 38,4 ms p50 medidos en Galaxy S26 y los 41 ms en Pixel 8a.
- Procesado en NPU de dispositivos Snapdragon: con 14,3 ms p50 en Hexagon v81 y carga de 158 ms, es adecuado para pipelines de vídeo donde el presupuesto por fotograma es muy ajustado.
- Segmentación en navegador sin backend: LiteRT.js con WebGPU permite demos y herramientas de anotación que corren en el cliente, con 63,1 ms p50 en un M4 Max y salida idéntica a CPU.
- Visión en dispositivos de bajo coste: Raspberry Pi 5 con XNNPACK a 4 hilos ofrece 1096 ms p50, suficiente para aplicaciones de inspección no crítica en tiempo casi real.
- Preetiquetado de datasets: generar máscaras y cajas COCO automáticamente para revisión humana en herramientas de anotación, reduciendo el coste manual.
- Robótica y automatización de borde: localizar y separar objetos sobre superficies de trabajo en un robot con Android o Linux embebido, usando las máscaras para cálculo de área o agarre.
- Análisis de imágenes médicas o industriales no críticas: conteo y delimitación de elementos en imágenes controladas, siempre con validación humana por las limitaciones de dominio del checkpoint COCO.

## Benchmarks y rendimiento

Latencias medidas con el modelo convertido (p50 salvo indicación):

| Dispositivo / runtime | Backend | Latencia |
|---|---|---|
| Galaxy S26, LiteRT 2.2.0 | NPU (QNN/HTP) | 14,3 ms p50 (14,34 ms mediana; mínimo 13,89 ms) |
| Galaxy S26, LiteRT 2.2.0 | GPU (ML Drift) | 38,4 ms p50 |
| Pixel 8a, LiteRT `CompiledModel` (`LITERT_CL`) | GPU | ~41 ms |
| Chromium 151 en M4 Max, LiteRT.js 2.5.3 | WebGPU | 63,1 ms p50 |
| Pixel 8a, TFLite `benchmark_model` (`TfLiteGpuDelegateV2`) | GPU (OpenCL) | 130,4 ms |
| Raspberry Pi 5, LiteRT 2.2.0.dev20260804 | CPU/XNNPACK, 4 hilos | 1096 ms p50 |
| Pixel 8a, TFLite `benchmark_model` | CPU (XNNPACK, 4 hilos) | 1426,2 ms |

Carga del modelo en Snapdragon: 158 ms en NPU frente a 2060 ms en GPU (13,02x más rápida). La NPU es 2,67x más rápida en inferencia que la GPU en ese dispositivo. No se han publicado resultados de benchmarks de precisión (mAP, mask AP) en la información disponible; la model card solo reporta correlación numérica frente a PyTorch (0,99999–1,0 en GPU; 1,0 en CPU).

## Requisitos de hardware

- Tamaño del artefacto: 125 MB (`.tflite`) más `priors.bin`; el repo completo ocupa 0,1 GB.
- GPU móviles: Mali y Adreno mediante el delegado GPU de LiteRT; el grafo completo cabe en un único partition (138/138 nodos).
- NPU: Hexagon v81 en Snapdragon con backend QNN/HTP y compilación JIT en dispositivo.
- GPU de escritorio: cualquier GPU compatible con WebGPU para LiteRT.js; medido en M4 Max.
- Consumer GPU para escritorio (NVIDIA/AMD): no disponible en la información; el modelo está orientado a LiteRT, no a PyTorch/CUDA.
- CPU: XNNPACK con 4 hilos funciona en Raspberry Pi 5; en Pixel 8a el camino CPU ronda 1,4 s por inferencia.
- Despliegue: LiteRT `CompiledModel` (Kotlin/Android), `ai-edge-litert` en Python, LiteRT.js en navegador, TFLite `benchmark_model` para medición.
- Throughput estimado: a 14,3 ms por fotograma en NPU Hexagon v81, el techo teórico ronda 70 FPS; a 38,4 ms en GPU, unos 26 FPS; en Raspberry Pi 5, menos de 1 FPS.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Despliegue en borde | Rendimiento reportado |
|---|---|---|---|---|---|
| YOLACT-ResNet50-LiteRT (esta ficha) | Segmentación de instancias de una etapa | 550x550 | MIT | LiteRT GPU/NPU/CPU/WebGPU | 14,3–1426 ms según backend |
| YOLACT original (dbolya) | Segmentación de instancias de una etapa | 550x550 | MIT | PyTorch/CUDA | no disponible en esta información |
| Mask R-CNN | Segmentación de instancias de dos etapas | variable | depende de implementación | no orientado a móvil | no disponible en esta información |
| YOLOv8-seg | Segmentación de instancias de una etapa | variable | AGPL-3.0 (Ultralytics) | exportable a TFLite/ONNX | no disponible en esta información |

La comparación cuantitativa de precisión (mask AP) entre estos modelos no está disponible en la información proporcionada; solo se dispone de latencias del modelo de esta ficha.

## Limitaciones y advertencias

- El checkpoint base es de 2019; su precisión queda por debajo de segmentadores más recientes, aunque no se aportan cifras de mAP en la model card.
- Entrenado exclusivamente sobre COCO (80 clases); el rendimiento en dominios alejados (industrial, médico, aéreo) requerirá ajuste fino o validación específica.
- Entrada fija de 550x550 en NCHW y BGR con normalización concreta; cualquier desviación en el preprocesado degrada las salidas.
- El decodificado (SSD decode, NMS y combinación de máscaras) debe implementarse en el host; errores en `priors.bin`, umbrales o varianzas producen resultados incorrectos sin aviso del modelo.
- Riesgo de falsos positivos y solapamientos en escenas con muchos objetos pequeños o muy ocluidos, inherente a la arquitectura de una etapa con anchors.
- Sesgos heredados del dataset COCO en cuanto a categorías, contextos y distribución geográfica de las imágenes.
- Licencia MIT permite uso comercial, pero conviene verificar las licencias de las dependencias del pipeline de conversión y del código del host.
- Las latencias reportadas son p50 en dispositivos concretos; en hardware inferior o con thermally throttling pueden degradarse notablemente.
- El soporte NPU depende del backend QNN/HTP y de la versión de LiteRT; no está garantizado en todos los chips Android.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/YOLACT-ResNet50-LiteRT
- Modelo base: https://huggingface.co/dbolya/yolact-resnet50
- Repositorio original de YOLACT: https://github.com/dbolya/yolact
- Paper YOLACT (ICCV 2019): https://arxiv.org/abs/1904.02689
- Ficha de compatibilidad en borde (edge-compat): https://github.com/john-rocky/edge-compat/blob/main/cards/yolact-resnet50/CARD.md
- Documentación de medición LiteRT: https://ai.google.dev/edge/litert/models/measurement
