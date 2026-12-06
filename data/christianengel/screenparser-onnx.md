# christianengel/ScreenParser-ONNX

## Resumen

ScreenParser-ONNX es la exportación independiente a formato ONNX del modelo ScreenParser, un detector de objetos YOLO11-Large desarrollado originalmente por IBM Research y ETH Zurich (publicado bajo el paraguas del proyecto docling) y reempaquetado por christianengel. Su función es el "screen parsing": localizar y clasificar elementos de interfaz de usuario (botones, campos de texto, iconos, menús, etc.) en capturas de pantalla, lo que lo convierte en una pieza útil para pipelines de comprensión de UI y agentes de computer-use que necesitan "ver" y "entender" la pantalla antes de actuar sobre ella.

El modelo original cuenta con 25,3 millones de parámetros y detecta 55 clases de elementos de UI a una resolución fija de 1280x1280. Esta versión ONNX elimina la dependencia del runtime de ultralytics: se ejecuta directamente con onnxruntime y numpy, incluyendo un archivo labels.json con los 55 nombres de clase. Se ofrecen dos variantes, FP32 (102,1 MB) y FP16 mixta con cabeza Detect en FP32 (54,5 MB), verificadas contra la referencia PyTorch FP32.

La relevancia actual radica en su ligereza y en su licencia Apache-2.0, que permite uso comercial sin restricciones, además de su facilidad de despliegue en entornos donde instalar ultralytics no es deseable. No es un modelo generativo ni de lenguaje: es un detector puro, por lo que su valor está en alimentar sistemas mayores de automatización de escritorio, testing de interfaces o agentes autónomos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11-Large (detector de objetos, una etapa) |
| Parametros totales | 25,3 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 1280x1280) |
| Tipos de cuantizacion | FP32 y FP16 mixta (cabeza Detect en FP32); no se documentan GGUF ni INT8 |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnx/model.onnx y onnx/model_fp16.onnx) |
| Resolucion de entrada | 1280x1280 RGB, letterbox, escala [0,0, 1,0] |
| Salida | output0 float32[batch, 59, 33600]: 4 canales de caja (cx, cy, w, h) + 55 clases UI |
| Clases detectadas | 55 clases de elementos de UI (labels.json incluido) |
| Tamano del repo | 0,2 GB |
| Runtime | onnxruntime (sin dependencia de ultralytics) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11-Large de una sola etapa, adaptado a la detección de elementos de interfaz gráfica. La entrada se normaliza mediante letterbox a 1280x1280 y se reescala a [0,0, 1,0]; la salida es un tensor de 59 canales por 33600 candidatos, donde los cuatro primeros canales codifican la caja delimitadora en coordenadas de 1280 px y los 55 restantes son probabilidades por clase de UI. El post-procesado requiere aplicar NMS estándar (el autor sugiere iou=0,10 en el ejemplo).

La información disponible no detalla la composición del dataset de entrenamiento ni el número de tokens o imágenes empleadas; la model card original referencia el paper arXiv:2602.14276 (ScreenParse v2), pero no se incluyen en esta ficha datos sobre RLHF, DPO ni técnicas de aumento. La innovación destacable de esta exportación es la paridad numérica con la referencia PyTorch FP32: coeficiente de Pearson de 1,000000 en ambas variantes, con diferencias máximas de probabilidad de clase de 1,0e-6 (FP32) y 3,85e-4 (FP16), y diferencias de caja de 0,015 px y 10,87 px respectivamente.

## Capacidades

- Detección de objetos de interfaz de usuario en capturas de pantalla, con 55 clases predefinidas (botones, campos de entrada, iconos, menús, etc.).
- Localización precisa de cajas delimitadoras en coordenadas de 1280 px, exportables a coordenadas de la imagen original mediante la escala del letterbox.
- Grounding visual de elementos de UI para pipelines de computer-use y automatización.
- Ejecución sin dependencia de ultralytics: solo onnxruntime, numpy y PIL.
- Dos variantes de precisión con paridad verificada frente a PyTorch FP32.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un detector puro, no un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Automatización de pruebas de interfaz: el detector localiza botones y campos en capturas de la aplicación bajo test, permitiendo a un framework de QA hacer clic o verificar la presencia de elementos sin selectores DOM, útil en apps de escritorio o canvas.
- Agentes de computer-use: un agente que opera un escritorio virtual puede usar las cajas y clases detectadas como observación estructurada del estado de la pantalla antes de decidir la siguiente acción, con latencia de 76,9 ms en RTX 3090.
- Extracción de estructura de documentación visual: procesar capturas de manuales o tutoriales para identificar regiones de UI y generar índices o descripciones automáticas.
- Asistencia a accesibilidad: detectar elementos interactivos en pantallas para generar descripciones o resúmenes de la interfaz destinados a usuarios con discapacidad visual.
- Monitorización de cambios en interfaces: comparar detecciones entre versiones de una aplicación para detectar regresiones visuales o elementos desplazados en pipelines de CI.
- Preprocesado para OCR selectivo: usar las cajas detectadas para recortar solo las regiones de texto relevantes antes de pasarlas a un motor OCR, reduciendo coste y ruido.
- Automatización de tareas repetitivas de escritorio (RPA): localizar el botón o campo objetivo en cada iteración sin depender de coordenadas fijas, aumentando la robustez ante cambios de resolución o tema.

## Benchmarks y rendimiento

La información disponible no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, COCO mAP, etc.). Sí se publican métricas de paridad y latencia de la exportación ONNX frente a la referencia PyTorch FP32:

| Metrica | model.onnx (FP32) | model_fp16.onnx (FP16 mixta) | Referencia PyTorch FP32 |
|---|---|---|---|
| Tamano | 102,1 MB | 54,5 MB | no disponible |
| Pearson r | 1,000000 | 1,000000 | — |
| Max diff prob. clase | 1,0e-6 | 3,85e-4 | — |
| Max diff caja (1280 px) | 0,015 px | 10,87 px | — |
| Latencia GPU p50 (RTX 3090, ORT CUDA) | 76,9 ms (13 FPS) | 93,9 ms | no disponible |
| Latencia CPU 1 imagen (Ryzen 9 5950X, ORT CPU) | 4327,8 ms | 963,0 ms | 3442,7 ms |

No se han publicado resultados de benchmarks de detección (mAP, precisión por clase) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo es muy ligero (25,3 M de parámetros); la variante FP32 ocupa unos 102 MB de pesos y la FP16 unos 54,5 MB, por lo que la VRAM necesaria es mínima (por debajo de 1 GB incluyendo activaciones a 1280x1280).
- GPU recomendadas: RTX 3090 medida a 76,9 ms por imagen (13 FPS) con ORT CUDA; cualquier GPU con soporte CUDA y al menos 2 GB de VRAM debería ser suficiente. A100 y H100 no están medidas en la información disponible, pero por tamaño caben holgadamente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante, e incluso integradas con soporte ONNX), dado el reducido tamaño.
- Opciones de despliegue: onnxruntime (CPU y CUDA), sin necesidad de ultralytics; también es posible usar otros runtimes compatibles con ONNX (TensorRT, OpenVINO) aunque no se documentan en la información disponible.
- Latencia y throughput: 76,9 ms por imagen en RTX 3090 (FP32, ~13 FPS); 963,0 ms por imagen en CPU Ryzen 9 5950X con FP16 (3,58x más rápido que la referencia PyTorch FP32 en CPU, 3442,7 ms). El throughput en batch no está documentado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de detección para comparar directamente con alternativas. A continuación se comparan características estructurales con detectores genéricos y con el modelo base:

| Modelo | Parametros | Entrada | Clases | Licencia | Formato |
|---|---|---|---|---|---|
| ScreenParser-ONNX (este) | 25,3 M | 1280x1280 | 55 UI | Apache-2.0 | ONNX |
| docling-project/ScreenParser (base) | 25,3 M | 1280x1280 | 55 UI | Apache-2.0 | PyTorch |
| YOLO11-Large genérico | ~25 M | variable | 80 COCO | AGPL-3.0 (ultralytics) | PyTorch/ONNX |
| Detectores de UI especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

La ventaja frente a YOLO11-Large genérico es la especialización en 55 clases de UI y la licencia Apache-2.0 (frente a la AGPL de ultralytics), además de la ausencia de dependencia del runtime de ultralytics. No se conocen en la información disponible otros detectores de UI comparables con métricas publicadas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; su uso debe integrarse en un sistema mayor.
- Resolución de entrada fija a 1280x1280 con letterbox: capturas muy alargadas o de muy alta resolución pueden perder detalle tras el reescalado.
- El post-procesado requiere NMS manual (el autor sugiere iou=0,10); no se incluye en el grafo ONNX.
- La variante FP16 mixta presenta una diferencia máxima de caja de 10,87 px frente a la referencia FP32, lo que puede ser relevante en tareas de clic preciso.
- No se documentan sesgos del dataset de entrenamiento ni cobertura por tipo de aplicación, sistema operativo o tema visual; el rendimiento en dominios no representados puede degradarse.
- Riesgo de falsos positivos y negativos en elementos poco comunes o con estilos muy distintos a los del entrenamiento; el umbral de confianza (0,10 en el ejemplo) debe calibrarse por caso de uso.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero se recomienda conservar la atribución a IBM Research y ETH Zurich indicada por el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una exportación reciente y poco validada por la comunidad.
- No se dispone de información sobre el rendimiento en tiempo real con vídeo o streaming, ni de soporte multi-GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/christianengel/ScreenParser-ONNX
- Modelo base: https://huggingface.co/docling-project/ScreenParser
- Paper de referencia: https://arxiv.org/abs/2602.14276
- Proyecto docling (IBM Research): no disponible en la información proporcionada
- Repositorio de ultralytics (YOLO11): no disponible en la información proporcionada
