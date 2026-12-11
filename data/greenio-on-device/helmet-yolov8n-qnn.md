# GreenIO-On-Device/helmet-yolov8n-qnn

## Resumen

helmet-yolov8n-qnn es un modelo de deteccion de objetos derivado de YOLOv8n, especializado en la deteccion de cascos de seguridad (hard hats) en entornos industriales. Lo publica el colectivo GreenIO-On-Device como un artefacto optimizado para inferencia en dispositivos Qualcomm, concretamente compilado con el stack QNN/SNPE para las plataformas QCS6490, QCS8275 y QCS9075. El modelo base es keremberke/yolov8n-hard-hat-detection, entrenado sobre el dataset keremberke/hard-hat-detection.

Se trata, por tanto, de un modelo de vision de pequeno tamano (variante "n" de YOLOv8, la mas ligera de la familia) pensado para ejecucion en el borde (edge) sobre aceleradores NPU de Qualcomm, no para servidores GPU. Su relevancia es practica: demuestra el flujo de exportacion de un detector Ultralytics a un formato cuantizado compatible con SNPE/QNN para su despliegue en hardware embebido de vigilancia de seguridad laboral.

La informacion disponible en la model card es muy escasa: no se detallan parametros exactos, contexto (no aplica, es vision), ni resultados de benchmarks. El repositorio ocupa unos 0,1 GB y la licencia es AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de objetos, red convolucional de una etapa) |
| Parametros totales | no disponible (variante "n" de YOLOv8, la mas pequena de la familia) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | cuantizacion para QNN/SNPE (precision exacta no disponible) |
| Idiomas soportados | no disponible (no aplica, modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | QNN/SNPE (modelo compilado para Qualcomm); repositorio de 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv8n, un detector de objetos de una sola etapa basado en una red troncal convolucional con estructura CSP y un cabezal de prediccion anclado, tal como lo implementa la libreria Ultralytics. El modelo parte del checkpoint keremberke/yolov8n-hard-hat-detection, que fue entrenado sobre el dataset keremberke/hard-hat-detection para la tarea de deteccion de cascos de seguridad.

La contribucion de esta publicacion no es el entrenamiento, sino la conversion y cuantizacion del modelo para su ejecucion en los aceleradores NPU de Qualcomm mediante el stack QNN/SNPE, dirigido a los SoCs QCS6490, QCS8275 y QCS9075. No se especifican en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de ajuste fino posteriores. Tampoco se detalla el esquema de cuantizacion (por ejemplo, INT8 con calibracion) ni las metricas de degradacion tras la cuantizacion.

## Capacidades

- Deteccion de objetos en imagenes, especificamente cascos de seguridad (hard hats) en escenarios industriales.
- Salida de cajas delimitadoras y clases propias de un detector YOLO de una etapa.
- Inferencia en dispositivo (on-device) sobre NPU Qualcomm mediante QNN/SNPE.
- Optimizado para ejecucion de baja latencia en hardware embebido (QCS6490, QCS8275, QCS9075).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision).
- No dispone de modo "thinking", vision generativa ni audio.

## Casos de uso

- Monitorizacion de seguridad laboral en obra: el modelo detecta en tiempo real si los trabajadores llevan casco, permitiendo alertas automaticas en camaras de vigilancia desplegadas sobre dispositivos Qualcomm en el borde.
- Control de acceso a zonas de riesgo: integrado en una camara IP con SoC QCS6490, verifica el cumplimiento de equipo de proteccion personal antes de permitir la entrada.
- Analisis de video en fabricas: procesa flujos de camaras industriales localmente sin enviar video a la nube, reduciendo latencia y preservando la privacidad.
- Robotica movil y drones industriales: el bajo coste computacional de YOLOv8n y su compilacion para NPU permiten su integracion en plataformas con recursos limitados para inspeccion de plantas.
- Sistemas de auditoria de cumplimiento: registro automatico de infracciones de uso de casco para informes de seguridad y formacion.
- Prototipado rapido en hardware Qualcomm: sirve como referencia de flujo de exportacion Ultralytics a QNN/SNPE para equipos que desarrollan otros detectores personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Disenado para ejecucion en NPU Qualcomm de los SoCs QCS6490, QCS8275 y QCS9075 mediante QNN/SNPE.
- No esta pensado para GPU de servidor (A100, H100) ni para tarjetas consumer (RTX 4090); el formato de pesos es especifico de Qualcomm.
- VRAM estimada en GPU: no disponible (el artefacto publicado es para NPU, no para CUDA).
- Opciones de despliegue: runtime QNN/SNPE de Qualcomm; el modelo base Ultralytics podria ejecutarse con ONNX Runtime o TensorRT si se reexporta, pero no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| helmet-yolov8n-qnn | no disponible (YOLOv8n) | Deteccion de cascos | no aplica | AGPL-3.0 | Hugging Face |
| keremberke/yolov8n-hard-hat-detection (base) | no disponible (YOLOv8n) | Deteccion de cascos | no aplica | no disponible en la informacion | Hugging Face |
| YOLOv8n estandar (Ultralytics) | ~3,2 M (referencia de la familia, no confirmado en la ficha) | Deteccion de objetos generica | no aplica | AGPL-3.0 | Ultralytics |

La comparativa con alternativas especificas de deteccion de cascos en formato QNN no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos ni limitaciones especificas; al ser un detector entrenado sobre un dataset concreto (keremberke/hard-hat-detection), su rendimiento puede degradarse fuera de ese dominio (iluminacion, angulos, tipos de casco).
- Riesgo de falsos positivos y falsos negativos inherente a un detector de una etapa de tamano "n"; no se publican metricas de precision/recall.
- La cuantizacion para QNN/SNPE puede introducir perdida de precision respecto al modelo en punto flotante; no se documenta la degradacion.
- El modelo esta ligado al hardware Qualcomm objetivo; no es portable directamente a otras plataformas sin reexportacion.
- Licencia AGPL-3.0: impone obligaciones de distribucion del codigo fuente para servicios en red, lo que puede ser restrictivo para uso comercial propietario.
- No se especifican idiomas ni capacidades de texto (no aplica), pero conviene no confundirlo con un modelo de lenguaje.
- Fecha de creacion indicada como 2026-12-11; verificar la vigencia y el mantenimiento del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/GreenIO-On-Device/helmet-yolov8n-qnn
- Modelo base: https://huggingface.co/keremberke/yolov8n-hard-hat-detection
- Dataset: https://huggingface.co/datasets/keremberke/hard-hat-detection
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
- Qualcomm QNN/SNPE: no disponible en la informacion proporcionada.
