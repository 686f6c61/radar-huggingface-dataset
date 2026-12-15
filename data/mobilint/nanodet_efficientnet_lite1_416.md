# mobilint/NanoDet_EfficientNet_Lite1_416

## Resumen

NanoDet_EfficientNet_Lite1_416 es un modelo de deteccion de objetos en una sola etapa (one-stage, anchor-free) que combina la arquitectura NanoDet con un backbone EfficientNet-Lite1 a una resolucion de entrada de 416x416. Lo publica la organizacion mobilint en Hugging Face, pero el modelo original proviene del proyecto NanoDet de RangiLyu (https://github.com/RangiLyu/nanodet), con licencia declarada Apache-2.0.

El modelo esta pensado para inferencia en dispositivos con recursos limitados. La publicacion de mobilint no distribuye pesos genericos en safetensors ni GGUF, sino un binario compilado en formato MXQv7 para su runtime propietario (core modes `single`, `multi`, `global4` y `global8`), acompanado de metadatos de evaluacion y hashes SHA-256. El paquete ocupa 6.533.057 bytes (unos 6,2 MiB).

Su relevancia es practica: es una referencia reproducible de deteccion de objetos con un resultado medido de mAP50-95 de 0,28944 sobre las 5000 imagenes de COCO val2017, con una retencion del 99,01 % respecto al modelo de referencia tras la compilacion. Es un modelo pequeno, no un LLM, y su interes esta en el despliegue embebido, no en capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector one-stage anchor-free NanoDet con backbone EfficientNet-Lite1, entrada 416x416 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es un binario MXQv7 precompilado |
| Idiomas soportados | no aplica (deteccion de objetos sobre imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (runtime mobilint); el proyecto upstream usa ONNX/PyTorch |

## Arquitectura y entrenamiento

NanoDet es un detector de objetos de una sola etapa y sin anchors (anchor-free), disenado para minimizar el coste computacional en el borde. El backbone es EfficientNet-Lite1, una variante ligera de EfficientNet pensada para movil, y la cabeza de deteccion sigue el esquema de NanoDet con predicciones de centro y regresion de caja. La resolucion de entrada es 416x416, un compromiso habitual entre precision y coste.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni el uso de tecnicas como RLHF o DPO, ya que no es un modelo de lenguaje. La model card de mobilint describe el proceso de compilacion y validacion (release check 1.5.1, run `20261205T091500Z-61ff0108`, toolchain `2ce0bc8a4676`) y los modos de nucleo soportados por el runtime (`single`, `multi`, `global4`, `global8`). La innovacion destacable es la propia cadena de compilacion a MXQv7 con verificacion de retencion de precision.

## Capacidades

- Deteccion de objetos en imagenes (bounding boxes) en una sola pasada.
- Inferencia sobre COCO (80 clases) segun el protocolo de evaluacion declarado `coco/coco-bbox-map@1`.
- Ejecucion en modos de nucleo `single`, `multi`, `global4` y `global8` del runtime mobilint.
- No es un modelo de lenguaje: no genera texto, no razona, no hace tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de vision generativa (no describe imagenes, solo localiza objetos).
- No dispone de modo thinking, audio ni otras modalidades.

## Casos de uso

- Deteccion de objetos en dispositivos embebidos: el modelo, de unos 6,2 MiB, cabe en memoria de microcontroladores o SoCs con NPU, lo que permite ejecutar deteccion local sin nube.
- Control de calidad en linea de produccion: con una entrada fija de 416x416 y un unico pase, se puede integrar en camaras industriales para detectar piezas defectuosas o faltantes a baja latencia.
- Vigilancia y analitica de video en el borde: al ser un detector ligero, se puede desplegar en camaras IP o gateways para contar personas o vehiculos sin enviar video a un servidor.
- Robotica movil y drones: la combinacion de bajo coste computacional y deteccion anchor-free encaja en plataformas con presupuesto de energia reducido para evitar obstaculos o localizar objetivos.
- Automatizacion de inventario en retail: deteccion de productos en estanterias a partir de imagenes fijas, con el modelo ejecutandose en el propio terminal de tienda.
- Prototipado y validacion de pipelines de vision: el paquete incluye metadatos de evaluacion reproducibles (hashes de anotaciones y de lista de muestras), lo que facilita comparar resultados frente a otras variantes de NanoDet.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| mAP50-95 | 0,28944 | COCO val2017 | 5000 |
| Retencion de mAP50-95 tras compilacion | 99,01 % | COCO val2017 | 5000 |

Protocolo declarado: `coco/coco-bbox-map@1`, conjunto `coco/val2017/all`. No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo, latencia o throughput) ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el binario MXQv7 ocupa 6.533.057 bytes (unos 6,2 MiB), por lo que el consumo de memoria es muy bajo.
- GPU recomendadas: no disponible; el modelo esta compilado para el runtime mobilint (core modes `single`, `multi`, `global4`, `global8`), orientado a aceleradores de borde y NPUs, no a GPUs de datacenter.
- Cabe en GPU consumer: si, en principio cualquier GPU consumer puede alojar un modelo de este tamano, aunque el formato MXQv7 requiere el runtime de mobilint y no es directamente ejecutable en PyTorch/CUDA sin reconversion.
- Opciones de despliegue: runtime mobilint con el binario MXQv7; para el modelo upstream (NanoDet original) se puede usar ONNX Runtime, OpenVINO o TensorRT tras exportar desde el repositorio de RangiLyu.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP50-95 COCO | Licencia | Formato |
|---|---|---|---|---|---|
| NanoDet_EfficientNet_Lite1_416 (mobilint) | no disponible | 416x416 | 0,28944 | Apache-2.0 | MXQv7 |
| NanoDet original (RangiLyu) | no disponible | configurable | no disponible | Apache-2.0 | PyTorch/ONNX |
| Otras variantes NanoDet (p. ej. con ShuffleNetV2) | no disponible | configurable | no disponible | Apache-2.0 | PyTorch/ONNX |

No se dispone de datos numericos de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y origen.

## Limitaciones y advertencias

- El artefacto publicado es un binario MXQv7 para el runtime de mobilint; no es un checkpoint generico y no se puede cargar directamente en PyTorch, ONNX Runtime o llama.cpp.
- La licencia Apache-2.0 permite uso comercial, pero el runtime de ejecucion (mobilint) puede tener sus propias condiciones que deben revisarse por separado.
- El modelo esta entrenado y evaluado sobre COCO (80 clases); el rendimiento fuera de ese dominio no esta documentado.
- mAP50-95 de 0,28944 es un valor moderado: es adecuado para escenarios de bajo coste, no para aplicaciones que exijan alta precision.
- No se dispone de informacion sobre sesgos, robustez ante condiciones adversas (oclusion, baja luz) ni comportamiento con clases no vistas.
- No hay datos de latencia, throughput ni consumo energetico en la informacion proporcionada.
- El repositorio de Hugging Face muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/NanoDet_EfficientNet_Lite1_416
- Repositorio upstream NanoDet: https://github.com/RangiLyu/nanodet
- Carpeta de archivo del modelo en mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/NanoDet_EfficientNet_Lite1_416
