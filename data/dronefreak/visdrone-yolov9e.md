# dronefreak/visdrone-yolov9e

## Resumen
`dronefreak/visdrone-yolov9e` es un modelo de deteccion de objetos en imagenes aereas obtenido por ajuste fino (*fine-tuning*) de Ultralytics/YOLOv9 en su variante extendida (YOLOv9e) sobre el conjunto de datos VisDrone2019-DET. Lo publica el usuario `dronefreak` (Saumya Kumaar Saksena), autor del repositorio VisDrone Dataset Python Toolkit, y esta pensado para detectar categorias propias de escenas captadas desde drones: peatones, personas, bicicletas, coches, furgonetas, camiones, triciclos, autobuses y motos.

El modelo tiene 58,25 millones de parametros, se distribuye en formato safetensors/PyTorch compatible con la libreria Ultralytics y requiere 193,0 GFLOPs segun la model card. La arquitectura es una red neuronal convolucional de la familia YOLOv9, con 10 clases de salida, entrenada durante 300 epocas con el pipeline propio del autor (no con la receta DetectionBench), lo que condiciona la comparabilidad con otros modelos de su zoo.

Es relevante porque ofrece un punto de partida listo para usar en tareas de vision aerea con un mAP@50 de 40,02 en el split de test, pero con dos advertencias criticas: la licencia declarada en el repositorio es AGPL-3.0 y el dataset VisDrone original se distribuye bajo CC BY-NC-SA 3.0, por lo que su uso en produccion comercial debe evaluarse juridicamente con atencion. El numero de descargas (413) y los 4 likes indican un modelo de nicho, no un estandar consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9e (CNN de deteccion, familia Ultralytics/YOLOv9) |
| Parametros totales | 58.254.769 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; la model card indica inferencia a 1280 px en la comparativa de latencia) |
| Tipos de cuantizacion | No disponible (pesos en `best.pt`, formato PyTorch/safetensors) |
| Idiomas soportados | No disponible (modelo de vision, sin texto) |
| Licencia | agpl-3.0 (dataset VisDrone original: CC BY-NC-SA 3.0) |
| Formato de pesos | PyTorch en `.pt` y safetensors (`best.pt`) |
| Tarea | object-detection |
| Dataset de entrenamiento | Voxel51/VisDrone2019-DET |
| Clases | 10: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor |
| Epocas de entrenamiento | 300 |
| Coste computacional | 193,0 GFLOPs |
| Libreria | ultralytics |

## Arquitectura y entrenamiento
YOLOv9e es la variante mas grande de la familia YOLOv9 de Ultralytics, una red de deteccion one-stage de tipo convolutional con cuello de botella y cabeceras de prediccion multi-escala. En la familia YOLOv9 se introduce el concepto de Programmable Gradient Information (PGI) y el bloque GELAN, orientado a mitigar la perdida de informacion en la propagacion de gradientes, si bien la model card de este ajuste no detalla la configuracion exacta empleada. El autor evalua el modelo a 1280 px en su comparativa de latencia, lo que indica que el tamano de entrada habitual en su receta es resolucion alta, coherente con la necesidad de detectar objetos pequenos en imagenes aereas.

El ajuste fino se ha realizado durante 300 epocas sobre VisDrone2019-DET, un conjunto de imagenes capturadas desde drones con anotaciones densas de trafico urbano y peatonal en 10 clases. El autor indica explicitamente que el entrenamiento se ha hecho con su VisDrone Dataset Python Toolkit y no con la receta DetectionBench usada en el resto de modelos de su zoo, de modo que los resultados no son directamente comparables con esa tabla. No se detalla el numero total de tokens ni la composicion exacta del split, ni si hubo tecnicas de aumento de datos, DPO o RLHF (no aplicables en un detector). La evaluacion de test se realizo con el mismo toolkit.

## Capacidades
- Deteccion de objetos en imagenes aereas captadas por drones en 10 clases de trafico y viandantes.
- Localizacion por cajas delimitadoras con puntuaciones de confianza; la integracion con la API de Ultralytics permite ajustar el umbral `conf` en inferencia.
- Inferencia en imagen individual o por lotes via `YOLO(...).predict(...)`, con visualizacion directa de resultados.
- Rendimiento especialmente fuerte en vehiculos: `car` (78,42 mAP@50) y `bus` (62,55 mAP@50) son las clases mejor resueltas.
- Capacidades multi-escala inherentes a la arquitectura YOLO, aunque con degradacion documentada en objetos de pocos pixeles.
- No soporta texto, generacion, tool calling, agentes, vision-lenguaje, audio ni razonamiento multi-paso: es un detector puro.

## Casos de uso
- **Analisis de trafico aereo en escenas urbanas**: aplicar el modelo sobre fotogramas capturados por dron para contar vehiculos por clase (coches, autobuses, camiones), usando el `bus` y `car` como categorias de mayor fiabilidad dado su rendimiento por clase.
- **Monitorizacion de afluencia peatonal en eventos**: detectar `pedestrian` y `people` en imagenes aereas de 1280 px; conviene acompañarlo de umbrales de confianza conservadores y revision humana por el mAP@50-95 bajo de estas clases (15,0 y 6,85 respectivamente).
- **Vigilancia de aparcamientos y vias rapidas desde drones**: combinar la deteccion con un pipeline de seguimiento (por ejemplo, ByteTrack) para estimar ocupacion o trayectorias; la clase `car` con 78,42 mAP@50 lo hace adecuado para este escenario.
- **Auditoria de sistemas de deteccion alternativos**: utilizar este modelo como baseline AGPL-3.0 para comparar frente a modelos del zoo de VisDrone del autor en el mismo dataset, recordando que la receta de entrenamiento es distinta (toolkit propio vs DetectionBench).
- **Prototipado en investigacion academica sobre deteccion aerea**: servir como punto de partida reproducible con `ultralytics` para experimentos de ajuste fino adicional o para validar tecnicas de aumento de datos con el VisDrone Dataset Python Toolkit.
- **Generacion de pseudo-etiquetas para datasets propios**: usar las detecciones con umbral alto de confianza como etiquetas preliminares de imagenes aereas sin anotar, con revision manual posterior, siempre dentro del marco no comercial impuesto por el dataset.
- **Integracion en pipelines de vision con Ultralytics**: desplegar mediante `model.predict()` en scripts Python o en el ecosistema Ultralytics (exportacion a ONNX, TensorRT, etc., sujeto a soporte de la propia libreria) para alimentar procesos de conteo o analitica.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de VisDrone-DET, evaluados con el VisDrone Dataset Python Toolkit (no verificados, `verified: false`):

| Metrica | Valor |
|---|---:|
| mAP@50 | 40,02 |
| mAP@50-95 | 23,73 |
| Precision | 54,78 |
| Recall | 42,42 |
| Parametros | 58,2 M |
| FLOPs | 193,0 B |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 78,42 | 51,15 |
| bus | 62,55 | 45,45 |
| truck | 52,54 | 35,55 |
| van | 43,86 | 30,07 |
| motor | 41,46 | 17,40 |
| pedestrian | 36,05 | 15,00 |
| tricycle | 26,32 | 14,91 |
| awning-tricycle | 22,21 | 13,20 |
| people | 19,34 | 6,85 |
| bicycle | 17,42 | 7,73 |

El autor advierte que este modelo no es directamente comparable con la tabla de su zoo de VisDrone, porque ese zoo usa la receta DetectionBench y este ajuste se entreno con el VisDrone Dataset Python Toolkit. A modo de referencia, en ese zoo los mAP@50 van desde 37,92 (RF-DETR Nano) hasta 49,11 (YOLO26m), con latencias TensorRT bf16 medidas en una RTX 4070 SUPER (batch 1, red sin NMS, YOLO a 1280 px y RF-DETR a 640 px). Es decir, el mAP@50 de 40,02 colocaria a este modelo por debajo de la mayoria de las variantes medias y grandes de ese zoo, aunque la diferencia de receta impide una comparacion rigurosa.

## Requisitos de hardware
- **VRAM estimada**: no disponible en la model card. Con 58,25 M de parametros en precision fp32, el peso ronda los 233 MB; en fp16/bf16, unos 117 MB. El repo completo ocupa 0,3 GB. La VRAM real de inferencia depende del tamano de imagen (1280 px en la comparativa del autor) y del batch, y no se ha publicado una cifra concreta.
- **GPU recomendadas**: no disponible como recomendacion explicita del autor. En su comparativa de latencia usa una RTX 4070 SUPER con TensorRT bf16 a batch 1.
- **Cabida en GPU de consumo**: por tamano de parametros y coste computacional (193,0 GFLOPs), es plausible que quepa en GPU de consumo modernas, pero no hay medida publicada especifica para este checkpoint.
- **Opciones de despliegue**: libreria `ultralytics` (via `YOLO(...).predict(...)`); exportacion a otros formatos soportados por Ultralytics (ONNX, TensorRT, etc.) no esta documentada en la model card pero el autor emplea TensorRT bf16 en sus mediciones de latencia.
- **Latencia y throughput**: no se publican latencias especificas para este checkpoint. El zoo de referencia del autor mide latencias TensorRT bf16 (batch 1, RTX 4070 SUPER, red sin NMS) de entre 1,18 ms y 7,75 ms para modelos YOLO, pero son medidas de otros modelos y otras recetas.

## Comparativa con modelos similares

La model card incluye un zoo VisDrone del mismo autor, con receta DetectionBench, que se puede usar como referencia aunque el autor advierte explicitamente que no es directamente comparable con este checkpoint. Se muestran las variantes mas cercanas por tamano o relevancia:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Receta |
|---|---:|---:|---:|---:|---:|---|
| visdrone-yolov9e (este modelo) | 40,02 | 23,73 | 54,78 | 42,42 | No medida | VisDrone Dataset Python Toolkit |
| YOLOv9m (zoo) | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 | DetectionBench |
| YOLO26m (zoo) | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 | DetectionBench |
| YOLO11m (zoo) | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 | DetectionBench |
| RF-DETR Medium (zoo) | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 | DetectionBench |
| YOLOv9t (zoo) | 40,67 | 23,73 | 52,84 | 41,78 | 1,95 | DetectionBench |

Lectura: comparado con las variantes medias del zoo (YOLOv9m, YOLO26m, YOLO11m), este YOLOv9e ajustado con el toolkit obtiene mAP mas bajos, pero la diferencia de receta de entrenamiento impide atribuir la brecha al modelo. Frente a modelos pequenos como YOLOv9t el mAP@50 es ligeramente inferior (40,02 vs 40,67) con un coste de FLOPs mucho mayor (193,0 B). La licencia AGPL-3.0 y la restriccion CC BY-NC-SA del dataset son un factor diferencial frente a modelos entrenados con datasets permisivos.

## Limitaciones y advertencias
- **Licencia y uso comercial**: el repositorio se distribuye bajo AGPL-3.0. Ademas, el autor advierte de que VisDrone se publica bajo CC BY-NC-SA 3.0 (uso no comercial e investigacion unicamente), y que esa restriccion se extiende a cualquier modelo entrenado con el dataset. Cualquier uso comercial debe revisarse legalmente antes de desplegar.
- **Degradacion documentada en escenas dificiles**: el autor lista explicitamente multitudes extremadamente densas, oclusiones fuertes, desenfoque de movimiento severo, objetos muy pequenos de solo unos pixeles y luz nocturna o baja iluminacion.
- **Rendimiento desigual por clase**: `bicycle` (17,42 mAP@50), `people` (19,34), `awning-tricycle` (22,21) y `tricycle` (26,32) son clases con rendimiento bajo en comparacion con `car` (78,42) y `bus` (62,55). Un sistema en produccion que dependa de esas clases necesitara revision manual o umbrales especificos.
- **mAP@50-95 bajo a nivel global** (23,73): indica que las cajas localizadas no son muy precisas, algo relevante si la aplicacion requiere localizacion fina (por ejemplo, conteo o seguimiento).
- **No comparabilidad con el zoo**: el propio autor indica que su receta no es la misma que la del zoo relativamente comparable; no usar este checkpoint como sustituto directo de un YOLO del zoo sin revalidar.
- **Sesgos**: el modelo se entrena en escenas aereas de VisDrone, que tienen una distribucion geografica, condiciones de iluminacion y tipos de trafico concretos; es esperable un peor comportamiento fuera de ese dominio. No hay analisis de sesgos publicado en la model card.
- **Riesgo de alucinacion**: en deteccion, se traduce en falsos positivos y clasificaciones erroneas; la precision global de 54,78 y un recall de 42,42 indican un margen amplio de error. No es un modelo para decisiones autonomas sin supervision humana.
- **Tamano de entrada**: la referencia del autor es 1280 px para YOLO; probar resoluciones diferentes sin revalidar el rendimiento no es recomendable.
- **Modelo de nicho**: 413 descargas y 4 likes en el Hub; no hay evidencia de mantenimiento activo ni de una comunidad amplia.

## Enlaces
- Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov9e
- VisDrone Dataset Python Toolkit: https://github.com/dronefreak/VisDrone-dataset-python-toolkit
- Modelo base (Ultralytics/YOLOv9): https://huggingface.co/Ultralytics/YOLOv9
- Dataset VisDrone2019-DET en Voxel51: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Paper VisDrone ("Vision Meets Drones: A Challenge", Zhu et al., IJCV 2021): no se ha incluido URL en la model card; se cita en formato BibTeX en la propia model card.
- Toolkit (BibTeX): Saksena, Saumya Kumaar. *VisDrone Detection Toolkit: Modern PyTorch Implementation for Aerial Object Detection*, v2.0.0, 2025 — https://github.com/dronefreak/VisDrone-dataset-python-toolkit
