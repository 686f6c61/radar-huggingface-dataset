# mobilint/YOLO11n

## Resumen

YOLO11n es la variante "nano" del detector de objetos YOLO11 de Ultralytics, distribuida por Mobilint como un paquete cuantizado y compilado para su hardware de aceleracion (NPU Aries-RB). No es un modelo de lenguaje, sino un modelo de vision por computador para deteccion de objetos en tiempo real, con pesos en formato propietario MXQv7 y un modelo ONNX asociado.

Este repositorio concreto de Mobilint contiene el artefacto compilado y verificado para su toolchain, con metricas de evaluacion sobre COCO val2017 (5000 muestras) y un mAP50-95 de 0,38682, que representa una retencion del 98,42 % respecto al modelo base Ultralytics/YOLO11. Es relevante para desarrolladores que despliegan deteccion de objetos sobre aceleradores Mobilint y necesitan un artefacto listo para produccion con trazabilidad de versiones y hashes.

La ficha se centra en el artefacto de Mobilint; los detalles arquitectonicos del modelo base YOLO11n (parametros, contexto de entrenamiento, dataset exacto) no estan documentados en la informacion proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de deteccion de objetos (familia YOLO11 de Ultralytics); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Cuantizacion integrada en el formato MXQv7; esquemas concretos (INT8, INT4, etc.) no disponibles |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB); modelo base Ultralytics/YOLO11 y tag ONNX en el repositorio |
| Tamano del artefacto | 4 854 232 bytes (4,85 MB), SHA-256 `ebe976dcbe16be0f848fe1eb003526a49b20476ab2c2aec7e341c34822172cae` |
| Modos de ejecucion soportados | single, multi, global4, global8 |
| Version de toolchain | 2ce0bc8a4676 (release check 1.5.1, run 20261205T101650Z-e8a4831c) |

## Arquitectura y entrenamiento

El modelo base es Ultralytics/YOLO11 en su variante nano, un detector de objetos de una sola etapa de la familia YOLO, orientado a inferencia de baja latencia. La informacion proporcionada no detalla el numero de capas, canales, parametros ni la composicion del dataset de entrenamiento del modelo base; solo se indica el origen (repositorio de Ultralytics) y que el artefacto de Mobilint es una version cuantizada (`base_model_relation: quantized`) compilada para el acelerador Aries-RB.

La innovacion tecnica del repositorio es el pipeline de compilacion y verificacion: el artefacto MXQv7 se genera con un toolchain versionado (hash `2ce0bc8a4676`), se evalua sobre COCO val2017 completo (5000 muestras) con el protocolo `coco/coco-bbox-map@1` y se registra la retencion de precision frente al modelo base (98,42 % en mAP50-95). El JSON de metadatos incluye hashes de anotaciones y de la lista de muestras para reproducibilidad. El modo de inferencia compilado es `all`.

## Capacidades

- Deteccion de objetos en imagenes (bounding boxes) sobre las 80 clases de COCO.
- Inferencia en tiempo real gracias al tamano reducido del modelo (4,85 MB compilado).
- Ejecucion en cuatro modos de core: `single`, `multi`, `global4` y `global8`, que permiten repartir la carga entre distintos numeros de nucleos del acelerador Aries-RB.
- Salida en formato compatible con el protocolo de evaluacion COCO bbox mAP.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues: es exclusivamente un modelo de vision.
- No se documentan capacidades de segmentacion, pose, clasificacion ni vision-lenguaje en este artefacto.

## Casos de uso

- Deteccion de objetos en produccion sobre aceleradores Mobilint: el artefacto MXQv7 esta compilado y verificado para Aries-RB, por lo que puede desplegarse directamente sin pasar por el pipeline de conversion, con la ventaja de que el binario y el toolchain estan fijados por hash.
- Vigilancia y analisis de video en el borde: con 4,85 MB de pesos y modos multi-core (`global4`, `global8`), el modelo es adecuado para procesar varios flujos de camara en dispositivos con recursos limitados.
- Sistemas de conteo y control de aforo: la deteccion de personas y vehiculos de COCO permite contar objetos por fotograma y agregar series temporales para aplicaciones de movilidad o retail.
- Automatizacion industrial y control de calidad: deteccion de piezas o defectos visibles en lineas de produccion, donde la baja latencia del modelo nano permite inspeccion por fotograma.
- Robotica y vehiculos autonomos de bajo coste: percepcion basica de obstaculos y peatones como modulo de deteccion dentro de un pipeline mayor, aprovechando los modos multi-core para ajustar latencia frente a consumo.
- Prototipado rapido de aplicaciones de vision: al estar el modelo base disponible en Ultralytics y el artefacto compilado en este repositorio, se puede validar primero en CPU/GPU con el modelo original y despues desplegar la version MXQv7 en el acelerador sin cambiar la logica de aplicacion.
- Benchmarking de hardware: el JSON de evaluacion con mAP y retencion permite comparar el rendimiento del acelerador Aries-RB frente a otras plataformas usando un modelo de referencia estandar.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP50-95 | 0,38682 | COCO val2017 (5000 muestras) | Release check 1.5.1, run 20261205T101650Z-e8a4831c |
| Retencion mAP50-95 | 98,42 % | COCO val2017 | Respecto al modelo base Ultralytics/YOLO11 |
| Protocolo | coco/coco-bbox-map@1 | COCO | Evaluation set: coco/val2017/all |

No se han publicado en la informacion disponible resultados de latencia, throughput, mAP50 ni comparativas frente a otros modelos en el mismo hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto esta pensado para el acelerador NPU Aries-RB de Mobilint, no para GPU convencional.
- GPU recomendadas: no aplica para el artefacto MXQv7; para el modelo base Ultralytics/YOLO11n se puede ejecutar en GPU consumer, pero no se proporcionan requisitos concretos.
- Cabe en GPU consumer: si, el modelo base YOLO11n es de tamano nano, aunque no se especifican cifras de memoria en la informacion disponible.
- Opciones de despliegue: runtime `mobilint` con el artefacto MXQv7 sobre Aries-RB (modos single, multi, global4, global8); para el modelo base, el ecosistema Ultralytics (PyTorch/ONNX) y exportaciones estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mobilint/YOLO11n (este) | no disponible | Deteccion de objetos; entrada de imagen no especificada | mAP50-95 0,38682 en COCO val2017 | AGPL-3.0 | Hugging Face (artefacto MXQv7) |
| Ultralytics/YOLO11 (modelo base) | no disponible | Deteccion de objetos | Referencia sobre la que se calcula la retencion del 98,42 % | AGPL-3.0 | Repositorio Ultralytics |
| Otras variantes YOLO11 (s, m, l, x) | no disponible | Deteccion de objetos | No disponible en la informacion proporcionada | AGPL-3.0 | Repositorio Ultralytics |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes (por ejemplo, detectores de una etapa de otros ecosistemas) en las mismas condiciones de hardware.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos distribuidos o en servicios en red puede obligar a liberar el codigo fuente bajo la misma licencia; es imprescindible revisar las implicaciones legales antes de integrarlo en produccion.
- El artefacto MXQv7 es especifico del acelerador Aries-RB y del toolchain `2ce0bc8a4676`; no es portable a GPU o CPU sin volver al modelo base.
- Solo detecta las 80 clases de COCO; no cubre clases personalizadas ni dominios especializados sin reentrenamiento.
- Riesgo de falsos positivos y negativos en escenas con oclusion, objetos pequenos o condiciones de iluminacion adversas, propio de un modelo nano; no se documentan curvas de precision-recall por clase.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre el rendimiento por subgrupos demograficos o geograficos.
- No se documentan requisitos de version de runtime `mobilint` ni compatibilidad hacia atras del formato MXQv7.
- El repositorio tiene un tamano de 0,0 GB reportado y solo 19 descargas, lo que sugiere un artefacto de nicho con soporte comunitario limitado.
- No se proporcionan datos de latencia ni consumo energetico, por lo que no se puede garantizar el cumplimiento de requisitos de tiempo real sin medirlo en el dispositivo objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/YOLO11n
- Modelo base Ultralytics/YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Codigo fuente de Ultralytics: https://github.com/ultralytics/ultralytics
- Carpeta del artefacto en el repositorio mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/YOLO11n
