# mobilint/YOLO12x-seg

## Resumen

YOLO12x-seg es un modelo de segmentación de instancias derivado de YOLOv12 (repositorio `sunsmarterjie/yolov12`) y publicado por Mobilint como artefacto compilado y cuantizado para su acelerador ARIES-RB. No es un modelo entrenado desde cero por Mobilint: la model card lo describe como una variante cuantizada (`base_model_relation: quantized`) del modelo original, empaquetada en el formato propietario MXQv7 con el que la compañía distribuye sus binarios de inferencia.

El interés práctico está en que se trata de un artefacto de despliegue verificado: la model card documenta una comprobación de release (versión 1.5.1, run `20261205T091501Z-a7fe0f51`, toolchain `2ce0bc8a4676`) sobre COCO val2017 completo (5000 muestras) con un resultado de mask mAP@50-95 de 0,43369 y una retención del 99,79 % respecto al modelo de referencia. El binario ocupa 91 283 738 bytes (unos 87 MiB) dentro de un repositorio de 0,9 GB.

Su relevancia es limitada fuera del ecosistema Mobilint: el formato MXQv7 y la librería `mobilint` no son estándar, y la licencia AGPL-3.0 impone obligaciones copyleft en uso comercial. Para un desarrollador que no vaya a desplegar sobre hardware ARIES-RB, la alternativa razonable es usar los pesos originales de YOLOv12-seg en PyTorch o exportarlos a ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv12 (detector/segmentador de una etapa, familia YOLO); variante `x` de mayor capacidad. Detalles internos de bloques no disponibles en la informacion proporcionada |
| Parametros totales | no disponible (la model card no declara el numero de parametros; el binario MXQ empaquetado pesa 91 283 738 bytes) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; la entrada es una imagen) |
| Tipos de cuantizacion | Cuantizacion propietaria MXQv7 (formato `MXQv7`); el detalle de precision (int8, int16, mixta) no esta disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); la etiqueta `onnx` aparece en los tags del repositorio, pero el artefacto descrito en la model card es MXQ |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Lo que se puede afirmar con los datos proporcionados es que el modelo pertenece a la familia YOLOv12, un detector de una etapa con rama de segmentacion de instancias, en su variante de escala `x`, y que el artefacto publicado es una version cuantizada del modelo original alojado en `github.com/sunsmarterjie/yolov12`. No hay informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de ajuste posteriores.

La innovacion tecnica documentada no esta en el modelo sino en el pipeline de compilacion y verificacion de Mobilint: el binario se compila con el esquema de inferencia `all` y admite cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`), que presumiblemente corresponden a distintas configuraciones de paralelismo o reparto de trabajo sobre el acelerador ARIES-RB. La verificacion de release incluye hashes SHA-256 de las anotaciones y de la lista de muestras del conjunto de evaluacion, lo que permite reproducir la medicion.

## Capacidades

- Segmentacion de instancias: genera mascaras por objeto, no solo cajas delimitadoras, segun el pipeline declarado `image-segmentation` y el protocolo de evaluacion `coco/coco-mask-map@1`.
- Deteccion de objetos multiple en una misma imagen (el propio nombre de la tarea, instance segmentation, implica separar instancias individuales de una misma clase).
- Ejecucion en cuatro modos de inferencia (`single`, `multi`, `global4`, `global8`) sobre hardware ARIES-RB.
- Inferencia compilada para el runtime `mobilint`; no se documenta soporte para otros runtimes.
- No disponible: soporte de tool calling, capacidades de agente, razonamiento multi-paso, capacidades multilingues, vision-lenguaje, audio o modo de razonamiento extendido. Es un modelo puramente visual y discriminativo.

## Casos de uso

- Inspeccion industrial en linea de produccion: el modelo segmenta cada pieza o defecto de forma individual sobre la imagen de una camara, lo que permite contar instancias y medir areas de defecto por objeto en lugar de solo localizar cajas. La variante `x` y el modo `multi` encajan en escenarios de varias camaras compartiendo acelerador.
- Analisis de imagen medica o biologica asistido: segmentacion de celulas, organulos o lesiones donde interesa la mascara precisa de cada instancia. El mAP@50-95 de 0,43369 en COCO da una referencia de calidad, aunque en dominios medicos haria falta reentrenamiento o ajuste.
- Conteo y seguimiento en video: al ser un modelo de una etapa con inferencia ligera (87 MiB empaquetados), es viable procesar fotogramas a alta frecuencia y encadenar las mascaras entre frames para seguimiento.
- Robotica y conduccion asistida: segmentacion de obstaculos, peatones y vehiculos con mascara por instancia, util para planificacion de trayectorias que necesita la extension real del objeto, no solo su caja.
- Sector agroalimentario: segmentacion de frutos, hojas o plagas en imagenes de campo, con recuento por instancia para estimacion de cosecha o control de calidad en linea de envasado.
- Automatizacion de anotacion de datasets: usar el modelo como preanotador de mascaras en un pipeline de etiquetado humano, reduciendo el coste de crear conjuntos de segmentacion propios. Requiere revisar la licencia AGPL antes de integrarlo en un producto cerrado.

## Benchmarks y rendimiento

Datos publicados en la model card (release check 1.5.1, run `20261205T091501Z-a7fe0f51`, toolchain `2ce0bc8a4676`):

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| mask mAP@50-95 | 0,43369 | COCO val2017 (completo) | 5000 |
| Retencion de mask mAP@50-95 | 99,79 % | COCO val2017 | 5000 |

Protocolo declarado: `coco/coco-mask-map@1`, conjunto `coco/val2017/all`. No se han publicado en la informacion disponible resultados de otros benchmarks ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: no disponible. El binario MXQ empaquetado ocupa 91 283 738 bytes (unos 87 MiB), lo que sugiere un modelo compacto en memoria, pero no se indica el consumo real en el acelerador.
- GPU recomendadas: el artefacto esta compilado para el acelerador ARIES-RB de Mobilint. No se documenta compatibilidad con A100, H100, RTX 4090 ni otras GPU de proposito general.
- Cabe en GPU de consumo: no disponible para este artefacto. Los pesos originales de YOLOv12x-seg en PyTorch si son ejecutables en GPU de consumo, pero eso corresponde al modelo base, no a este MXQ.
- Opciones de despliegue: runtime `mobilint` (libreria declarada en la model card). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO12x-seg (Mobilint, MXQ) | no disponible | imagen | mask mAP@50-95 0,43369 en COCO val2017 | AGPL-3.0 | Hugging Face, runtime `mobilint` |
| YOLOv12x-seg original (sunsmarterjie) | no disponible en la informacion proporcionada | imagen | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | GitHub `sunsmarterjie/yolov12` |
| YOLOv8x-seg (Ultralytics) | no disponible en la informacion proporcionada | imagen | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| Mask R-CNN (ResNet-50/101 FPN) | no disponible en la informacion proporcionada | imagen | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

Solo la primera fila esta respaldada por datos de la informacion proporcionada; el resto se incluye como referencia de categoria y sus celdas quedan sin datos verificables.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso en red de una obra derivada obliga a liberar el codigo fuente bajo la misma licencia. Es un caveat serio para integracion en productos comerciales cerrados.
- Formato propietario MXQv7 y runtime `mobilint`: el artefacto no es portable a PyTorch, ONNX Runtime, TensorRT ni otras herramientas estandar. Si el hardware ARIES-RB no esta disponible, el modelo es inutilizable tal cual.
- Sin informacion de arquitectura interna ni de parametros: no se puede estimar con precision el coste computacional ni comparar directamente con otras variantes de YOLO.
- Riesgo de alucinacion y sesgos: no hay documentacion sobre sesgos del dataset de entrenamiento ni sobre tasas de falsos positivos en dominios fuera de COCO. Como todo detector entrenado en COCO, su rendimiento caera en dominios no representados (imagen medica, satelite, industrial).
- Evaluacion limitada a una sola metrica (mask mAP@50-95) sobre un unico conjunto (COCO val2017). No hay datos de latencia, throughput ni consumo energetico.
- Repositorio con 2 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- La etiqueta `onnx` figura en los tags del repositorio, pero la model card describe un artefacto MXQv7. Conviene verificar que contiene realmente el repositorio antes de asumir compatibilidad con ONNX.
- No se documenta el preprocesado esperado (resolucion de entrada, normalizacion, formato de las mascaras de salida), lo que dificulta una integracion correcta sin consultar el codigo de Mobilint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/YOLO12x-seg
- Repositorio del modelo base (YOLOv12): https://github.com/sunsmarterjie/yolov12
- Carpeta de artefactos y verificacion de release: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/YOLO12x_seg
