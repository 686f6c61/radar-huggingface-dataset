# JustViping/team-qh-005-wathba-yolov8n-pose

## Resumen

Wathba YOLOv8n-pose es un ajuste fino del detector de pose YOLOv8n-pose de Ultralytics, desarrollado por el equipo JustViping para el prototipo de fisioterapia Wathba durante el hackathon Qai × Hugging Face celebrado en Doha en noviembre de 2026. El modelo parte de Xenova/yolov8n-pose y se especializa en la detección de personas y la estimación de puntos clave corporales en fotografías reales de ejercicio, con especial énfasis en la precisión de las articulaciones de la pierna (cadera, rodilla y tobillo), que son las relevantes para evaluar la calidad de movimientos como la sentadilla.

El problema que aborda es concreto: en la aplicación Wathba, este modelo se encarga de localizar y seleccionar a la persona en la imagen y de actuar como respaldo del rastreador principal MoveNet, que sigue realizando el seguimiento continuo. El ajuste busca mejorar la detección de personas y la usabilidad de las articulaciones de la pierna en fotogramas de ejercicio real, un escenario donde el modelo base rendía peor.

Se distribuye en formato Ultralytics (`best.pt`) y en exportaciones ONNX para navegador (`model.onnx` y `model_quantized.onnx`), con una salida `output0` de forma `[1, 56, 8400]` idéntica a la del modelo que la aplicación ya utilizaba, lo que permite un intercambio directo sin cambios en el pipeline. Es relevante ahora porque demuestra un ciclo completo de ajuste fino, evaluación con regla de aceptación predefinida y despliegue en navegador sobre un caso de uso sanitario, aunque el propio autor advierte que no es un dispositivo médico ni está validado clínicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n-pose (detector de pose de una etapa, familia Ultralytics YOLOv8, variante nano) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen redimensionada a 640×640) |
| Tipos de cuantizacion | Exportación ONNX cuantizada (`model_quantized.onnx`) además de pesos completos; no se detallan los esquemas de cuantización empleados |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 (pesos, heredada de Ultralytics YOLOv8); datos de entrenamiento MPII solo para investigación, sin uso comercial |
| Formato de pesos | `best.pt` (Ultralytics) y `model.onnx` / `model_quantized.onnx` (ONNX) |

## Arquitectura y entrenamiento

El modelo es un YOLOv8n-pose, un detector de pose de una sola etapa de la familia YOLOv8 de Ultralytics en su variante nano. La salida mantiene la forma `[1, 56, 8400]`, es decir, 56 canales por candidato (4 de caja delimitadora, 1 de confianza de persona y 51 correspondientes a 17 puntos clave con sus coordenadas y confianza), sobre 8400 predicciones candidatas, lo que confirma que la cabeza de detección y el esquema de puntos clave son los estándar de YOLOv8-pose. La entrada se estira a 640×640 para coincidir con el procesamiento del navegador en la aplicación Wathba.

El ajuste fino se realizó sobre 1.264 fotos de entrenamiento y 150 de validación extraídas de la categoría "conditioning exercise" del dataset MPII Human Pose. Las actividades de validación (ejercicio en casa y pilates) se reservaron por tipo, de modo que la evaluación mide generalización a tipos de actividad no vistos. Como preparación, las imágenes se estiraron a 640×640 y las personas sin etiquetar se enmascararon usando el modelo anterior para localizarlas. El entrenamiento consistió en 50 épocas sobre una instancia `a10g-small`, con optimizador AdamW, tasa de aprendizaje 0,0008 y backbone congelado (`freeze=10`). La regla de aceptación se escribió en `pass_rule.json` antes de iniciar el entrenamiento y el modelo la superó. No se menciona uso de RLHF ni DPO, algo esperable en un modelo de visión.

## Capacidades

- Detección de personas en imágenes: localiza y selecciona a la persona principal en fotografías de ejercicio.
- Estimación de pose con 17 puntos clave estándar de YOLOv8-pose, con atención especial a cadera, rodilla y tobillo.
- Detección de múltiples personas por imagen (la evaluación cubre 436 personas en 328 fotos).
- Exportación a ONNX para inferencia en navegador, incluida una variante cuantizada.
- Ejecución en CPU con un coste de aproximadamente 100 ms por imagen según la model card.
- Actúa como respaldo del rastreador principal MoveNet en la aplicación Wathba.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Corrección de postura en ejercicios de fisioterapia: el modelo localiza a la persona y estima cadera, rodilla y tobillo para calcular ángulos articulares y evaluar la calidad de una sentadilla o un estiramiento; su mejora de +4,9 puntos en PCKh@0.5 para estas articulaciones lo hace adecuado para este fin dentro de la aplicación Wathba.
- Aplicaciones web de ejercicio en el navegador: al distribuirse como ONNX cuantizado con la misma forma de salida que el modelo anterior, puede sustituir al detector existente sin modificar el pipeline de inferencia del cliente.
- Seguimiento de repeticiones en vídeo: en los clips de sentadilla del propio equipo (1.401 fotogramas) el modelo rastreó a la persona en el 98,4 % de los fotogramas con el motor de seguimiento normal de la aplicación, lo que permite contar repeticiones de forma automática.
- Detección de presencia de persona como paso previo: sirve para decidir si hay alguien en el encuadre antes de activar el análisis articular, con una tasa de personas encontradas del 90,8 % en el conjunto de prueba.
- Prototipado rápido en investigación de visión aplicada a la salud: el repositorio incluye `result.json`, `eval_before.json`, `eval_after.json`, `results.csv`, `split.json` y `pass_rule.json`, lo que facilita reproducir la evaluación y comparar con el modelo base.
- Educación y demostraciones de estimación de pose: al ejecutarse en CPU a unos 100 ms por imagen, es viable en portátiles sin GPU para talleres o demos de detección de puntos clave.
- Integración en aplicaciones móviles o de escritorio vía ONNX Runtime: la exportación ONNX permite desplegarlo fuera del navegador en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 328 fotos de 436 personas, con tipos de actividad excluidos del entrenamiento (entrenamiento de resistencia, calistenia y estiramientos suaves). La entrada y la decodificación coinciden con las del navegador de Wathba: fotograma completo estirado a 640×640, umbral de persona 0,5 y NMS 0,5.

| Medida | Modelo actual | Este modelo | Cambio |
|---|---|---|---|
| PCKh@0.5 de cadera, rodilla y tobillo | 51,1 % | 55,9 % | +4,9 pts (intervalo del 95 %: +2,1 a +7,7) |
| Personas encontradas | 88,3 % | 90,8 % | +2,5 pts |
| Articulaciones de pierna usables en la app (confianza ≥ 0,5) | 50,0 % | 55,3 % | +5,3 pts |
| Tiempo de CPU por imagen | 100 ms | 100 ms | sin cambio |
| Personas encontradas, modelo cuantizado | 85,6 % | 90,4 % | +4,8 pts |

Una medida empeoró: en la distancia predicha frente a la real de cadera a tobillo (301 personas detectadas por ambos modelos), el error medio mejoró de 0,44 a 0,42 longitudes de cabeza, pero el R² cayó de 0,793 a 0,755; el nuevo modelo fue más preciso en 166 de las 301 personas, pero tuvo 7 fallos por encima de tres longitudes de cabeza frente a 4 del modelo actual.

En los vídeos propios del equipo (4 clips de sentadilla, 1.401 fotogramas) con el motor de seguimiento real de la aplicación, la persona se rastreó en el 98,4 % de los fotogramas con seguimiento normal, frente al 99,0 % del modelo original; con YOLO haciendo todo el seguimiento fue del 95,9 % frente al 98,9 %. Esta comprobación mide si se encuentra a la persona, no la precisión articular.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño nano de YOLOv8 y la exportación ONNX, la huella es muy reducida y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una `a10g-small`. Para inferencia, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) es más que suficiente, y también funciona en CPU.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño nano del modelo y la variante cuantizada.
- Opciones de despliegue: Ultralytics (pesos `best.pt`), ONNX Runtime en navegador (la aplicación Wathba usa `onnx/model_quantized.onnx` para detección y `onnx/model.onnx` como rastreador de puntos clave de respaldo), y cualquier runtime compatible con ONNX.
- Latencia y throughput: aproximadamente 100 ms por imagen en CPU según la model card; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wathba YOLOv8n-pose (este modelo) | no disponible (variante nano) | imagen 640×640 | PCKh@0.5 pierna 55,9 %; personas encontradas 90,8 % en el conjunto de prueba del autor | AGPL-3.0 (datos MPII solo investigación) | Hugging Face, pesos `.pt` y ONNX |
| Xenova/yolov8n-pose (modelo base) | no disponible (variante nano) | imagen 640×640 | PCKh@0.5 pierna 51,1 %; personas encontradas 88,3 % en el mismo conjunto | AGPL-3.0 | Hugging Face, ONNX |
| MoveNet | no disponible | imagen (entrada propia de TensorFlow) | no comparable con las métricas publicadas aquí | licencia de TensorFlow / Google, consultar términos | TensorFlow Hub |

La comparación directa con MoveNet no es posible con los datos de la model card, ya que Wathba usa MoveNet para el seguimiento continuo y no se ofrecen métricas equivalentes. No se dispone de datos de otros detectores de pose de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico ni está validado clínicamente; el propio autor lo indica de forma explícita.
- Las fotos de prueba son fotografías generales de ejercicio, no pacientes con lesión de ligamento cruzado anterior ni grabaciones de rehabilitación.
- La evaluación usó una única partición fija de 328 fotos, por lo que las diferencias pequeñas pueden ser ruido.
- MPII no tiene etiquetas faciales; los puntos de la cara provienen de predicciones confiables del modelo anterior, así que no se hace ninguna afirmación sobre la precisión facial.
- El R² de la distancia cadera-tobillo empeoró (de 0,793 a 0,755) y aumentaron los fallos graves (7 frente a 4 por encima de tres longitudes de cabeza).
- En los vídeos propios del equipo el rastreo fue ligeramente inferior al del modelo original (98,4 % frente a 99,0 % con seguimiento normal).
- Licencia AGPL-3.0 en los pesos, heredada de Ultralytics, con obligaciones de copyleft para uso en red.
- Los datos de entrenamiento MPII están restringidos a investigación y no permiten uso comercial, ya que los autores no poseen los derechos de las imágenes; hay que revisar estos términos antes de cualquier uso comercial.
- Riesgo de sesgo y alucinación: no se documentan sesgos demográficos; como todo detector de pose, puede fallar en oclusiones, encuadres atípicos o personas parcialmente visibles, y no se han publicado análisis al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JustViping/team-qh-005-wathba-yolov8n-pose
- Demo de la aplicación Wathba: https://huggingface.co/spaces/JustViping/team-qh-005-wathba-app
- Blog del proyecto: https://huggingface.co/spaces/JustViping/wathba-blog
- Modelo base: https://huggingface.co/Xenova/yolov8n-pose
- Dataset de entrenamiento: https://huggingface.co/datasets/Voxel51/MPII_Human_Pose_Dataset
