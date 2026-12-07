# kypli/rdd2022-sempro-10pct-onnx

## Resumen

El repositorio `kypli/rdd2022-sempro-10pct-onnx` contiene un conjunto de pesos ONNX para deteccion de danos en carretera (road damage detection) entrenados sobre un subconjunto estratificado del 10 % del dataset RDD2022 (772 imagenes: 542 de entrenamiento, 73 de validacion y 157 de prueba). Los pesos corresponden al trabajo de fin de grado de Rifky Naufal Athaya, del programa de Sistemas de Informacion de la UIN Sultan Syarif Kasim Riau, y comparan dos familias de detectores: YOLOv8s y SSD-MobileNetV2, cada una entrenada con tres optimizadores distintos (Adam, SGD y RMSprop).

No se trata de un modelo de lenguaje ni de un modelo fundacional, sino de un artefacto de vision por computador orientado a la deteccion de objetos en imagenes de firme. El repositorio es de caracter academico y experimental: el subconjunto de datos es reducido (772 imagenes) y los resultados de precision son modestos, con un mejor mAP@50 del 36,03 % en el conjunto de prueba. Su valor principal es la reproducibilidad del experimento y la disponibilidad de los pesos en formato ONNX listos para inferencia.

Por su naturaleza, el modelo no emplea arquitecturas transformer ni dispone de ventana de contexto; su relevancia actual es limitada fuera del ambito academico, aunque sirve como referencia para tareas de inspeccion visual de infraestructuras con recursos computacionales reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s y SSD-MobileNetV2 (dos familias de detectores, seis pesos ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en ONNX; no se documenta cuantizacion adicional) |
| Idiomas soportados | id, en (etiquetas de la model card; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio agrupa seis ficheros ONNX derivados de dos arquitecturas de deteccion de objetos de una sola etapa. Por un lado, YOLOv8s (variante small de Ultralytics), un detector ancla-libre con cabeza desacoplada; por otro, SSD-MobileNetV2, un detector clasico con backbone ligero disenado para dispositivos con recursos limitados. Cada arquitectura se entreno con tres optimizadores (Adam, SGD y RMSprop) para comparar su efecto en la convergencia y la precision final.

El entrenamiento se realizo sobre un subconjunto estratificado del 10 % de RDD2022, con semilla fija `SEED=42` y particion en 542 imagenes de entrenamiento, 73 de validacion y 157 de prueba. No se documentan en la informacion disponible el numero de epocas, el tamano de lote, la resolucion de entrada, las tecnicas de aumento de datos ni la composicion detallada de clases del dataset. Tampoco se indica si hubo ajuste fino de hiperparametros mas alla de la eleccion del optimizador.

## Capacidades

- Deteccion de danos en carretera en imagenes digitales de firme (grietas, baches y otras clases de RDD2022, aunque el desglose por clase no se detalla).
- Inferencia en formato ONNX, lo que permite ejecucion con ONNX Runtime en CPU, GPU y entornos embebidos.
- Comparacion controlada de dos arquitecturas (YOLOv8s y SSD-MobileNetV2) bajo tres optimizadores.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de capacidades multilingues en sentido estricto: las etiquetas id/en de la model card son metadatos, no funcionalidad del modelo.
- No incorpora modo de razonamiento (thinking), vision generativa ni audio.

## Casos de uso

- Prototipado academico de deteccion de danos: el modelo permite reproducir el experimento del autor con los mismos pesos ONNX y la misma particion (SEED=42), util para validar resultados o como linea base en trabajos similares.
- Inspeccion visual de firmes con drones o vehiculos instrumentados: al ejecutarse en ONNX Runtime, puede integrarse en pipelines de captura y procesamiento en el borde (edge) para prefiltrar imagenes con posibles danos antes de una revision humana.
- Comparativa de optimizadores en docencia: los seis pesos permiten ilustrar de forma empirica el impacto de Adam, SGD y RMSprop en la convergencia de un detector (del 36,03 % al 13,60 % de mAP@50 en YOLOv8s, y del 23,76 % al 0,92 % en SSD).
- Mantenimiento municipal a pequena escala: como filtro preliminar en inventarios de via publica, con revision manual obligatoria dada la baja precision.
- Benchmark de despliegue ONNX: util para medir latencia y throughput de YOLOv8s frente a SSD-MobileNetV2 en el mismo hardware y comparar el coste de precision frente a velocidad.
- Base para ajuste fino: los pesos pueden servir como inicializacion para reentrenar sobre el dataset RDD2022 completo o sobre datos locales de una ciudad concreta.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre las 157 imagenes de prueba (mAP@50):

| Pesos ONNX | Arquitectura | Optimizador | Test mAP@50 |
|---|---|---|---|
| `yolov8s_adam.onnx` | YOLOv8s | Adam | 36,03 % |
| `yolov8s_sgd.onnx` | YOLOv8s | SGD | 30,50 % |
| `yolov8s_rmsprop.onnx` | YOLOv8s | RMSprop | 13,60 % |
| `ssd_mobilenetv2_sgd.onnx` | SSD-MobileNetV2 | SGD | 23,76 % |
| `ssd_mobilenetv2_adam.onnx` | SSD-MobileNetV2 | Adam | 17,36 % |
| `ssd_mobilenetv2_rmsprop.onnx` | SSD-MobileNetV2 | RMSprop | 0,92 % |

No se han publicado en la informacion disponible resultados de otros benchmarks (mAP@50-95, precision, recall, F1) ni comparaciones con modelos de referencia sobre RDD2022 completo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano de los modelos (YOLOv8s y SSD-MobileNetV2, ambos ligeros) la inferencia es viable en GPU consumer con pocos GB, aunque no se documenta una cifra concreta.
- GPU recomendadas: no disponible; cualquier GPU compatible con ONNX Runtime (CUDA o TensorRT) deberia bastar. Para SSD-MobileNetV2 es habitual el despliegue en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna; no se aportan medidas de latencia ni de memoria.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), TensorRT, OpenVINO y otros runtimes compatibles con ONNX. No se distribuyen pesos en formato GGUF ni se menciona soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 en prueba | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kypli/rdd2022-sempro-10pct-onnx` (YOLOv8s Adam) | no disponible | no aplica | 36,03 % (157 imagenes) | MIT | Hugging Face |
| YOLOv8s oficial (Ultralytics, COCO) | no disponible en la informacion | no aplica | no comparable (clases distintas) | AGPL-3.0 / comercial | Ultralytics |
| SSD-MobileNetV2 oficial (TensorFlow Model Zoo) | no disponible en la informacion | no aplica | no comparable (clases distintas) | Apache 2.0 | TensorFlow Hub |

No se dispone en la informacion proporcionada de otros modelos especificamente entrenados sobre RDD2022 con los que comparar de forma directa.

## Limitaciones y advertencias

- Precision baja: el mejor resultado es un 36,03 % de mAP@50 sobre solo 157 imagenes de prueba, insuficiente para uso en produccion sin revision humana.
- Subconjunto muy reducido: 772 imagenes en total, lo que limita la generalizacion a otras regiones, condiciones de iluminacion, climas o tipos de firme.
- Un peso diverge claramente (`ssd_mobilenetv2_rmsprop.onnx`, 0,92 % de mAP@50); no debe utilizarse.
- No se documentan sesgos especificos, pero la composicion del subconjunto y su procedencia geografica condicionan el rendimiento.
- Riesgo de falsos negativos y positivos elevado en escenarios distintos al de entrenamiento; no se aportan metricas de recall ni de calibracion.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias de idoneidad ni soporte.
- El repositorio es un artefacto academico sin mantenimiento declarado; conviene verificar la integridad de los ficheros ONNX antes de desplegarlos.
- No hay informacion sobre el preprocesado esperado (resolucion de entrada, normalizacion, umbrales de confianza), lo que puede provocar inferencias incorrectas si se usa sin consultar el codigo del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kypli/rdd2022-sempro-10pct-onnx
- Dataset RDD2022 (referencia del conjunto de datos): no se proporciona enlace directo en la informacion disponible
- Ultralytics YOLOv8 (arquitectura base): https://github.com/ultralytics/ultralytics
- TensorFlow Model Zoo, SSD-MobileNetV2 (arquitectura base): https://github.com/tensorflow/models/tree/master/research/object_detection
- ONNX Runtime: https://onnxruntime.ai
