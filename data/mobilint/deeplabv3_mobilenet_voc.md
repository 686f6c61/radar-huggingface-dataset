# mobilint/deeplabv3_mobilenet_voc

## Resumen

`mobilint/deeplabv3_mobilenet_voc` es un paquete de despliegue para segmentación semántica de imágenes basado en la arquitectura DeepLabV3 con backbone MobileNetV3, adaptado por Mobilint para su plataforma de aceleración Aries-RB. No se publica como un modelo de pesos estándar en safetensors o PyTorch, sino como un artefacto compilado en formato propietario MXQv7 (34.492.463 bytes) acompañado de un ONNX de referencia, orientado a la inferencia en hardware de Mobilint.

El modelo resuelve la tarea de segmentación semántica sobre el conjunto PASCAL VOC 2012 (21 clases, incluyendo fondo). Según la model card, en la release check 1.5.1 (run `20261205T101837Z-4e97f65e`, toolchain `2ce0bc8a4676`) obtiene un mIoU de 0,70084 sobre 1449 muestras del split de validación, con una retención del 100,018 % respecto al modelo de referencia. Soporta los modos de ejecución `single`, `multi`, `global4` y `global8` del compilador de Mobilint.

Su relevancia es acotada: se trata de un artefacto de despliegue específico para el NPU Aries-RB de Mobilint, con licencia MIT, y no de un modelo de propósito general. Resulta útil para desarrolladores que integren segmentación semántica ligera en dicho hardware o que necesiten una referencia de rendimiento del toolchain de Mobilint sobre un backbone MobileNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3 con backbone MobileNet (variante VOC, 21 clases) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; no se detallan esquemas de cuantización) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB) y ONNX |
| Tamano del artefacto | 34.492.463 bytes (SHA-256 `f9004d749bc8793e7b900a08f0b4815540cecd9c18cf2d4af72d3b84123b2375`) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Esquema de inferencia | `all` |
| Dataset de evaluacion | PASCAL VOC 2012, split val, 1449 muestras |
| Protocolo de evaluacion | `pascal-voc2012/voc2012-crop513-miou@1` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DeepLabV3, un encoder-decoder para segmentación semántica que emplea convoluciones dilatadas (atrous) y un módulo ASPP (Atrous Spatial Pyramid Pooling) para capturar contexto multi-escala. El backbone es MobileNet, según indica el nombre del repositorio y la referencia al proyecto `VainF/DeepLabV3Plus-Pytorch`. La model card no detalla la versión exacta de MobileNet (v2 o v3), ni el número de capas, ni el esquema de entrenamiento original.

No se proporciona información sobre el dataset de entrenamiento, el número de épocas, la función de pérdida, ni si hubo aumentos de datos o ajuste fino. El único dato de entrenamiento o evaluación disponible es el resultado de la release check de Mobilint: mIoU de 0,70084 sobre PASCAL VOC 2012 val con 1449 muestras, medido con el protocolo `voc2012-crop513-miou@1` y una retención del 100,018 % respecto al modelo de referencia. El artefacto se compila con el toolchain de Mobilint (hash `2ce0bc8a4676`) y se almacena en formato MXQv7.

## Capacidades

- Segmentación semántica de imágenes con 21 clases (fondo más 20 clases de PASCAL VOC: aeroplano, bicicleta, ave, barco, botella, autobús, coche, gato, silla, vaca, mesa, perro, caballo, motocicleta, persona, planta en maceta, oveja, sofá, tren y televisor).
- Inferencia optimizada para el NPU Aries-RB de Mobilint en cuatro modos: `single`, `multi`, `global4` y `global8`.
- Exportación a ONNX para integración en pipelines de inferencia estándar.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni multilingüismo, al ser un modelo puramente discriminativo de visión.

## Casos de uso

- Segmentación de escenas en sistemas de visión embebida: el modelo clasifica cada píxel en una de las 21 clases de VOC, lo que permite separar personas, vehículos y objetos en imágenes de cámara en dispositivos con NPU Aries-RB.
- Preprocesado para pipelines de detección y seguimiento: la máscara semántica generada puede alimentar etapas posteriores de detección de objetos o seguimiento multi-objeto, reduciendo el ruido de fondo en aplicaciones de videovigilancia.
- Análisis de imágenes en robótica móvil: con un backbone MobileNet ligero y un artefacto de 34 MB, es adecuado para robots con recursos computacionales limitados que necesiten identificar superficies transitables, obstáculos o personas.
- Automatización de inspección visual en industria: la segmentación por clases permite delimitar regiones de interés en imágenes de línea de producción, por ejemplo para separar piezas, operarios y fondo antes de aplicar reglas de calidad.
- Evaluación y benchmarking del toolchain de Mobilint: el repositorio incluye el JSON de release check con mIoU, retención y hashes, lo que lo convierte en una referencia reproducible para validar compiladores y versiones del SDK de Aries-RB.
- Prototipado de aplicaciones de realidad aumentada o edición de imágenes: la máscara semántica permite sustituir fondos o resaltar categorías concretas (personas, vehículos) en aplicaciones de escritorio o móvil con inferencia ONNX.
- Investigación en segmentación semántica ligera: sirve como baseline reproducible sobre PASCAL VOC 2012 val (mIoU 0,70084) para comparar variantes de backbone o esquemas de cuantización en hardware de Mobilint.

## Benchmarks y rendimiento

| Metrica | Valor | Dataset | Muestras | Protocolo |
|---|---|---|---|---|
| mIoU | 0,70084 | PASCAL VOC 2012 (val) | 1449 | `pascal-voc2012/voc2012-crop513-miou@1` |
| Retencion mIoU | 100,01855261092321 % | PASCAL VOC 2012 (val) | 1449 | respecto al modelo de referencia |
| Release check | 1.5.1 | — | — | run `20261205T101837Z-4e97f65e`, toolchain `2ce0bc8a4676` |

No se han publicado resultados de benchmarks adicionales (latencia, throughput, consumo energético) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 34,49 MB en disco; el consumo en memoria del NPU Aries-RB no se detalla.
- GPU recomendadas: no aplica para el modo MXQv7, que requiere hardware Aries-RB de Mobilint. Para la variante ONNX se puede ejecutar en GPU convencional, pero no se especifican requisitos mínimos.
- Cabe en GPU consumer: no disponible para el artefacto MXQv7; para ONNX, un backbone MobileNet de segmentación semántica suele caber en GPUs consumer, pero no hay datos confirmados en la documentación.
- Opciones de despliegue: runtime de Mobilint para Aries-RB (modos `single`, `multi`, `global4`, `global8`) y ONNX Runtime para la variante exportada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | mIoU VOC 2012 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/deeplabv3_mobilenet_voc | DeepLabV3 + MobileNet | no disponible | no disponible (crop 513 en evaluacion) | 0,70084 | MIT | Hugging Face + GitHub Mobilint |
| VainF/DeepLabV3Plus-Pytorch (referencia) | DeepLabV3+ con backbone seleccionable | no disponible | no disponible | no disponible en esta ficha | MIT (segun repo de origen) | GitHub |
| DeepLabV3 con ResNet-101 (referencia clasica) | DeepLabV3 + ResNet-101 | no disponible | no disponible | no disponible en esta ficha | no disponible | Implementaciones publicas |

La comparativa se limita a señalar la procedencia (el proyecto `VainF/DeepLabV3Plus-Pytorch`) y el backbone MobileNet. No se dispone de cifras de los modelos alternativos en la información proporcionada, por lo que no se incluyen valores concretos.

## Limitaciones y advertencias

- El artefacto principal está en formato MXQv7, propietario de Mobilint, y solo es ejecutable en hardware Aries-RB; no es un checkpoint estándar de PyTorch ni safetensors.
- El modelo está entrenado y evaluado sobre PASCAL VOC 2012 (21 clases); no cubre categorías fuera de ese conjunto y su rendimiento fuera de dominio no está documentado.
- No se detalla el esquema de cuantización ni la precisión numérica del artefacto MXQv7, lo que dificulta prever la degradación en dominios distintos al de evaluación.
- No se publican datos de sesgo, robustez ante condiciones de iluminación adversas, oclusión o imágenes de baja resolución.
- La licencia MIT permite uso comercial, pero el uso del formato MXQv7 puede estar sujeto a los términos del SDK de Mobilint, que no se detallan en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los pesos pueden no estar subidos directamente a Hugging Face y residir en el repositorio de GitHub de Mobilint.
- No se proporcionan métricas de latencia, throughput ni consumo energético, imprescindibles para dimensionar despliegues en producción.
- La fecha de creación del repositorio (2026-12-16) y los identificadores de release check son posteriores a la fecha habitual de consulta; conviene verificar la vigencia de los artefactos antes de integrarlos.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/deeplabv3_mobilenet_voc
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/semantic_segmentation/deeplabv3_mobilenet_voc
- Proyecto de origen (DeepLabV3+ PyTorch): https://github.com/VainF/DeepLabV3Plus-Pytorch
