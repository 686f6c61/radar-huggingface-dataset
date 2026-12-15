# anan19990108/yolov10n_tflite

## Resumen

`anan19990108/yolov10n_tflite` es un repositorio de exportaciones TFLite cuantizadas del detector de objetos YOLOv10n, el modelo más pequeño de la familia YOLOv10 publicada por THU-MIG (Tsinghua University) y Ultralytics. El repositorio lo mantiene el usuario `anan19990108` y contiene tres ficheros `.tflite` de 640×640 con distintos grados de cuantización (INT8 completo, núcleo cuantizado con entrada/salida FP32 y cuantización parcial), pensados para inferencia en dispositivos con LiteRT/TFLite.

El modelo resuelve detección de objetos end-to-end sin NMS (non-maximum suppression), una de las innovaciones de YOLOv10, con una única salida de forma `[1, 300, 6]` que codifica hasta 300 detecciones (coordenadas, confianza y clase). Su relevancia es práctica: ofrece una versión cuantizada de ~3 MiB apta para despliegue en móvil o edge, aunque la propia model card advierte de que la detección end-to-end no está validada y de que los términos de redistribución no están resueltos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOv10n (CNN, detección end-to-end sin NMS) |
| Parámetros totales | no disponible (variante "n" de YOLOv10; el fichero TFLite ocupa ~2,95 MiB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | INT8 (completa), núcleo cuantizado con I/O FP32, cuantización parcial (77 tensores cuantizados) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | TFLite (`.tflite`) |

## Arquitectura y entrenamiento

YOLOv10n es un detector de objetos de la familia YOLOv10 basado en una red convolucional con cabeza de detección end-to-end que elimina la necesidad de NMS en post-procesado, devolviendo directamente un tensor `[1, 300, 6]`. Los tres ficheros TFLite exportados operan sobre entradas de 640×640×3 y producen 504, 503 y 77 tensores cuantizados respectivamente según la variante.

No hay información sobre el entrenamiento específico de estas exportaciones en la model card. El autor indica que los pesos coinciden con 65 tensores de convolución de los checkpoints `yolov10n.pt` v8.3.0 de Ultralytics y `yolov10n.pt` v1.1 de THU-MIG dentro de la tolerancia de cuantización. Las exportaciones se generaron con Ultralytics 8.3.248 y Andrew Chiao preparó los ficheros TFLite. Las dos variantes con cuantización más extensa mantienen tensores en coma flotante en la cabeza de salida, incluyendo Top-K.

## Capacidades

- Detección de objetos end-to-end sobre imágenes RGB de 640×640, con salida de hasta 300 detecciones.
- Inferencia cuantizada INT8 para ejecución en CPU/edge mediante LiteRT (`ai-edge-litert`).
- Tres variantes de interfaz de tensor: INT8 I/O, FP32 I/O con núcleo cuantizado y FP32 I/O con cuantización parcial.
- Ejecución sin NMS en post-procesado (característica de YOLOv10).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Detección de objetos en aplicaciones móviles Android/iOS: los ficheros TFLite de ~3 MiB se integran con LiteRT y permiten inferencia local sin conexión, adecuados para apps de conteo, señalización o accesibilidad.
- Sistemas embebidos y edge computing: el tamaño reducido y la cuantización INT8 permiten ejecutar detección en Raspberry Pi, Jetson Nano o microcontroladores con acelerador NPU compatible con TFLite.
- Prototipado de pipelines de visión: la salida `[1, 300, 6]` simplifica el post-procesado al evitar NMS, útil para validar rápidamente ideas en investigación.
- Control de calidad industrial en línea: detección de defectos o piezas en cinta transportadora con latencia baja en dispositivos locales.
- Análisis de vídeo en tiempo real en dispositivos con recursos limitados: la variante INT8 completa reduce el coste computacional frente a FP32.
- Investigación comparativa de cuantización: las tres variantes permiten estudiar el impacto de distintos niveles de cuantización en la precisión de detección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los tres exports pasaron una comprobación de tensores en CPU con LiteRT, pero la precisión etiquetada y la latencia en dispositivo no están reportadas.

## Requisitos de hardware

- VRAM/RAM estimada: ~3 MiB de pesos por variante; el consumo en ejecución depende del runtime LiteRT y del tamaño de los tensores intermedios (entrada 640×640×3).
- GPU recomendadas: no requiere GPU; diseñado para CPU, DSP o NPU compatibles con TFLite/LiteRT.
- Cabe en cualquier dispositivo consumer, incluidos móviles y microcontroladores con suficiente memoria para los tensores intermedios.
- Opciones de despliegue: LiteRT (`ai-edge-litert`), TensorFlow Lite, Android Neural Networks API, ejecución en Python con `ai-edge-litert` y `numpy`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `anan19990108/yolov10n_tflite` | no disponible (~3 MiB TFLite) | 640×640 | AGPL-3.0 | Hugging Face |
| YOLOv10n (THU-MIG, `jameslahm/yolov10n`) | ~2,3 M | 640×640 | AGPL-3.0 | Hugging Face / GitHub |
| YOLOv8n (Ultralytics) | ~3,2 M | 640×640 | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLOv5n (Ultralytics) | ~1,9 M | 640×640 | AGPL-3.0 | GitHub |

Los tres modelos comparables son detectores de la misma categoría (variantes "nano" para edge). YOLOv10n destaca por la detección end-to-end sin NMS; YOLOv8n y YOLOv5n requieren NMS en post-procesado. No hay datos de rendimiento comparativo en la información disponible.

## Limitaciones y advertencias

- La model card advierte explícitamente de que la detección end-to-end no está validada.
- La procedencia de la exportación original y los términos de redistribución están parcialmente sin resolver; los términos de redistribución de los ficheros TFLite no están verificados.
- Las convenciones de coordenadas de fila y de ID de clase necesitan confirmación frente a la exportación original.
- La licencia AGPL-3.0 impone obligaciones de código abierto para uso comercial y redistribución.
- La precisión etiquetada y la latencia en dispositivo no están reportadas, por lo que no se puede garantizar rendimiento en producción.
- El archivo de entrada histórico no está registrado, lo que dificulta la trazabilidad completa.
- Los dos grafos más cuantizados mantienen tensores en coma flotante en la cabeza de salida (incluido Top-K), por lo que no son INT8 puros de extremo a extremo.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov10n_tflite
- Model card de YOLOv10n original: https://huggingface.co/jameslahm/yolov10n
- Repositorio THU-MIG YOLOv10: https://github.com/THU-MIG/yolov10
- Checkpoint Ultralytics `yolov10n.pt` v8.3.0: https://github.com/ultralytics/assets/releases/download/v8.3.0/yolov10n.pt
- Checkpoint THU-MIG `yolov10n.pt` v1.1: https://github.com/THU-MIG/yolov10/releases/download/v1.1/yolov10n.pt
- Ultralytics 8.3.248 en PyPI: https://pypi.org/project/ultralytics/8.3.248/
- Licencia Ultralytics: https://www.ultralytics.com/license
