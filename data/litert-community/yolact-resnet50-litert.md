# litert-community/YOLACT-ResNet50-LiteRT

## Resumen

YOLACT-ResNet50-LiteRT es una conversión a LiteRT (TFLite) del modelo YOLACT con backbone ResNet50, publicado por la comunidad litert-community. YOLACT (ICCV 2019) resuelve la segmentación de instancias en tiempo real: en lugar de refinar máscaras por región, predice coeficientes de máscara por instancia y los combina linealmente con un conjunto de máscaras prototipo, lo que permite obtener segmentaciones por objeto en una sola pasada.

El artefacto principal es un grafo `yolact.tflite` de 125 MB que se ejecuta íntegramente en el delegado GPU de LiteRT `CompiledModel` (138 de 138 nodos en el delegado, una sola partición), con la decodificación ligera (NMS y combinación lineal de máscaras) en host. Está orientado a dispositivos móviles y edge: Android con GPU o NPU, Raspberry Pi 5 en CPU y navegador con WebGPU mediante LiteRT.js.

Su relevancia actual es práctica: demuestra que un detector-segmentador clásico de CNN pura, con una única parcheación en el stem de ResNet50 (el `MaxPool2d(padding=1)` se sustituye por pad a cero más maxpool sin padding), se convierte de forma completa a aceleración GPU/NPU sin caídas a CPU, con latencias de 14,3 ms en NPU y 38,4 ms en GPU en un Galaxy S26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLACT-ResNet50 (CNN pura: ResNet50 + FPN + protonet + cabezas de localización, confianza y coeficientes de máscara; sin convoluciones deformables) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada fija de imagen) |
| Tipos de cuantizacion | no disponible (el repo distribuye un grafo LiteRT; el modelo base figura como `quantized` respecto a `dbolya/yolact-resnet50`) |
| Idiomas soportados | no disponible (modelo de segmentación de imágenes, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | LiteRT/TFLite (`yolact.tflite`) más `priors.bin` (19248 priors SSD `[cx,cy,w,h]` en float32) |
| Entrada | `[1, 3, 550, 550]` NCHW, BGR, normalizada como `(x - [103.94,116.78,123.68]) / [57.38,57.12,58.40]` (sin dividir por 255) |
| Salidas | `loc [1,19248,4]`, `conf [1,19248,81]` (softmax con fondo), `mask [1,19248,32]`, `proto [1,138,138,32]` |
| Dataset | COCO (81 clases incluyendo fondo) |
| Tamano del repo | 0,1 GB (pesos de 125 MB) |
| Libreria | litert |

## Arquitectura y entrenamiento

YOLACT-ResNet50 es una red convolucional pura. El backbone ResNet50 extrae características que se combinan mediante una FPN; sobre ellas actúan la protonet, que genera 32 máscaras prototipo de 138x138, y las cabezas de predicción, que producen 19248 detecciones candidatas sobre priors tipo SSD con localización de caja, confianza por clase y 32 coeficientes de máscara. La máscara final de cada instancia se obtiene como `sigmoid(proto @ coeff)`, recortada a la caja y reescalada. El modelo base es `dbolya/yolact-resnet50`, concretamente los pesos `yolact_resnet50_54_800000` del repositorio `dbolya/yolact`, con licencia MIT. No hay datos en la información disponible sobre el número de tokens, composición del dataset de entrenamiento ni sobre fases de RLHF o DPO; el entrenamiento original de YOLACT se realiza sobre COCO.

La innovación técnica de esta conversión es que todo el grafo corre en el delegado GPU de LiteRT `CompiledModel` sin fallback a CPU: 138 de 138 nodos y una sola partición, con correlación de dispositivo de 0,99999 a 1,0 frente a PyTorch en las cuatro salidas crudas. Para lograrlo se aplica un único parche: el `MaxPool2d(padding=1)` del stem de ResNet50 se loweriza a un PADV2 con `-inf` que Mali rechaza, y se sustituye por pad a cero más maxpool sin padding, equivalente exacto tras la ReLU. Además, la FPN se hace trazable desactivando el JIT de YOLACT (`use_jit=False`). En CPU el resultado es exacto frente a PyTorch (correlación 1,0). El NMS y la combinación lineal de máscaras se ejecutan en host.

## Capacidades

- Segmentación de instancias en tiempo real sobre imágenes RGB con resolución de entrada fija de 550x550 píxeles.
- Detección de cajas delimitadoras con localización tipo SSD (`variances=[0.1,0.2]`) y clasificación en 80 clases COCO más fondo.
- Generación de máscaras por instancia mediante combinación lineal de 32 prototipos, no segmentación semántica agregada.
- Ejecución completamente en dispositivo con LiteRT `CompiledModel` en GPU, NPU (Hexagon/QNN HTP), CPU con XNNPACK y navegador con WebGPU mediante LiteRT.js.
- Sin capacidades de texto, código, matemáticas, tool calling, agentes, razonamiento multi-paso, audio ni multilingüismo: es un modelo exclusivamente visual.
- Salidas numéricas reutilizables por el host: el consumidor controla umbrales de confianza, IoU de NMS y top-k en su propia implementación.

## Casos de uso

- Segmentación de instancias en apps Android de realidad aumentada: el grafo corre en GPU o NPU del móvil con latencias de 14 a 38 ms, lo que permite recortar y recolocar objetos detectados sobre el vídeo de cámara en tiempo real sin enviar fotogramas a la nube.
- Conteo y clasificación de objetos en agricultura e inventario: uso offline en campo con umbral de confianza ajustable y máscaras por instancia para contar plantas, frutos o piezas individuales aunque se solapen parcialmente.
- Demo web interactiva sin servidor: con LiteRT.js y WebGPU en Chromium el modelo se ejecuta en el navegador (63,1 ms p50 en M4 Max) con salida equivalente a CPU, útil para herramientas de prueba de concepto sobre imágenes subidas por el usuario.
- Prototipado en Raspberry Pi 5 para robótica educativa o pequeñas líneas de montaje: a 1096 ms p50 en CPU/XNNPACK con 4 hilos permite procesamiento a aproximadamente 1 fotograma por segundo, suficiente para inspección no crítica o tareas de captura intermitente.
- Generación de máscaras para pipelines de anotación y recorte: al exponer coeficientes y prototipos por separado, se pueden aplicar umbrales de máscara personalizados o combinar varias instancias para crear conjuntos de datos de segmentación.
- Análisis de escenas con restricción de privacidad: el procesamiento íntegro en dispositivo evita enviar imágenes a servidores externos, adecuado en contextos sanitarios, industriales o de vigilancia con requisitos de datos locales.
- Selección de objetos en la interfaz: con las cajas y máscaras por instancia devueltas al host, una app puede permitir al usuario tocar un objeto para aislarlo y recortarlo, dado que la decodificación y el NMS se personalizan en Kotlin o Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, máscara AP, MMLU, HumanEval, GSM8K) en la información disponible. Sí hay mediciones de latencia en dispositivo del artefacto LiteRT:

| Plataforma | Backend | Latencias p50 |
|---|---|---|
| Galaxy S26 (Snapdragon 8 Elite Gen 5, Hexagon v81) | LiteRT 2.2.0, NPU (QNN/HTP) | 14,3 ms (mín. 13,89 ms); carga 158 ms |
| Galaxy S26 | LiteRT 2.2.0, GPU (ML Drift / Adreno) | 38,4 ms (mín. 31,57 ms); carga 2060 ms |
| Raspberry Pi 5 | LiteRT 2.2.0.dev20260804, CPU/XNNPACK 4 hilos | 1096 ms |
| Navegador, Chromium 151 en M4 Max | LiteRT.js 2.5.3, WebGPU | 63,1 ms; salida equivalente a CPU |
| Pixel 8a (Tensor G3, Android 16) | LiteRT `CompiledModel` (GPU) y TFLite `TfLiteGpuDelegateV2` | 138/138 nodos en GPU; el delegado clásico OpenCL es más lento que `LITERT_CL` (sin cifras exactas en la información) |

La NPU Hexagon es 2,67 veces más rápida que la GPU en inferencia (14,34 ms frente a 38,37 ms) y carga 13,02 veces más rápido (158 ms frente a 2060 ms). Las mediciones se hicieron con 5 ejecuciones de calentamiento y N=50 medidas, mediana reportada, y estado térmico `NONE` mantenido (headroom 0,77 frente a umbral de 1,0).

## Requisitos de hardware

- VRAM o memoria: el modelo ocupa 125 MB, más 19248x4 priors (~0,3 MB) y los búferes intermedios de `proto [138,138,32]` (unos 2,4 MB en float32). El repo completo es de 0,1 GB, de modo que cabe holgadamente en cualquier móvil, SBC o GPU consumer.
- GPUs y aceleradores recomendados: Snapdragon con NPU Hexagon v81 (medido), Adreno GPU vía LiteRT `CompiledModel`, GPU Mali (requiere el parche del stem para evitar el PADV2 con `-inf`), WebGPU en navegador. En Pixel 8a (Tensor G3) el grafo completo cae en GPU con 138/138 nodos.
- En GPU consumer de escritorio no hay datos medidos; por el tamaño y la resolución de entrada cabe en tarjetas como RTX 4090 sin problema de memoria, pero la conversión está orientada a LiteRT y no se publican cifras para esos entornos.
- Opciones de despliegue: LiteRT `CompiledModel` en Android (Kotlin), LiteRT / `ai-edge-litert` en Python con el `Interpreter`, TFLite `benchmark_model` con el delegado GPU OpenCL para medición, LiteRT.js con WebGPU en navegador.
- Latencia y throughput: de 14,3 ms a 38,4 ms p50 en un SoC de referencia moderno, 63,1 ms en WebGPU en M4 Max y 1096 ms en Raspberry Pi 5 en CPU a 4 hilos.
- La parte host (decodificación SSD, NMS por clase con umbral de puntuación ~0,3 e IoU 0,5, y combinación de máscaras) consume CPU y debe tenerse en cuenta en el presupuesto temporal si se encadenan fotogramas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLACT-ResNet50-LiteRT | no disponible (pesos de 125 MB) | Imagen 550x550 | 14,3 ms NPU / 38,4 ms GPU en Galaxy S26; segmentación por instancia en una pasada | MIT | Hugging Face, litert-community |
| YOLACT-ResNet50 original (dbolya/yolact) | no disponible | Imagen 550x550 | Entrenado sobre COCO (`yolact_resnet50_54_800000`); sin mediciones en dispositivo en la información | MIT | Repositorio GitHub y pesos del autor |
| YOLACT (variantes con convoluciones deformables) | no disponible | Imagen 550x550 | Mejoras de precisión reportadas en el paper frente a la variante base, pero no incluirían la conversión GPU de LiteRT | MIT | Repositorio `dbolya/yolact` |
| Máscaras R-CNN / Mask R-CNN | no disponible | no disponible | No disponible | no disponible | no disponible |

Los datos de rendimiento comparativos de los modelos alternativos no están disponibles en la información proporcionada; solo se confirma que el modelo base es `dbolya/yolact-resnet50` con pesos `yolact_resnet50_54_800000`.

## Limitaciones y advertencias

- Sesgos: el modelo está entrenado sobre clases COCO y hereda los sesgos y la cobertura limitada de ese dataset; objetos o conceptos fuera de esas 80 categorías no se segmentan correctamente.
- Alucinación: en detección existen falsos positivos con confianza no despreciable; el umbral de puntuación ~0,3 y el IoU 0,5 por clase son valores por defecto del ejemplo y deben validarse para cada aplicación.
- Resolución fija de 550x550: objetos pequeños o escenas de alta densidad pueden perder detecciones; no hay datos disponibles sobre curvas de precisión por tamaño de objeto.
- Limitación de idioma: no aplica; es un modelo visual sin componente lingüístico.
- Restricción de entrada: el formato es NCHW en BGR con normalización `(x - [103.94,116.78,123.68]) / [57.38,57.12,58.40]` sin dividir por 255; cualquier error en el preprocesado degrada la salida sin aviso.
- Dependencia del host: la decodificación, el NMS y la combinación lineal de máscaras no forman parte del grafo LiteRT; sin `priors.bin` y la implementación host el modelo no produce resultados utilizables.
- Compatibilidad GPU: el grafo original falla en Mali por el PADV2 con `-inf` en el stem; solo la versión parcheada del repo es portable. El delegado GPU clásico de TFLite (`TfLiteGpuDelegateV2`) es más lento que `CompiledModel` en el mismo grafo.
- Licencia MIT permisiva, sin restricciones de uso comercial conocidas, siempre que se mantenga el aviso de copyright; los pesos derivan de los pesos originales de YOLACT también en MIT.
- Estado del artefacto: el repositorio tiene 111 descargas y 1 like, y se ha actualizado el 24 de diciembre de 2026; no hay resultados de precisión publicados en la model card, por lo que conviene medir mAP/mask AP en el propio dominio antes de llevarlo a producción.
- Latencia no determinista entre plataformas: las mediciones térmicas y de versión de LiteRT (2.2.0 / 2.2.0.dev20260804) deben replicarse en el dispositivo objetivo, especialmente en entornos con throttling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/YOLACT-ResNet50-LiteRT
- Modelo base: https://huggingface.co/dbolya/yolact-resnet50
- Repositorio YOLACT: https://github.com/dbolya/yolact
- Paper YOLACT (arXiv 1904.02689): https://arxiv.org/abs/1904.02689
- Registro de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/yolact-resnet50/CARD.md
- Herramienta de medición TFLite `benchmark_model`: https://ai.google.dev/edge/litert/models/measurement
