# mobilint/YOLO12l-seg

## Resumen

YOLO12l-seg es un modelo de segmentación de instancias basado en la arquitectura YOLO12 (variante "large" con cabeza de segmentación), publicado por Mobilint como un artefacto cuantizado en formato MXQv7 para su plataforma de aceleración Aries-RB. El modelo deriva del repositorio upstream `sunsmarterjie/yolov12` y se distribuye con la etiqueta `base_model_relation: quantized`, lo que indica que es una versión cuantizada del YOLO12l-seg original, no un entrenamiento desde cero.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje ni un modelo fundacional, sino un checkpoint de visión por computador empaquetado para un runtime propietario. Su interés práctico está en que reporta métricas de retención tras cuantización (99,96 % de retención de mAP50-95 respecto al modelo de referencia) y un mAP50-95 de 0,42538 sobre COCO val2017 con 5000 muestras, lo que permite evaluar el coste de la cuantización en una tarea de segmentación densa.

El repositorio ocupa 0,4 GB y el artefacto MXQ pesa 41 925 687 bytes. La licencia es AGPL-3.0, lo que condiciona fuertemente su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO12 (variante large) con cabeza de segmentacion de instancias; no disponible el detalle de capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | GPTQ (variante `c0923-gptq`), empaquetado en MXQv7 |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (artefacto propietario de Mobilint); el repo tambien declara la etiqueta `onnx` |
| Tamano del artefacto | 41 925 687 bytes (MXQ); repo completo 0,4 GB |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 del artefacto | `01519d95c42f8201ce004e171656066eafcc76cfa9f3b20511833406f06d952d` |
| Version de release check | 1.5.1 (run `20261205T091500Z-8b23c31c`, toolchain `2ce0bc8a4676`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLO12, un detector de un solo estadio de la familia YOLO con cabeza de segmentacion de instancias (prediccion simultanea de cajas, clases y mascaras por instancia). El modelo base procede del repositorio `sunsmarterjie/yolov12`; Mobilint no ha entrenado el modelo, sino que ha tomado el checkpoint YOLO12l-seg y lo ha cuantizado con GPTQ (variante identificada como `c0923-gptq`) para su runtime Aries-RB.

No se dispone de informacion sobre el numero de tokens, composicion del dataset de entrenamiento, ni sobre si el modelo original uso tecnicas de refinamiento como RLHF o DPO (no aplicables en un detector). La innovacion tecnica destacable de esta publicacion es el propio pipeline de cuantizacion y verificacion: el release check reporta una retencion de mAP50-95 del 99,9624 % respecto al modelo sin cuantizar, lo que sugiere una degradacion practicamente nula por la cuantizacion GPTQ en esta tarea. El artefacto se compila con `inference_scheme: all` y admite cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`), que presumiblemente corresponden a distintas estrategias de paralelizacion o reparto de trabajo entre los nucleos del acelerador.

## Capacidades

- Segmentacion de instancias: genera mascaras por objeto ademas de cajas delimitadoras y etiquetas de clase.
- Deteccion de objetos: salida estandar de deteccion YOLO (clase, confianza, bbox) junto con la mascara.
- Inferencia sobre imagenes RGB en el dominio de COCO (80 clases).
- Ejecucion en cuatro modos de compilacion (`single`, `multi`, `global4`, `global8`) orientados al acelerador Aries-RB de Mobilint.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo "thinking", vision-lenguaje, audio ni ninguna capacidad generativa.

## Casos de uso

- Segmentacion de objetos en lineas de inspeccion industrial: el modelo produce mascaras de instancia con mAP50-95 de 0,42538 en COCO, suficiente para tareas de conteo, medicion de area y deteccion de defectos cuando las clases de interes se mapean a las 80 clases de COCO o se reentrena la cabeza.
- Analisis de imagenes de satelite o dron para inventario de vehiculos y edificaciones: la segmentacion por instancia permite separar objetos solapados, algo que la deteccion por cajas no resuelve.
- Automatizacion de anotacion (pre-etiquetado) en pipelines de datos: el modelo genera mascaras iniciales que un anotador humano revisa, reduciendo el coste de construir datasets de segmentacion propios.
- Vision artificial en edge con acelerador Aries-RB: el artefacto MXQ esta compilado para ese runtime, por lo que el caso natural es el despliegue en hardware Mobilint con latencia baja y sin dependencia de GPU generica.
- Robotica movil y navegacion: la segmentacion de instancias permite distinguir obstaculos y superficies transitables en tiempo real, siempre que el modelo se ejecute en el acelerador soportado.
- Control de aforo y analisis de escenas urbanas: conteo de personas y vehiculos con mascaras para estimar ocupacion o densidad por region.
- Investigacion en cuantizacion: el modelo sirve como referencia reproducible para medir la retencion de mAP tras GPTQ en tareas de segmentacion, dado que publica hashes de anotaciones y de la lista de muestras de evaluacion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP50-95 (mascara) | 0,42538 | COCO val2017, 5000 muestras | Protocolo `coco/coco-mask-map@1` |
| Retencion de mAP50-95 | 99,9624 % | COCO val2017 | Respecto al modelo sin cuantizar |
| Release check | 1.5.1 | run `20261205T091500Z-8b23c31c` | Toolchain `2ce0bc8a4676` |

No se han publicado en la informacion disponible resultados de otros benchmarks (mAP50, mAP75, latencia, throughput) ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto MXQ ocupa 41,9 MB, pero no se especifica el consumo de memoria en ejecucion ni el modelo sin cuantizar.
- GPU recomendadas: el modelo esta compilado para el acelerador Aries-RB de Mobilint; no se documenta soporte para GPU genericas (A100, H100, RTX 4090) en la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible. Al ser un formato MXQv7 propietario, no es ejecutable directamente con llama.cpp, Ollama, vLLM ni TGI.
- Opciones de despliegue: runtime `mobilint` (libreria declarada en el repo) sobre Aries-RB. El tag `onnx` sugiere que existe o existio un artefacto ONNX, pero no se detalla en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO12l-seg (Mobilint, MXQ) | no disponible | no aplica | mAP50-95 0,42538 en COCO | AGPL-3.0 | Hugging Face, formato MXQ |
| YOLO12l-seg (upstream, sunsmarterjie) | no disponible en esta ficha | no aplica | no disponible en esta ficha | AGPL-3.0 (segun upstream) | GitHub |
| YOLOv11l-seg (Ultralytics) | no disponible en esta ficha | no aplica | no disponible en esta ficha | AGPL-3.0 / comercial | Ultralytics |
| Mask R-CNN (ResNet-50 FPN) | no disponible en esta ficha | no aplica | no disponible en esta ficha | MIT (detectron2) | GitHub |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa fiable con alternativas; las filas distintas de la primera se incluyen solo como referencia de categoria y sus cifras deben consultarse en las fuentes originales.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso en un servicio en red obliga a liberar el codigo fuente del servicio; para productos propietarios se requiere licencia comercial alternativa de Mobilint o del titular de los derechos.
- Formato propietario MXQv7: no es portable a runtimes estandar; el modelo queda ligado al ecosistema Mobilint/Aries-RB.
- Modelo de vision sin componente linguistico: no puede generar descripciones, responder preguntas ni ejecutar instrucciones en lenguaje natural.
- Entrenado sobre COCO (80 clases): el rendimiento fuera de ese dominio o con clases no representadas no esta garantizado y requerira reentrenamiento.
- Riesgo de alucinacion en el sentido de falsos positivos y mascaras imprecisas en objetos pequenos u ocluidos, comun en detectores de un solo estadio; el mAP50-95 de 0,42538 implica un margen de error considerable en mascaras de alta precision.
- Sesgos de dominio: COCO sobrerrepresenta escenas cotidianas y subrepresenta imagenes medicas, industriales o de satelite.
- La model card no documenta el preprocesado exacto (redimensionado, normalizacion) ni el postprocesado (umbral de confianza, NMS), datos necesarios para reproducir el mAP reportado.
- El numero de descargas (3) y likes (0) indica una adopcion practicamente nula; no hay evidencia de uso en produccion ni de soporte activo.
- No se especifica si el tag `onnx` corresponde a un artefacto descargable o solo a una etiqueta heredada del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO12l-seg
- Repositorio upstream YOLO12: https://github.com/sunsmarterjie/yolov12
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/YOLO12l_seg
- Repositorio mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv
