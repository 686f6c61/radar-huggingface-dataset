# FrankImLate/pitch-keypoints

## Resumen

Pitch keypoints es un modelo de deteccion de puntos clave (keypoint detection) entrenado sobre la arquitectura YOLO26 en su variante pose, desarrollado por el usuario FrankImLate como parte del proyecto FutbolEye. Su tarea concreta es localizar 32 puntos clave del campo de futbol en imagenes de retransmision, que despues se usan para ajustar una homografia sobre un campo reglamentario de 105 x 68 metros y proyectar posiciones de jugadores a un radar 2D.

El modelo parte de `yolo26n-pose.pt`, un backbone muy pequeno (variante nano) entrenado a 640 pixeles durante 200 epocas sobre el dataset `roboflow-jvuqo/football-field-detection-f07vi` de Roboflow Universe. Es relevante ahora porque muestra un caso de uso muy especifico (vision deportiva con geometria de campo) construido con la libreria Ultralytics y con licencia AGPL-3.0, y porque el propio autor documenta de forma transparente sus limites: el modelo funciona bien en el conjunto de test pero no generaliza a retransmisiones de otras ligas.

No es un modelo de lenguaje: no procesa texto ni tiene ventana de contexto. Las filas de contexto e idiomas de la tabla se marcan como no disponibles o no aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 pose (Ultralytics, variante nano `yolo26n-pose.pt`), red convolucional de deteccion de keypoints |
| Parametros totales | no disponible (variante nano de Ultralytics; cifra exacta no publicada en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision; la model card no declara idiomas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | pesos Ultralytics (`yolo26n-pose` entrenado); tamano del repo 0.0 GB segun Hugging Face |
| Pipeline | keypoint-detection |
| Libreria | ultralytics |
| Numero de keypoints | 32 |
| Entrada de imagen | 640 x 640 |

## Arquitectura y entrenamiento

El modelo es una red YOLO26 en configuracion pose, la tarea de Ultralytics que predice simultaneamente cajas y puntos clave sobre la imagen. Se entrena a partir del checkpoint `yolo26n-pose.pt` (variante nano, la mas ligera de la familia) con imagenes de 640 pixeles, 200 epocas, paciencia de early stopping de 30, batch size 16, semilla 0 y probabilidad de volteo horizontal (`fliplr`) de 0.5.

El conjunto de entrenamiento es la version 18 del dataset `roboflow-jvuqo/football-field-detection-f07vi`, exportado en formato `yolo26`. Las anotaciones estan bajo CC BY 4.0, pero los fotogramas originales provienen del DFL Bundesliga Data Shootout de Kaggle, marcado como "Competition-Use Only"; el repositorio solo distribuye los pesos, no las imagenes. La model card no indica si se aplico aumento de datos adicional, destilacion ni ajuste fino posterior.

## Capacidades

- Deteccion de 32 puntos clave del campo de futbol (esquinas, areas, circulo central y otras referencias geometricas) en fotogramas individuales.
- Salida compatible con el pipeline de Ultralytics para tareas pose (cajas + keypoints con confianza por punto).
- Base para estimar una homografia y proyectar el plano del campo a coordenadas reales de 105 x 68 m.
- Integracion en el pipeline FutbolEye: genera video anotado, resumen y, en modo experimental, un radar 2D.
- No soporta texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.
- No dispone de modo thinking ni de procesamiento de audio.

## Casos de uso

- Analisis de retransmisiones de futbol amateur o de ligas inferiores con grabacion propia: el modelo localiza los 32 keypoints y permite calibrar el campo para dibujar un radar de posiciones, siempre que la camara y la calidad se parezcan a las del dataset de entrenamiento.
- Investigacion academica en vision deportiva: sirve como linea base reproducible (semilla fija, hiperparametros publicados) para comparar metodos de estimacion de homografia en futbol.
- Prototipado de pipelines de analitica deportiva: integrarlo con Ultralytics permite obtener keypoints en tiempo real en una GPU de consumo y alimentar modulos de seguimiento de jugadores.
- Generacion de video anotado para clubes y analistas: superponer las lineas del campo detectadas sobre el video original para revisar jugadas o preparar material de formacion.
- Dataset de evaluacion para homografia: usar los keypoints detectados como entrada para probar algoritmos de ajuste de homografia y comparar errores de reproyeccion entre metodos.
- Demostracion de portfolio o proyecto de codigo abierto: el modelo y el pipeline FutbolEye asociado sirven como ejemplo completo de vision aplicada al deporte con licencia AGPL-3.0.
- Deteccion de errores de calibracion en camaras fijas: en instalaciones con camara fija y campo visible, los keypoints permiten recalibrar automaticamente la homografia cuando la camara se mueve ligeramente.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre el split de test reservado del dataset:

| Metrica | Valor |
|---|---|
| Pose mAP50 | 100.0 % |
| Pose mAP50-95 | 86.6 % |
| Error medio de reproyeccion | 3.32 m (comprobacion antigua y laxa) |
| Fotogramas con homografia fiable | 100.0 % (comprobacion antigua y laxa) |

El autor advierte que las dos ultimas cifras se midieron con una comprobacion de homografia mas laxa que FutbolEye ha sustituido por una mas estricta (ADR 0009), por lo que no describen el pipeline actual ni son comparables con mediciones nuevas.

Error medio por keypoint (de la misma evaluacion, en metros):

| Keypoint | Error medio | Keypoint | Error medio | Keypoint | Error medio | Keypoint | Error medio |
|---|---|---|---|---|---|---|---|
| 0 | 0.92 | 8 | 0.94 | 16 | 2.96 | 24 | 3.05 |
| 1 | 0.86 | 9 | 1.66 | 17 | 13.76 | 25 | 1.72 |
| 2 | 0.97 | 10 | 1.73 | 18 | 8.13 | 26 | 1.02 |
| 3 | 1.01 | 11 | 2.18 | 19 | 1.78 | 27 | 1.39 |
| 4 | 1.04 | 12 | 1.17 | 20 | 0.84 | 28 | 2.04 |
| 5 | 1.86 | 13 | 6.74 | 21 | 0.74 | 29 | 4.63 |
| 6 | 0.91 | 14 | 4.74 | 22 | 0.81 | 30 | 2.68 |
| 7 | 0.75 | 15 | 4.37 | 23 | 1.00 | 31 | 9.20 |

Los keypoints 17, 31 y 18 concentran los errores mas altos (13.76 m, 9.20 m y 8.13 m respectivamente).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de una variante nano de YOLO26 a 640 px, el requisito es muy bajo (del orden de 1-2 GB en FP16, segun el comportamiento tipico de la familia, aunque el autor no publica cifras).
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 16xx/RTX 20xx en adelante. En CPU es viable para procesamiento por lotes, no para tiempo real de alta tasa de fotogramas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna; el cuello de botella sera el pipeline de homografia, no el modelo.
- Opciones de despliegue: inferencia via `ultralytics` (PyTorch), exportacion a ONNX, TensorRT, OpenVINO o TFLite segun el soporte de Ultralytics; llama.cpp, vLLM, Ollama y TGI no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pitch keypoints (FrankImLate) | Keypoint detection de campo (32 puntos) | no disponible (variante nano YOLO26) | Imagen 640 px | AGPL-3.0 | Hugging Face, 194 descargas |
| `yolo26n-pose.pt` (Ultralytics) | Pose estimation generica | no disponible | Imagen 640 px | AGPL-3.0 | Checkpoint base oficial de Ultralytics |
| Modelos de deteccion de campo de Roboflow Universe | Deteccion de campo / keypoints de futbol | no disponible | Variable | CC BY 4.0 (anotaciones) | Roboflow Universe (`roboflow-jvuqo/football-field-detection-f07vi`) |
| Otros modelos de homografia deportiva (p. ej. enfoques especificos como Sports2D o TVCalib, no evaluados aqui) | Calibracion de campo | no disponible | no disponible | variable | no disponible |

No se dispone de comparativas numericas frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Generalizacion muy limitada: en una prueba sobre 19 partidos, mayoritariamente grabaciones de clubes de ligas inferiores, ninguna ventana de 18 s logro homografia fiable en el 60 % de sus fotogramas; las cuatro mejores alcanzaron 52 %, 47 %, 43 % y 41 %. En la mayoria de las mejores ventanas el modelo situaba un area de penalty sobre cesped libre. Por este motivo FutbolEye lo mantiene desactivado por defecto (ADR 0012).
- El dataset es pequeno, por lo que equipaciones poco frecuentes, condiciones de iluminacion y angulos de camara atipicos pueden manejarse mal.
- No existe ground truth de velocidad; las velocidades calculadas a partir de la homografia son estimaciones no validadas.
- Riesgo de falsos positivos geometricos: el modelo puede "colocar" lineas de campo donde no las hay, incluso con confianza alta.
- Licencia AGPL-3.0 en los pesos (heredada de Ultralytics): si se ejecuta en un servicio en red, la AGPL exige ofrecer el codigo fuente de ese servicio a sus usuarios. Esto afecta a cualquier uso comercial en backend.
- Las imagenes originales del dataset estan bajo terminos "Competition-Use Only" del DFL Bundesliga Data Shootout de Kaggle; el repositorio no redistribuye imagenes, pero el uso de datos derivados puede estar restringido.
- El autor restringe explicitamente el uso a portfolio e investigacion y prohibe usarlo para apuestas, vigilancia de jugadores o decisiones sobre personas reales.
- No apto para produccion sin validacion en el dominio objetivo: las metricas de test (mAP50 100 %) no reflejan el comportamiento en retransmisiones reales de otras ligas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FrankImLate/pitch-keypoints
- Proyecto FutbolEye: https://github.com/francoMarini/futbol-eye
- ADR 0009 (homography gating and smoothing): https://github.com/francoMarini/futbol-eye/blob/main/docs/adr/0009-homography-gating-and-smoothing.md
- ADR 0012 (pitch model off by default): https://github.com/francoMarini/futbol-eye/blob/main/docs/adr/0012-pitch-model-off-by-default.md
- Dataset en Roboflow Universe: `roboflow-jvuqo/football-field-detection-f07vi` (version 18)
- DFL Bundesliga Data Shootout (Kaggle): https://www.kaggle.com/competitions/dfl-bundesliga-data-shootout
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
