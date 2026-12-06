# APLUX-Pandora/YOLOv5

## Resumen

YOLOv5 es un modelo de deteccion de objetos en imagenes desarrollado originalmente por Ultralytics y adaptado por APLUX-Pandora para su ejecucion sobre aceleradores NPU de Qualcomm. Esta publicacion en Hugging Face no contiene un modelo nuevo entrenado desde cero, sino una redistribucion optimizada del YOLOv5 original (80 clases COCO) empaquetada en formato AIDEM para su despliegue en dispositivos con chipset Qualcomm (QCS8550, QCS8625, QCS8275, QCS9075 y QCS6490). El repositorio incluye las cinco variantes de tamano de YOLOv5 (n, s, m, l, x) en tres precisiones numericas: w8a8, w8a16 y fp16.

La relevancia de esta publicacion reside en el enfoque de despliegue en el borde (edge): permite ejecutar deteccion de objetos en tiempo real sobre la NPU integrada en SoCs Qualcomm, sin necesidad de instalar el SDK QNN por separado, usando el runtime Aidlux LMS y un elemento GStreamer unificado. Esto lo hace util para pipelines de vision por computador embebidos donde el consumo energetico y la latencia importan mas que la precision maxima alcanzable en GPU de datacenter.

El modelo mantiene la licencia AGPL-3.0 del YOLOv5 original de Ultralytics, lo que condiciona fuertemente su uso comercial. No se trata de un modelo de lenguaje ni de un transformer generativo: es un detector convolucional de una etapa (single-stage), por lo que las secciones de esta ficha relativas a contexto, tool calling o generacion de texto no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de deteccion de objetos de una etapa (YOLOv5, Ultralytics) |
| Parametros totales | no disponible (depende de la variante n/s/m/l/x; no se especifica en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | w8a8, w8a16, fp16 (segun dispositivo) |
| Idiomas soportados | no disponible (no aplica; etiquetas COCO en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | AIDEM (runtime propio) + pesos originales `.pt` de Ultralytics |
| Tarea | Deteccion de objetos (object-detection) |
| Clases | 80 clases COCO |
| Variantes de tamano | yolov5n, yolov5s, yolov5m, yolov5l, yolov5x |
| Dispositivos soportados | QCS8550, QCS8625, QCS8275 (Dragonwing IQ8), QCS9075 (Dragonwing IQ9), QCS6490 |
| Tamano del repositorio | 5.6 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv5 de Ultralytics, un detector de objetos de una sola etapa basado en una red troncal CSPDarknet con cuello PANet y cabecera de prediccion multi-escala. Detecta las 80 clases del dataset COCO. APLUX-Pandora no ha reentrenado el modelo: parte de los pesos oficiales de Ultralytics y los compila y cuantiza para la NPU de Qualcomm, generando artefactos en formato AIDEM para cada combinacion de dispositivo y precision.

No se proporcionan en la model card datos sobre el proceso de entrenamiento original (numero de imagenes, aumentos de datos, funcion de perdida, hiperparametros), ya que estos corresponden al YOLOv5 de Ultralytics y no se documentan aqui. La innovacion tecnica de esta publicacion es el pipeline de despliegue: cuantizacion a w8a8 y w8a16 por dispositivo, integracion con el runtime Aidlux LMS (verificable con `sudo lms check`) y exposicion mediante un SDK de Python (`pandora_yolov5`) y un elemento GStreamer. No se mencionan tecnicas como decodificacion especulativa ni atencion lineal, que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de objetos en imagenes individuales sobre las 80 clases COCO.
- Procesamiento por lotes (batches) de imagenes.
- Integracion en pipelines de video en tiempo real mediante GStreamer.
- Ejecucion acelerada en NPU de Qualcomm con precisiones w8a8, w8a16 y fp16.
- API de Python (`ObjectDetectionModel`) con salida de cajas, etiquetas y puntuaciones de confianza.
- Soporte para cargar modelos propios (documentado en `docs/CUSTOM_MODEL.md`).
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes (no es un modelo de lenguaje).
- Capacidades multilingues: no aplica; las etiquetas de clase estan en ingles.

## Casos de uso

- Videovigilancia en el borde: el modelo se ejecuta sobre la NPU del SoC Qualcomm dentro de una camara IP o un NVR, detectando personas y vehiculos en el flujo de video mediante el elemento GStreamer, sin enviar frames a la nube y reduciendo latencia y ancho de banda.
- Analisis de trafico urbano: procesamiento de imagenes de camaras de trafico para contar vehiculos, peatones y senales de stop, aprovechando la cuantizacion w8a8 para maximizar el rendimiento por vatio en dispositivos alimentados por bateria o PoE.
- Robotica movil y drones: deteccion de obstaculos y objetos en tiempo real a bordo de plataformas con SoC QCS8550 o QCS9075, donde el consumo energetico y el peso del modelo son criticos.
- Control de calidad industrial: inspeccion visual en linea de productos en cinta transportadora, integrando el detector en un pipeline GStreamer que alimenta un sistema de rechazo automatico.
- Retaileo y analitica de tienda: conteo de personas y analisis de flujo de clientes a partir de camaras existentes, desplegando la variante yolov5n o yolov5s en hardware de bajo coste con QCS6490.
- Procesamiento por lotes offline: clasificacion y anotacion automatica de grandes volumenes de imagenes (por ejemplo, catalogacion de archivos fotograficos) usando la API de Python con batches.
- Prototipado de vision embebida: uso del SDK y los ejemplos como base para validar modelos propios de deteccion sobre NPU Qualcomm antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de mAP, latencia ni throughput para ninguna de las variantes ni precisiones.

## Requisitos de hardware

- El modelo no se ejecuta en GPU convencionales (A100, H100, RTX 4090) como destino principal: esta compilado para NPU de Qualcomm.
- Dispositivos soportados: QCS8550, QCS8625, QCS8275 (Dragonwing IQ8), QCS9075 (Dragonwing IQ9) y QCS6490.
- Precisiones por dispositivo: w8a8, w8a16 y fp16 en QCS8550, QCS8625, QCS8275 y QCS9075; solo w8a8 y w8a16 en QCS6490.
- Requiere el runtime Aidlux LMS instalado en el dispositivo (`sudo lms check` debe devolver true); no requiere instalacion separada de QNN.
- Despliegue mediante SDK de Python (`pandora_yolov5`) o elemento GStreamer.
- No cabe en GPU de consumo en el sentido habitual porque el artefacto desplegable es especifico de NPU Qualcomm; los pesos `.pt` originales podrian ejecutarse con PyTorch en GPU, pero esa no es la via documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Familia | Clases | Licencia | Destino de despliegue | Disponibilidad |
|---|---|---|---|---|---|
| APLUX-Pandora/YOLOv5 | YOLOv5 (Ultralytics) | 80 COCO | AGPL-3.0 | NPU Qualcomm (AIDEM) | Hugging Face + GitHub |
| Ultralytics YOLOv5 | YOLOv5 | 80 COCO | AGPL-3.0 | GPU/CPU (PyTorch, ONNX, TensorRT) | GitHub oficial |
| Ultralytics YOLOv8 | YOLOv8 | 80 COCO | AGPL-3.0 | GPU/CPU/edge (multiples exportaciones) | GitHub oficial |
| YOLO-NAS / otros detectores | varias | 80 COCO | variable | GPU/CPU | variable |

La comparativa detallada de parametros, contexto y rendimiento no esta disponible en la informacion proporcionada. La diferencia principal de esta publicacion frente al YOLOv5 oficial es el empaquetado y la cuantizacion para NPU Qualcomm, no una mejora en precision.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos o servicios en red puede obligar a liberar el codigo fuente bajo la misma licencia; es una restriccion relevante para produccion.
- Solo detecta las 80 clases COCO; no cubre clases personalizadas sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Dependencia fuerte del hardware: los artefactos AIDEM solo funcionan en los SoC Qualcomm listados y con el runtime Aidlux LMS.
- Riesgo de falsos positivos y negativos inherente a la deteccion de objetos, especialmente en condiciones de baja iluminacion, oclusion o clases poco representadas en COCO.
- La cuantizacion w8a8 puede degradar la precision respecto a fp16; no se aportan metricas de esa perdida.
- No hay datos publicados de benchmarks, latencia ni throughput que permitan estimar el rendimiento real.
- El repositorio es de gran tamano (5.6 GB) por incluir todas las variantes y precisiones; se recomienda descargar solo la carpeta necesaria con `hf download --include`.
- La demo grabada esta reservada para una publicacion posterior; no hay evidencia visual de funcionamiento en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/YOLOv5
- GitHub del proyecto: https://github.com/APLUX-Pandora/YOLOv5
- Documentacion de la API de Python: https://github.com/APLUX-Pandora/YOLOv5/blob/main/sdk/PYTHON_API.md
- Documentacion de GStreamer: https://github.com/APLUX-Pandora/YOLOv5/blob/main/gstreamer/README.md
- Ejemplos: https://github.com/APLUX-Pandora/YOLOv5/blob/main/examples/README.md
- Uso de modelos propios: https://github.com/APLUX-Pandora/YOLOv5/blob/main/docs/CUSTOM_MODEL.md
- YOLOv5 original de Ultralytics: https://github.com/ultralytics/yolov5
