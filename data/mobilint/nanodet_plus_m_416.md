# mobilint/NanoDet_Plus_m_416

## Resumen

NanoDet_Plus_m_416 es un modelo de deteccion de objetos de la familia NanoDet-Plus, en su variante de tamano medio ("m") y resolucion de entrada de 416x416 pixeles. El modelo original procede del proyecto open source NanoDet de RangiLyu, y esta ficha corresponde a una version empaquetada y verificada por mobilint dentro de su catalogo de modelos compatibles con su acelerador Aries-RB. Se distribuye en formato MXQv7, un formato propietario para ejecucion en hardware de mobilint, aunque el modelo upstream es Apache-2.0.

El modelo resuelve deteccion de objetos en tiempo real con un coste computacional reducido, lo que lo hace adecuado para dispositivos de borde y sistemas embebidos. La relevancia de esta publicacion concreta radica en que mobilint proporciona una verificacion reproducible del modelo: sobre el conjunto COCO val2017 completo (5000 muestras) obtiene un mAP@50-95 de 0.30033, con una retencion del 98.9 % respecto al modelo de referencia, lo que permite a los desarrolladores integrarlo en pipelines de inferencia en el acelerador Aries-RB con garantias de fidelidad numerica.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica a un detector) ni los idiomas soportados, ya que se trata de un modelo de vision puramente perceptual sin generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa basado en NanoDet-Plus (anchor-free, ligeramente acoplado con asignacion dinamica de etiquetas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es MXQv7 (cuantizacion propietaria de mobilint) |
| Idiomas soportados | no aplica (deteccion de objetos) |
| Licencia | Apache-2.0 (declarada en el modelo upstream) |
| Formato de pesos | MXQv7 (artefacto de 4.356.816 bytes); el proyecto upstream distribuye ONNX y pesos PyTorch |
| Resolucion de entrada | 416x416 |
| Dataset de evaluacion | COCO val2017 (5000 muestras) |
| mAP@50-95 | 0.30033 |
| Retencion respecto a referencia | 98.90 % |
| Modos de ejecucion soportados | single, multi, global4, global8 |

## Arquitectura y entrenamiento

NanoDet-Plus es un detector de objetos de una etapa disenado para inferencia en dispositivos con recursos limitados. Su arquitectura emplea una red troncal ligera (tipicamente ShuffleNetV2 en las variantes estandar del proyecto), un cuello de fusion de caracteristicas tipo FPN/PAN y cabezas de prediccion anchor-free que estiman directamente la distribucion de clases y la regresion de cajas. La innovacion principal de NanoDet-Plus frente a NanoDet es un esquema de asignacion dinamica de etiquetas (label assignment) asistido por un modulo de coste, junto con una cabeza de clasificacion mejorada que reduce la brecha de precision respecto a detectores mas pesados sin incrementar el coste de inferencia.

No se dispone de informacion detallada sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de destilacion o ajuste fino adicional en esta variante. El modelo upstream se entrena sobre COCO, y la variante "m" corresponde a un compromiso intermedio entre capacidad y coste computacional. La version publicada por mobilint no reentrena el modelo, sino que lo compila y cuantiza al formato MXQv7 para el acelerador Aries-RB, verificando la retencion de precision mediante una ejecucion reproducible (release check 1.5.1, run 20261205T091459Z-e7383913, toolchain 2ce0bc8a4676).

## Capacidades

- Deteccion de objetos en imagenes RGB a resolucion 416x416, con cajas delimitadoras y clases del conjunto COCO (80 categorias).
- Inferencia en tiempo real orientada a dispositivos de borde gracias a la arquitectura ligera de NanoDet-Plus.
- Ejecucion en el acelerador Aries-RB de mobilint en cuatro modos de nucleo: single, multi, global4 y global8, lo que permite ajustar el paralelismo segun el despliegue.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni capacidades multilingues.
- No dispone de tool calling, soporte de agentes ni modos de razonamiento extendido.
- No incluye capacidades de vision multimodal (captioning, VQA); su unica tarea es la deteccion.

## Casos de uso

- Vigilancia y analitica de video en el borde: el modelo procesa fotogramas a 416x416 en el acelerador Aries-RB y detecta personas, vehiculos y objetos comunes con un coste energetico bajo, adecuado para camaras IP con computo limitado.
- Conteo automatico en retail: deteccion de productos o personas en imagenes de estanterias o pasillos para inventario y analitica de afluencia, aprovechando la inferencia de baja latencia.
- Sistemas de asistencia a la conduccion de bajo coste: deteccion de peatones, vehiculos y senales en cuadros reducidos como componente de alerta temprana en plataformas embebidas.
- Automatizacion industrial: inspeccion visual de piezas en cinta transportadora para detectar defectos o presencia/ausencia de componentes, con el modelo ejecutandose localmente sin dependencia de la nube.
- Robotica movil: percepcion de obstaculos y objetos en robots de servicio o drones de pequeno tamano donde el presupuesto de computo y energia es critico.
- Procesamiento por lotes de imagenes en servidor: con los modos multi, global4 y global8 se puede aumentar el throughput en el acelerador para tareas de etiquetado masivo o analisis offline de archivos de imagen.
- Prototipado rapido de pipelines de deteccion: al estar verificado sobre COCO val2017 con una retencion del 98.9 %, sirve como linea base reproducible para comparar cuantizaciones o configuraciones de despliegue en Aries-RB.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP@50-95 | 0.30033 | COCO val2017 (5000 muestras) | Release check 1.5.1, run 20261205T091459Z-e7383913 |
| Retencion de mAP@50-95 | 98.90 % | COCO val2017 | Respecto al modelo de referencia tras compilacion a MXQv7 |

No se han publicado en la informacion disponible resultados adicionales (mAP@50, latencia, throughput, consumo) ni comparativas con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el artefacto MXQv7 ocupa 4.356.816 bytes (aproximadamente 4,2 MiB), lo que sugiere un modelo muy ligero, pero no se especifica el consumo de memoria en ejecucion.
- GPU recomendadas: el modelo esta compilado para el acelerador Aries-RB de mobilint; no se indica compatibilidad con GPU convencionales (A100, H100, RTX 4090) en el formato MXQv7.
- Cabe en GPU consumer: no disponible; para ejecucion en GPU estandar seria necesario usar los pesos ONNX/PyTorch del proyecto upstream NanoDet, no el artefacto MXQv7.
- Opciones de despliegue: runtime de mobilint para Aries-RB (libreria `mobilint`); para el modelo upstream, ONNX Runtime, OpenVINO, NCNN o TensorRT segun el formato exportado por NanoDet.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | mAP@50-95 (COCO) | Licencia | Formato |
|---|---|---|---|---|---|
| NanoDet_Plus_m_416 (esta ficha) | no disponible | 416x416 | 0.30033 (verificado en MXQv7) | Apache-2.0 | MXQv7 |
| NanoDet-Plus m (upstream) | no disponible | 416x416 | no disponible en esta ficha | Apache-2.0 | PyTorch / ONNX |
| YOLOv5n | no disponible | 640x640 | no disponible en esta ficha | GPL-3.0 (upstream) | PyTorch / ONNX |
| YOLOv8n | no disponible | 640x640 | no disponible en esta ficha | AGPL-3.0 (upstream) | PyTorch / ONNX |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a categoria, licencia y formato. La ventaja diferencial de esta ficha es la verificacion reproducible en el acelerador Aries-RB y la licencia Apache-2.0 permisiva frente a las licencias GPL/AGPL de las familias YOLO.

## Limitaciones y advertencias

- El artefacto publicado esta en formato MXQv7 y depende del runtime de mobilint; no es directamente ejecutable en GPU convencionales sin recurrir al modelo upstream en ONNX o PyTorch.
- La licencia Apache-2.0 es permisiva para uso comercial, pero conviene verificar las condiciones del runtime y del acelerador Aries-RB, que no se detallan en la model card.
- Al ser un detector entrenado sobre COCO, su rendimiento en clases fuera de las 80 categorias de COCO o en dominios muy distintos (imagenes medicas, satelitales, termicas) no esta garantizado.
- La resolucion fija de 416x416 limita la deteccion de objetos muy pequenos en imagenes de alta resolucion; sera necesario redimensionar o usar recortes.
- No se han publicado datos sobre sesgos, robustez ante condiciones adversas (oclusion, baja iluminacion) ni comportamiento en dominios no representados en COCO.
- El mAP@50-95 de 0.30033 es moderado y corresponde a un detector ligero; para aplicaciones que exijan alta precision conviene considerar variantes mayores o modelos mas pesados.
- No hay informacion sobre el numero de parametros ni sobre la latencia real en Aries-RB, lo que dificulta estimar el coste de despliegue sin pruebas propias.
- El repositorio de Hugging Face no contiene el modelo upstream en PyTorch/ONNX; solo el artefacto MXQv7 y los metadatos del release check.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/NanoDet_Plus_m_416
- Proyecto upstream NanoDet: https://github.com/RangiLyu/nanodet
- Carpeta del modelo en mobilint mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/NanoDet_Plus_m_416
