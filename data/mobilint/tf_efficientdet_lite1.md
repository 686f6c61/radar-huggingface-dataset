# mobilint/tf_efficientdet_lite1

## Resumen

`mobilint/tf_efficientdet_lite1` es un modelo de deteccion de objetos en imagenes publicado por Mobilint en Hugging Face, derivado de la implementacion de EfficientDet disponible en `rwightman/efficientdet-pytorch` (variante lite1, familia EfficientDet-Lite de Google). El repositorio no contiene pesos en formato estandar de PyTorch o safetensors, sino un artefacto compilado en formato propietario MXQv7 destinado al acelerador de inferencia ARIES-RB de Mobilint, empaquetado bajo la libreria `mobilint`.

El modelo resuelve la tarea de deteccion de objetos con bounding boxes sobre imagenes, con una evaluacion publicada sobre COCO val2017 (5000 muestras) que reporta un mAP50-95 de 0,32114 y una retencion del 99,74 % respecto al modelo de referencia. Su relevancia practica es limitada fuera del ecosistema de hardware de Mobilint: al tratarse de un artefacto compilado para un acelerador concreto, no es directamente ejecutable en GPU generica ni en frameworks de inferencia habituales como ONNX Runtime, TensorRT o llama.cpp.

La ficha se basa exclusivamente en la informacion disponible en el repositorio de Hugging Face y en la model card; muchos datos habituales (parametros, contexto, idiomas, cuantizacion) no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet-Lite (variante lite1), red de deteccion de objetos tipo anchor-based con backbone EfficientNet-Lite y feature pyramid |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto compilado MXQv7; modos de ejecucion `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (no aplica a un detector de objetos) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint, 10 201 940 bytes, SHA-256 `9f5b0c20…fede68`) |
| Pipeline | object-detection |
| Libreria | mobilint |
| Hardware objetivo | ARIES-RB (acelerador de Mobilint) |

## Arquitectura y entrenamiento

El modelo corresponde a la variante `tf_efficientdet_lite1` de EfficientDet-Lite, una familia de detectores de objetos disenada para eficiencia computacional en dispositivos con recursos limitados. EfficientDet combina un backbone EfficientNet-Lite con una feature pyramid network (BiFPN) y cabezas de clasificacion y regresion de cajas ancladas. La variante lite1 es una de las mas pequenas de la familia, pensada para inferencia de baja latencia.

Los detalles de entrenamiento (numero de tokens o imagenes, composicion del dataset, tecnicas de aumento de datos, si hubo destilacion o ajuste fino) no estan publicados en la informacion disponible. La model card indica unicamente que el artefacto fue generado con el toolchain de Mobilint (`2ce0bc8a4676`) en una release check 1.5.1 (run `20261205T101836Z-d88a4a9e`), con un esquema de inferencia `all` y soporte para los modos de ejecucion `single`, `multi`, `global4` y `global8`. El origen del modelo es la implementacion de `rwightman/efficientdet-pytorch`.

## Capacidades

- Deteccion de objetos con bounding boxes sobre imagenes (tarea principal, pipeline `object-detection`).
- Evaluado sobre COCO val2017 con protocolo `coco/coco-bbox-map@1`, reportando mAP50-95 de 0,32114.
- Ejecucion en el acelerador ARIES-RB de Mobilint en cuatro modos de core (`single`, `multi`, `global4`, `global8`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multilingues (no aplica).
- No dispone de modo de pensamiento (thinking), audio ni otras modalidades.

## Casos de uso

- Deteccion de objetos en tiempo real en dispositivos edge con acelerador ARIES-RB: el modelo esta compilado en MXQv7 para ejecutarse directamente en el hardware de Mobilint, por lo que es adecuado para aplicaciones embebidas donde se prioriza baja latencia y consumo reducido.
- Sistemas de videovigilancia y conteo de personas u objetos: el detector puede procesar fotogramas de camaras y devolver cajas delimitadoras con etiquetas de clase, integrándose en pipelines de analitica de video en el borde.
- Automatizacion industrial y control de calidad visual: permite localizar defectos o piezas en lineas de produccion sobre imagenes capturadas por camaras industriales, siempre que el despliegue se realice sobre hardware ARIES-RB.
- Robotica movil y navegacion: la deteccion de obstaculos y objetos del entorno en tiempo real es una aplicacion habitual de los detectores EfficientDet-Lite en plataformas con recursos limitados.
- Analisis de imagenes en comercio minorista: conteo de productos en estanterias o deteccion de articulos en imagenes de inventario, con inferencia local en el dispositivo.
- Prototipado de investigacion en deteccion de objetos: el modelo puede servir como referencia o baseline en experimentos que requieran un detector ligero, siempre que se disponga del entorno de compilacion y ejecucion de Mobilint.
- Integracion en aplicaciones de realidad aumentada o asistencia visual: localizacion de objetos en la escena capturada por la camara, con procesamiento en el borde para evitar dependencia de la nube.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto de evaluacion |
|---|---|---|---|
| COCO | mAP50-95 | 0,32114 | COCO val2017 (5000 muestras) |
| COCO | Retencion mAP50-95 | 99,74 % | Respecto al modelo de referencia |
| COCO | Protocolo | coco/coco-bbox-map@1 | — |

No se han publicado resultados adicionales de benchmarks (mAP50, mAP75, latencia, throughput) en la informacion disponible.

## Requisitos de hardware

- El artefacto esta compilado en formato MXQv7 para el acelerador ARIES-RB de Mobilint; no es ejecutable directamente en GPU generica (NVIDIA, AMD) ni en CPU con frameworks estandar.
- VRAM estimada: no disponible (no se ejecuta en GPU convencional; depende de la memoria del acelerador ARIES-RB).
- GPU recomendadas: no aplica; el hardware objetivo es el acelerador ARIES-RB de Mobilint.
- Cabe en consumer GPU: no, al menos no en el formato MXQv7 publicado.
- Opciones de despliegue: runtime de Mobilint con la libreria `mobilint` y el toolchain asociado; modos de core `single`, `multi`, `global4` y `global8`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Tamano del artefacto: 10 201 940 bytes (aproximadamente 10,2 MB) en formato MXQv7.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento COCO mAP50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/tf_efficientdet_lite1 | no disponible | no aplica | 0,32114 | Apache 2.0 | Hugging Face (formato MXQv7, hardware ARIES-RB) |
| EfficientDet-Lite1 (referencia rwightman/efficientdet-pytorch) | no disponible | no aplica | no disponible | Apache 2.0 | GitHub (pesos PyTorch) |
| EfficientDet-D0 | no disponible | no aplica | no disponible | Apache 2.0 | TensorFlow Hub / GitHub |
| YOLOv5s | no disponible | no aplica | no disponible | GPL-3.0 / AGPL-3.0 (segun version) | GitHub / PyTorch Hub |

Los datos de los modelos comparables no estan disponibles en la informacion proporcionada; la comparativa se limita a indicar categoria y disponibilidad general.

## Limitaciones y advertencias

- El artefacto esta en formato propietario MXQv7 y solo es ejecutable en el acelerador ARIES-RB de Mobilint; no es portable a GPU generica ni a runtimes estandar como ONNX Runtime, TensorRT o llama.cpp.
- La model card no documenta el dataset de entrenamiento, el numero de parametros ni las tecnicas de aumento o destilacion empleadas, lo que dificulta evaluar sesgos y generalizacion.
- El mAP50-95 reportado (0,32114) es propio de un detector ligero; puede ser insuficiente para aplicaciones que requieran alta precision en objetos pequenos o en escenas densas.
- No se han publicado evaluaciones de sesgo por clase, demografia o dominio; se recomienda validar en el dominio objetivo antes de produccion.
- La licencia Apache 2.0 permite uso comercial, pero el uso practico queda condicionado a disponer de hardware ARIES-RB y del toolchain de Mobilint.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopcion muy limitada y poca validacion externa.
- No hay informacion sobre latencia, throughput ni consumo energetico en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientdet_lite1
- Repositorio de origen (efficientdet-pytorch): https://github.com/rwightman/efficientdet-pytorch
- Carpeta de archivo del modelo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/tf_efficientdet_lite1
