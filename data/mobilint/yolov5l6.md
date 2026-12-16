# mobilint/YOLOv5l6

## Resumen

YOLOv5l6 es un modelo de deteccion de objetos de la familia YOLOv5 de Ultralytics, en su variante "large" con cabeza P6 (resolucion de entrada ampliada). Este repositorio, publicado por Mobilint, no contiene los pesos originales en PyTorch, sino una version cuantizada y compilada en formato MXQv7 (MXQ) destinada a la aceleracion en hardware Aries-RB de Mobilint, junto con artefactos ONNX. El modelo base es `Ultralytics/YOLOv5`.

La relevancia de esta ficha es practica: permite desplegar un detector YOLOv5l6 ya calibrado y verificado sobre el conjunto COCO val2017 (5000 imagenes), con una metrica publicada de mAP@0.5:0.95 de 0,52933 y una retencion del 99,16 % respecto al modelo de referencia. Es un artefacto orientado a inferencia en produccion sobre el acelerador Aries-RB, no un checkpoint para reentrenamiento.

El repositorio ocupa 1,2 GB e incluye el fichero MXQ en `aries-rb/` (80 527 912 bytes, SHA-256 `ad96a866...ee0f75`), con soporte para los modos de nucleo `single`, `multi`, `global4` y `global8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN detectora de un solo paso, familia YOLOv5 (variante l6, cabeza P6) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | cuantizacion propia del formato MXQv7 para Aries-RB; no se detallan esquemas (INT8/INT16) en la informacion disponible |
| Idiomas soportados | no aplica (deteccion de objetos sobre imagenes) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (MXQ) y ONNX |
| Tamano del repositorio | 1,2 GB |
| Tamano del fichero MXQ | 80 527 912 bytes |
| Modos de nucleo soportados | single, multi, global4, global8 |
| Modelo base | Ultralytics/YOLOv5 |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

YOLOv5l6 es una red convolucional de deteccion en una sola etapa. La variante "l" corresponde al mayor ancho y profundidad de la familia YOLOv5, y el sufijo "6" indica el uso de una cabeza de deteccion P6, pensada para objetos de mayor tamano y resoluciones de entrada superiores (tipicamente 1280 px en lugar de 640 px). La arquitectura emplea un backbone CSPDarknet con modulos C3, un cuello PANet/FPN para fusion multi-escala y una cabeza de prediccion anclada con asignacion dinamica de etiquetas durante el entrenamiento.

El entrenamiento original corresponde a Ultralytics sobre el conjunto COCO; en esta ficha no se dispone del numero de tokens, composicion del dataset ni detalles de aumento de datos, al no tratarse de un modelo de lenguaje. Lo que si documenta el autor es el proceso de cuantizacion y compilacion: el modelo se convierte a MXQv7 mediante la toolchain de Mobilint (hash `2ce0bc8a4676`) y se valida con el release check 1.5.1 (run `20261205T091501Z-92cdb63f`) sobre COCO val2017 completo. La retencion de precision tras la cuantizacion es del 99,16 % en mAP@0.5:0.95, lo que indica una perdida minima respecto al modelo flotante de referencia.

## Capacidades

- Deteccion de objetos en imagenes con cajas delimitadoras (bounding boxes) y clases COCO.
- Inferencia sobre imagenes de resolucion elevada gracias a la cabeza P6 de la variante l6.
- Ejecucion en cuatro modos de nucleo (`single`, `multi`, `global4`, `global8`) que permiten ajustar el reparto de trabajo en el acelerador Aries-RB.
- Exportacion a ONNX ademas del formato nativo MXQv7.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling, agentes ni capacidades multilingues: es exclusivamente un detector de objetos.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Vigilancia y analitica de video en tiempo real: el modelo puede procesar fotogramas de camaras IP y emitir detecciones de personas, vehiculos y objetos COCO; su compilacion para Aries-RB reduce la latencia frente a inferencia en CPU y permite desplegar en dispositivos de borde.
- Control de aforo y conteo de personas: la cabeza P6 y la resolucion ampliada mejoran la deteccion de objetos pequenos en escenas con muchas personas, util para conteo en comercios o transporte publico.
- Inspeccion industrial y deteccion de defectos: reentrenando o adaptando la salida sobre clases propias (si la licencia y el flujo lo permiten) se puede usar para localizar piezas o anomalias en lineas de produccion; el formato MXQ acelera la inferencia en el acelerador.
- Sistemas de asistencia a la conduccion (ADAS) en prototipos: deteccion de vehiculos, peatones y senales en imagenes de camara, con la ventaja de un modelo compacto (80 MB en MXQ) apto para hardware embebido.
- Analisis de imagenes de dron o satelite: la variante l6 con entrada de mayor resolucion es adecuada para detectar objetos pequenos en vistas aereas, como vehiculos o infraestructuras.
- Automatizacion de inventario y logistica: deteccion de cajas, palets y productos en imagenes de almacen, integrable en pipelines de vision con salida en bounding boxes para sistemas de gestion.
- Procesamiento por lotes en servidor: con los modos `multi` y `global4`/`global8` se puede paralelizar la inferencia sobre lotes de imagenes en el acelerador Aries-RB para tareas de etiquetado o auditoria offline.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del release check 1.5.1 sobre COCO val2017 (5000 muestras):

| Metrica | Valor |
|---|---|
| mAP@0.5:0.95 (COCO val2017) | 0,52933 |
| Retencion de mAP@0.5:0.95 tras cuantizacion | 99,16 % |
| Protocolo | coco/coco-bbox-map@1 |
| Conjunto de evaluacion | coco/val2017/all |
| Muestras | 5000 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales (mAP@0.5, latencia, throughput).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el fichero MXQ ocupa 80,5 MB, por lo que el modelo cuantizado es muy ligero en memoria.
- GPU recomendadas: el artefacto esta compilado para el acelerador Aries-RB de Mobilint; no se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: no disponible; al estar orientado a Aries-RB, la ejecucion en GPU consumer requeriria usar la version ONNX o los pesos originales de Ultralytics, no el MXQ.
- Opciones de despliegue: runtime de Mobilint para MXQv7 (libreria `mobilint`), y ONNX Runtime o TensorRT si se parte del artefacto ONNX incluido.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv5l6 (este repo, MXQ) | no disponible | no aplica | mAP@0.5:0.95 = 0,52933 en COCO val2017 | GPL-3.0 | Hugging Face (mobilint/YOLOv5l6) |
| YOLOv5l6 original (Ultralytics) | no disponible en esta ficha | no aplica | referencia de la que deriva la retencion del 99,16 % | GPL-3.0 | GitHub Ultralytics |
| YOLOv8l / YOLO11l | no disponible en esta ficha | no aplica | no disponible | GPL-3.0 (AGPL-3.0 en Ultralytics reciente) | Ultralytics |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial en productos propietarios puede verse condicionado por las obligaciones de copyleft; conviene revisar el cumplimiento antes de integrarlo en un producto cerrado.
- El artefacto MXQv7 esta compilado especificamente para el acelerador Aries-RB; no es portable a otras GPU sin recompilar o usar el ONNX.
- Al ser un modelo cuantizado, puede perder precision en escenas con objetos muy pequenos, oclusiones severas o condiciones de iluminacion adversas; la retencion del 99,16 % es global y no garantiza el mismo comportamiento por clase.
- Solo detecta las clases del conjunto COCO; no cubre clases personalizadas sin reentrenamiento o adaptacion.
- Riesgo de falsos positivos y falsos negativos en escenas densas o con objetos atipicos, comun en detectores de una etapa.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento multi-paso.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- La informacion disponible no detalla el esquema exacto de cuantizacion (bits, calibracion) ni el hardware minimo requerido.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv5l6
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/YOLOv5l6
- Codigo fuente de YOLOv5 (Ultralytics): https://github.com/ultralytics/yolov5
