# mobilint/deeplabv3_mobilenet_voc

## Resumen

`deeplabv3_mobilenet_voc` es un modelo de segmentacion semantica publicado por Mobilint en Hugging Face, orientado a su propio ecosistema de compilacion e inferencia (formato MXQv7, libreria `mobilint`). Se trata de una adaptacion del clasico DeepLabV3 con backbone MobileNet, entrenada habitualmente sobre PASCAL VOC, y distribuida en este repositorio como artefacto compilado y verificado para los modos de nucleo `single`, `multi`, `global4` y `global8`.

Su relevancia practica es doble. Por un lado, ofrece una linea base de segmentacion semantica compacta: el binario MXQ ocupa 34.492.463 bytes (unos 34,5 MB) y alcanza un mIoU de 0,70084 sobre el conjunto de validacion completo de PASCAL VOC 2012 (1449 muestras, protocolo `voc2012-crop513-miou@1`). Por otro, incluye metadata de reproducibilidad muy detallada: release `1.5.1`, run `20261205T101837Z-4e97f65e`, hash de toolchain `2ce0bc8a4676` y SHA-256 del artefacto `f9004d749bc8793e7b900a08f0b4815540cecd9c18cf2d4af72d3b84123b2375`.

El modelo se etiqueta con los tags `onnx`, `image-segmentation`, `semantic-segmentation` y `aries-rb`, lo que situa su origen en el flujo de conversion de checkpoints PyTorch a formatos propietarios de Mobilint. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3 con backbone MobileNet (codificador-decificador con convoluciones atrous) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no textual) |
| Tipos de cuantizacion | no disponible (artefacto compilado MXQv7; modos de nucleo `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (no aplica; modelo de segmentacion de imagen) |
| Licencia | MIT |
| Formato de pesos | MXQv7 (artefacto de 34.492.463 bytes) |
| Entrada / tarea | Segmentacion semantica de imagen, protocolo de evaluacion `pascal-voc2012/voc2012-crop513-miou@1` |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Dataset de evaluacion | PASCAL VOC 2012, split val, 1449 muestras |
| SHA-256 del artefacto | `f9004d749bc8793e7b900a08f0b4815540cecd9c18cf2d4af72d3b84123b2375` |

## Arquitectura y entrenamiento

El modelo sigue el esquema DeepLabV3 aplicado a segmentacion semantica: un backbone CNN tipo MobileNet extrae caracteristicas a varias escalas y un modulo de agrupamiento de contexto (ASPP en DeepLabV3) combina representaciones con distintos ratios de dilatacion para capturar contexto multiescala. El objetivo es producir un mapa denso de clases por pixel, en este caso las clases semanticas de PASCAL VOC.

La model card identifica el origen del codigo como `https://github.com/VainF/DeepLabV3Plus-Pytorch` y el artefacto publicado como resultado de una "release check" de la herramienta interna de Mobilint. No se documentan en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento, ni si hubo fases de refinamiento posteriores: esos datos no constan. La verificacion publicada solo cubre el resultado de inferencia compilada: release `1.5.1`, modo de esquema `all`, evaluación sobre `pascal_voc2012/val/all-1449`, con retention_percent de 100,01998 sobre mIoU, es decir, el artefacto compilado iguala o supera ligeramente la referencia evaluada.

## Capacidades

- Segmentacion semantica densa de imagenes: asigna una clase VOC a cada pixel de la imagen de entrada.
- Ejecucion en formato compilado MXQv7 sobre el runtime de Mobilint, con cuatro modos de nucleo disponibles (`single`, `multi`, `global4`, `global8`).
- Inferencia sobre el protocolo de evaluacion `voc2012-crop513-miou@1`, pensado para entradas recortadas a 513 pixeles.
- Integracion con la libreria `mobilint` para carga del modelo y ejecucion.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Linea base de segmentacion semantica en proyectos de vision por computador: util como referencia medible (mIoU 0,70084 en VOC 2012) antes de pasar a modelos mayores o a datasets propios.
- Preprocesado de imagenes para pipelines de analisis: separar fondo de objeto o generar mascaras por clase antes de etapas de deteccion, clasificacion o conteo.
- Prototipado ligero en dispositivos con hardware Mobilint: el artefacto MXQ de 34,5 MB y los modos de nucleo configurables permiten ajustar el perfil de ejecucion al presupuesto disponible.
- Evaluacion comparativa de toolchain: la metadata de release, run y hash de toolchain permite reproducir la verificacion y comparar versiones del compilador.
- Automatizacion de anotacion asistida: usar las mascaras generadas como borrador para acelerar el etiquetado humano en tareas de segmentacion.
- Validacion de cuantizacion y despliegue: comprobar el impacto de los distintos modos de nucleo sobre la calidad de segmentacion en datos reales.
- Docencia e investigacion: ejemplo compacto y reproducible de DeepLabV3 con backbone MobileNet frente a variantes mas pesadas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| mIoU | 0,70084 | PASCAL VOC 2012 val, 1449 muestras | `pascal-voc2012/voc2012-crop513-miou@1` |
| Retencion de mIoU | 100,01998 % | Respecto a la referencia evaluada | Release check 1.5.1, run `20261205T101837Z-4e97f65e` |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El artefacto MXQv7 ocupa 34.492.463 bytes (aproximadamente 34,5 MB), lo que sugiere un modelo muy ligero en memoria de pesos.
- No se especifican en la informacion disponible los requisitos de VRAM, GPU recomendadas ni si cabe en GPU de consumo; no disponible.
- El modelo esta empaquetado para el runtime de Mobilint (`library_name: mobilint`, tag `aries-rb`), lo que condiciona el despliegue a ese ecosistema. No consta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

No se han publicado datos comparativos con otros modelos en la informacion disponible. Como referencia contextual, el modelo se basa en DeepLabV3 con backbone MobileNet, una familia ampliamente utilizada en segmentacion semantica ligera, pero no se ofrecen metricas de terceros en este repositorio para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | mIoU VOC 2012 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deeplabv3_mobilenet_voc (este) | no disponible | no aplica | 0,70084 | MIT | Hugging Face, formato MXQv7 |
| Alternativas de la misma familia | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El artefacto esta compilado en MXQv7 y depende del runtime de Mobilint; no es un checkpoint PyTorch ni un ONNX directamente ejecutable con frameworks genericos, pese al tag `onnx`.
- La evaluacion publicada se limita a PASCAL VOC 2012 val (20 clases + fondo); el rendimiento en dominios, clases o resoluciones distintas no esta documentado.
- No hay informacion sobre sesgos, robustez frente a condiciones de iluminacion, oclusion o imagenes fuera de dominio.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe el riesgo habitual de segmentaciones incorrectas en clases poco representadas.
- La licencia MIT se declara en la model card; conviene verificar la licencia de los pesos originales y del dataset VOC 2012 (uso no comercial en determinadas condiciones) antes de un despliegue comercial.
- El repositorio tiene 0,0 GB de tamano reportado y solo 15 descargas y 0 likes; es un artefacto reciente (creado el 2026-12-16) sin comunidad establecida ni soporte documentado.
- La metadata del release check fija run y hash de toolchain concretos; reproducir los resultados exige disponer de esa version exacta (`2ce0bc8a4676`, release 1.5.1).

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/deeplabv3_mobilenet_voc
- Codigo fuente de referencia: https://github.com/VainF/DeepLabV3Plus-Pytorch
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/semantic_segmentation/deeplabv3_mobilenet_voc
