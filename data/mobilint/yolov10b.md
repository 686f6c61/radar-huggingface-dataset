# mobilint/YOLOv10b

## Resumen

YOLOv10b es un detector de objetos de la familia YOLOv10 (Ultralytics) publicado por Mobilint en formato ONNX/MXQ bajo el identificador `mobilint/YOLOv10b`. Se trata de una conversión cuantizada del modelo base `jameslahm/yolov10b`, empaquetada para el runtime `mobilint` y orientada a las NPU Aries de Mobilint. El repositorio ocupa 0,3 GB y el artefacto principal (`aries-rb/`) es un fichero MXQv7 de 22.322.998 bytes.

El problema que resuelve es la ejecución de detección de objetos con baja latencia sobre aceleradores dedicados: el modelo se compila con el esquema de inferencia `all` y admite cuatro modos de núcleo (`single`, `multi`, `global4`, `global8`), lo que permite repartir la carga entre distintos números de unidades de cómputo. La relevancia actual reside en que el autor publica resultados verificables de su *release check*: mAP@0,5:0,95 de 0,51675 sobre COCO val2017 (5000 muestras), con una retención del 99,18 % respecto al modelo de referencia.

La model card es puramente técnica y orientada a la reproducibilidad (hashes, run_id, toolchain, identidad del conjunto de evaluación); no aporta información sobre entrenamiento, datos ni licencias más allá de AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLOv10 (familia convolucional de una etapa, variante "b"); no disponible el detalle de bloques en la informacion proporcionada |
| Parametros totales | No disponible de forma explicita (el artefacto cuantizado MXQv7 ocupa 22.322.998 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no lingüistico) |
| Tipos de cuantizacion | Modelo cuantizado (relacion `base_model_relation: quantized` respecto a `jameslahm/yolov10b`); no se especifica esquema (INT8/INT4) ni bit-width en la informacion proporcionada |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (ONNX, tag `onnx`; carpeta `aries-rb/` con el MXQ) |

Datos adicionales relevantes:

| Parametro | Valor |
|---|---|
| Libreria | `mobilint` |
| Pipeline | `object-detection` |
| Modos de core soportados | `single`, `multi`, `global4`, `global8` |
| Esquema de inferencia en compilacion | `all` |
| SHA-256 del artefacto | `6e2809b3362c348ce52d9c988e8be45ff0ebaca576883a0ba57cd3496002db3d` |
| Release check | 1.5.1, run `20261205T091500Z-108a3767`, toolchain `2ce0bc8a4676` |
| Tamano del repo | 0,3 GB |
| Descargas / likes | 74 / 0 |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLOv10 variante `b`, cita directa del repositorio de Ultralytics (`https://github.com/ultralytics/ultralytics`). La model card no detalla capas, bloques ni número de parámetros; únicamente indica que este repositorio distribuye una versión cuantizada del modelo `jameslahm/yolov10b` para el runtime de Mobilint y compilada para la NPU Aries con cuatro modos de ejecución (un core, modo multi, y modos globales de agregación 4 y 8).

No hay información sobre el proceso de entrenamiento en la model card: ni número de tokens o imágenes, ni composición del dataset, ni técnicas de post-entrenamiento. Lo único cuantificable es la evaluación posterior a la conversión: sobre COCO val2017 completo (5000 muestras, protocolo `coco/coco-bbox-map@1`) se obtiene mAP@0,5:0,95 = 0,51675, con una retención del 99,18 % frente al modelo de referencia, lo que sugiere una pérdida de precisión muy contenida durante la cuantización y compilación.

## Capacidades

- Detección de objetos por cajas delimitadoras (bounding boxes) en imágenes: salida con etiquetas de clase y cajas.
- Inferencia compilada para NPU Aries de Mobilint con esquema `all` (todos los núcleos disponibles).
- Ejecución configurable en cuatro modos de core (`single`, `multi`, `global4`, `global8`) para ajustar paralelismo y rendimiento.
- Pesos en formato MXQv7 consumibles por la librería `mobilint`; el artefacto incluye SHA-256 y metadatos de reproducibilidad (run_id, toolchain).
- No soporta generación de texto, razonamiento, tool calling, agentes, capacidades multilingües ni modo de razonamiento extendido: es exclusivamente un modelo de vision con salida de detección.

## Casos de uso

- Detección de personas y objetos en cámaras de vigilancia urbana en el borde: el modelo puede ejecutarse en la NPU Aries con el modo de core adecuado al presupuesto térmico del dispositivo y devolver cajas por fotograma, manteniendo un mAP@0,5:0,95 de 0,516 sobre COCO.
- Control de calidad industrial en línea de producción: con un motor de detección de cajas, el modelo inspecciona piezas en movimiento para localizar defectos localizados; el modo `single` permite un consumo mínimo cuando la cadencia de la línea no exige paralelismo.
- Recuento y localización de vehículos en parking o tráfico: la detección por cajas es el primer eslabón de un pipeline de seguimiento (tracking) y análisis de ocupación; la cuantización reduce el coste de despliegue en múltiples cámaras.
- Automatización de inventario en retail o almacén: localizar productos en estanterías a partir de imágenes capturadas por dispositivos portátiles, usando el formato MXQv7 dentro del runtime nativo del dispositivo para evitar dependencias de servidores externos.
- Robótica móvil con percepción embarcada: detección de obstáculos y objetos operables con una huella de memoria reducida (22,3 MB de artefacto cuantizado), lo que permite reservar el resto de la memoria a planificación y control.
- Validación y benchmarking de despliegues en hardware Aries: el modelo sirve como referencia reproducible (hash, run_id, protocolo `coco/coco-bbox-map@1`) para comparar rendimiento entre modos de core y versiones de toolchain antes de poner en producción otro detector.

## Benchmarks y rendimiento

Datos publicados en la model card (release check 1.5.1, run `20261205T091500Z-108a3767`):

| Benchmark | Dataset | Muestras | Metrica | Resultado |
|---|---|---|---|---|
| COCO bbox mAP@0,5:0,95 | coco/val2017/all | 5000 | mAP50_95 | 0,51675 |
| Retencion de precision | coco/val2017/all | 5000 | Porcentaje respecto al modelo de referencia | 99,18 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo mAP50 aislado, latencias o comparaciones con otros modelos) en la informacion disponible. Tampoco se aportan numeros de rendimiento de la familia YOLOv10b en su version sin cuantizar dentro de este repositorio.

## Requisitos de hardware

- Inferencia en NPU Aries de Mobilint: es el destino declarado del artefacto (`aries-rb/`, librería `mobilint`). No hay datos de VRAM ni de memoria de dispositivo consumida más allá del tamaño del fichero MXQv7 (22.322.998 bytes).
- GPU convencionales (A100, H100, RTX 4090, etc.): no disponible. La model card no documenta ejecución con PyTorch, CUDA, TensorRT ni vLLM.
- Cabida en GPU de consumo: no disponible; el formato entregado (MXQv7 para el runtime `mobilint`) no es directamente desplegable en GPU de consumo por lo indicado en la informacion proporcionada.
- Opciones de despliegue: runtime `mobilint` con la carpeta `aries-rb/` y sus cuatro modos de core (`single`, `multi`, `global4`, `global8`). No se indica soporte de llama.cpp, Ollama, TGI ni vLLM (son stacks de LLM, no aplicables aquí).
- Latencia y throughput estimados: no disponibles. La model card solo reporta precisión (mAP), no tiempos de ejecución ni FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/YOLOv10b` (esta ficha) | No disponible (artefacto MXQ 22,3 MB) | No aplica | mAP@0,5:0,95 0,51675 en COCO val2017 | AGPL-3.0 | ONNX/MXQv7 para runtime `mobilint` |
| `jameslahm/yolov10b` (modelo base) | No disponible en la informacion proporcionada | No aplica | No disponible en la informacion; retencion medida 99,18 % | No disponible en la informacion | Pesos originales de YOLOv10b |
| YOLOv10 variantes `n`/`s`/`m`/`l`/`x` (Ultralytics) | No disponible en la informacion proporcionada | No aplica | No disponible en la informacion | No disponible en la informacion | Repositorio Ultralytics |

No se dispone de datos verificados de benchmarks de terceros para construir una comparativa numérica más amplia; la tabla se limita a lo documentado en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft en red; el uso en productos o servicios expuestos por red exige analizar la distribución del código fuente derivado. No es apta para integración propietaria sin revisión legal.
- Es un modelo de visión con salida de cajas: no genera texto, no admite diálogo ni razonamiento simbólico, y no tiene soporte de idiomas.
- Riesgo de errores de detección inherente a la familia YOLO: falsos positivos y negativos en objetos pequeños, ocluidos o con clases poco representadas en COCO; el mAP de 0,516 indica margen amplio de error en escenarios no vistos.
- La cuantización introdujo una pérdida del 0,82 % de precisión frente al modelo de referencia; si la aplicación exige máxima fidelidad, debe evaluarse el modelo original sin cuantizar.
- Toda la reproducibilidad depende de la toolchain y del hardware Aries: los resultados citados (run_id `20261205T091500Z-108a3767`, toolchain `2ce0bc8a4676`, release 1.5.1) no son necesariamente trasladables a otras versiones del runtime o a otro hardware.
- No hay información sobre sesgos del dataset de entrenamiento; COCO presenta sesgos conocidos en clase y contexto geográfico que se trasladan al detector.
- El repositorio no incluye documentación de integración (API, pre/post-proceso, normalización de entradas); hay que consultar el runtime `mobilint` y el repositorio `mblt-model-arxiv`.
- Versión de modelo: variante `b` y `baseline` dentro de la release 1.5.1; no se garantiza compatibilidad con futuras releases del runtime.
- Pese a la falta de descargas (74) y likes (0), no debe asumirse obsolescencia: el artefacto se actualizó en diciembre de 2026 con un release check verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/YOLOv10b
- Modelo base: https://huggingface.co/jameslahm/yolov10b
- Repositorio Ultralytics (fuente citada): https://github.com/ultralytics/ultralytics
- Carpeta del artefacto en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/YOLOv10b
- Organización Mobilint en Hugging Face: https://huggingface.co/mobilint
