# FrankImLate/pitch-keypoints

## Resumen

Pitch keypoints es un modelo de deteccion de puntos clave (keypoint detection) basado en YOLO26-pose, desarrollado por el usuario FrankImLate como parte del proyecto FutbolEye. Su funcion es localizar 32 puntos clave del campo de futbol en fotogramas de retransmisiones televisivas, lo que permite ajustar una homografia sobre un campo reglamentario de 105 x 68 metros y, a partir de ahi, proyectar posiciones de jugadores y balon a un plano cenital (radar).

El modelo parte de la arquitectura `yolo26n-pose.pt` (variante nano de la familia YOLO26 para estimacion de pose) y se entrena sobre el dataset publico de Roboflow `football-field-detection-f07vi` (version 18). Es relevante para desarrolladores que trabajan en analitica deportiva por ordenador, ya que proporciona una pieza concreta y ligera (repo de 0,0 GB) para el paso de calibracion de camara en pipelines de vision por computador aplicados a futbol.

No es un modelo de lenguaje: no procesa texto ni dispone de parametros en el sentido habitual de los LLM. Su ambito es exclusivamente la vision por computador aplicada a retransmisiones de futbol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26-pose (familia Ultralytics, variante nano `yolo26n-pose.pt`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | pesos Ultralytics (`.pt`), libreria `ultralytics` |
| Tarea (pipeline) | keypoint-detection |
| Puntos clave detectados | 32 |
| Tamano del repositorio | 0,0 GB |
| Dataset de entrenamiento | `roboflow-jvuqo/football-field-detection-f07vi`, version 18 (CC BY 4.0) |
| Descargas / likes | 59 / 0 |

## Arquitectura y entrenamiento

El modelo es un detector de puntos clave de un solo estadio basado en YOLO26 en su variante pose (`yolo26n-pose.pt`), orientado a la localizacion de 32 keypoints del terreno de juego. Se entrena con imagenes de 640 px, durante 200 epocas con early stopping (paciencia 30), batch size 16, semilla 0 y probabilidad de volteo horizontal (`fliplr`) de 0,5. El run de entrenamiento no quedo registrado y los logs de W&B solo almacenan metricas escalares, sin imagenes del dataset.

El dataset empleado es `roboflow-jvuqo/football-field-detection-f07vi` (version 18, exportado en formato `yolo26`), publicamente disponible bajo CC BY 4.0. Sus fotogramas provienen del DFL Bundesliga Data Shootout de Kaggle, cuyos datos estan marcados como "Competition-Use Only"; la licencia CC BY 4.0 cubre las anotaciones y no modifica los terminos de esos fotogramas. El repositorio solo contiene los pesos, no redistribuye imagenes.

## Capacidades

- Deteccion de 32 puntos clave del campo de futbol en fotogramas de retransmision.
- Estimacion de homografia para proyectar el plano del campo (105 x 68 m) a una vista cenital.
- Deteccion de jugadores, porteros, arbitros y balon, segun la model card, dentro del pipeline FutbolEye.
- Generacion de video anotado, radar y resumen como parte del pipeline completo (no capacidades del modelo aislado).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Calibracion de camara en retransmisiones de futbol: el modelo localiza los 32 keypoints del campo y permite calcular una homografia para transformar coordenadas de imagen a coordenadas de campo, paso previo a cualquier analitica posicional.
- Generacion de radar cenital: a partir de la homografia obtenida, se proyectan las posiciones de jugadores y balon sobre un plano 2D del campo, produciendo el radar que el proyecto FutbolEye describe como salida.
- Video anotado para analisis tactico: superponer las detecciones de keypoints y entidades sobre el fotograma original para revision manual por analistas o entrenadores.
- Investigacion en vision por computador deportiva: usar el modelo como baseline reproducible (semilla fija, hiperparametros documentados) para experimentos de deteccion de keypoints en campos de futbol.
- Prototipos de portfolio y demos: el propio autor lo declara apto para uso de portfolio e investigacion, con un coste computacional bajo al partir de la variante nano.
- Extraccion de metricas espaciales agregadas: a partir de las posiciones proyectadas se pueden derivar estadisticas de ocupacion de zonas, aunque las velocidades calculadas aguas abajo no estan validadas (ver limitaciones).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test reservado del dataset:

| Metrica | Valor |
|---|---|
| Pose mAP50 | 100,0 % |
| Pose mAP50-95 | 86,6 % |
| Error medio de reproyeccion | 3,32 m |
| Fotogramas con homografia fiable | 100,0 % |

Error medio por keypoint (metros):

| Keypoint | Error medio | Keypoint | Error medio |
|---|---|---|---|
| 0 | 0,92 m | 16 | 2,96 m |
| 1 | 0,86 m | 17 | 13,76 m |
| 2 | 0,97 m | 18 | 8,13 m |
| 3 | 1,01 m | 19 | 1,78 m |
| 4 | 1,04 m | 20 | 0,84 m |
| 5 | 1,86 m | 21 | 0,74 m |
| 6 | 0,91 m | 22 | 0,81 m |
| 7 | 0,75 m | 23 | 1,00 m |
| 8 | 0,94 m | 24 | 3,05 m |
| 9 | 1,66 m | 25 | 1,72 m |
| 10 | 1,73 m | 26 | 1,02 m |
| 11 | 2,18 m | 27 | 1,39 m |
| 12 | 1,17 m | 28 | 2,04 m |
| 13 | 6,74 m | 29 | 4,63 m |
| 14 | 4,74 m | 30 | 2,68 m |
| 15 | 4,37 m | 31 | 9,20 m |

Los keypoints 17 (13,76 m), 31 (9,20 m) y 18 (8,13 m) concentran los errores mas altos, mientras que los keypoints 0-8 y 20-23 se mantienen por debajo de 1,1 m.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al derivar de `yolo26n-pose.pt` (variante nano) y procesar imagenes de 640 px, es esperable un consumo bajo, apto para GPU de consumo, aunque el dato exacto no se publica.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; por la variante nano del modelo base es plausible en RTX 4090 y gamas inferiores, pero no hay dato publicado.
- Opciones de despliegue: libreria `ultralytics` (formato `.pt`); no se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni otros runtimes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El modelo es una variante especifica de YOLO26-pose afinada para keypoints de campo de futbol; no se proporcionan resultados frente a otras variantes de YOLO, modelos de keypoint detection genericos ni soluciones de calibracion de campo alternativas.

## Limitaciones y advertencias

- Solo probado con retransmisiones televisivas; no se han evaluado camaras tacticas ni configuraciones amateur.
- El dataset es pequeno, por lo que equipaciones poco frecuentes, condiciones de iluminacion y angulos de camara inusuales pueden degradar el rendimiento.
- No existe ground truth de velocidad, por lo que las velocidades calculadas aguas abajo son estimaciones no validadas.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si existe riesgo de detecciones erroneas en escenarios fuera de distribucion (camaras no vistas, campos no reglamentarios).
- Licencia AGPL-3.0 (heredada de Ultralytics): si se ejecuta en un servicio en red, la AGPL exige ofrecer el codigo fuente de ese servicio a sus usuarios.
- Los fotogramas de origen estan marcados como "Competition-Use Only" en Kaggle; la licencia CC BY 4.0 del dataset cubre solo las anotaciones, no los fotogramas. El repositorio no redistribuye imagenes.
- Uso previsto limitado a portfolio e investigacion; el autor prohibe explicitamente su uso para apuestas, vigilancia de jugadores o toma de decisiones sobre personas reales.
- No se registra el run de entrenamiento, lo que dificulta la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FrankImLate/pitch-keypoints
- Proyecto FutbolEye (GitHub): https://github.com/francoMarini/futbol-eye
- Dataset de entrenamiento (Roboflow Universe): `roboflow-jvuqo/football-field-detection-f07vi`, version 18
- Origen de los fotogramas: DFL Bundesliga Data Shootout en Kaggle
