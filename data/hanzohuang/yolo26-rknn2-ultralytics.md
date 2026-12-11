# HanzoHuang/YOLO26-RKNN2-Ultralytics

## Resumen

YOLO26-RKNN2-Ultralytics es una coleccion de 140 exportaciones del modelo YOLO26 de Ultralytics, convertidas al formato RKNN2 para su ejecucion sobre las NPU de los SoC Rockchip RK3576 y RK3588. El autor, HanzoHuang, no entrena un modelo nuevo: parte de los checkpoints oficiales de Ultralytics y aplica el flujo de exportacion de Ultralytics junto con RKNN Toolkit2 2.3.2 para generar grafos compilados en FP16 e INT8. El repositorio pesa 6,9 GB y esta publicado bajo licencia AGPL-3.0.

El interes practico esta en que permite desplegar deteccion y otras tareas de vision sobre hardware de borde de bajo consumo (placas con RK3588, como Orange Pi 5 o Radxa Rock 5, y RK3576) sin necesidad de recompilar el modelo uno mismo. Las exportaciones cubren siete tareas: clasificacion, profundidad, deteccion, cajas orientadas, pose, segmentacion de instancias y segmentacion semantica. Cada modelo se acompana de un `metadata.yaml` y el conjunto se documenta en un `manifest.json` con sumas de verificacion.

La relevancia es acotada pero clara para quien trabaja con vision embebida en Rockchip: el repositorio incluye tambien los checkpoints originales, los scripts de conversion y los registros de entorno y calibracion, lo que permite reproducir o ajustar la cuantizacion. No es un modelo de lenguaje ni un modelo generativo; es un paquete de artefactos de inferencia para tareas visuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), exportado a RKNN2 para NPU Rockchip |
| Parametros totales | no disponible (depende de la variante; no se detalla en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP16 e INT8 |
| Idiomas soportados | no aplica (vision por computador) |
| Licencia | AGPL-3.0 |
| Formato de pesos | RKNN (`.rknn`); checkpoints originales de Ultralytics en el directorio `source` |
| Tareas cubiertas | clasificacion, profundidad, deteccion, cajas orientadas, pose, segmentacion de instancias, segmentacion semantica |
| Chips objetivo | RK3576 y RK3588 |
| Numero de exportaciones | 140 |
| Toolkit de conversion | RKNN Toolkit2 2.3.2 |
| Tamano del repositorio | 6,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLO26 de Ultralytics, un detector de la familia YOLO. La model card no describe la arquitectura interna (backbone, neck, cabezas) ni los datos de entrenamiento, el numero de tokens o imagenes, ni si hubo etapas de ajuste fino. Toda esa informacion corresponde al modelo original de Ultralytics y no se reproduce en este repositorio.

La contribucion del repositorio es el proceso de conversion y cuantizacion. Se emplea el flujo de exportacion de Ultralytics combinado con RKNN Toolkit2 2.3.2 para producir grafos ejecutables en las NPU de RK3576 y RK3588. Para INT8 se realiza calibracion: en deteccion se pasa un YAML de dataset COCO128 y en el resto de tareas una lista de imagenes COCO128, con `--calibration-limit 128` y el tamano de entrada indicado en el manifiesto. El repositorio incluye los scripts (`source/convert-model.py`), los registros de entorno y calibracion, y las URL y hashes de los checkpoints originales en `source/weights.json`.

Una particularidad tecnica relevante es que las salidas de deteccion en INT8 estan normalizadas: el `metadata.yaml` correspondiente declara `coordinates: normalized`. Si se interpretan como pixeles, el resultado puede ser que no aparezca ninguna caja.

## Capacidades

- Deteccion de objetos en imagenes, con salidas de cajas y clases.
- Deteccion con cajas orientadas (oriented bounding boxes), util para objetos rotados en imagen aerea o satelital.
- Segmentacion de instancias (mascaras por objeto).
- Segmentacion semantica (mascara por clase a nivel de pixel).
- Estimacion de pose (puntos clave sobre personas u objetos).
- Clasificacion de imagenes.
- Estimacion de profundidad (mapas de profundidad por pixel).
- Inferencia acelerada en NPU Rockchip RK3576 y RK3588, en FP16 o INT8.
- No incluye generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Vigilancia con camaras IP en placas RK3588: ejecutar la variante de deteccion INT8 sobre el flujo de video en la NPU permite procesar fotogramas en el propio dispositivo, sin enviar video a la nube, reduciendo latencia y ancho de banda.
- Control de aforo y analisis de personas en comercios: combinando deteccion y pose se pueden contar personas y estimar posturas en un dispositivo de borde de bajo coste.
- Inspeccion industrial en linea de produccion: la deteccion con cajas orientadas resulta adecuada para localizar piezas rotadas sobre una cinta transportadora en tiempo real.
- Agricultura de precision con drones o robots: la segmentacion semantica y la estimacion de profundidad permiten delimitar cultivos, malas hierbas o terreno en equipos embebidos.
- Robotica movil y navegacion: los mapas de profundidad y la segmentacion de instancias alimentan modulos de evitacion de obstaculos en robots con SoC RK3576 o RK3588.
- Analitica de video en el borde para ciudades o infraestructuras: deteccion y segmentacion en camaras con NPU local, con menos dependencia de conectividad.
- Prototipado rapido en placas Rockchip: al incluir checkpoints, scripts y registros de calibracion, un equipo puede reproducir la conversion y ajustar la cuantizacion a su propio dataset COCO128 o a otro conjunto de calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision (mAP, IoU), latencia ni throughput para ninguna de las variantes ni para ninguno de los dos chips.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3576 y RK3588 con NPU integrada; no esta pensado para GPU NVIDIA ni para CPU de proposito general.
- VRAM: no aplica; el consumo es de memoria compartida del SoC y depende de la variante y de la precision. No se detalla en la model card.
- GPU recomendadas: no aplica. El formato RKNN solo se ejecuta en NPU Rockchip mediante el runtime correspondiente.
- Cabe en hardware de consumo: si, en placas SBC con RK3588 o RK3576 (por ejemplo, familias Orange Pi 5 o Radxa Rock 5 con RK3588); la compatibilidad exacta debe verificarse placa a placa.
- Opciones de despliegue: runtime RKNN de Rockchip sobre el SoC; la conversion se realiza con RKNN Toolkit2 2.3.2. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26-RKNN2-Ultralytics | RKNN (FP16/INT8) | NPU RK3576 y RK3588 | 7 tareas de vision | AGPL-3.0 | Hugging Face (HanzoHuang) |
| YOLO26-RKNN2 (mismo autor) | RKNN | Rockchip (model zoo y exportaciones personalizadas) | no detallado | no disponible en la informacion | Hugging Face (HanzoHuang) |
| Checkpoints oficiales de Ultralytics YOLO26 | PyTorch | GPU/CPU genericos | 7 tareas de vision | AGPL-3.0 | PyPI (ultralytics) |

No se dispone de datos de rendimiento comparado entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no aporta metricas de precision ni de velocidad; no se puede evaluar la perdida por cuantizacion INT8 sin medirla en el hardware objetivo.
- Las salidas de deteccion INT8 estan normalizadas (`coordinates: normalized`); tratarlas como pixeles puede provocar que no se detecte ninguna caja. Hay que cargar el `metadata.yaml` junto con el `model.rknn`.
- La calibracion INT8 se hizo con COCO128 y un limite de 128 imagenes; en dominios muy distintos (imagen medica, aerea, industrial) la precision puede degradarse y conviene recalibrar.
- Solo funciona en NPU Rockchip RK3576 y RK3588; no es portable a otras plataformas sin reconversion.
- Licencia AGPL-3.0: el uso en servicios en red puede obligar a liberar el codigo fuente derivado; revisar implicaciones antes de un despliegue comercial.
- No hay informacion sobre sesgos del modelo base; al tratarse de un detector entrenado por Ultralytics, hereda los sesgos de su dataset de entrenamiento, no documentados aqui.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos propios de cualquier detector.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria documentada.
- La fecha de creacion indicada (2026-11-10) es posterior a la fecha habitual de referencia; verificar la vigencia de los artefactos antes de usarlos en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HanzoHuang/YOLO26-RKNN2-Ultralytics
- Repositorio complementario (model zoo y exportaciones personalizadas): https://huggingface.co/HanzoHuang/YOLO26-RKNN2
- RKNN Toolkit2: https://github.com/airockchip/rknn-toolkit2
- Ultralytics en PyPI: https://pypi.org/project/ultralytics/#history
- Manifiesto de modelos: https://huggingface.co/HanzoHuang/YOLO26-RKNN2-Ultralytics/blob/main/manifest.json
- Directorio de fuentes y scripts: https://huggingface.co/HanzoHuang/YOLO26-RKNN2-Ultralytics/tree/main/source
- Licencia: https://huggingface.co/HanzoHuang/YOLO26-RKNN2-Ultralytics/blob/main/LICENSE
- Hashes de checkpoints: https://huggingface.co/HanzoHuang/YOLO26-RKNN2-Ultralytics/blob/main/source/weights.json
