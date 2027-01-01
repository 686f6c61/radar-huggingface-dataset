# EdgeFirst/visdrone-yolo26-det

## Resumen

`visdrone-yolo26-det` es un modelo de deteccion de objetos orientado a imagen aerea (drones y sensores elevados), publicado por EdgeFirst dentro de su ecosistema de IA para borde. Se apoya en la familia YOLO26 y se distribuye en formatos de despliegue para hardware embedded (TFLite, ONNX e INT8), con soporte declarado para aceleradores NPU de NXP, Hailo, Jetson y Qualcomm. El problema que aborda es la deteccion de objetos pequenos en escenas aereas de gran resolucion, donde los objetos ocupan pocos pixeles y la ventana de inferencia debe ser lo bastante grande (640, 1280 o 1344x768) para no perderlos.

El modelo se ofrece en varias escalas (Nano, Small y Medium) y en distintas resoluciones de entrada, lo que permite ajustar el compromiso entre precision y coste computacional en el dispositivo. Segun la model card, la variante Medium a 1344x768 alcanza 35.23 de AP en VisDrone2019-DET val (56.16 de AP50), mientras que la Nano a 640 baja a 18.38 de AP, lo que evidencia la dependencia de la resolucion en este dominio.

Su relevancia actual radica en que cubre un hueco poco atendido: modelos de deteccion aerea listos para NPU, con cuantizacion INT8 y formatos de runtime heterogeneos, orientados a vigilancia, inspeccion y robotica con restricciones de consumo y latencia. El repositorio ocupa 3.8 GB y acumula 1104 descargas desde su publicacion en octubre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia YOLO26 (detector de una etapa, segun la nomenclatura del autor) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resoluciones de entrada declaradas: 640, 1280 y 1344x768 |
| Tipos de cuantizacion | FP32 (ONNX) e INT8 (etiqueta `int8` y exportaciones TFLite/ONNX para NPU) |
| Idiomas soportados | no disponible (tarea puramente visual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite |

## Arquitectura y entrenamiento

El autor declara el modelo como un detector de la familia YOLO26 con variantes de escala Nano, Small y Medium. No se detalla en la informacion proporcionada el numero de parametros, la composicion de la arquitectura interna (backbone, cuello, cabeza), ni si se emplean tecnicas especificas como decodificacion sin NMS o asignacion dinamica de etiquetas. La informacion disponible confirma unicamente que el modelo produce detecciones en el dominio de objetos aereos y que se exporta a ONNX y TFLite para ejecucion en NPU.

El corpus de entrenamiento y evaluacion declarado es VisDrone2019-DET (conjunto de imagenes tomadas desde drones con anotaciones de personas, vehiculos y otros objetos). Los resultados publicados en el `model-index` corresponden al split `val` de VisDrone2019-DET. No se indica el numero de tokens o imagenes, la composicion exacta del dataset, ni el uso de tecnicas de ajuste por refuerzo (RLHF, DPO) o de post-entrenamiento. Tampoco se especifica si se aplicaron tecnicas de aumento de datos orientadas a objetos pequenos o entrenamiento en mosaico.

## Capacidades

- Deteccion de objetos en imagenes aereas y de drone, con enfasis en objetos pequenos.
- Evaluacion declarada en categorias de tamano pequeno, medio y grande (APs, APm, APl y AR equivalentes).
- Inferencia a multiples resoluciones de entrada: 640, 1280 y 1344x768.
- Inferencia en modo tiled (procesamiento por teselas) para escenas de gran resolucion.
- Exportacion a ONNX y TFLite para despliegue en CPU, GPU y NPU.
- Cuantizacion INT8 declarada en las etiquetas y en el flujo de exportacion.
- Compatibilidad declarada con aceleradores de NXP, Hailo, NVIDIA Jetson y Qualcomm.
- No se declaran capacidades de tool calling, agentes, texto, audio o vision generalista; se trata de un detector puro.

## Casos de uso

- Vigilancia y conteo de vehiculos y personas desde drone: el modelo ofrece AP50 de hasta 59.95 en la variante Medium a 1344x768, suficiente para conteo operativo y deteccion de aglomeraciones.
- Inspeccion de infraestructuras con drones: la inferencia a 1344x768 y el modo tiled permiten analizar escenas extensas de carreteras, tendidos electricos o cubiertas sin perder objetos de pocos pixeles.
- Seguridad perimetral en dispositivos de borde: la exportacion a TFLite e INT8 permite ejecutar la deteccion en SoCs con NPU (NXP, Qualcomm) sin conexion a la nube.
- Robotica aerea autonoma: la variante Nano a 640 (18.38 AP, 32.52 AP50) es adecuada para bucles de control embarcados donde prima la latencia sobre la precision.
- Analisis de trafico y aforo urbano: a partir de imagenes cenitales fijas o de dron, las variantes Small/Medium a resolucion alta reducen falsos negativos en objetos pequenos frente a modelos de 640.
- Procesamiento por lotes de imagenes de satelite de alta resolucion: el modo tiled permite dividir la imagen en teselas y aplicar el detector Nano o Small segun la capacidad del servidor.
- Control de calidad en inspeccion industrial aerea: deteccion de defectos o componentes en cubiertas y estructuras vistas desde arriba, con cuantizacion INT8 para desplegar en dispositivos de campo.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card sobre VisDrone2019-DET val, todos con `verified: false` (no verificados). Las metricas son las de evaluacion COCO para deteccion.

| Variante y resolucion | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| Nano 640 ONNX FP32 | 18.38 | 32.52 | 17.55 | 10.32 | 27.10 | 40.61 |
| Small 640 ONNX FP32 | 22.38 | 38.30 | no disponible | 13.95 | no disponible | no disponible |
| Medium 640 ONNX FP32 | 26.80 | 45.00 | no disponible | 18.26 | no disponible | no disponible |
| Nano 1280 ONNX FP32 | 29.14 | 47.93 | 29.55 | 20.68 | 39.61 | 50.28 |
| Small 1280 ONNX FP32 | 33.00 | 53.57 | no disponible | 24.60 | no disponible | no disponible |
| Medium 1280 ONNX FP32 | 36.68 | 58.11 | no disponible | 28.09 | no disponible | no disponible |
| Nano 1344x768 ONNX FP32 | 30.49 | 49.68 | 31.03 | 21.57 | 42.08 | 51.15 |
| Small 1344x768 ONNX FP32 | 35.23 | 56.16 | no disponible | 26.50 | no disponible | no disponible |
| Medium 1344x768 ONNX FP32 | 38.18 | 59.95 | no disponible | 29.38 | no disponible | no disponible |
| Nano tiled ONNX FP32 | no disponible | no disponible | no disponible | 20.35 | no disponible | no disponible |

Tabla complementaria de recall (AR) para la variante Nano:

| Variante y resolucion | AR@1 | AR@10 | AR@100 | ARs | ARm | ARl |
|---|---|---|---|---|---|---|
| Nano 640 ONNX FP32 | 8.82 | 23.54 | 31.53 | 22.09 | 43.66 | 59.66 |
| Nano 1280 ONNX FP32 | 11.64 | 33.24 | 43.99 | 36.18 | 54.96 | 68.11 |
| Nano 1344x768 ONNX FP32 | 11.95 | 34.85 | 45.99 | 37.24 | 58.60 | 69.90 |

Observaciones derivadas de los propios datos: subir la resolucion de entrada de 640 a 1344x768 multiplica la AP de la variante Nano de 18.38 a 30.49 (+12.11 puntos) y la APs de 10.32 a 21.57. El salto de Nano a Medium a 1344x768 anade 7.69 puntos de AP (38.18 frente a 30.49).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo pesa 3.8 GB por incluir todas las variantes, resoluciones y formatos.
- GPU recomendadas: no disponible de forma explicita. El autor orienta el despliegue a NPU de NXP, Hailo, NVIDIA Jetson y Qualcomm, y proporciona ONNX y TFLite.
- Cabe en GPU consumer: si, en principio cualquiera con soporte CUDA u ONNX Runtime, dado el tamano reducido de las variantes Nano/Small; no se publican cifras concretas de memoria.
- Opciones de despliegue: ONNX Runtime, TFLite, ecosistema EdgeFirst; no se declara soporte para vLLM, llama.cpp ni Ollama (son para LLM, fuera de proposito de este modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado tablas comparativas con modelos alternativos en la informacion disponible. Como referencia estructural, este paquete se posiciona frente a otros detectores de la misma familia exportados a ONNX/TFLite (YOLOv8, YOLOv10, YOLO11), pero no se dispone de sus metricas en VisDrone2019-DET dentro de esta ficha, por lo que no se ofrece comparacion numerica.

| Aspecto | visdrone-yolo26-det | Alternativas de la familia YOLO | Notas |
|---|---|---|---|
| Parametros | no disponible | no disponible | - |
| Contexto / resolucion | 640 / 1280 / 1344x768 | variable | - |
| AP en VisDrone val | 18.38 a 38.18 segun variante | no disponible | Datos del autor, no verificados |
| Licencia | AGPL-3.0 | tipicamente AGPL-3.0 o Apache-2.0 segun proyecto | Revisar para uso comercial |
| Disponibilidad | Hugging Face (EdgeFirst) | amplia | - |

## Limitaciones y advertencias

- Licencia AGPL-3.0: uso comercial permitido, pero obliga a distribuir codigo fuente bajo la misma licencia si se ofrece el modelo como servicio en red o se redistribuye el software derivado; revisar implicaciones legales antes de integrar en producto cerrado.
- Los resultados del `model-index` estan marcados como no verificados; no se ha reproducido ni auditado la evaluacion.
- Las metricas se han obtenido solo sobre VisDrone2019-DET val; no hay datos de dominios distintos (satelite, camaras fijas, otras alturas), por lo que la generalizacion es incierta.
- No se declaran categorias de salida ni el mapeo de clases en la informacion disponible.
- No se indica robustez frente a condiciones adversas (noche, lluvia, oclusion, contraste bajo) ni frente a imagenes no aereas.
- Riesgo de alucinacion: siendo un detector, el riesgo se traduce en falsos positivos en objetos de pocos pixeles; la APs de 10.32 en Nano 640 es baja y advierte de este limite.
- Expectativa de cuantizacion: los benchmarks publicados son en FP32; la precision en INT8 para NPU no esta documentada, por lo que el rendimiento real desplegado puede ser inferior.
- Dependencia de la resolucion: forzar el despliegue a 640 puede degradar notablemente la deteccion de objetos pequenos, que es el caso de uso central.
- No se especifica soporte de licencia o requisitos de atribucion especificos del dataset VisDrone2019-DET, ademas de la licencia AGPL-3.0 del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EdgeFirst/visdrone-yolo26-det
- Organizacion: https://huggingface.co/EdgeFirst
- Dataset VisDrone2019-DET: no disponible como enlace en la informacion proporcionada
- Paper, blog o demo oficial: no disponible en la informacion proporcionada
