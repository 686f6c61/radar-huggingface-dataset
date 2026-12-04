# Ceres000/kalyesight-models

## Resumen

KalyeSight es una coleccion de pesos ONNX preentrenados basados en YOLOv11 (variantes nano y small) para deteccion de objetos en el contexto del trafico filipino. El repositorio, publicado por el usuario Ceres000 en Hugging Face, contiene cuatro artefactos: dos modelos para deteccion de vehiculos (clases Bus, Car, Jeep, Motor, Tricycle y Van) y dos para reconocimiento de senales de trafico filipinas (10 clases). Forma parte del proyecto "KalyeSight: Real-Time Philippine Traffic Sign Recognition and Local Vehicle Analytics".

El modelo no es un LLM ni un transformer generativo, sino un detector de objetos convolucional derivado de la familia YOLOv11 de Ultralytics, exportado a formato ONNX para inferencia portable. Su relevancia radica en la especializacion regional: incorpora clases locales como jeep y tricycle, habituales en el transporte filipino pero ausentes en los datasets genericos de deteccion (COCO, etc.), y un conjunto de senales de trafico especificas de Filipinas.

El repositorio es de muy reciente creacion (diciembre de 2026 segun los metadatos), con cero descargas y cero likes en el momento de la consulta, y un tamano de 0,1 GB. La informacion disponible es escasa: la model card solo enumera los ficheros y las clases, sin detallar datasets de entrenamiento, metricas ni hiperparametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv11 (CNN, deteccion de objetos en una etapa), variantes n y s |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX; se desconoce si hay versiones cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv11, un detector de objetos de una sola etapa basado en redes convolucionales con un cabezal de prediccion sin anchors (anchor-free) y asignacion dinamica de etiquetas. Se distribuyen dos escalas: YOLOv11n (nano) y YOLOv11s (small), pensadas para inferencia en tiempo real en hardware modesto. Los pesos se exportan a ONNX, lo que permite ejecutarlos con ONNX Runtime, OpenCV DNN u otros runtimes compatibles sin depender del framework original de Ultralytics.

No se dispone de informacion sobre el dataset de entrenamiento: numero de imagenes, composicion, aumentos de datos, numero de epocas ni si se partio de pesos preentrenados en COCO y se hizo fine-tuning. Tampoco se documentan hiperparametros ni proceso de validacion. La model card unicamente especifica las clases de salida: seis para el modelo de vehiculos (Bus, Car, Jeep, Motor, Tricycle, Van) y diez para el de senales de trafico filipinas, cuyos nombres no se enumeran.

## Capacidades

- Deteccion de objetos en imagenes y fotogramas de video en tiempo real.
- Deteccion de seis clases de vehiculos relevantes en el contexto filipino: autobus, coche, jeep, motocicleta, triciclo y furgoneta.
- Reconocimiento de diez clases de senales de trafico filipinas (las etiquetas concretas no se detallan en la model card).
- Inferencia portable mediante ONNX Runtime, sin dependencia del ecosistema Ultralytics.
- Dos escalas de modelo (n y s) para equilibrar velocidad y precision segun el hardware.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Analisis de trafico urbano en Filipinas: procesar flujos de camara de vigilancia o drones para contar y clasificar vehiculos por tipo, incluyendo jeeps y triciclos que los detectores genericos no reconocen.
- Sistemas de peaje o control de acceso: identificar la clase de vehiculo que cruza un punto de control para aplicar tarifas diferenciadas o registrar accesos.
- Asistencia a la conduccion (ADAS) localizada: reconocer senales de trafico filipinas en tiempo real desde la camara frontal de un vehiculo y avisar al conductor.
- Inventario de senalizacion vial: procesar grabaciones de dashcam o recorridos en vehiculo para mapear que senales existen en una ruta y detectar ausencias o deterioros.
- Aforo y planificacion de transporte publico: cuantificar la presencia de jeepneys, triciclos y motos en corredores concretos para estudios de movilidad.
- Despliegue en dispositivos de borde: gracias al formato ONNX y a las variantes nano/small, el modelo puede ejecutarse en mini-PC, Raspberry Pi con acelerador o moviles con ONNX Runtime para aplicaciones de campo.
- Prototipado rapido en OpenCV DNN: integrar el ONNX directamente en un pipeline de vision existente sin instalar PyTorch ni Ultralytics.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mAP, precision, recall, latencia ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Las variantes nano y small de YOLOv11 son ligeras (tipicamente por debajo de 1 GB de pesos en FP32 para la nano), pero el repositorio no publica el tamano exacto de cada fichero ONNX.
- GPU recomendadas: cualquier GPU con soporte CUDA y ONNX Runtime (RTX 3060, RTX 4090, A100, H100). Para las variantes nano/small, una GPU de gama media es mas que suficiente.
- Consumer GPU: si, cabe holgadamente en cualquier GPU de consumo moderna e incluso en iGPU con ONNX Runtime o en CPU para cargas moderadas.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML), OpenCV DNN, TensorRT tras conversion desde ONNX, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Formato | Licencia | Especializacion |
|---|---|---|---|---|---|
| KalyeSight (este repo) | YOLOv11n / YOLOv11s | 6 vehiculos + 10 senales | ONNX | CC-BY-4.0 | Trafico filipino |
| YOLOv11 (Ultralytics) | YOLOv11 n/s/m/l/x | 80 (COCO) | PyTorch, ONNX, etc. | AGPL-3.0 | Generico |
| YOLOv8 (Ultralytics) | YOLOv8 n/s/m/l/x | 80 (COCO) | PyTorch, ONNX, etc. | AGPL-3.0 | Generico |
| RT-DETR (Peking University / Baidu) | Transformer detector | 80 (COCO) | PyTorch | Apache-2.0 | Generico |

La diferencia clave frente a los modelos genericos es la especializacion en clases locales filipinas (jeep, tricycle) y en senalizacion vial del pais, a costa de no detectar el resto de categorias de COCO. No se dispone de metricas para comparar precision con estas alternativas.

## Limitaciones y advertencias

- No hay metricas publicadas (mAP, precision, recall), por lo que no es posible evaluar su calidad objetivamente antes de desplegarlo.
- Se desconoce el dataset de entrenamiento: tamano, procedencia de las imagenes, balance de clases y posibles sesgos geograficos o de condiciones de iluminacion.
- El modelo esta acotado a 6 clases de vehiculos y 10 senales filipinas; cualquier objeto fuera de esas categorias no se detectara.
- El rendimiento en condiciones adversas (lluvia, noche, oclusion) no esta documentado.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero al derivar de YOLOv11 de Ultralytics conviene verificar las obligaciones de la licencia AGPL-3.0 del modelo original, que pueden afectar a la distribucion del software que lo incorpore.
- Repositorio sin descargas ni validacion de la comunidad: no hay evidencia externa de que los pesos funcionen segun lo descrito.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos propio de cualquier detector: sin umbrales de confianza documentados, la calibracion queda a cargo del integrador.

## Enlaces

- Hugging Face: https://huggingface.co/Ceres000/kalyesight-models
- Repositorio Ultralytics YOLOv11 (arquitectura base): https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics sobre exportacion a ONNX: https://docs.ultralytics.com/integrations/onnx/
- ONNX Runtime: https://onnxruntime.ai/
