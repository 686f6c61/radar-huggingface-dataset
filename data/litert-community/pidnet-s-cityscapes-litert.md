# litert-community/PIDNet-S-Cityscapes-LiteRT

## Resumen

PIDNet-S-Cityscapes-LiteRT es la version convertida a LiteRT (el runtime on-device de Google, antiguo TensorFlow Lite) del modelo PIDNet-S, una red convolucional de segmentacion semantica en tiempo real publicada en CVPR 2023 por XuJiacong y colaboradores. La conversión la mantiene la organizacion litert-community y permite ejecutar el modelo integramente en GPU o NPU de dispositivos Android sin dependencias de servidor.

PIDNet-S resuelve el problema de segmentacion semantica densa en escenas de conduccion urbana: clasifica cada pixel de la imagen en una de las 19 categorias de Cityscapes (carretera, acera, edificio, peaton, coche, etc.). Su arquitectura de tres ramas (P para detalle, I para contexto, D para fronteras) le permite operar en tiempo real con un coste computacional muy bajo.

La relevancia actual radica en que la conversion a LiteRT es completamente nativa para GPU: el grafo resultante contiene 75 operaciones CONV_2D y 11 RESIZE_BILINEAR sin ningun parche, sin tensores de rango mayor que 4 y sin operaciones incompatibles con el delegado GPU. El modelo pesa 30 MB (~7,6 M parametros), lo que lo hace desplegable en dispositivos moviles de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de tres ramas (PIDNet-S: ramas P, I y D) |
| Parametros totales | ~7,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | fp16 en GPU Mali; fp32 en referencia CPU |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | TFLite (.tflite) para LiteRT |

## Arquitectura y entrenamiento

PIDNet-S es una red convolucional pura sin mecanismos de atencion ni formas dinamicas a un tamano de entrada fijo. Se compone de tres ramas paralelas: una rama P (pixel path) que preserva detalles espaciales de alta resolucion, una rama I (integral path) que captura contexto semantico de forma global, y una rama D (boundary path) que refina las fronteras entre clases mediante funciones de activacion tipo logistic. La combinacion de las tres ramas se realiza mediante operaciones de fusión que permiten resuperar las bordes perdidos en las ramas de mayor nivel.

El modelo original fue entrenado sobre el dataset Cityscapes, que contiene imagenes de escenas urbanas de 19 clases con anotaciones a nivel de pixel. Los pesos originales estan disponibles en el repositorio XuJiacong/PIDNet bajo licencia MIT, con un rendimiento declarado de 78,8% mIoU en la validacion de Cityscapes. La conversion a LiteRT se realizo con litert-torch a partir de un espejo ONNX cuyos nombres de inicializadores coinciden con las claves originales de PyTorch; no se requirio ningun parche para GPU. En CPU, el grafo convertido coincide bit a bit con el modelo original (correlacion 0,99999999999, 100% de argmax coincidente); en GPU Mali en fp16, coincide con la referencia fp32 en el 97% de los pixeles con clases correctas.

## Capacidades

- Segmentacion semantica densa en 19 clases de escenas urbanas (Cityscapes): carretera, acera, edificio, muro, valla, poste, semaforo, senal de trafico, vegetacion, terreno, cielo, persona, ciclista, coche, camion, autobus, tren, motocicleta y bicicleta.
- Inferencia en tiempo real completamente en GPU o NPU sin fallback a CPU.
- Entrada fija de [1, 3, 1024, 1024] en formato NCHW, RGB, normalizada con media ImageNet y desviacion tipica ImageNet.
- Salida de logits de clase con forma [1, 19, 128, 128] a resolucion 1/8; el argmax por pixel seguido de un upscale por vecino mas cercano produce el mapa de segmentacion final.
- Ejecucion en dispositivos Android mediante LiteRT CompiledModel y en Python mediante ai-edge-litert.
- Compatibilidad con delegados GPU (OpenCL y LiteRT CompiledModel) y NPU Hexagon en Qualcomm Snapdragon.

## Casos de uso

- Asistencia a la conduccion en vehiculos: el modelo puede integrarse en la ECU o en un dispositivo Android empotrado para segmentar la escena en tiempo real (5,48 ms en NPU de Snapdragon) y detectar carretera, peatones, vehiculos y senales para sistemas de alerta de colision o asistencia de mantenimiento de carril.
- Realidad aumentada urbana en movil: aplicaciones Android pueden usar el modelo para superponer informacion contextual sobre edificios, carreteras y mobiliario urbano en la camara, aprovechando la latencia de 16,20 ms en GPU Adreno y el reducido tamano de 30 MB.
- Robotica autonoma de bajo coste: en plataformas con Raspberry Pi 5 el modelo funciona en CPU (482 ms p50 con XNNPACK a 4 hilos) permitiendo prototipos de navegacion basada en vision con presupuesto de computo muy limitado.
- Analisis de trafico en edge: camaras con Android o Snapdragon pueden procesar la segmentacion localmente para contar vehiculos, estimar ocupacion de carriles o detectar peatones y ciclistas sin enviar video a la nube, reduciendo latencia y mejorando la privacidad.
- Demo y prototipado con LiteRT.js en navegador: con WebGPU en Chromium 151 sobre M4 Max el modelo corre en 14,8 ms p50, lo que permite demos interactivas de segmentacion en web sin servidor.
- Validacion de pipelines de conversion litert-torch: por su grafo puro de CNN sin operaciones incompatibles con GPU, sirve como caso de referencia para verificar conversiones de modelos PyTorch a LiteRT y medir precision numerica.

## Benchmarks y rendimiento

| Hardware / runtime | Backend | Inferencia | Carga | Notas |
|---|---|---|---|---|
| Snapdragon 8 Elite Gen 5 (Galaxy S26) | NPU Hexagon v81, LiteRT CompiledModel 2.2.0 | 5,48 ms mediana (min 5,44 ms) | 119 ms | 2,95x mas rapido que GPU; artefactos compilados con QAIRT 2.47.0 |
| Snapdragon 8 Elite Gen 5 (Galaxy S26) | GPU Adreno, LiteRT CompiledModel 2.2.0 | 16,20 ms mediana (min 15,73 ms) | 1502 ms | Archivos publicados sin modificacion |
| Raspberry Pi 5 Model B (8 GB) | CPU XNNPACK, 4 hilos, LiteRT 2.2.0.dev20260804 | 482 ms p50 | No disponible | Android/Linux edge |
| Chromium 151 en M4 Max | WebGPU, LiteRT.js 2.5.3 | 14,8 ms p50 | No disponible | Salida difiere de CPU (max rel diff 1,7e+05) |
| Pixel 8a (Tensor G3), TFLite benchmark_model | GPU OpenCL (TfLiteGpuDelegateV2) | 190/190 ops en GPU | No disponible | No se reportan ms |
| Cityscapes val (modelo original) | PyTorch, 1024x1024 | — | — | 78,8% mIoU |

## Requisitos de hardware

- VRAM/tamano de modelo: 30 MB de pesos; la salida de logits [1, 19, 128, 128] en fp32 ocupa aproximadamente 1,2 MB; la entrada [1, 3, 1024, 1024] en fp32 ocupa aproximadamente 12,6 MB.
- GPU moviles recomendadas: Adreno (Snapdragon 8 Elite Gen 5), Mali en Pixel 8a (Tensor G3). En Mali en fp16 hay un 97% de coincidencia de clases respecto a la referencia fp32.
- NPU: Hexagon v81 en Snapdragon 8 Elite Gen 5 es la opcion mas rapida (5,48 ms frente a 16,20 ms en GPU). La compilacion para NPU puede hacerse en el dispositivo al primer uso de LiteRT.
- CPU: Raspberry Pi 5 Model B con 4 hilos XNNPACK rinde 482 ms p50. Cabe en cualquier dispositivo con unos pocos cientos de MB de RAM libre.
- Consumer GPU: cabe ampliamente en cualquier GPU moderna; su uso principal son moviles y edge, no escritorio.
- Despliegue: LiteRT CompiledModel (Android, Kotlin), ai-edge-litert (Python), TFLite benchmark_model para medicion, LiteRT.js con WebGPU en navegador, y litert-torch para conversion desde PyTorch.
- Latencia: 5,48 ms en NPU, 16,20 ms en GPU Adreno, 14,8 ms en WebGPU (M4 Max), 482 ms en Raspberry Pi 5 CPU. Throughput no reportado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento Cityscapes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PIDNet-S-LiteRT (este) | ~7,6 M | 1024x1024 | 78,8% mIoU | MIT | Hugging Face, .tflite |
| PIDNet-M / PIDNet-L (misma familia) | Mayor que S (no disponible en la info) | 1024x1024 | No disponible en la info | MIT | Repositorio XuJiacong/PIDNet |
| Segmentadores de escena moviles (p. ej. DeepLabV3-MobileNet, BiSeNet) | No disponible en la info | No disponible | No disponible | Variable | Variable |

No se han publicado en la informacion disponible resultados comparativos con otros modelos; la unica referencia numerica es el 78,8% mIoU del PIDNet-S original en Cityscapes val.

## Limitaciones y advertencias

- Entrada fija de 1024x1024 en formato NCHW RGB con normalizacion ImageNet especifica; no acepta otras resoluciones ni canales sin recompilar.
- El modelo esta entrenado exclusivamente para las 19 clases de Cityscapes; en escenas interiores o dominios distintos del urbano su precision no esta garantizada.
- La salida tiene resolucion 1/8 (128x128); el upscale por vecino mas cercano produce bordes suavizados y puede perder objetos pequenos.
- En Mali GPU con fp16 la coincidencia con la referencia fp32 es del 97% de pixeles; el 3% restante puede suponer errores en fronteras o clases poco representadas.
- En WebGPU la salida difiere de CPU con una diferencia relativa maxima de 1,7e+05, por lo que no es adecuado usar LiteRT.js/WebGPU como sustituto de un backend fiable para medidas numericas.
- La conversion a NPU requiere o bien compilacion previa con QAIRT para el SoC concreto (SM8850 con QAIRT 2.47.0 en las mediciones) o bien compilacion en dispositivo al primer uso, con dependencias de diez librerias de runtime.
- No se han publicado datos de sesgo ni evaluaciones fuera de Cityscapes en la informacion disponible.
- La licencia es MIT para los pesos originales y la conversion, pero el uso en producto debe verificar la licencia del dataset Cityscapes para entrenamiento y evaluacion.
- No se dispone de informacion sobre el idioma ni sobre capacidades fuera de la segmentacion de imagenes.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/PIDNet-S-Cityscapes-LiteRT
- Paper PIDNet (arXiv:2206.02066): https://arxiv.org/abs/2206.02066
- Repositorio original de pesos: https://github.com/XuJiacong/PIDNet
- Ficha de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/pidnet-s-cityscapes/CARD.md
- Mediciones Android de referencia: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Receta para GPU en Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gpu.md
- Receta para NPU Hexagon: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Documentacion de medicion LiteRT: https://ai.google.dev/edge/litert/models/measurement
