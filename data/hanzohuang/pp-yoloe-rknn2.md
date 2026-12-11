# HanzoHuang/PP-YOLOE-RKNN2

## Resumen

PP-YOLOE-RKNN2 es un repositorio de modelos de deteccion de objetos PP-YOLOE ya convertidos al formato RKNN para su ejecucion en los SoC Rockchip RK3576 y RK3588. Lo publica el usuario HanzoHuang como artefacto derivado de los builds del Rockchip Model Zoo, no como un modelo entrenado desde cero: el valor anadido esta en la conversion y empaquetado para la NPU de Rockchip.

El repositorio organiza los artefactos por version de toolkit (`v2.5.0` con RKNN Toolkit2 2.5.0 y `v2.3.2` probada en placa), tarea, variante, chip y precision. Cada build incluye un "conversion receipt" que identifica el grafo ONNX de origen y el compilador empleado, lo que facilita la trazabilidad.

Es relevante para quienes despliegan deteccion de objetos en dispositivos de borde con aceleracion NPU Rockchip, ya que evita tener que reproducir el pipeline de conversion. No es un modelo de lenguaje: no tiene parametros, contexto ni capacidades generativas, y la informacion disponible sobre rendimiento y entrenamiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-YOLOE (detector de objetos, familia YOLO de PaddleDetection), convertido a RKNN |
| Parametros totales | no disponible (depende de la variante PP-YOLOE incluida) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible en detalle; los artefactos se organizan por "precision" (carpeta `<precision>`) |
| Idiomas soportados | no disponible |
| Licencia | other, con terminos upstream por artefacto (`upstream-terms-by-artifact`); ver `LICENSES.md` |
| Formato de pesos | RKNN (modelos compilados para NPU Rockchip) |

## Arquitectura y entrenamiento

PP-YOLOE es un detector de objetos de la familia YOLO desarrollado en el ecosistema PaddleDetection, con backbone CSPRepResNet y cabecera de deteccion anclada. Este repositorio no entrena el modelo: parte de los builds del Rockchip Model Zoo y los convierte a RKNN para las NPU de RK3576 y RK3588 mediante RKNN Toolkit2, en versiones 2.5.0 y 2.3.2.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de imagenes, el regimen de aumento de datos ni el proceso de optimizacion, mas alla de lo que pueda figurar en la documentacion upstream de PP-YOLOE y del Rockchip Model Zoo. Tampoco se detalla la tecnica de cuantizacion aplicada en cada carpeta de precision.

## Capacidades

- Deteccion de objetos en imagenes, en el dominio para el que fue entrenado PP-YOLOE.
- Inferencia acelerada en NPU Rockchip RK3576 y RK3588 mediante el runtime RKNN.
- Distribucion en variantes por chip y por nivel de precision, para ajustar velocidad y exactitud.
- Trazabilidad de cada build mediante conversion receipts que identifican el ONNX de origen y el compilador.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision-lenguaje.

## Casos de uso

- Vigilancia con camaras IP en dispositivos RK3588: el modelo corre en la NPU del SoC y permite deteccion en tiempo real sin enviar video a la nube.
- Control de aforo y conteo de personas en comercios: se integra en un gateway de borde basado en RK3576 que procesa el flujo de la camara localmente.
- Inspeccion visual industrial: deteccion de defectos o piezas en cadenas de produccion con una placa RK3588 embebida en la linea.
- Robotica movil y drones: deteccion de obstaculos o marcadores a bordo, aprovechando el bajo consumo de la NPU Rockchip.
- Analitica de trafico: deteccion de vehiculos y peatones en farolas o armarios de comunicaciones con RK3576 para computo de ocupacion viaria.
- Prototipado rapido de producto: al estar ya convertido a RKNN, se puede validar el pipeline de deteccion en placa sin reproducir la conversion desde ONNX.
- Sistemas de seguridad perimetral: deteccion de intrusiones en grabadores NVR con SoC Rockchip, con inferencia local y sin dependencia de conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU integrada en los SoC Rockchip RK3576 y RK3588; no esta pensado para GPU de escritorio.
- VRAM: no aplica; el modelo consume memoria compartida del SoC y se ejecuta en la NPU.
- GPU recomendadas: no aplica (no es un modelo para A100, H100 ni RTX 4090).
- Compatibilidad con GPU de consumo: no, el formato RKNN es especifico de Rockchip.
- Despliegue: runtime RKNN en la placa objetivo (RKNN Toolkit2 / librerias RKNN Runtime); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Formato | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-YOLOE-RKNN2 | Deteccion de objetos | RKNN | NPU RK3576 / RK3588 | other (terminos upstream) | Hugging Face |
| PP-YOLOE (PaddleDetection) | Deteccion de objetos | Paddle / ONNX | GPU / CPU | Apache 2.0 (upstream, a verificar) | PaddleDetection |
| YOLOv8 / YOLO11 (Ultralytics) | Deteccion de objetos | PyTorch / ONNX / RKNN | GPU / CPU / NPU | AGPL-3.0 o licencia comercial | Ultralytics y coleccion de exports RKNN del mismo autor |
| YOLOX | Deteccion de objetos | PyTorch / ONNX | GPU / CPU | Apache 2.0 | Megvii |

## Limitaciones y advertencias

- La licencia es "other" con terminos upstream por artefacto; es imprescindible revisar `LICENSES.md` antes de cualquier uso comercial, ya que puede heredar condiciones de PP-YOLOE, del Rockchip Model Zoo o de ambas.
- El modelo solo funciona en NPU Rockchip RK3576 y RK3588; no es portable a otras plataformas sin reconversion.
- No hay informacion publicada sobre precision, mAP ni latencia de estos builds concretos.
- Al ser una conversion de terceros, la calidad depende del ONNX de origen y del compilador empleado; conviene validar en la placa objetivo.
- Riesgo de sesgos y de falsos positivos o negativos heredado del entrenamiento original de PP-YOLOE, sobre el que no se aporta detalle.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria documentada.
- No dispone de capacidades de lenguaje, razonamiento ni tool calling; no debe confundirse con un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/HanzoHuang/PP-YOLOE-RKNN2
- Avisos de licencia: https://huggingface.co/HanzoHuang/PP-YOLOE-RKNN2/blob/main/LICENSES.md
- Builds toolkit 2.5.0: https://huggingface.co/HanzoHuang/PP-YOLOE-RKNN2/tree/main/models/v2.5.0
- Builds toolkit 2.3.2: https://huggingface.co/HanzoHuang/PP-YOLOE-RKNN2/tree/main/models/v2.3.2
- Coleccion de exports RKNN de Ultralytics del mismo autor: https://huggingface.co/collections/HanzoHuang/ultralytics-rknn-exports-6af1d088ba04ccf2dcbf81c2
- Rockchip Model Zoo: no disponible en la informacion proporcionada
- PP-YOLOE (PaddleDetection): no disponible en la informacion proporcionada
