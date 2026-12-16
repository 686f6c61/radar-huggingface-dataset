# mobilint/yolact_base

## Resumen

`mobilint/yolact_base` es una conversión y empaquetado del modelo YOLACT (You Only Look At Coefficients), una red de segmentación de instancias en tiempo real desarrollada originalmente por Daniel Bolya y publicada en el repositorio `dbolya/yolact`. El modelo aquí disponible ha sido compilado por Mobilint en su formato propietario MXQv7 para su acelerador `aries-rb`, orientado a despliegue eficiente en hardware de borde.

La ficha corresponde a una variante "baseline" del modelo YOLACT con backbone ResNet-101, evaluada sobre el conjunto de validación de COCO (5000 muestras) con un resultado de mask mAP@[0.5:0.95] de 0,29697. El paquete ocupa aproximadamente 62,4 MB en disco (0,1 GB de repositorio) e incluye el fichero MXQ con SHA-256 verificable, así como metadatos de la release check 1.5.1.

Su relevancia radica en que permite ejecutar segmentación de instancias en tiempo real sobre el hardware NPU de Mobilint con modos de ejecución configurables (`single`, `multi`, `global4`, `global8`), lo que facilita integrar este modelo en pipelines de visión por computador con restricciones de latencia y consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLACT (segmentación de instancias en tiempo real basada en prototipos y coeficientes) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no aplica) |
| Tipos de cuantizacion | no disponible (formato compilado MXQv7; modos de ejecución `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | MXQv7 (formato propietario de Mobilint para `aries-rb`); el modelo original YOLACT se distribuye en PyTorch |
| Tamano del paquete | 62.414.876 bytes (aprox. 62,4 MB) |
| SHA-256 | `85a9c5025c438c094461a12013966f4b45bf015f5c2b34fb5e5a7727a68f3f8f` |
| Pipeline | image-segmentation / instance-segmentation |
| Libreria | mobilint |

## Arquitectura y entrenamiento

YOLACT es una arquitectura de segmentación de instancias en una sola etapa. En lugar de generar máscaras por región (como Mask R-CNN), predice un conjunto de prototipos de máscara a nivel de imagen y coeficientes por instancia, combinándolos linealmente para obtener la máscara final. Esta aproximación permite inferencia en tiempo real sin necesidad de una segunda etapa de refinamiento. La variante `yolact_base` emplea un backbone ResNet-101 con FPN y cabezas de detección y coeficientes de máscara.

El modelo original fue entrenado sobre COCO. En esta versión, Mobilint ha compilado los pesos al formato MXQv7 para su NPU `aries-rb`, con modos de ejecución `single`, `multi`, `global4` y `global8`. La release check 1.5.1 (run `20261205T091501Z-5abcef80`, toolchain `2ce0bc8a4676`) reporta una retención de precisión del 99,56 % en mask mAP@[0.5:0.95] respecto al modelo de referencia. No se dispone de detalles sobre el proceso de compilación, cuantización interna ni hiperparámetros de entrenamiento en la información proporcionada.

## Capacidades

- Segmentación de instancias en imágenes: detecta objetos y genera máscaras por instancia.
- Detección de objetos con bounding boxes asociadas a cada máscara.
- Inferencia en tiempo real sobre el acelerador `aries-rb` de Mobilint.
- Modos de ejecución configurables (`single`, `multi`, `global4`, `global8`) para adaptar el rendimiento al hardware.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión.
- No se ha documentado soporte de vídeo, audio ni modos de pensamiento.

## Casos de uso

- Segmentación de objetos en tiempo real en cámaras de vigilancia o control industrial: el modelo genera máscaras por instancia con latencia baja sobre el NPU `aries-rb`, adecuado para inspección en línea de piezas o detección de intrusiones.
- Robótica de manipulación: la segmentación por instancia permite separar objetos apilados o solapados en la escena para planificar agarres, aprovechando la salida de máscaras y bounding boxes.
- Automoción y sistemas ADAS: detección y segmentación de peatones, vehículos y señalización en el flujo de vídeo, con modos `global4`/`global8` para ajustar el compromiso entre precisión y throughput.
- Análisis de imágenes médicas o de laboratorio: segmentación de células u objetos en micrografías donde se requiere separar instancias individuales, siempre que el dominio esté cubierto por las clases de COCO o se reentrene el modelo.
- Agricultura de precisión: conteo y segmentación de frutos o plantas en imágenes de campo para estimación de cosecha, usando el modelo como extractor de máscaras en un pipeline de visión.
- Control de calidad en líneas de producción: detección de defectos o piezas mal posicionadas con máscaras por instancia para medir áreas y geometrías.
- Prototipado de aplicaciones de visión en borde: al estar compilado para `aries-rb` y ocupar ~62 MB, es adecuado para dispositivos con recursos limitados donde no cabe un modelo de segmentación de mayor tamaño.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mask mAP@[0.5:0.95] | 0,29697 | COCO val2017 (5000 muestras) | Release check 1.5.1, run `20261205T091501Z-5abcef80` |
| Retención de mask mAP@[0.5:0.95] | 99,56 % | COCO val2017 | Respecto al modelo de referencia |
| Protocolo | `coco/coco-mask-map@1` | COCO val2017 | evaluation_set `coco/val2017/all` |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, box mAP, latencia o throughput).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el paquete MXQ ocupa ~62,4 MB, pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no aplica directamente; el modelo está compilado para el acelerador NPU `aries-rb` de Mobilint. No se documenta ejecución sobre GPU convencional en esta ficha.
- Cabe en GPU consumer: no disponible; el formato MXQv7 es específico de Mobilint y no se indica compatibilidad con CUDA.
- Opciones de despliegue: runtime de Mobilint para `aries-rb` (librería `mobilint`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/yolact_base | Segmentación de instancias (YOLACT, ResNet-101) | no disponible | no aplica | mask mAP@[0.5:0.95] 0,29697 en COCO val2017 | MIT | Hugging Face (formato MXQv7 para `aries-rb`) |
| dbolya/yolact (original) | Segmentación de instancias (YOLACT) | no disponible | no aplica | Resultados publicados en el paper original de YOLACT | MIT | GitHub `dbolya/yolact` |
| Mask R-CNN (referencia) | Segmentación de instancias en dos etapas | no disponible | no aplica | Mayor precisión típica que YOLACT a costa de menor velocidad | MIT (implementaciones) | Múltiples repositorios |
| YOLOv8-seg | Segmentación de instancias en una etapa | no disponible | no aplica | Resultados publicados por Ultralytics | AGPL-3.0 / licencia comercial | Ultralytics |

No se dispone de datos comparativos detallados de parámetros ni de benchmarks cruzados en la información proporcionada.

## Limitaciones y advertencias

- El modelo está compilado en formato MXQv7 para el acelerador `aries-rb` de Mobilint; no es directamente ejecutable en GPU convencional ni en runtimes estándar como PyTorch o ONNX Runtime sin el toolchain de Mobilint.
- La precisión reportada (mask mAP@[0.5:0.95] de 0,29697) corresponde a la variante baseline; variantes más grandes de YOLACT ofrecen mayor precisión.
- Solo se han documentado resultados sobre COCO; el rendimiento en dominios fuera de las 80 clases de COCO no está garantizado.
- No se dispone de información sobre sesgos, comportamiento en condiciones de baja iluminación, oclusión severa o imágenes de alta resolución.
- La licencia MIT permite uso comercial, pero el formato MXQv7 y el runtime de Mobilint pueden tener condiciones adicionales no detalladas en la model card.
- No se documentan límites de resolución de entrada, tamaño de lote máximo ni requisitos de memoria en ejecución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente o poco difundido; conviene validar su funcionamiento en el hardware objetivo antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/yolact_base
- Repositorio original de YOLACT: https://github.com/dbolya/yolact
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/yolact_base
