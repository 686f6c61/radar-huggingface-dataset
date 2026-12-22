# APLUX-Pandora/YOLO11

## Resumen

YOLO11 es un modelo de deteccion de objetos de la familia Ultralytics YOLO11, empaquetado por APLUX-Pandora en formato AIDEM para su ejecucion sobre la NPU Hexagon de Qualcomm (backend QNN HTP) con cuantizacion `w8a8`. Detecta las 80 clases de COCO a una resolucion de entrada de 640x640 y emplea un diseno anchor-free con distribucion focal (DFL). El repositorio incluye las cinco variantes de tamano de la familia: `yolo11n`, `yolo11s` (por defecto), `yolo11m`, `yolo11l` y `yolo11x`.

El modelo resuelve la inferencia de deteccion en dispositivos embebidos con acelerador Qualcomm, evitando la necesidad de instalar QNN por separado: los ficheros se cargan mediante el SDK de Pandora incluido en el repositorio de demostracion y requieren Aidlux LMS activo en el dispositivo. El repositorio ocupa 0,7 GB e incluye variantes compiladas para las plataformas QCS8550, QCS9075 (Dragonwing IQ9), QCS8625, QCS8275 (Dragonwing IQ8) y QCS6490, todas en precision `w8a8`.

Es relevante para desarrolladores que despliegan vision por computador en hardware Qualcomm de borde (edge AI), ya que ofrece un artefacto precompilado y listo para cargar en NPU en lugar de requerir el proceso de conversion y cuantizacion desde los pesos originales de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (detector anchor-free con DFL, familia Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | `w8a8` (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (o licencia enterprise de Ultralytics) |
| Formato de pesos | AIDEM (precompilado para QNN HTP); variantes `yolo11n`, `yolo11s`, `yolo11m`, `yolo11l`, `yolo11x` |

## Arquitectura y entrenamiento

YOLO11 es un detector de objetos de una sola etapa, anchor-free, con distribucion focal (DFL) en la cabeza de regresion de cajas, derivado del proyecto Ultralytics. La entrada es de 640x640 pixeles y la salida cubre las 80 clases del conjunto COCO. Los pesos de este repositorio no se entrenan desde cero: se convierten a partir de Ultralytics YOLO11 y se empaquetan en formato AIDEM para ejecucion en la NPU Hexagon de Qualcomm mediante QNN HTP, con cuantizacion `w8a8` por dispositivo.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de ajuste como RLHF o DPO, que en cualquier caso no aplican a un detector de objetos. La innovacion tecnica destacable es el empaquetado precompilado por plataforma (QCS8550, QCS9075, QCS8625, QCS8275 y QCS6490) y la integracion con el SDK de Pandora, que permite cargar el modelo con `ObjectDetectionModel.from_pretrained` sin instalar QNN de forma independiente.

## Capacidades

- Deteccion de objetos en 80 clases COCO sobre imagenes de 640x640.
- Inferencia acelerada en NPU Hexagon de Qualcomm mediante QNN HTP con precision `w8a8`.
- Cinco variantes de tamano (`n`, `s`, `m`, `l`, `x`) para ajustar el compromiso entre precision y coste computacional.
- Empaquetado AIDEM con SDK asociado (`pandora_yolo11`) y API Python para cargar el modelo y obtener cajas, etiquetas y puntuaciones.
- Compatibilidad con las plataformas QCS8550, QCS9075 (Dragonwing IQ9), QCS8625, QCS8275 (Dragonwing IQ8) y QCS6490.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni tool calling, al no ser un modelo de lenguaje.

## Casos de uso

- Vigilancia y analitica de video en camaras de borde: el modelo se ejecuta en la NPU del SoC Qualcomm, permitiendo deteccion de personas y objetos en tiempo real sin enviar el flujo de video a la nube.
- Sistemas de conteo y aforo: sobre QCS6490 o QCS8550 en dispositivos de vision, la variante `yolo11s` o `yolo11n` permite contar personas u objetos en escenas de interior con latencia baja.
- Automatizacion industrial y control de calidad: deteccion de piezas o defectos en lineas de produccion usando `yolo11m` o `yolo11l` cuando se requiere mayor precision.
- Robotica y vehiculos autonomos de bajo coste: integracion en plataformas con Dragonwing IQ8/IQ9 para deteccion de obstaculos y objetos del entorno.
- Aplicaciones de realidad aumentada y movil: carga del modelo mediante el SDK de Pandora en dispositivos con Aidlux LMS para superponer detecciones sobre la imagen de camara.
- Prototipado rapido en Python: el ejemplo de la model card permite cargar `models/yolo11s` con `ObjectDetectionModel.from_pretrained` y obtener cajas, etiquetas y puntuaciones sobre una imagen de ejemplo, util para validar el pipeline antes de desplegar.
- Analisis de imagenes en retail: deteccion de productos y estanterias en dispositivos empotrados con NPU Qualcomm, evitando costes de inferencia en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en NPU Hexagon de Qualcomm (QNN HTP), no en GPU ni CPU convencional; el modelo esta precompilado para plataformas concretas.
- Plataformas soportadas: QCS8550, QCS9075 (Dragonwing IQ9), QCS8625, QCS8275 (Dragonwing IQ8) y QCS6490, todas en precision `w8a8`.
- Requiere Aidlux LMS activo en el dispositivo (`sudo lms check` debe devolver verdadero); no se necesita instalacion separada de QNN.
- No cabe en GPU consumer (RTX 4090, etc.) ni en GPU de centro de datos (A100, H100) en el formato distribuido, ya que los artefactos son AIDEM/QNN para NPU.
- Opciones de despliegue: SDK de Pandora (`pandora_yolo11`) y demo web del repositorio `APLUX-Pandora/yolo11-demo`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Tamano del repositorio: 0,7 GB, incluyendo las cinco variantes y las carpetas por dispositivo.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Clases | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO11 (APLUX-Pandora) | Detector anchor-free DFL | 640x640 | 80 COCO | `w8a8` en QNN HTP | AGPL-3.0 | Hugging Face (repo APLUX-Pandora/YOLO11) |
| Ultralytics YOLO11 original | Detector anchor-free DFL | 640x640 | 80 COCO | FP32/FP16/INT8 segun exportacion | AGPL-3.0 o enterprise | GitHub Ultralytics |
| YOLOv8 (Ultralytics) | Detector anchor-free | 640x640 | 80 COCO | FP32/FP16/INT8 | AGPL-3.0 o enterprise | GitHub Ultralytics |

La diferencia principal frente a Ultralytics YOLO11 original es el empaquetado precompilado para NPU Qualcomm y la integracion con el SDK de Pandora; el modelo base y la licencia son los mismos.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos cerrados exige adquirir una licencia enterprise de Ultralytics o cumplir las obligaciones de la AGPL.
- El modelo esta restringido a plataformas Qualcomm soportadas; no es portable a GPU o CPU sin reconvertir los pesos originales.
- La cuantizacion `w8a8` puede reducir la precision respecto a los pesos en FP32/FP16 originales; no se publican metricas de degradacion.
- Depende de Aidlux LMS y del SDK de Pandora; no funciona como un checkpoint generico de PyTorch.
- No se dispone de informacion sobre sesgos, dominios de aplicacion fuera de COCO ni robustez ante condiciones adversas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia publica de validacion por terceros.
- La model card indica que la grabacion de demostracion esta reservada para una publicacion posterior, por lo que no hay demo publica verificable.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/YOLO11
- Repositorio de demostracion: https://github.com/APLUX-Pandora/yolo11-demo
- API Python: https://github.com/APLUX-Pandora/yolo11-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/yolo11-demo/blob/main/examples/README.md
- Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
