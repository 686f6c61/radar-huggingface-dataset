# mobilint/tf_efficientdet_lite0

## Resumen

`tf_efficientdet_lite0` es un modelo de deteccion de objetos en imagenes publicado por Mobilint, derivado de la implementacion de EfficientDet-Lite0 de Ross Wightman (repositorio `efficientdet-pytorch`). Se distribuye como un paquete MXQv7 compilado para el acelerador Aries-RB de Mobilint, con soporte para los modos de ejecucion `single`, `multi`, `global4` y `global8`. El modelo esta orientado a inferencia de deteccion de objetos sobre el conjunto COCO y se publica bajo licencia Apache 2.0.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje ni de un modelo generativo, sino de un artefacto de despliegue especifico para hardware de Mobilint. Su interes practico esta en la evaluacion reproducible que acompania al paquete (release check 1.5.1, run `20261205T101823Z-cc23005d`), que reporta un mAP@[0.5:0.95] de 0,26793 sobre 5000 muestras de COCO val2017 y una retencion del 99,01 % respecto al modelo de referencia.

El repositorio de Hugging Face ocupa 0,0 GB y el artefacto MXQ ocupa 5.904.187 bytes (aproximadamente 5,9 MB), lo que confirma que se trata de un detector ligero pensado para dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet-Lite0 (familia EfficientDet, backbone EfficientNet-Lite) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 precompilado) |
| Idiomas soportados | no disponible (modelo de deteccion de objetos, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (paquete compilado para Aries-RB); el modelo base se distribuye en ONNX segun las etiquetas del repositorio |
| Tarea (pipeline) | object-detection |
| Tamano del artefacto | 5.904.187 bytes (SHA-256 `1aacaf0a27fc19ad827597e748de691c3d57c583208fc01469cdaa7bed4f59fa`) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Libreria | mobilint |
| Variante | fixed-inputs-baseline |

## Arquitectura y entrenamiento

El modelo base es EfficientDet-Lite0, un detector de objetos de una etapa de la familia EfficientDet, que combina un backbone EfficientNet-Lite con un modulo de fusion bidireccional de caracteristicas (BiFPN) y cabezas de prediccion de clase y caja. La variante "Lite" reduce el coste computacional mediante convoluciones separables en profundidad y funciones de activacion ReLU6, lo que la hace adecuada para inferencia en dispositivos con recursos limitados. El origen del codigo es el repositorio `efficientdet-pytorch` de Ross Wightman.

No se dispone de informacion sobre el numero de parametros, el numero de tokens o imagenes de entrenamiento, la composicion del dataset de entrenamiento ni sobre si se aplicaron tecnicas de ajuste fino o destilacion. El paquete publicado por Mobilint es un artefacto compilado (MXQv7) para el acelerador Aries-RB, con entradas fijas ("fixed-inputs-baseline") y esquema de inferencia `all`. La evaluacion se realizo con la herramienta de release check 1.5.1 (toolchain `2ce0bc8a4676`) sobre COCO val2017 completo (5000 muestras, protocolo `coco/coco-bbox-map@1`).

## Capacidades

- Deteccion de objetos en imagenes con cajas delimitadoras (bounding boxes) sobre las clases de COCO.
- Inferencia compilada para el acelerador Aries-RB de Mobilint en cuatro modos de ejecucion: `single`, `multi`, `global4` y `global8`.
- Entradas fijas ("fixed-inputs-baseline"), lo que implica que el tamano de entrada debe respetar la configuracion compilada.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, soporte de agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio.

## Casos de uso

- Deteccion de objetos en dispositivos de borde con acelerador Aries-RB: el modelo se despliega como paquete MXQv7 y ejecuta inferencia de deteccion sobre imagenes con entradas fijas, aprovechando los modos `single`, `multi`, `global4` y `global8` segun el paralelismo disponible en el hardware.
- Vision por computador en camaras de vigilancia o domotica: al ser un EfficientDet-Lite0 de aproximadamente 5,9 MB, cabe en memoria de dispositivos empotrados y permite detectar personas, vehiculos y objetos cotidianos en flujo continuo.
- Automatizacion de inventario o conteo de objetos: la salida de cajas delimitadoras sobre clases COCO permite contar y localizar productos o elementos en imagenes capturadas por camaras fijas.
- Preprocesado para pipelines de analitica de video: el detector actua como primera etapa que filtra fotogramas con presencia de objetos de interes antes de enviarlos a etapas mas costosas.
- Verificacion de calidad en linea de produccion: deteccion de piezas o defectos visibles en imagenes de inspeccion, siempre que las clases de interes esten cubiertas por el conjunto COCO o se acepte la limitacion de clases.
- Evaluacion comparativa de hardware: el paquete incluye una evaluacion reproducible (mAP@[0.5:0.95] de 0,26793 sobre COCO val2017) que permite medir la retencion de precision (99,01 %) al ejecutar en Aries-RB frente al modelo de referencia.
- Prototipado de sistemas de deteccion en entornos Movidius/Mobilint: sirve como referencia de integracion de la libreria `mobilint` y del formato MXQv7 para otros modelos de la misma familia.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras | Protocolo |
|---|---|---|---|---|
| mAP@[0.5:0.95] | 0,26793 | COCO val2017 | 5000 | `coco/coco-bbox-map@1` |
| Retencion de mAP@[0.5:0.95] | 99,0059862537876 % | COCO val2017 | 5000 | respecto al modelo de referencia |

Datos de la ejecucion: release check 1.5.1, run `20261205T101823Z-cc23005d`, toolchain `2ce0bc8a4676`. No se han publicado otros resultados de benchmarks (mAP@0.5, latencia, throughput) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 5.904.187 bytes (aproximadamente 5,9 MB), por lo que el requisito de memoria del modelo es muy reducido, pero no se especifica el consumo de memoria del runtime.
- GPU recomendadas: no disponible. El modelo esta compilado para el acelerador Aries-RB de Mobilint, no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible. Al ser un paquete MXQv7 especifico de Aries-RB, no se garantiza su ejecucion en RTX 4090, RTX 3090 u otras GPU consumer.
- Opciones de despliegue: runtime de la libreria `mobilint` sobre hardware Aries-RB. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje y no aplican a este detector).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tf_efficientdet_lite0 (Mobilint, MXQv7) | no disponible | no aplica (vision) | mAP@[0.5:0.95] 0,26793 en COCO val2017 | Apache 2.0 | Hugging Face (`mobilint/tf_efficientdet_lite0`) |
| EfficientDet-Lite0 (referencia, efficientdet-pytorch) | no disponible | no aplica (vision) | no disponible en la informacion proporcionada | Apache 2.0 (segun el repositorio de origen) | GitHub `rwightman/efficientdet-pytorch` |
| Otros detectores ligeros de la familia EfficientDet-Lite | no disponible | no aplica (vision) | no disponible en la informacion proporcionada | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la unica cifra publicada es el mAP@[0.5:0.95] de 0,26793 sobre COCO val2017 para este artefacto.

## Limitaciones y advertencias

- El modelo esta compilado en formato MXQv7 para el acelerador Aries-RB de Mobilint; no es un checkpoint generico y su uso en otro hardware no esta garantizado.
- Las entradas son fijas ("fixed-inputs-baseline"), por lo que no admite resoluciones de entrada arbitrarias sin recompilacion.
- Solo detecta las clases del conjunto COCO; no cubre clases personalizadas ni dominios especializados.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni procedencia del dataset, mas alla de la evaluacion sobre COCO val2017.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de falsos positivos y falsos negativos propios de un detector con mAP@[0.5:0.95] de 0,26793, relativamente bajo.
- La licencia Apache 2.0 permite uso comercial con atribucion y sin garantia; conviene revisar las condiciones del hardware y del runtime de Mobilint, que no se detallan en la model card.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.
- No hay informacion sobre latencia, throughput ni consumo energetico, datos criticos para planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientdet_lite0
- Repositorio de origen (efficientdet-pytorch): https://github.com/rwightman/efficientdet-pytorch.git
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/tf_efficientdet_lite0
- Repositorio mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv
