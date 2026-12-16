# mobilint/deeplabv3_resnet101_voc_vainf

## Resumen

`deeplabv3_resnet101_voc_vainf` es un paquete de artefactos de segmentacion semantica publicado por Mobilint que empaqueta el conocido modelo DeepLabV3 con backbone ResNet-101, originalmente implementado en el repositorio de VainF (`DeepLabV3Plus-Pytorch`), en formato propietario MXQv7 para su despliegue sobre el acelerador de inferencia Aries-RB de Mobilint. El modelo esta entrenado y evaluado sobre el conjunto PASCAL VOC 2012 en su particion de validacion completa (1449 imagenes), obteniendo un mIoU de 0,77374 segun la release check 1.5.1.

El interes de esta ficha no reside en una arquitectura nueva, sino en que Mobilint distribuye el modelo ya compilado para su runtime, con modos de ejecucion configurables (`single`, `multi`, `global4`, `global8`) y trazabilidad completa del proceso de evaluacion (hash de toolchain, hashes de anotaciones y de la lista de muestras). Es un recurso util para quienes necesitan desplegar segmentacion semantica clasica de 21 clases VOC sobre hardware Aries-RB sin pasar por el pipeline de compilacion propio, o para verificar la fidelidad numerica del compilador frente al modelo de referencia.

El repositorio ocupa aproximadamente 0,1 GB y contiene tanto el artefacto MXQ como el ONNX asociado, con licencia MIT. No se proporcionan datos sobre idiomas, ni sobre arquitectura interna mas alla de lo que implica el nombre (DeepLabV3 + ResNet-101).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3 con backbone ResNet-101 (segmentacion semantica) |
| Parametros totales | no disponible (el nombre indica ResNet-101 como backbone; no se publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen, no secuencia de texto) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | MXQv7 (artefacto propietario para Aries-RB) y ONNX |
| Tamano del artefacto | 80.407.534 bytes (MXQv7), SHA-256 `42a057f5...e22cc` |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Dataset de evaluacion | PASCAL VOC 2012, val, 1449 muestras |
| Protocolo de evaluacion | `pascal-voc2012/voc2012-crop513-miou@1` |
| Release check | 1.5.1, run `20261205T091501Z-175c6733`, toolchain `2ce0bc8a4676` |
| Retencion de mIoU | 100,062 % respecto a la referencia |

## Arquitectura y entrenamiento

DeepLabV3 es una arquitectura de segmentacion semantica basada en redes convolucionales que utiliza convoluciones atrous (dilatadas) en cascada o en paralelo mediante el modulo ASPP (Atrous Spatial Pyramid Pooling) para capturar contexto multiescala sin perder resolucion espacial. El backbone ResNet-101 aporta 101 capas residuales que extraen caracteristicas de alto nivel; sobre ellas, el modulo ASPP combina ramas con distintas tasas de dilatacion y una rama de pooling global, y la cabeza de segmentacion produce un mapa de etiquetas por pixel a resolucion de entrada (recorte de 513 pixeles segun el protocolo de evaluacion).

El modelo no ha sido entrenado por Mobilint: procede del repositorio `VainF/DeepLabV3Plus-Pytorch` y se ha reempaquetado y compilado para el runtime Aries-RB. La model card no documenta el numero de tokens ni la composicion del dataset de entrenamiento original, ni si hubo tecnicas de ajuste fino adicionales. La innovacion tecnica destacable de este paquete es la trazabilidad y la verificacion de retencion: la release check compara el mIoU del artefacto compilado (0,77374) contra la referencia y reporta una retencion del 100,062 %, es decir, el proceso de compilacion no degrada la calidad numerica y de hecho la supera ligeramente. Se publican hashes SHA-256 de las anotaciones (`f129d94b...b229`) y de la lista de muestras (`2124567b...a8d3`) para permitir la reproduccion exacta de la evaluacion.

## Capacidades

- Segmentacion semantica de imagenes en las 21 clases de PASCAL VOC 2012 (fondo mas 20 clases de objeto: aeroplano, bicicleta, ave, barco, botella, autobus, coche, gato, silla, vaca, mesa de comedor, perro, caballo, motocicleta, persona, planta en maceta, oveja, sofa, tren, televisor).
- Generacion de mascaras por pixel a resolucion de entrada (recorte de 513 pixeles en el protocolo de evaluacion).
- Ejecucion sobre el acelerador Aries-RB de Mobilint en cuatro modos de core (`single`, `multi`, `global4`, `global8`), lo que permite ajustar el reparto de trabajo entre nucleos.
- Exportacion en formato MXQv7 listo para el runtime de Mobilint y disponibilidad de ONNX como representacion intermedia.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues, vision multimodal ni modo de pensamiento: es exclusivamente un modelo de vision para segmentacion.

## Casos de uso

- Segmentacion de escenas en pipelines de vision artificial industrial: el modelo clasifica cada pixel en una de las 21 clases VOC, util para separar personas, vehiculos y objetos en imagenes de camaras fijas antes de un postprocesado de conteo o medicion.
- Preprocesado para sistemas de conduccion asistida o analisis de trafico: la deteccion de clases como `car`, `bus`, `person` y `motorbike` permite generar mascaras de region de interes que alimentan modulos de planificacion o de conteo de flujo vehicular.
- Anotacion asistida en proyectos de etiquetado: las mascaras generadas por el modelo pueden usarse como propuesta inicial que un anotador humano corrige, reduciendo el coste de construir datasets propios de segmentacion.
- Recorte y edicion automatica de imagenes: las mascaras por clase permiten aislar personas u objetos para tareas de reencuadre, eliminacion de fondo o composicion, con la ventaja de que el modelo ya esta compilado para Aries-RB y no requiere GPU de proposito general.
- Verificacion de fidelidad de compiladores de modelos: al publicarse el mIoU de referencia (0,77374) y la retencion (100,062 %), el paquete sirve como caso de prueba para validar que un nuevo toolchain o release del runtime Aries-RB no degrada la precision.
- Integracion en sistemas embebidos de bajo consumo: al ejecutarse sobre Aries-RB con modos de core configurables, es adecuado para dispositivos donde no cabe un modelo de segmentacion basado en transformer y se necesita una CNN clasica con requisitos de computo moderados.
- Analisis de imagen aerea o de satelite en clases VOC: aunque el modelo esta entrenado en VOC, las clases `aeroplane`, `boat`, `bird` y `person` permiten usarlo como linea base en tareas de deteccion de objetos en imagenes de dominio similar.

## Benchmarks y rendimiento

| Metrica | Valor | Dataset / protocolo |
|---|---|---|
| mIoU | 0,77374 | PASCAL VOC 2012 val, 1449 muestras, `voc2012-crop513-miou@1` |
| Retencion de mIoU | 100,062 % | Respecto a la referencia del modelo original |
| Release check | 1.5.1 | Run `20261205T091501Z-175c6733`, toolchain `2ce0bc8a4676` |

No se han publicado resultados de benchmarks adicionales (latencia, throughput, consumo energetico) en la informacion disponible. Tampoco se proporcionan comparativas numericas frente a otras implementaciones de DeepLabV3 en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El artefacto MXQv7 pesa 80,4 MB, lo que da una cota inferior del espacio de memoria necesario para los pesos, pero no se documenta el pico de memoria de activaciones.
- GPU recomendadas: el modelo esta compilado para el acelerador Aries-RB de Mobilint; no se indican GPU de proposito general (A100, H100, RTX 4090) como objetivo de despliegue.
- Cabe en consumer GPU: no disponible. Al estar orientado a Aries-RB, no se especifica compatibilidad con GPU de consumo; el ONNX asociado podria ejecutarse en GPU generica mediante runtime ONNX, pero no se documenta.
- Opciones de despliegue: runtime de Mobilint sobre Aries-RB con los modos `single`, `multi`, `global4` y `global8`; ONNX como formato alternativo para runtimes genericos (no se detalla cual).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Contexto / entrada | mIoU VOC 2012 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `deeplabv3_resnet101_voc_vainf` (Mobilint) | ResNet-101 | no disponible | recorte 513 px | 0,77374 (val, 1449 muestras) | MIT | Hugging Face, formato MXQv7 + ONNX |
| DeepLabV3+ (VainF, referencia) | ResNet-101 | no disponible | recorte 513 px | no disponible en esta ficha | MIT | GitHub `VainF/DeepLabV3Plus-Pytorch` |
| DeepLabV3 (PyTorch torchvision) | ResNet-101 | no disponible | variable | no disponible en esta ficha | BSD-3-Clause | torchvision |

La comparativa se limita a la familia DeepLabV3 porque la model card no menciona alternativas de otros autores. No se dispone de datos de parametros ni de mIoU de las implementaciones de referencia en la informacion proporcionada, por lo que no se puede establecer una comparacion numerica rigurosa mas alla del propio resultado publicado.

## Limitaciones y advertencias

- El modelo esta entrenado sobre PASCAL VOC 2012 (21 clases); su rendimiento fuera de ese dominio y de esas clases no esta garantizado y no se documenta.
- No se publican datos de sesgo, robustez frente a condiciones de iluminacion, oclusion o resoluciones distintas de la de evaluacion.
- El formato MXQv7 es propietario de Mobilint y esta ligado al acelerador Aries-RB; el uso fuera de ese hardware requiere el ONNX asociado y un runtime compatible, cuyo comportamiento no se documenta.
- No se detallan los esquemas de cuantizacion aplicados en la compilacion, por lo que no se puede evaluar el impacto de la cuantizacion en precision mas alla del mIoU agregado.
- La licencia MIT permite uso comercial, pero el modelo original procede de `VainF/DeepLabV3Plus-Pytorch`; conviene verificar la licencia de ese repositorio y de los pesos originales antes de un despliegue comercial.
- El modelo no es un modelo de lenguaje: no soporta texto, tool calling ni agentes, y no debe evaluarse con las metricas habituales de LLM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validacion comunitaria publica del artefacto.
- La fecha de creacion del repositorio (2026-12-16) es posterior a la de la release check (2026-12-05); no se documenta el historial de versiones del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/deeplabv3_resnet101_voc_vainf
- Repositorio de artefactos arXiv de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/semantic_segmentation/deeplabv3_resnet101_voc_vainf
- Implementacion original de DeepLabV3+: https://github.com/VainF/DeepLabV3Plus-Pytorch
