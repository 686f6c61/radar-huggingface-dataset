# APLUX-Pandora/DepthPro2-S

## Resumen

DepthPro2-S es un modelo de estimación de profundidad monocular (depth estimation) desarrollado originalmente por Apple y adaptado por APLUX-Pandora para su ejecución en NPU de Qualcomm. La adaptación convierte el modelo original en grafos QNN de forma fija con pesos y activaciones en FP16, lo que permite realizar inferencia en dispositivo (on-device) sobre SoCs de la familia QCS de Qualcomm sin necesidad de una GPU dedicada. El repositorio ocupa 0,3 GB y se distribuye en formato AIDEM, cargado mediante un SDK específico.

El modelo resuelve el problema de estimar un mapa de profundidad a partir de una única imagen, una tarea fundamental en visión por computador con aplicaciones en robótica, realidad aumentada, fotografía computacional y navegación autónoma. La relevancia de esta ficha radica en que se trata de una adaptación orientada a despliegue en hardware embebido (edge), no de un modelo de lenguaje, y su licencia restringe el uso a investigación científica no comercial.

La información disponible es limitada: no se publican detalles sobre la arquitectura interna, el número de parámetros, el dataset de entrenamiento ni resultados de benchmarks. La model card se centra en el proceso de descarga, despliegue y uso del SDK en dispositivos Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de estimacion de profundidad monocular; adaptado a grafos QNN con FP16) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 (pesos y activaciones en los grafos QNN) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | Apple Machine Learning Research Model License (solo investigacion no comercial) |
| Formato de pesos | AIDEM (grafos QNN empaquetados; cargados por SDK) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo original DepthPro2-S de Apple ni sobre su proceso de entrenamiento (número de tokens o imágenes, composición del dataset, uso de RLHF/DPO u otras técnicas). La model card de la adaptación de APLUX-Pandora no detalla estos aspectos.

La innovación técnica destacable de esta adaptación es la conversión del modelo a grafos QNN de forma fija con pesos y activaciones en FP16, lo que permite su ejecución en la NPU de SoCs Qualcomm QCS8550, QCS9075, QCS8625 y QCS8275. El modelo se distribuye en formato AIDEM y se carga mediante el SDK `pandora_depthpro2_s`, que requiere Aidlux LMS en el dispositivo (`sudo lms check` debe devolver true) y no necesita una instalación separada de QNN.

## Capacidades

- Estimación de profundidad monocular a partir de una única imagen (single-image depth estimation).
- Devuelve un mapa de profundidad inversa (`inverse_depth`) y la longitud focal en píxeles (`focallength_px`).
- Ejecución en NPU de Qualcomm (on-device) sobre SoCs QCS8550, QCS9075, QCS8625 y QCS8275.
- Inferencia en dispositivo sin GPU dedicada, con pesos y activaciones en FP16.
- Integración mediante SDK de Python (`DepthPro2.from_pretrained`) y demo web.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Robótica móvil y navegación: el modelo genera mapas de profundidad a partir de la cámara monocular de un robot, permitiendo estimar distancias a obstáculos en tiempo real sobre la NPU del SoC Qualcomm sin depender de una GPU.
- Realidad aumentada en dispositivos edge: la estimación de profundidad monocular permite colocar objetos virtuales con oclusión correcta respecto a la escena real, ejecutándose en la NPU de un dispositivo QCS.
- Fotografía computacional: el mapa de profundidad y la longitud focal estimada permiten aplicar efectos de desenfoque selectivo (bokeh) o reenfoque posterior en imágenes capturadas por cámaras integradas en dispositivos embebidos.
- Inspección industrial y agrícola: cámaras montadas en drones o vehículos con SoC Qualcomm pueden estimar la profundidad de cultivos o estructuras para tareas de monitorización, aprovechando la inferencia on-device.
- Asistencia a la conducción de bajo consumo: estimación de profundidad de la escena frontal para sistemas de alerta en vehículos, ejecutándose en la NPU del SoC sin GPU adicional.
- Digitalización 3D y reconstrucción: generación de mapas de profundidad por fotograma para pipelines de reconstrucción de escena a partir de vídeo monocular capturado en dispositivos edge.
- Prototipado en investigación académica: al estar limitado a uso no comercial, es adecuado para experimentos de visión por computador en laboratorios que trabajen con hardware Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona una demostración en vídeo de 10 segundos sobre un QCS8550 que ejecuta la estimación de profundidad sobre cinco fotos de ejemplo (Cattle, Street, Cactus, Goat y Bicycle), sin aportar métricas cuantitativas de precisión, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo se ejecuta en NPU, no en GPU; el repositorio ocupa 0,3 GB).
- GPU recomendadas: no aplica; el despliegue está orientado a NPU de Qualcomm.
- SoCs soportados: QCS8550 (`qcs8550_qnn248`), QCS9075 (`qcs9075_qnn248`), QCS8625 (`qcs8625_qnn248`) y QCS8275 (`qcs8275_qnn248`).
- ¿Cabe en GPU consumer? No aplica; el modelo está empaquetado para NPU Qualcomm, no para GPU de consumo.
- Opciones de despliegue: SDK `pandora_depthpro2_s` (Python) y demo web del repositorio de GitHub; requiere Aidlux LMS en el dispositivo (`sudo lms check`).
- Latencia y throughput estimados: no disponibles; la demo muestra una ejecución de 10 segundos sobre cinco imágenes en un QCS8550, sin desglose por imagen.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada (parámetros, contexto, rendimiento, licencia y disponibilidad de alternativas). No disponible.

## Limitaciones y advertencias

- Licencia restrictiva: la Apple Machine Learning Research Model License limita el modelo original y sus derivados a investigación científica no comercial y desarrollo académico; el uso comercial no está permitido.
- Información técnica escasa: no se publican parámetros, arquitectura interna, dataset de entrenamiento ni métricas de precisión, lo que dificulta evaluar su calidad frente a alternativas.
- Dependencia de hardware específico: el despliegue está atado a SoCs Qualcomm QCS8550, QCS9075, QCS8625 y QCS8275 y al entorno Aidlux LMS; no es portable a GPU convencionales sin reconversión.
- Formato propietario: los pesos en formato AIDEM requieren el SDK correspondiente; no se ofrece GGUF, safetensors ni otros formatos estándar.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la estimación de profundidad monocular puede producir mapas inexactos en escenas ambiguas, con oclusiones o texturas repetitivas.
- Idiomas: no aplica; es un modelo de visión, no procesa texto.
- Sin métricas publicadas: la ausencia de benchmarks impide garantizar el rendimiento en producción.
- Repositorio sin adopción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/DepthPro2-S
- Modelo base: https://huggingface.co/apple/DepthPro2-S
- Repositorio de demo en GitHub: https://github.com/APLUX-Pandora/depthpro2-s-demo
- Instalación: https://github.com/APLUX-Pandora/depthpro2-s-demo#1-install
- Ejecución de la demo web: https://github.com/APLUX-Pandora/depthpro2-s-demo#3-run-the-web-demo
- API de Python: https://github.com/APLUX-Pandora/depthpro2-s-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/depthpro2-s-demo/blob/main/examples/README.md
- Licencia: https://huggingface.co/APLUX-Pandora/DepthPro2-S/blob/main/LICENSES/Apple-Machine-Learning-Research-Model.txt
