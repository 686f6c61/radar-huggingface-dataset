# fireviewer/yolo11m-flame-smoke-augmented-a100

## Resumen

YOLO11M fine-tuneado para deteccion de llama y humo en imagenes, publicado por el usuario fireviewer bajo el identificador `yolo11m-flame-smoke-augmented-a100`. Se trata de un modelo de deteccion de objetos derivado de la arquitectura YOLO11 en su variante M (medium) de Ultralytics, reentrenado sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native` para dos clases: llama (clase 0) y humo (clase 1). El modelo parte del checkpoint `best.pt` de un entrenamiento previo (`fireviewer/yolo11m-flame-smoke-resume-a100`) tras 46 epocas y continua el entrenamiento con un regimen de aumentos de datos mas agresivo.

El interes practico reside en su aplicacion a sistemas de deteccion temprana de incendios mediante vision por computador, un caso de uso con demanda creciente en vigilancia forestal, industrial y de infraestructuras. El entrenamiento se realizo en una NVIDIA A100 con imagenes de 928 px, un tamano de entrada superior al estandar de 640 px de YOLO, lo que favorece la deteccion de objetos pequenos como columnas de humo incipientes.

La informacion publicada es limitada: no hay benchmarks comparativos, no se detallan los hiperparametros completos ni la composicion exacta del dataset, y la model card esta redactada en frances. El mejor AP50-95 en validacion reportado es 0,3918, alcanzado en la epoca 53 de 300, con parada temprana tras 7 epocas sin mejora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11M (Ultralytics), detector de objetos one-stage tipo CNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (formato nativo PyTorch; exportable a ONNX/TensorRT via Ultralytics) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, Ultralytics); tamano del repo 2,0 GB |

## Arquitectura y entrenamiento

YOLO11M es un detector de objetos one-stage de la familia YOLO11 de Ultralytics, con backbone y neck convolucionales y una cabeza de deteccion anclada libre (anchor-free) que predice cajas y clases directamente. La variante M corresponde al tamano medio de la familia, aunque el numero exacto de parametros no se especifica en la informacion disponible. La resolucion de entrenamiento es de 928 px, superior a la convencional de 640 px.

El entrenamiento se realizo sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native` (revision `69d5af0d15e15ef756caa9160eaf835f36587d81`), con 105.655 imagenes de entrenamiento y 11.266 de validacion; el conjunto de test se mantiene reservado. Se reanudo desde el `best.pt` de un entrenamiento anterior conservando pesos, estado de AdamW y EMA, con la misma tasa de aprendizaje. Las 566 imagenes de siete ZIP humanos se muestrean con un peso relativo de 5. Los aumentos aplicados sobre el train incluyen rotacion de ±8 grados, cizalladura de ±1 grado, variacion HSV (H=0,02, S=0,75, V=0,45), volteo horizontal del 50 % y vertical del 10 %, estiramiento independiente de ejes de 0,85 a 1,15 en el 35 % de los casos y conversion a blanco y negro de tres canales en el 15 % de los casos; las cajas siguen las transformaciones geometricas. La validacion y el test no aplican estos aumentos. La ultima epoca completamente guardada fue la 53 de 300, con parada temprana tras 7 epocas sin mejora.

## Capacidades

- Deteccion de objetos en imagenes con dos clases: llama (0) y humo (1).
- Localizacion mediante cajas delimitadoras con puntuacion de confianza por clase.
- Deteccion en imagenes de alta resolucion (entrenado a 928 px), adecuada para objetos pequenos como columnas de humo lejanas.
- Robustez ante variaciones de iluminacion, color y orientacion gracias al regimen de aumentos aplicado.
- Inferencia sobre imagenes individuales o por lotes mediante la libreria Ultralytics.
- Exportacion a otros formatos de despliegue (ONNX, TensorRT, etc.) a traves de las utilidades de Ultralytics, aunque no se confirma en la informacion disponible.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Vigilancia forestal con camaras fijas: el modelo puede procesar fotogramas periodicos de torres de vigilancia para detectar columnas de humo incipientes antes de que el fuego se propague, aprovechando el entrenamiento a 928 px para identificar humo a distancia.
- Monitorizacion industrial de plantas y almacenes: integrado en un pipeline de video sobre camaras IP, detecta conatos de llama o humo en zonas de riesgo y dispara alertas al sistema de supervision.
- Deteccion temprana en infraestructuras criticas (tuneles, subestaciones electricas, plantas de residuos): el modelo actua como primera capa de filtrado en sistemas de alarma, reduciendo falsos positivos frente a sensores termicos convencionales.
- Analisis post-incendio de imagenes aereas o de dron: permite etiquetar automaticamente zonas con llama o humo en vuelos de reconocimiento, acelerando la evaluacion de danos.
- Preprocesado para sistemas de extincion automatizados: la salida de cajas y confianzas puede alimentar logica de control que oriente boquillas o dirija drones extintores hacia la region detectada.
- Investigacion en vision para incendios: sirve como baseline reentrenado sobre un dataset especifico para comparar tecnicas de aumento de datos o arquitecturas en tareas de deteccion de llama y humo.
- Filtrado de contenido en plataformas de video: deteccion de escenas con fuego o humo para moderacion o indexacion automatica de material audiovisual.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Best validation AP50-95 | 0,3918 |
| Epoca del mejor checkpoint | 53 de 300 |
| Parada temprana | tras 7 epocas sin mejora |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, COCO AP, etc.) ni metricas por clase en la informacion disponible; la model card remite a `metrics.json` para el detalle por clase, pero no se incluye su contenido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo pesa 2,0 GB en formato PyTorch, lo que orienta sobre el orden de magnitud del checkpoint.
- GPU de entrenamiento utilizada: NVIDIA A100.
- GPU recomendadas para inferencia: cualquier GPU moderna con suficiente VRAM para un modelo de deteccion de tamano medio; una RTX 4090 o superior ofrece margen amplio a 928 px.
- Cabe en GPU de consumo: previsiblemente si en GPUs de gama media-alta (RTX 3060 en adelante), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: libreria Ultralytics (PyTorch); exportacion a ONNX, TensorRT u otros formatos via Ultralytics, no confirmada en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Notas |
|---|---|---|---|---|
| fireviewer/yolo11m-flame-smoke-augmented-a100 | no disponible (variante M de YOLO11) | 928 px | AGPL-3.0 | Fine-tune llama/humo, AP50-95 0,3918 en validacion |
| fireviewer/yolo11m-flame-smoke-resume-a100 | no disponible | no disponible | AGPL-3.0 | Checkpoint previo del que parte este modelo (46 epocas) |
| YOLO11M base (Ultralytics) | no disponible | 640 px | AGPL-3.0 | Modelo general COCO, no especializado en fuego |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El AP50-95 en validacion es 0,3918, un valor moderado que sugiere margen de mejora; puede producir falsos negativos y positivos en escenarios reales.
- No se publican metricas por clase ni curvas de precision-recall, lo que dificulta evaluar el equilibrio entre deteccion de llama y de humo.
- El dataset de entrenamiento no esta documentado en detalle (origen, diversidad geografica, condiciones de captura), lo que limita la evaluacion de su generalizacion.
- Riesgo de sesgo hacia las condiciones visuales presentes en el dataset de entrenamiento; el rendimiento puede degradarse con camaras termicas, vision nocturna o humo muy tenue.
- La licencia AGPL-3.0 impone obligaciones copyleft: el uso comercial en servicios de red requiere liberar el codigo fuente derivado, lo que puede ser restrictivo para productos propietarios.
- La model card esta en frances y la documentacion es escasa; no se detallan hiperparametros completos ni el proceso de seleccion del checkpoint.
- El conjunto de test permanece reservado y no se reportan resultados sobre el, por lo que no hay una estimacion independiente del rendimiento.
- No es un modelo multimodal ni de texto: no admite prompts en lenguaje natural ni razonamiento; su salida son cajas y clases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo11m-flame-smoke-augmented-a100
- Modelo previo (checkpoint de partida): https://huggingface.co/fireviewer/yolo11m-flame-smoke-resume-a100
- Dataset: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com
