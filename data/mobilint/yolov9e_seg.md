# mobilint/YOLOv9e_seg

## Resumen

YOLOv9e_seg es la variante de segmentación de instancias de YOLOv9 en su version extra large (e), publicada por mobilint como un paquete listo para despliegue en su toolchain y aceleradores. El modelo original procede del repositorio Ultralytics (ultralytics/ultralytics) y aqui se distribuye en formato MXQv7, un formato de pesos compilado y cuantizado propio de mobilint, junto con un fichero ONNX en la etiqueta del repositorio.

El problema que resuelve es la segmentación de instancias en imagen: detectar objetos y generar la mascara binaria de cada instancia individual, no solo la caja delimitadora. Es relevante para pipelines de vision por computador en produccion que necesitan inferencia optimizada sobre hardware especifico (la familia de aceleradores aries-rb de mobilint), con modos de ejecucion configurables (single, multi, global4, global8).

La evaluacion publicada por el autor es sobre COCO val2017 (5000 muestras) con una metrica principal mAP50-95 de mascara de 0,43289 y una retencion del 99,68 % respecto al modelo de referencia tras la compilacion. El repositorio ocupa unos 0,1 GB, con un fichero MXQ de 67 440 024 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en detalle (familia YOLOv9, variante e/extra large, tarea de segmentacion de instancias; pesos en MXQv7) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible en detalle; el fichero distribuido es MXQv7 (formato compilado de mobilint) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (fichero de 67 440 024 bytes, SHA-256 f002069bc19aa5457159ae866959d9a3a914c40cd545bcbb9e06c9c133cec031); el repo tambien etiqueta ONNX |

## Arquitectura y entrenamiento

El modelo es una variante de segmentacion de instancias de la familia YOLOv9 de Ultralytics, en su escala "e" (extra large). La model card no detalla la arquitectura interna, el numero de parametros ni la composicion del dataset de entrenamiento; solo indica el origen en el repositorio Ultralytics y que la redistribucion de mobilint es un artefacto compilado.

La informacion tecnica disponible se centra en el proceso de compilacion y verificacion de mobilint: el fichero MXQv7 admitido en modos single, multi, global4 y global8 se evaluo en una release check (version 1.5.1, run 20261205T091501Z-2e23b47f, toolchain 2ce0bc8a4676) sobre COCO val2017 con 5000 muestras. La retencion de mAP50-95 tras la compilacion es del 99,68 %, lo que indica que la cuantizacion/compilacion apenas degrada el modelo de referencia. No se documentan detalles de RLHF u otros metodos de ajuste, que no aplican a este tipo de modelo.

## Capacidades

- Segmentación de instancias en imagen: deteccion de objetos con mascara por instancia.
- Compatible con el esquema de compilacion `all` de mobilint.
- Modos de ejecucion soportados: `single`, `multi`, `global4`, `global8` (configuraciones de despliegue en el runtime de mobilint).
- Evaluada sobre el protocolo `coco/coco-mask-map@1` en COCO val2017.
- Sin capacidades de generacion de texto, lenguaje, razonamiento simbólico ni tool calling, por su naturaleza de modelo de vision.
- No se documentan capacidades adicionales (deteccion de pose, clasificacion, etc.).

## Casos de uso

- Segmentación de objetos en linea de produccion industrial: detectar y delimitar piezas en cinta transportadora para inspeccion automatica, usando las mascaras para medir area, forma y posicion de cada instancia.
- Vision por computador sobre aceleradores mobilint (aries-rb): desplegar el modelo compilado en MXQv7 con los modos single/multi/global4/global8 para aprovechar el hardware objetivo sin recompilar el modelo.
- Analisis de imagenes en control de calidad: localizar defectos superficiales por instancia y cuantificar su extension mediante la mascara, integrandolo en un pipeline de inspeccion con umbrales de area.
- Deteccion de personas y objetos en escenas de vigilancia: segmentar individuos y vehiculos para conteo y seguimiento por instancia, sirviendo de base a un modulo de tracking posterior.
- Segmentacion en imagenes medicas o de laboratorio (uso general de segmentacion de instancias): aislar celulas u objetos de interes por instancia, siempre que el dominio sea compatible con el entrenamiento en COCO.
- Robotica movil y conduccion: obtener mascaras de obstaculos y peatones en el bucle de percepcion cuando exista hardware de inferencia compatible con el runtime de mobilint.
- Evaluacion comparativa y prototipado rapido: usar el artefacto con metrica conocida (mAP50-95 0,43289 en COCO) como linea base frente a otras variantes YOLO en investigacion de segmentacion.

## Benchmarks y rendimiento

| Metrica | Dataset | Valor | Notas |
|---|---|---|---|
| mAP50-95 (mascara) | COCO val2017, 5000 muestras | 0,43289 | release check 1.5.1, run 20261205T091501Z-2e23b47f |
| Retencion mAP50-95 | COCO val2017 | 99,6799 % | respecto al modelo de referencia antes de compilacion |

Protocolo: `coco/coco-mask-map@1`, conjunto `coco/val2017/all`. SHA-256 de anotaciones `f861ac042425b4ddfe85a33a39e66dbd9a8c8d3c328b55746966b5a91a0c5a39`, SHA-256 de lista de muestras `9914f742d15a3a098cb4bee0d1a04313a05b3a57c36eeb0a86becdc7b5f3b237`. No se han publicado en la informacion disponible otros benchmarks comparativos (latencia, throughput, FLOPs).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El fichero MXQv7 pesa 67,44 MB, lo que da una cota inferior de memoria, pero la informacion no detalla activaciones ni memoria total.
- GPU recomendadas: no disponible; el despliegue documentado es sobre runtime y aceleradores de mobilint (familia aries-rb).
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: runtime/toolchain de mobilint (fichero MXQv7, modos single, multi, global4, global8); el repo tambien incluye etiqueta ONNX, pero no se documenta un flujo de despliegue con vLLM (no aplica), llama.cpp (no aplica), Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Formato | Licencia | mAP50-95 mascara (COCO) | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv9e_seg | Segmentacion de instancias | MXQv7 / ONNX | AGPL-3.0 | 0,43289 | Hugging Face + arxiv mobilint |
| YOLOv9e-seg (Ultralytics, original) | Segmentacion de instancias | PyTorch / ONNX | AGPL-3.0 | no disponible en esta ficha | GitHub Ultralytics |
| Otras variantes YOLO de segmentacion | Segmentacion de instancias | varios | depende del autor | no disponible | Hugging Face / Ultralytics |

La comparativa se limita a la familia YOLOv9; no se dispone en la informacion proporcionada de cifras de otros modelos de segmentacion equivalentes para una comparacion numerica.

## Limitaciones y advertencias

- Licencia AGPL-3.0: uso comercial permitido solo cumpliendo sus obligaciones de copyleft, lo que puede resultar restrictivo en productos propietarios; conviene revision legal antes de produccion.
- Metrica de segmentacion relativamente baja en valores absolutos (mAP50-95 de mascara 0,43289), típica de segmentacion de instancias en COCO pero limitante para dominios muy especificos sin fine-tuning.
- Modelo entrenado en COCO: puede generalizar peor a dominios distintos (medicina, industria, satelite) y hereda sesgos de las clases y anotaciones de COCO.
- Riesgo de falsos positivos y mascaras imprecisas en objetos ocluidos o de pequeno tamano; no se documenta calibracion de confianza especifica.
- Artefacto especifico para el runtime de mobilint: la portabilidad a otros stacks no esta documentada fuera de la etiqueta ONNX.
- No dispone de datos de idiomas ni de capacidades linguisticas por ser un modelo de vision.
- La documentacion de parametros, cuantizacion y entrenamiento es escasa; cualquier integracion en produccion debe validarse con el propio conjunto objetivo.
- Tamano del fichero MXQ y modos de ejecucion dependen de la version del toolchain (1.5.1, hash 2ce0bc8a4676); cambios de version pueden alterar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv9e_seg
- Repositorio arxiv de mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/YOLOv9e_seg
- Ultralytics (origen del modelo): https://github.com/ultralytics/ultralytics
