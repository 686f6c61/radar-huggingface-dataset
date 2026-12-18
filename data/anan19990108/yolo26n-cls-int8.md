# anan19990108/yolo26n-cls-int8

## Resumen
YOLO26n-cls-int8 es una versión cuantizada a INT8 del clasificador de imágenes YOLO26n de Ultralytics, publicada por el usuario anan19990108. El modelo clasifica recortes RGB de 224 × 224 píxeles en las 1.000 clases de ImageNet y se distribuye en tres formatos: ONNX, TFLite y un contexto compilado para el procesador neuronal HTP de Qualcomm (QNN). Su objetivo es ofrecer inferencia de baja latencia en dispositivos edge con aceleración NPU, en concreto sobre la plataforma Qualcomm QCS8550 con Linux AArch64.

La relevancia de esta publicación radica en que incluye artefactos listos para producción (ONNX de 2,92 MiB, TFLite de 2,88 MiB y context.bin de 2,89 MiB) junto con scripts de ejemplo, configuración de preprocesado y resultados medidos en hardware real. La cuantización INT8 reduce el tamaño y la latencia frente al export FP32 (69,6 % Top-1 en Imagenette) manteniendo un 68,8 % Top-1 y un 90,8 % Top-5 en los tres runtimes evaluados.

El modelo deriva del checkpoint Ultralytics YOLO26n-cls y se distribuye bajo licencia AGPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN clasificadora YOLO26n-cls (Ultralytics), cuantizada a INT8 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 RGB) |
| Tipos de cuantización | INT8 (W8A8); export FP32 de referencia para comparación |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de 1.000 clases de ImageNet) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (2,92 MiB), TFLite (2,88 MiB), QNN context.bin (2,89 MiB) |

## Arquitectura y entrenamiento
El modelo es un clasificador de imágenes basado en la arquitectura YOLO26n-cls de Ultralytics, una red convolucional ligera diseñada para clasificación de 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224. La versión publicada aplica cuantización INT8 con esquema W8A8 (pesos y activaciones en 8 bits), generada a partir de los mismos pesos del checkpoint original y calibrada con 400 imágenes de entrenamiento según el flujo por defecto de Qualcomm AI Hub.

No se dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento original ni si hubo fases de ajuste fino posteriores. La model card documenta el proceso de reconstrucción (huellas del checkpoint, entradas de calibración y programas de compilación) en el directorio `examples/rebuild/`. El export ONNX usa entradas de tipo byte sin signo, mientras que el TFLite emplea enteros con signo.

## Capacidades
- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia en tres runtimes: ONNX Runtime (CPU o EP de QNN), LiteRT/TFLite (con delegado QNN) y QNN nativo sobre HTP.
- Ejecución en dispositivos edge con NPU Qualcomm (QCS8550, Linux AArch64, QAIRT 2.47.0).
- Salida de probabilidades por clase con codificación documentada en `config.json` (orden de clases, reglas de redimensionado y recorte, layouts de tensores).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión y clasificación.

## Casos de uso
- Clasificación en tiempo real en cámaras edge: el modelo procesa recortes de 224 × 224 con latencias p95 de 0,7 ms (TFLite QNN) a 2,0 ms (QNN nativo), adecuado para pipelines de vídeo en dispositivos con NPU Qualcomm.
- Filtrado previo en sistemas de visión industrial: clasificar piezas o productos en 1.000 categorías antes de enviar solo los casos relevantes a modelos más pesados.
- Organización automática de fototecas: etiquetar imágenes por clase ImageNet en dispositivos móviles o embebidos sin conexión a la nube.
- Moderación de contenido preliminar: descartar o marcar imágenes por categoría antes de un análisis más fino.
- Prototipado de aplicaciones de visión en Linux AArch64: los ejemplos incluidos (`examples/classify.py`, `examples/run-native.sh`) permiten validar el pipeline completo con ONNX, TFLite y QNN nativo.
- Benchmarking de cuantización y delegados NPU: el paquete incluye resultados medidos y scripts de reconstrucción para comparar flujos W8A8 frente al export FP32.
- Clasificación embebida de bajo consumo: el tamaño de ~2,9 MiB por artefacto facilita el despliegue en dispositivos con memoria limitada.

## Benchmarks y rendimiento
Evaluación sobre 500 imágenes de Imagenette (10 clases, manteniendo la salida completa de 1.000 clases), en Linux, con el grafo neuronal en HTP y decodificación/recorte en host:

| Runtime | Top-1 | Top-5 | JPEG a Top-5 p95 | p95 por defecto Qualcomm |
|---|---:|---:|---:|---:|
| TFLite QNN delegate | 68,8 % | 90,8 % | 0,705 ms | 0,790 ms |
| ONNX QNN EP | 68,8 % | 90,8 % | 0,737 ms | 0,902 ms |
| QNN native | 68,8 % | 90,8 % | 2,012 ms | 2,311 ms |
| Export FP32 (referencia) | 69,6 % | 91,0 % | no disponible | no disponible |

La línea base es una reconstrucción del flujo W8A8 por defecto de Qualcomm AI Hub con los mismos pesos y 400 imágenes de entrenamiento. Los tiempos excluyen lectura de ficheros e inicialización del modelo.

## Requisitos de hardware
- VRAM/memoria: cada artefacto ocupa entre 2,88 y 2,92 MiB; la huella en memoria es mínima y cabe en dispositivos embebidos.
- GPU/NPU recomendadas: Qualcomm QCS8550 con HTP para QNN nativo y delegados; en CPU funciona vía ONNX Runtime o LiteRT sin aceleración.
- Cabe en cualquier GPU consumer y en CPU: el modelo es lo bastante pequeño para ejecutarse en Raspberry Pi, móviles o portátiles sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU o QNN EP), LiteRT/TFLite con delegado QNN, y QNN nativo con `qnn-net-run` (QAIRT 2.47.0, Linux AArch64).
- Latencia: p95 de JPEG a Top-5 de 0,705 ms (TFLite QNN), 0,737 ms (ONNX QNN EP) y 2,012 ms (QNN nativo) en el hardware evaluado. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Top-1 (Imagenette, 1.000 clases) | Licencia | Formatos |
|---|---|---|---|---|---|
| YOLO26n-cls-int8 (este) | no disponible | 224 × 224 RGB | 68,8 % (INT8) / 69,6 % (FP32) | AGPL-3.0 | ONNX, TFLite, QNN |
| YOLO26n-cls FP32 (Ultralytics) | no disponible | 224 × 224 RGB | 69,6 % | AGPL-3.0 | PyTorch (.pt) |
| Flujo W8A8 por defecto de Qualcomm AI Hub | no disponible | 224 × 224 RGB | no disponible (línea base) | no disponible | QNN |

No se dispone de datos de otros clasificadores comparables (por ejemplo, MobileNet o EfficientNet cuantizados) en la información proporcionada.

## Limitaciones y advertencias
- Licencia AGPL-3.0: el uso en productos o servicios propietarios requiere cumplir las obligaciones de copyleft o adquirir una licencia comercial de Ultralytics.
- La evaluación se realizó sobre Imagenette (10 clases de ImageNet), no sobre el conjunto completo de validación de ImageNet; el rendimiento en las 900 clases restantes no está documentado.
- La cuantización INT8 introduce una pérdida de 0,8 puntos de Top-1 y 0,2 de Top-5 frente al export FP32.
- El contexto QNN nativo está compilado específicamente para QCS8550, Linux AArch64 y QAIRT 2.47.0; no es portable a otras plataformas sin recompilación.
- El modelo solo clasifica imágenes en las 1.000 clases de ImageNet; no detecta objetos, no segmenta ni genera texto.
- Riesgo de sesgo heredado del dataset ImageNet y del checkpoint original de Ultralytics; no se documentan análisis de sesgo.
- No hay información sobre parámetros totales, dataset de entrenamiento ni proceso de calibración más allá de las 400 imágenes citadas.

## Enlaces
- Hugging Face: https://huggingface.co/anan19990108/yolo26n-cls-int8
- Paquete de descarga (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/yolo26n-cls-int8-onnx-tflite-qnn
- Checkpoint original Ultralytics YOLO26n-cls: https://huggingface.co/Ultralytics/YOLO26/resolve/070ac3c51435984d992ba92eb3f234daf4e4500d/yolo26n-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Resultados de evaluación: https://huggingface.co/anan19990108/yolo26n-cls-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Ejemplo de reconstrucción: https://huggingface.co/anan19990108/yolo26n-cls-int8-onnx-tflite-qnn/blob/main/examples/rebuild/README.md
