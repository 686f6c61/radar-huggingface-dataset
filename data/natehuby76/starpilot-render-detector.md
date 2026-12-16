# Natehuby76/starpilot-render-detector

## Resumen

StarPilot render-object detector es un detector de objetos basado en la arquitectura RTMDet-tiny, desarrollado por Natehuby76 y publicado en Hugging Face bajo el identificador `Natehuby76/starpilot-render-detector`. Su proposito es alimentar la vista 3D de conduccion de StarPilot, un proyecto de asistencia a la conduccion: detecta personas, vehiculos, ciclistas, semaforos, senales de stop e hidrantes en fotogramas RGB de 384x640 para su representacion visual. El modelo es exclusivamente de visualizacion ("display only") y no interviene en ningun control del vehiculo.

El repositorio contiene dos variantes: un modelo fp16 en ONNX (`light1215ft.onnx`) mas una version troceada en cinco pickles compilados con tinygrad para la GPU Snapdragon 845, y una variante int8 cuantizada con QAT exportada como ONNX QDQ (`qat1215_qdq.onnx`). La relevancia actual es limitada pero concreta: es un ejemplo de despliegue de deteccion de objetos en hardware movil de automocion (Snapdragon 845) con un pipeline de destilacion y cuantizacion, aunque el repositorio no tiene descargas ni likes y la variante int8 no se ha probado en vehiculo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMDet-tiny |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp16 y int8 (QDQ, weights int8, activaciones uint8 con rangos aprendidos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp16 e int8 QDQ) y pickles compilados con tinygrad (rev 9d0446a4) |

Otros datos tecnicos: entrada RGB de 384x640 con nombre de tensor `images`; salida fp16 empaquetada de forma 1x5040x16; 6 clases en la variante fp16 (vehicle, person, cyclist, traffic_light, stop_sign, hydrant) y 12 clases en la variante int8.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RTMDet-tiny, un detector de objetos en una etapa de la familia RTMDet. La variante fp16 (`light1215ft`) se entreno con fotogramas de conduccion etiquetados por un modelo profesor ("teacher-labelled driving frames"), destilados a un estudiante y posteriormente afinados en diciembre de 2026. El modelo completo se exporta a ONNX; adicionalmente, la misma red se divide en cinco piezas y se compila con tinygrad (revision 9d0446a4) para la GPU del Snapdragon 845 con `DEV=QCOM` en fp16. Los pickles solo cargan con esa revision exacta de tinygrad y la receta de compilacion fijada.

La variante int8 (`qat1215_qdq`) es un reentrenamiento con cuantizacion consciente del entrenamiento (QAT) sobre `light1214`, con pesos int8, activaciones uint8 y rangos aprendidos, exportada como ONNX QDQ. Los rangos aprendidos son criticos: recalibrar con MinMax simple degrada la mAP de 0.423 a 0.346. No existe todavia version compilada para el DSP de comma, porque requiere herramientas Qualcomm SNPE no disponibles en el proyecto.

## Capacidades

- Deteccion de objetos en fotogramas RGB de conduccion a resolucion fija 384x640.
- Seis clases en la variante fp16: vehiculo, persona, ciclista, semaforo, senal de stop e hidrante.
- Doce clases en la variante int8 QDQ (la model card no detalla cuales son las clases adicionales).
- Inferencia en GPU movil Snapdragon 845 mediante tinygrad (fp16 troceado en 5 pickles).
- Inferencia en CPU o runtime ONNX estandar con el modelo `light1215ft.onnx` o `qat1215_qdq.onnx`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: es un detector de vision puro.
- No hay modo thinking, vision generativa, audio ni capacidades multilingues.

## Casos de uso

- Visualizacion de entorno en un HUD de conduccion: el modelo detecta vehiculos, personas y ciclistas en cada fotograma de 384x640 y los proyecta en una vista 3D del entorno. Es exactamente el proposito declarado del modelo y su uso previsto en StarPilot.
- Render de elementos de trafico en pantalla: los semaforos y senales de stop detectados se dibujan como iconos o marcadores en la interfaz, sin influir en el control del vehiculo.
- Prototipado de sistemas ADAS de solo aviso: al ser Apache 2.0 y ONNX, sirve como base para experimentar con deteccion en hardware movil antes de integrar un modelo de mayor precision.
- Benchmark de despliegue en Snapdragon 845: los pickles tinygrad permiten medir latencia y throughput de RTMDet-tiny en una GPU Adreno 630 con fp16, util para comparar recetas de compilacion.
- Evaluacion de tecnicas de cuantizacion QAT: la comparativa documentada entre fp32 (mAP 0.438/0.309) y QAT int8 (0.423/0.304) frente a MinMax (0.346) lo convierte en un caso de estudio reproducible de calibracion.
- Pipeline de destilacion profesor-estudiante para datos de conduccion: el modelo puede servir como estudiante base para reentrenar con datos propios etiquetados por un detector mayor.
- Deteccion offline en clips de camara de coche: al ser ONNX, se puede ejecutar en CPU con ONNX Runtime para analizar grabaciones y generar anotaciones preliminares.

## Benchmarks y rendimiento

La model card solo reporta mAP de 12 clases sobre dos conjuntos de validacion (conduccion propia y comma5k):

| Modelo | mAP (drives propios) | mAP (comma5k) |
|---|---|---|
| fp32 (referencia light1214) | 0.438 | 0.309 |
| int8 QAT QDQ (qat1215_qdq) | 0.423 | 0.304 |
| int8 con recalibracion MinMax | 0.346 | no disponible |

No se han publicado resultados de benchmarks adicionales (COCO, latencia, throughput) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el repositorio ocupa 0.0 GB y no se indica el numero de parametros; por la arquitectura RTMDet-tiny se espera un modelo pequeno, pero no hay cifra confirmada).
- GPU de destino principal: Snapdragon 845 (Adreno 630) con tinygrad y fp16, mediante los cinco pickles `light1215_384x640_qcom_part00-04.pkl`.
- Ejecucion en CPU o GPU generica: via ONNX Runtime con `light1215ft.onnx` (fp16) o `qat1215_qdq.onnx` (int8).
- Compatibilidad con consumer GPU (RTX 4090, etc.): tecnicamente posible con ONNX Runtime, pero no documentada ni validada.
- Opciones de despliegue: ONNX Runtime, tinygrad (revision fijada 9d0446a4, imprescindible para los pickles). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: no disponibles. La model card no publica tiempos de inferencia en Snapdragon 845 ni en otras plataformas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| StarPilot render-detector | RTMDet-tiny | no disponible | no aplica | mAP 0.423 (int8 QAT, 12 clases, comma5k 0.304) | Apache 2.0 | Hugging Face, 0 descargas |
| RTMDet-tiny oficial (OpenMMLab) | RTMDet-tiny | ~4.8 M (referencia publica) | no aplica | COCO mAP ~41.1 (referencia publica) | Apache 2.0 | MMDetection, ampliamente usado |
| YOLOv8n | YOLOv8 nano | ~3.2 M (referencia publica) | no aplica | COCO mAP ~37.3 (referencia publica) | AGPL-3.0 | Ultralytics |

Nota: los datos de RTMDet-tiny oficial y YOLOv8n son referencias publicas de sus respectivos proyectos, no cifras verificadas en esta ficha. La comparativa directa de rendimiento no es posible porque el modelo de StarPilot se evalua sobre clases y conjuntos propios (drives propios y comma5k), no sobre COCO.

## Limitaciones y advertencias

- Modelo de visualizacion: la model card indica explicitamente que es "display only" y nunca toca los controles del vehiculo. No debe usarse para toma de decisiones de conduccion.
- La variante int8 QDQ no se ha ejecutado en un coche ni tiene version compilada para el DSP de comma; requiere herramientas Qualcomm SNPE no disponibles.
- Los pickles tinygrad solo cargan con la revision exacta 9d0446a4 y la receta de compilacion fijada; cualquier cambio de version rompe la carga.
- La recalibracion con MinMax simple degrada la mAP de 0.423 a 0.346; es obligatorio conservar los rangos aprendidos.
- El repositorio tiene 0 descargas y 0 likes, y no se indica el numero de parametros ni la composicion del dataset de entrenamiento.
- La resolucion de entrada esta fijada a 384x640; no se documenta soporte para otras resoluciones.
- No hay informacion sobre sesgos, dominios de conduccion cubiertos (pais, condiciones meteorologicas, iluminacion) ni rendimiento en escenarios no vistos.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el autor no ofrece garantias ni soporte.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos: la mAP de 0.423 en 12 clases indica una precision moderada, insuficiente para aplicaciones criticas de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Natehuby76/starpilot-render-detector
- Repositorio StarPilot (mencionado en la model card, commit 86cf2ec6c y posteriores, ruta `starpilot/assets/render_objects`): no se proporciona URL en la informacion disponible.
- Tinygrad (revision 9d0446a4, dependencia de los pickles): no se proporciona URL en la informacion disponible.
