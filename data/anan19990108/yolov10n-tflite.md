# anan19990108/yolov10n-tflite

## Resumen

YOLOv10n TFLite es un conjunto de tres exportaciones en formato TFLite del detector de objetos YOLOv10n, la variante "nano" de la familia YOLOv10 publicada por el grupo THU-MIG (Universidad de Tsinghua). El modelo original es un detector de objetos en tiempo real con arquitectura YOLO sin NMS (non-maximum suppression), y estas exportaciones lo convierten a TensorFlow Lite con distintos grados de cuantizacion para su despliegue en entornos de inferencia ligera, principalmente CPU y dispositivos de borde.

El repositorio, publicado por el usuario anan19990108, no contiene pesos nuevos ni un modelo reentrenado: son conversiones de los checkpoints oficiales `yolov10n.pt` (Ultralytics v8.3.0 y THU-MIG v1.1) verificadas contra 65 tensores de peso convolucionales. El autor de las exportaciones es Andrew Chiao. El interes practico esta en disponer de un detector de 640x640 con salida fija de 300 detecciones en un fichero de menos de 3 MiB, apto para moviles, Raspberry Pi y microcontroladores con LiteRT.

Los tres ficheros difieren en el tipo de dato de entrada y salida y en el numero de tensores cuantizados: la variante completa INT8 (504 tensores cuantizados), la de nucleo cuantizado con entrada y salida FP32 (503) y una parcialmente cuantizada (77). El modelo no incluye model card de rendimiento ni resultados de precision etiquetados; la validacion se limita a una comprobacion tensorial en CPU con LiteRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10n (detector de objetos CNN, sin NMS) |
| Parametros totales | no disponible (variante nano de YOLOv10; el fichero TFLite pesa ~2,95 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 640x640x3) |
| Tipos de cuantizacion | INT8 completo (entrada/salida INT8), nucleo INT8 con E/S FP32, cuantizacion parcial INT8 (77 tensores) |
| Idiomas soportados | no aplica (deteccion de objetos; sin capacidades linguisticas) |
| Licencia | AGPL-3.0 segun el marcador embebido de Ultralytics; terminos de redistribucion de los ficheros TFLite sin verificar |
| Formato de pesos | TFLite (`.tflite`), tres variantes; checksums SHA-256 incluidos |

## Arquitectura y entrenamiento

El modelo subyacente es YOLOv10n, un detector de una etapa con backbone CNN y cabeza de deteccion que elimina la necesidad de NMS en postproceso mediante asignacion dual consistente (consistent dual assignments) durante el entrenamiento. La red procesa una imagen de 640x640 píxeles y produce directamente un tensor de salida `[1, 300, 6]`, donde las 300 filas corresponden a detecciones y las 6 columnas codifican coordenadas y clase (la convencion exacta de coordenadas y de identificadores de clase, segun la propia model card, queda pendiente de confirmar contra la exportacion original).

No se aportan datos sobre el entrenamiento: ni numero de tokens (no aplica), ni composicion del dataset (COCO es el habitual en YOLOv10, pero no se confirma en la informacion disponible), ni si hubo ajuste posterior. La innovacion tecnica relevante en este repositorio es la propia conversion a TFLite: se preservan 65 tensores de peso convolucionales de los checkpoints oficiales dentro de la tolerancia de cuantizacion, y se ofrecen tres niveles de cuantizacion para adaptarse a distintos backends de LiteRT. Las variantes con cuantizacion mas agresiva mantienen tensores en coma flotante en la cabeza de salida, incluido el Top-K.

## Capacidades

- Deteccion de objetos en imagenes RGB de 640x640 con salida fija de 300 detecciones.
- Inferencia en CPU mediante el interprete LiteRT (`ai-edge-litert`), sin necesidad de GPU.
- Tres perfiles de cuantizacion para equilibrar precision y compatibilidad de backend.
- Entrada y salida INT8 nativas en la variante completa, con escala de entrada 1/255 y punto cero -128.
- Despliegue en dispositivos de borde y moviles gracias al tamano reducido (~2,95 MiB por fichero).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.
- No incluye modo thinking, vision generativa ni audio.

## Casos de uso

- Deteccion de objetos en tiempo real en moviles y tablets: la variante INT8 completa permite ejecutar el detector en el interprete LiteRT de Android o iOS con un fichero de menos de 3 MiB, adecuado para apps de realidad aumentada o escaneo de productos.
- Vigilancia y analitica de video en dispositivos de borde: sobre Raspberry Pi o cámaras IP con CPU, la variante de nucleo cuantizado con E/S FP32 simplifica la integracion con pipelines que ya trabajan en coma flotante.
- Automatizacion industrial y control de calidad: deteccion de defectos o piezas en cadenas de montaje donde la latencia y el consumo importan mas que la precision maxima, aprovechando la salida fija de 300 detecciones sin NMS.
- Sistemas de conteo y aforo: conteo de personas o vehiculos en imagenes fijas o flujos de baja cadencia, con la ventaja de que la salida ya viene postprocesada sin NMS.
- Prototipado rapido en notebooks y entornos sin GPU: el ejemplo de la model card ejecuta el modelo en CPU con `ai-edge-litert`, `numpy` y `Pillow`, lo que facilita pruebas de concepto.
- Despliegue en microcontroladores con LiteRT for Microcontrollers: la variante parcialmente cuantizada (77 tensores INT8) reduce los requisitos de operadores cuantizados y puede encajar en hardware con soporte limitado de kernels INT8.
- Preprocesado en pipelines de vision mas amplios: usar el detector como etapa de regiones de interes antes de un clasificador o de un modelo OCR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la precision etiquetada y la latencia en dispositivo no se han reportado, y que la validacion se limita a una comprobacion tensorial en CPU con LiteRT para las tres exportaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso habitual; el modelo esta pensado para CPU. En GPU, el fichero de ~3 MiB ocupa un espacio despreciable, pero no se documenta soporte GPU de LiteRT para estas variantes.
- GPU recomendadas: no disponibles; el diseno apunta a CPU y aceleradores de borde (NPU/DSP de moviles, Edge TPU en teoria, aunque no se confirma compatibilidad).
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el requisito real es memoria RAM del orden de decenas de MB para el interprete y los tensores intermedios.
- Opciones de despliegue: interprete LiteRT (`ai-edge-litert`), LiteRT for Microcontrollers, TensorFlow Lite clasico y, potencialmente, delegados de Android NNAPI o GPU (no verificados en la informacion disponible).
- Latencia y throughput: no disponibles; no se han publicado mediciones en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| YOLOv10n TFLite (este repositorio) | variante nano, ~2,95 MiB | 640x640 | TFLite INT8/FP32 | AGPL-3.0 (marcador embebido) | Exportacion cuantizada, sin NMS, 300 detecciones |
| YOLOv10n original (jameslahm/yolov10n) | variante nano | 640x640 | PyTorch (`.pt`) | AGPL-3.0 | Modelo de referencia de THU-MIG, requiere conversion para borde |
| YOLOv8n | variante nano | 640x640 | PyTorch, exportable a TFLite/ONNX | AGPL-3.0 | Predecesor de la familia, con NMS en postproceso |
| YOLO11n | variante nano | 640x640 | PyTorch, exportable | AGPL-3.0 | Generacion posterior de Ultralytics, tambien exportable a TFLite |

No se dispone de datos de precision ni latencia para establecer una comparacion cuantitativa fiable entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia AGPL-3.0 embebida en las exportaciones impone obligaciones copyleft fuertes; el uso comercial en productos propietarios requiere evaluacion legal o licencia comercial de Ultralytics.
- Los terminos de redistribucion de los propios ficheros TFLite estan sin verificar segun la model card.
- No hay resultados de precision (mAP) ni de latencia publicados; no se puede garantizar el rendimiento en produccion sin una evaluacion propia.
- La convencion de coordenadas de la salida y de los identificadores de clase no esta confirmada contra la exportacion original, lo que puede provocar errores de interpretacion si se usa a ciegas.
- La variante completamente INT8 solo acepta entrada INT8 con escala 1/255 y punto cero -128; un preprocesado incorrecto degrada la deteccion sin aviso.
- Las variantes con cuantizacion mas agresiva mantienen la cabeza de salida en coma flotante, por lo que no son totalmente INT8 y pueden no ser compatibles con aceleradores que exigen grafos completamente cuantizados.
- Riesgo de sesgo y alucinacion heredado del dataset de entrenamiento original (no documentado aqui); en deteccion de objetos esto se traduce en falsos positivos y clases infrarrepresentadas.
- El repositorio tiene un mantenimiento minimo (1 like, 218 descargas) y no ofrece garantias de soporte.
- El ejemplo de la model card estira la imagen a 640x640 en lugar de aplicar letterbox, lo que altera la relacion de aspecto y puede afectar a la precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anan19990108/yolov10n-tflite
- Variante INT8 completa: https://huggingface.co/anan19990108/yolov10n-tflite/resolve/main/yolov10n_full_integer_quant.tflite
- Variante nucleo cuantizado con E/S FP32: https://huggingface.co/anan19990108/yolov10n-tflite/resolve/main/yolov10n_integer_quant.tflite
- Variante parcialmente cuantizada: https://huggingface.co/anan19990108/yolov10n-tflite/resolve/main/yolov10n_int8.tflite
- Checksums SHA-256: https://huggingface.co/anan19990108/yolov10n-tflite/blob/main/SHA256SUMS
- Resultados de evaluacion: https://huggingface.co/anan19990108/yolov10n-tflite/blob/main/evaluation/results.json
- Checkpoint Ultralytics v8.3.0: https://github.com/ultralytics/assets/releases/download/v8.3.0/yolov10n.pt
- Checkpoint THU-MIG v1.1: https://github.com/THU-MIG/yolov10/releases/download/v1.1/yolov10n.pt
- Repositorio THU-MIG YOLOv10: https://github.com/THU-MIG/yolov10
- Model card original YOLOv10n: https://huggingface.co/jameslahm/yolov10n
- Ultralytics 8.3.248 en PyPI: https://pypi.org/project/ultralytics/8.3.248/
- Licencia Ultralytics: https://www.ultralytics.com/license
