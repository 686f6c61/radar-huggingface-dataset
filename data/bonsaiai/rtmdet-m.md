# bonsaiai/RTMDet-m

## Resumen

RTMDet-m es un detector de objetos de una etapa basado en la arquitectura RTMDet, desarrollado originalmente por OpenMMLab y empaquetado aquí por bonsaiai para su ejecución sobre unidades de procesamiento neuronal (NPU) de AMD y Apple. El modelo detecta objetos en imágenes, devolviendo cajas delimitadoras y etiquetas de las 80 clases del dataset COCO, con un rendimiento declarado de 49,1 AP de caja. Cuenta con 24,7 millones de parámetros y procesa imágenes de 640x640 píxeles.

Este repositorio no contiene un modelo en formato transformers, llama.cpp u ONNX, sino un conjunto de artefactos compilados y cuantizados que solo funcionan con la herramienta bonsaiai. Se deriva del modelo bukuroo/RTMDet-ONNX (a su vez una conversión del RTMDet-m original de MMDetection) mediante cuantización, y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que permite ejecutar un detector de objetos consolidado directamente sobre aceleradores NPU integrados (AMD XDNA2 en Ryzen AI Strix Point y posteriores, Apple Neural Engine en Macs con Core AI), sin necesidad de convertir el modelo previamente. El paquete ocupa 0,3 GB en total y las descargas por máquina oscilan entre 0,05 GB y 0,19 GB según el acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMDet (detector de objetos de una etapa, CNN) |
| Parametros totales | 24,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 640x640) |
| Tipos de cuantizacion | cuantizacion para NPU (export IRON para AMD XDNA2, Core AI fp16 para Apple, Core ML para CPU); no se detallan esquemas numericos adicionales |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | exportaciones propietarias de bonsaiai: `amd-xdna2` (IRON), `coreai` / `coreai-<chip>` (Core AI), `coreml` (.mlpackage) con ficheros `.onnxpart` |

## Arquitectura y entrenamiento

RTMDet es un detector de objetos de una etapa que combina un backbone convolucional con un cuello de agregación de características y una cabeza de detección, siguiendo el diseño publicado por OpenMMLab en MMDetection. El modelo original se entrena sobre el dataset COCO, que contiene 80 clases de objetos, y alcanza 49,1 AP de caja según la model card. No se proporcionan en la información disponible detalles sobre el número de tokens, composición exacta del dataset de entrenamiento ni sobre técnicas de ajuste fino como RLHF o DPO, dado que no es un modelo generativo de lenguaje.

La innovación de este repositorio no reside en la arquitectura del modelo, sino en el proceso de empaquetado: bonsaiai exporta los pesos cuantizados a formatos específicos de cada acelerador (IRON para AMD XDNA2, Core AI para Apple Neural Engine y Core ML para CPU) y organiza los artefactos por carpeta según el hardware destino. La herramienta selecciona automáticamente la carpeta adecuada y descarga solo lo que la NPU de la máquina puede ejecutar. Para Apple, se ofrecen exportaciones precompiladas por chip (`coreai-h13g` para M1, `h14g` para M2, `h15g` para M3, `h16g` para M4, `h17g` para M5 y sus variantes c/s/d); si no existe carpeta para el chip, se compila `coreai` en el primer arranque.

## Capacidades

- Detección de objetos en imágenes con cajas delimitadoras y etiquetas de las 80 clases de COCO.
- Procesamiento de imágenes de entrada de 640x640 píxeles.
- Ejecución acelerada sobre NPU AMD Ryzen AI (XDNA2, Strix Point y posteriores) mediante exportación IRON.
- Ejecución sobre Apple Neural Engine en macOS 27 y posteriores mediante Core AI.
- Ejecución sobre CPU mediante paquetes Core ML en cualquier sistema operativo compatible con bonsaiai.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües ni de generación de texto.
- No incluye modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la detección visual.

## Casos de uso

- Videovigilancia en el borde: el modelo puede ejecutarse sobre la NPU de un mini-PC con Ryzen AI o un Mac para detectar personas, vehículos y objetos en flujos de cámara en tiempo real, aprovechando la aceleración por hardware y el bajo consumo de la NPU.
- Análisis de imágenes en aplicaciones de escritorio: integrado mediante bonsaiai, permite añadir detección de objetos a herramientas locales en macOS o Linux sin depender de servicios en la nube, con una descarga de entre 0,05 y 0,19 GB.
- Automatización de inventario y logística: detección de productos o cajas en imágenes capturadas en almacenes, ejecutándose en CPU o NPU según el hardware disponible en el dispositivo de captura.
- Procesamiento de imágenes médicas o industriales asistido: como paso de preprocesado para localizar regiones de interés (instrumentos, piezas, defectos visibles) antes de un análisis más detallado.
- Moderación de contenido visual: filtrado de imágenes en pipelines locales para identificar objetos o escenas no permitidas antes de su publicación.
- Robótica y sistemas embebidos: percepción visual básica en robots o drones equipados con Apple Silicon o plataformas AMD Ryzen AI, donde la inferencia debe ocurrir en el dispositivo con latencia baja y sin conexión.
- Prototipado rápido de visión artificial: desarrolladores que quieran validar un detector COCO sobre NPU sin gestionar conversiones de modelo, usando el comando `bonsaiai-image detect -m RTMDet-m`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Box AP (COCO) | 49,1 |
| Parametros | 24,7 M |
| Resolucion de entrada | 640x640 |

No se han publicado en la información disponible resultados desglosados por categoría, latencia ni throughput sobre los distintos aceleradores.

## Requisitos de hardware

- VRAM/RAM estimada en ejecución: 0,7 GB en AMD XDNA2; 0,25 GB en Apple Neural Engine; sin dato para CPU.
- Memoria mínima de máquina recomendada por bonsaiai: 16 GB.
- GPU/NPU recomendadas: AMD Ryzen AI con XDNA2 (Strix Point y posteriores) en Linux (Windows mediante XRT, no verificado); Apple Neural Engine en macOS 27 o posterior; CPU como alternativa universal.
- Cabe en hardware de consumo: sí, en equipos con Ryzen AI o Apple Silicon; también en CPU sin NPU.
- Tamaño de descarga por máquina: 0,19 GB (AMD XDNA2), 0,05 GB (Apple), sin dato explícito para CPU.
- Opciones de despliegue: exclusivamente la herramienta bonsaiai (`bonsaiai-image detect -m RTMDet-m`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Box AP (COCO) | Licencia | Despliegue |
|---|---|---|---|---|---|
| RTMDet-m (este) | 24,7 M | 640x640 | 49,1 | Apache 2.0 | NPU AMD/Apple y CPU vía bonsaiai |
| RTMDet-s | no disponible en la información | no disponible | no disponible | Apache 2.0 | MMDetection / ONNX |
| YOLOv8-m | no disponible en la información | no disponible | no disponible | AGPL-3.0 (Ultralytics) | ONNX, TensorRT, CoreML |
| Faster R-CNN | no disponible en la información | no disponible | no disponible | Apache 2.0 (MMDetection) | MMDetection |

No se dispone en la información proporcionada de datos comparativos verificados de rendimiento, parámetros o contexto para los modelos alternativos; las celdas marcadas como no disponibles reflejan esa ausencia.

## Limitaciones y advertencias

- El repositorio solo funciona con la herramienta bonsaiai; no es un modelo transformers, llama.cpp ni ONNX estándar, y su `config.json` no es una configuración de transformers.
- Modelo de visión sin capacidades de lenguaje: no genera texto, no razona y no soporta tool calling.
- Limitado a las 80 clases de COCO; no detecta categorías fuera de ese conjunto sin reentrenamiento.
- Resolución de entrada fija de 640x640, lo que puede penalizar objetos muy pequeños o imágenes de alta resolución sin preprocesado.
- Riesgo de falsos positivos y negativos inherente a los detectores de una etapa, especialmente en escenas con oclusiones o clases poco representadas.
- La ejecución en Windows sobre AMD XDNA2 mediante XRT no ha sido verificada según la model card.
- La compilación en Apple para chips sin carpeta `coreai-<chip>` específica ocurre en el primer arranque, lo que puede añadir latencia inicial.
- Licencia Apache 2.0 permite uso comercial, pero los artefactos derivados de los pesos cuantizados quedan sujetos a la misma licencia del modelo original.
- No se documentan sesgos específicos del dataset COCO más allá de los conocidos del propio benchmark (desequilibrio de clases, sesgos geográficos y culturales en las imágenes).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/RTMDet-m
- Modelo base en ONNX: https://huggingface.co/bukuroo/RTMDet-ONNX
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia de MMDetection: https://github.com/open-mmlab/mmdetection/blob/main/LICENSE
