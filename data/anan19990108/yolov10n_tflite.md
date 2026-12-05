# anan19990108/yolov10n_tflite

## Resumen

YOLOv10n TFLite es un conjunto de tres exportaciones en formato TFLite del detector de objetos YOLOv10n, la variante "nano" de la familia YOLOv10 publicada por el grupo THU-MIG (Universidad de Tsinghua). El repositorio, mantenido por el usuario anan19990108, no entrena un modelo nuevo: convierte los pesos oficiales de YOLOv10n a TensorFlow Lite con distintos niveles de cuantizacion para permitir inferencia en CPU y en dispositivos de borde sin dependencias de PyTorch. Las exportaciones fueron preparadas por Andrew Chiao.

El interes practico esta en el despliegue: los tres ficheros ocupan alrededor de 2,95 MiB y comparten la misma interfaz de entrada 640x640 y salida [1,300,6], lo que los hace aptos para moviles, Raspberry Pi, microcontroladores con LiteRT y navegadores. La variante principal expone tensores de entrada y salida en INT8, mientras que las otras dos mantienen la cabeza de salida en FP32 y difieren en la extension de la cuantizacion interna (504, 503 y 77 tensores cuantizados respectivamente).

Es relevante ahora porque YOLOv10 introduce la eliminacion de NMS mediante entrenamiento consistente dual (dual assignments) y un diseno de cabecera eficiente, y estas exportaciones ponen esa arquitectura al alcance de pipelines de inferencia sin GPU. La licencia es AGPL-3.0, heredada de Ultralytics, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10n (CNN, deteccion de objetos end-to-end sin NMS) |
| Parametros totales | no disponible (variante "nano" de YOLOv10) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | INT8 completo (entrada/salida INT8); nucleo cuantizado con E/S FP32; cuantizacion parcial (77 tensores) con E/S FP32 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | TFLite (tres variantes: full_integer_quant, integer_quant, int8) |

## Arquitectura y entrenamiento

La red subyacente es YOLOv10n, un detector de una sola etapa con backbone y cuello convolucionales y una cabecera que produce directamente las detecciones finales sin supresion no maxima (NMS). La innovacion central de YOLOv10 es el entrenamiento consistente dual: durante el entrenamiento se usan dos asignaciones de etiquetas (one-to-many y one-to-one) para que la cabecera one-to-one aprenda a predecir detecciones sin duplicados, eliminando el coste de NMS en inferencia. La variante "n" es la mas pequena de la familia y esta pensada para dispositivos con recursos limitados.

Estas exportaciones no aportan informacion sobre el dataset de entrenamiento original (presumiblemente COCO, segun la practica habitual de Ultralytics, aunque no se confirma en la model card). Lo que si se documenta es el proceso de conversion: cada fichero TFLite coincide con 65 tensores de pesos convolucionales de los checkpoints `yolov10n.pt` v8.3.0 de Ultralytics y v1.1 de THU-MIG dentro de la tolerancia de cuantizacion. Los dos archivos originales tienen hashes SHA-256 distintos y el archivo de entrada historico no esta registrado. Las exportaciones embeben Ultralytics 8.3.248 y un marcador de licencia AGPL-3.0. Se incluyen sumas de verificacion SHA-256 en el repositorio.

## Capacidades

- Deteccion de objetos en imagenes RGB de 640x640, con salida de hasta 300 detecciones en formato [1,300,6] (coordenadas y clase, segun la convencion del export original, pendiente de confirmacion).
- Inferencia en CPU pura mediante LiteRT (`ai-edge-litert`), sin necesidad de GPU ni de PyTorch.
- Tres perfiles de cuantizacion para adaptarse a distintos aceleradores: INT8 de extremo a extremo para hardware con soporte de enteros, y variantes con E/S FP32 para mayor compatibilidad.
- Ejecucion en dispositivos de borde y moviles gracias al tamano reducido (menos de 3 MiB por fichero).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.
- No se documentan modos especiales (thinking, vision-language, audio).

## Casos de uso

- Deteccion de objetos en tiempo real en moviles: el fichero INT8 completo se ejecuta en CPU con LiteRT y cabe holgadamente en la memoria de un telefono, permitiendo conteo de personas o vehiculos en camara en vivo.
- Vigilancia en dispositivos de borde: sobre una Raspberry Pi o un mini-PC sin GPU, la variante con nucleo cuantizado y E/S FP32 simplifica la integracion con frameworks de captura de video existentes.
- Automatizacion industrial: inspeccion visual de piezas en cadenas de produccion donde el coste por unidad y el consumo energetico son criticos y no se justifica una GPU.
- Procesamiento por lotes en servidores CPU: al no requerir NMS, el pipeline de post-procesado se simplifica y se pueden procesar imagenes en paralelo con menor latencia de cola.
- Aplicaciones web en el navegador: los 2,95 MiB permiten cargar el modelo en clientes con TensorFlow.js/LiteRT y ejecutar deteccion local sin enviar imagenes al servidor, con beneficios de privacidad.
- Prototipado rapido de sistemas de vision: util para validar una idea de deteccion antes de invertir en un modelo mayor o en hardware especializado, dado el reducido tamano de descarga.
- Robotica de bajo coste: drones o robots educativos donde el presupuesto de memoria y energia es muy ajustado y basta con deteccion de clases genericas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la precision etiquetada y la latencia en dispositivo no se han reportado; solo consta que las tres exportaciones superaron una comprobacion de tensores en CPU con LiteRT.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para inferencia en CPU. En GPU, el consumo de memoria seria minimo (menos de 10 MB en FP32), pero no se documenta soporte GPU para estas exportaciones.
- GPU recomendadas: no disponibles; el formato TFLite/LiteRT esta orientado a CPU y aceleradores de borde (NPU, DSP, Edge TPU).
- Cabe en cualquier GPU de consumo y en la mayoria de microcontroladores con suficiente RAM (menos de 3 MiB de pesos).
- Opciones de despliegue: LiteRT (`ai-edge-litert`), TensorFlow Lite clasico, TensorFlow.js, y conversores a formatos de aceleradores de borde. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no reportados. Dependeran del dispositivo; con un modelo de este tamano se espera inferencia en decenas de milisegundos en CPU movil, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv10n TFLite (este) | no disponible (variante nano) | no aplica | TFLite | AGPL-3.0 | Hugging Face, 218 descargas |
| YOLOv10n original (THU-MIG) | no disponible (variante nano) | no aplica | PyTorch (.pt) | AGPL-3.0 | Hugging Face y GitHub |
| YOLOv8n (Ultralytics) | no disponible (variante nano) | no aplica | PyTorch, exportable a TFLite/ONNX | AGPL-3.0 | Ultralytics y Hugging Face |
| YOLOv9t / YOLO11n | no disponible | no aplica | PyTorch, exportable | AGPL-3.0 | Repositorios oficiales |

No se dispone de datos de precision ni latencia para establecer una comparacion cuantitativa fiable entre estas alternativas.

## Limitaciones y advertencias

- La model card advierte que la convencion de coordenadas de fila y de identificadores de clase necesita confirmacion contra la exportacion original; no debe asumirse que la salida sigue el formato estandar de Ultralytics sin verificarlo.
- Solo una variante expone fronteras INT8; las otras dos mantienen tensores en coma flotante en la cabeza de salida, incluido el Top-K, lo que puede limitar la aceleracion en hardware puramente entero.
- No se han publicado metricas de precision (mAP) ni de latencia; no hay evidencia documentada de rendimiento en produccion.
- La licencia AGPL-3.0 es restrictiva: el uso en servicios en red puede obligar a liberar el codigo fuente; los terminos de redistribucion de estos ficheros TFLite concretos estan sin verificar segun el autor.
- Riesgo de sesgos y alucinaciones inherente a cualquier detector entrenado en un dataset generico: clases no representadas, objetos pequenos u oclusiones pueden degradar la deteccion. No se documenta la composicion del dataset de entrenamiento.
- No apto para tareas de lenguaje, razonamiento, codigo ni agentes; cualquier uso en esos dominios queda fuera de su alcance.
- El repositorio tiene un tamano declarado de 0.0 GB y muy pocas descargas (218) y likes (1), lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anan19990108/yolov10n_tflite
- Variante INT8 entrada/salida: https://huggingface.co/anan19990108/yolov10n-tflite/resolve/main/yolov10n_full_integer_quant.tflite
- Variante nucleo cuantizado, E/S FP32: https://huggingface.co/anan19990108/yolov10n-tflite/resolve/main/yolov10n_integer_quant.tflite
- Variante parcialmente cuantizada, E/S FP32: https://huggingface.co/anan19990108/yolov10n-tflite/resolve/main/yolov10n_int8.tflite
- Sumas de verificacion SHA-256: https://huggingface.co/anan19990108/yolov10n-tflite/blob/main/SHA256SUMS
- Checkpoint Ultralytics yolov10n.pt v8.3.0: https://github.com/ultralytics/assets/releases/download/v8.3.0/yolov10n.pt
- Checkpoint THU-MIG yolov10n.pt v1.1: https://github.com/THU-MIG/yolov10/releases/download/v1.1/yolov10n.pt
- Model card original de YOLOv10n: https://huggingface.co/jameslahm/yolov10n
- Paquete Ultralytics 8.3.248: https://pypi.org/project/ultralytics/8.3.248/
- Licencia Ultralytics: https://www.ultralytics.com/license
- Repositorio THU-MIG YOLOv10: https://github.com/THU-MIG/yolov10
