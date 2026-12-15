# Advantech-EIOT/AMD_ssd-mobilenet-v2_300x300_FP32

## Resumen

`AMD_ssd-mobilenet-v2_300x300_FP32` es un modelo de deteccion de objetos SSD MobileNetV2 en formato ONNX (FP32, entrada 300x300) publicado por Advantech-EIOT dentro de su benchmark AMD EdgeAI SDK para plataformas Ryzen AI. No es un modelo entrenado por Advantech: se trata de una conversion del modelo original de Google `ssd_mobilenet_v2_coco_2018_03_29` del TF1 Detection Model Zoo, entrenado sobre el dataset COCO.

El modelo combina la backbone MobileNetV2 (descrita en el paper arXiv:1801.04381) con una cabeza de deteccion SSD que produce 1917 anclas con 4 coordenadas de caja y 91 clases (indice 0 reservado para fondo). La conversion a ONNX se realizo con tf2onnx, manteniendo los pesos sin cambios, sin reentrenamiento y sin cuantizacion.

Su relevancia es practica: proporciona un detector ligero y de baja latencia en un formato estandar (ONNX, opset 13, batch 1) pensado para ejecutarse en CPU o iGPU de procesadores AMD Ryzen AI, lo que facilita el despliegue en dispositivos edge con requisitos de computo modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSD MobileNetV2 (backbone MobileNetV2 + cabeza de deteccion SSD) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 300x300) |
| Tipos de cuantizacion | FP32 (no se distribuyen versiones cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 13, batch 1) |

Interfaz del modelo:

| Tensor | Tipo | Forma | Descripcion |
|---|---|---|---|
| Entrada `input` | F32 | `[1, 3, 300, 300]` | NCHW, RGB, escalado a -1..1 |
| Salida `box_encodings` | F32 | `[1, 1917, 4]` | Codificaciones de caja relativas a las anclas SSD |
| Salida `class_logits` | F32 | `[1, 1917, 91]` | Logits de clase, indice 0 = fondo |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de deteccion en una sola etapa: una backbone MobileNetV2 (red convolucional con bloques residuales invertidos y convoluciones separables en profundidad) que extrae caracteristicas, seguida de una cabeza SSD que predice desplazamientos de caja y logits de clase sobre 1917 anclas predefinidas. La entrada es una imagen RGB de 300x300 en formato NCHW ya normalizada al rango -1..1.

El entrenamiento original corresponde al modelo `ssd_mobilenet_v2_coco_2018_03_29` de Google, entrenado sobre COCO con la TensorFlow Object Detection API (TF1). Advantech unicamente realizo la conversion del grafo congelado de TF1 a ONNX mediante tf2onnx, conservando solo el tramo que va desde la entrada preprocesada hasta `box_encodings` y `class_logits`. No hubo reentrenamiento ni cuantizacion, y el autor no declara una reevaluacion de precision tras la conversion. El modelo no incluye el preprocesado de TensorFlow, ni la decodificacion de cajas, ni el NMS posterior, que deben implementarse fuera del grafo ONNX.

## Capacidades

- Deteccion de objetos en imagenes de 300x300 con 91 clases del dataset COCO (indice 0 = fondo).
- Salida de codificaciones de caja y logits de clase sobre 1917 anclas SSD.
- Inferencia en batch 1 en formato ONNX (opset 13), ejecutable con runtimes compatibles con ONNX (ONNX Runtime, etc.).
- Orientado a ejecucion en CPU o iGPU de plataformas AMD Ryzen AI (referencia AMD P100 en la model card).
- No incluye preprocesado, decodificacion de cajas ni NMS: el usuario debe implementarlos.
- No dispone de capacidades linguisticas, de generacion de texto, tool calling ni agentes.

## Casos de uso

- Deteccion de objetos en dispositivos edge: el modelo puede ejecutarse en CPU o iGPU de procesadores Ryzen AI con entrada 300x300 y batch 1, lo que lo hace adecuado para equipos industriales o embebidos con recursos limitados.
- Benchmark de rendimiento en hardware AMD: forma parte del AMD EdgeAI SDK benchmark, por lo que sirve para comparar latencia y throughput entre configuraciones de CPU e iGPU.
- Control de calidad visual en linea de produccion: deteccion de piezas o defectos en imagenes capturadas por camaras industriales, con la decodificacion y el NMS implementados en la aplicacion.
- Videovigilancia y conteo de objetos: analisis de fotogramas 300x300 para detectar personas, vehiculos u objetos COCO en aplicaciones de monitorizacion.
- Prototipado rapido de pipelines de vision: al estar en ONNX estandar, permite integrar un detector preentrenado en prototipos con ONNX Runtime sin depender de TensorFlow.
- Automatizacion de tareas de inventario o logistica: deteccion de categorias COCO en imagenes de almacen o transporte para tareas de clasificacion y localizacion basica.
- Base para fine-tuning o destilacion: al ser un modelo ligero y con licencia Apache-2.0, puede servir como punto de partida para adaptar un detector a clases propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,1 GB en FP32, por lo que el modelo cabe holgadamente en memoria de CPU o iGPU.
- GPU recomendadas: la model card indica ejecucion en CPU / iGPU de AMD Ryzen AI (referencia AMD P100); no se especifican otras GPU.
- Cabe en GPU consumer: si, al tratarse de un modelo de deteccion ligero en FP32 de 0,1 GB, es apto para GPU consumer, aunque no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime y runtimes compatibles con ONNX (opset 13, batch 1); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMD_ssd-mobilenet-v2_300x300_FP32 (este) | SSD MobileNetV2 | 300x300 | ONNX FP32 | Apache-2.0 | Hugging Face (Advantech-EIOT) |
| ssd_mobilenet_v2_coco_2018_03_29 (original Google) | SSD MobileNetV2 | 300x300 | TensorFlow frozen graph | Apache-2.0 | TF1 Detection Model Zoo |
| Otras variantes SSD MobileNetV2 en ONNX | SSD MobileNetV2 | 300x300 | ONNX | Apache-2.0 (segun origen) | no disponible |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no incluye preprocesado, decodificacion de cajas ni NMS; es responsabilidad del usuario implementarlos correctamente.
- No se ha reevaluado la precision tras la conversion de TensorFlow a ONNX; el autor no reclama ninguna metrica de exactitud para esta version.
- Entrenado sobre COCO, cuyas imagenes provienen de Flickr con licencias variadas; existen sesgos propios del dataset (distribucion de clases, contextos y paises).
- Solo detecta las 91 clases de COCO; no cubre clases personalizadas sin reentrenamiento.
- Entrada fija de 300x300 en NCHW y batch 1: no admite resoluciones o lotes arbitrarios sin modificar el grafo.
- Riesgo de falsos positivos y falsos negativos inherente a un detector ligero de una etapa; en produccion conviene calibrar umbrales de confianza y NMS.
- Licencia Apache-2.0 para el modelo y los pesos; el uso comercial esta permitido respetando los terminos de la licencia, pero deben considerarse las condiciones de las imagenes de COCO.
- No es un modelo linguistico: no soporta texto, idiomas, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Advantech-EIOT/AMD_ssd-mobilenet-v2_300x300_FP32
- TF1 Detection Model Zoo: https://github.com/tensorflow/models/blob/master/research/object_detection/g3doc/tf1_detection_zoo.md
- Paper MobileNetV2: https://arxiv.org/abs/1801.04381
- Modelo original (tar.gz): http://download.tensorflow.org/models/object_detection/ssd_mobilenet_v2_coco_2018_03_29.tar.gz
- Licencia TensorFlow Models: https://github.com/tensorflow/models/blob/master/LICENSE
