# anan19990108/yolov5s_tflite

## Resumen

YOLOv5s TFLite es una colección de cuatro exportaciones en formato TensorFlow Lite del detector de objetos YOLOv5s de Ultralytics, preparadas por el usuario anan19990108 (Andrew Chiao según la model card). El paquete ofrece variantes a 320 y 640 píxeles de resolución de entrada, cada una en precisión completa FP32 y en cuantización INT8, lo que permite desplegar detección de objetos en entornos sin GPU o con recursos muy limitados.

El modelo resuelve el problema de llevar un detector YOLOv5 estándar a dispositivos de borde, navegadores o móviles mediante LiteRT (antes TensorFlow Lite). La variante cuantizada ocupa solo 7,35 MiB frente a los 27,77 MiB de la FP32, manteniendo las tres cabezas de detección con strides 8, 16 y 32 y 255 canales por cabeza (80 clases COCO más coordenadas y objectness).

Es relevante porque permite ejecutar detección de objetos COCO en CPU pura con un consumo de memoria mínimo, aunque el propio autor advierte que no se han publicado métricas de precisión ni latencias medidas, y que los términos de licencia para redistribuir estas exportaciones históricas están sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN YOLOv5s (Ultralytics), exportada a TensorFlow Lite / LiteRT |
| Parametros totales | no disponible (pesos derivados de yolov5s.pt v5.0) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32 y INT8 (entrada UINT8, escala 1/255, zero point 0) |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | AGPL-3.0 (etiqueta de Hugging Face); el árbol fuente v5.0 es GPL-3.0 y los términos de redistribución están sin verificar |
| Formato de pesos | TFLite (.tflite), cuatro ficheros: fp32_320, fp32_640, int8_320, int8_640 |
| Resoluciones de entrada | 320x320 y 640x640, layout NHWC |
| Salidas | 3 cabezas de 255 canales: (1,80,80,255), (1,40,40,255), (1,20,20,255) a 640 |
| Clases | 80 clases COCO (fichero yolov5s.labels incluido) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es la red YOLOv5s original de Ultralytics, una CNN de una sola etapa con tres cabezas de detección a distintos strides (8, 16 y 32), exportada a TFLite. No se ha reentrenado ni ajustado: las cuatro exportaciones coinciden con 59 tensores de pesos convolucionales del checkpoint oficial `yolov5s.pt` v5.0. El autor indica que la misma comprobación no encontró coincidencias con los checkpoints v4.0 ni v6.0, por lo que el modelo base es específicamente la versión 5.0.

No se documentan en la información disponible los detalles del dataset de entrenamiento original (COCO es el estándar para YOLOv5s, pero no se confirma explícitamente), el número de tokens o épocas, ni si hubo técnicas de ajuste adicionales. La model card solo menciona que los cuatro exports pasaron una comprobación de tensores en CPU con LiteRT y que la precisión etiquetada y la latencia en dispositivo no se han reportado. El manifiesto de exportación original con los anchors exactos no está disponible en el repositorio.

## Capacidades

- Detección de objetos en imágenes RGB con 80 clases del dataset COCO.
- Tres escalas de detección simultáneas (strides 8, 16 y 32) para objetos pequeños, medianos y grandes.
- Inferencia en CPU pura mediante LiteRT (`ai_edge_litert`), sin necesidad de GPU.
- Ejecución en dispositivos de borde y móviles gracias al formato TFLite y a la cuantización INT8.
- Entrada FP32 en rango [0,1] para las variantes de precisión completa; entrada UINT8 directa para las cuantizadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un detector visual.
- No incluye visión-lenguaje, audio ni modo thinking.

## Casos de uso

- Detección de objetos en aplicaciones móviles: la variante INT8 de 7,35 MiB cabe en el almacenamiento de un teléfono y se ejecuta en CPU, permitiendo detectar personas, vehículos o animales en tiempo real sin conexión.
- Vigilancia con cámaras IP en dispositivos de bajo coste: la versión 320 INT8 reduce el coste computacional y puede correr en una Raspberry Pi o similar para alertar de intrusiones.
- Análisis de imágenes en el navegador: TFLite se integra con TensorFlow.js y LiteRT, de modo que el detector puede ejecutarse en el cliente sin enviar imágenes a un servidor.
- Preprocesado en pipelines de visión por computador: usar YOLOv5s TFLite como primer filtro para recortar regiones de interés antes de un modelo más pesado (OCR, clasificación fina).
- Robótica y drones con recursos limitados: la variante 320 FP32 o INT8 permite detección a bordo en placas embebidas con poca memoria.
- Prototipado rápido de demos de detección: el ejemplo de la model card con `ai_edge_litert`, NumPy y Pillow permite validar el contrato de entrada/salida en pocas líneas antes de integrar el decodificado y NMS propios.
- Aplicaciones de conteo en retail o agricultura: detección de productos, personas o frutos en imágenes fijas con la variante 640 para mayor precisión en objetos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la precisión etiquetada (mAP) y la latencia en dispositivo no se han reportado; solo se confirma que los cuatro exports pasaron una comprobación de tensores en CPU con LiteRT.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; en GPU, las variantes INT8 requieren menos de 1 GB y las FP32 en torno a 1 GB, aunque no se han publicado medidas.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y LiteRT, no para CUDA.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en placas embebidas y móviles.
- Opciones de despliegue: LiteRT / `ai_edge_litert` (recomendado por el autor), TensorFlow Lite clásico, TensorFlow.js, y cualquier runtime compatible con TFLite.
- Latencia y throughput: no disponibles; el autor no ha medido latencias en dispositivo.
- Memoria: el fichero INT8 ocupa 7,35 MiB en disco; el FP32, 27,77 MiB.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv5s TFLite (este) | no disponible | 320 / 640 | FP32, INT8 | AGPL-3.0 (redistribución sin verificar) | Hugging Face, 4 ficheros TFLite |
| YOLOv5s original (Ultralytics) | ~7,2 M (referencia pública) | 640 | PyTorch FP32/FP16 | GPL-3.0 | GitHub Ultralytics |
| YOLOv8n (Ultralytics) | no disponible en esta ficha | 640 | PyTorch, ONNX, TFLite | AGPL-3.0 | GitHub Ultralytics |
| YOLOv5n | no disponible en esta ficha | 320 / 640 | PyTorch | GPL-3.0 | GitHub Ultralytics |

Nota: los datos de los modelos comparativos no provienen de la información proporcionada y se indican solo como referencia de categoría; no se han verificado en esta ficha.

## Limitaciones y advertencias

- No se han publicado métricas de precisión (mAP) ni latencias; no es posible evaluar su rendimiento real frente al YOLOv5s original sin medirlo.
- La licencia es AGPL-3.0 según la etiqueta de Hugging Face, pero la model card advierte que los términos para redistribuir estas exportaciones históricas están sin verificar y que el árbol fuente v5.0 es GPL-3.0. Es imprescindible revisar la licencia de Ultralytics antes de uso comercial.
- El modelo solo detecta las 80 clases COCO; no cubre clases personalizadas.
- Requiere preprocesado que preserve la relación de aspecto, los anchors correspondientes a YOLOv5, decodificado de las tres cabezas y NMS; la model card no incluye el manifiesto exacto de anchors.
- El ejemplo de la model card estira la imagen a 640x640, lo que distorsiona la relación de aspecto; no debe usarse tal cual en producción.
- La cuantización INT8 puede degradar la precisión respecto a FP32; no se han publicado comparativas.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí de falsos positivos y negativos propios de un detector no validado.
- El repositorio es de un tercero, no oficial de Ultralytics; la trazabilidad de los pesos está documentada solo mediante hashes en `evaluation/results.json`.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov5s_tflite
- FP32 320: https://huggingface.co/anan19990108/yolov5s_tflite/resolve/main/yolov5s_fp32_320.tflite
- FP32 640: https://huggingface.co/anan19990108/yolov5s_tflite/resolve/main/yolov5s_fp32_640.tflite
- INT8 320: https://huggingface.co/anan19990108/yolov5s_tflite/resolve/main/yolov5s_int8_320.tflite
- INT8 640: https://huggingface.co/anan19990108/yolov5s_tflite/resolve/main/yolov5s_int8_640.tflite
- Etiquetas COCO: https://huggingface.co/anan19990108/yolov5s_tflite/blob/main/yolov5s.labels
- Checksums SHA-256: https://huggingface.co/anan19990108/yolov5s_tflite/blob/main/SHA256SUMS
- Resultados de evaluación: https://huggingface.co/anan19990108/yolov5s_tflite/blob/main/evaluation/results.json
- Checkpoint fuente YOLOv5s v5.0: https://github.com/ultralytics/yolov5/releases/download/v5.0/yolov5s.pt
- Licencia del árbol v5.0: https://github.com/ultralytics/yolov5/blob/v5.0/LICENSE
- Términos de licencia actuales de Ultralytics: https://www.ultralytics.com/license
