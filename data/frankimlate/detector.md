# FrankImLate/detector

## Resumen

FutbolEye detector es un modelo de detección de objetos basado en la arquitectura YOLO26, desarrollado por FrankImLate como parte del proyecto FutbolEye. Su función es detectar jugadores, porteros, árbitros y el balón en grabaciones de fútbol retransmitidas por televisión, así como posibles puntos clave del campo. El modelo está pensado para integrarse en un pipeline que convierte clips cortos de retransmisiones en vídeo anotado, un radar de posiciones y un resumen textual.

El modelo se entrenó a partir de la variante `yolo26s.pt` sobre el conjunto de datos público `roboflow-jvuqo/football-players-detection-3zvbc` (versión 20), exportado en formato YOLO26 y con anotaciones bajo licencia CC BY 4.0. Es un modelo de tamaño pequeño (variante "s") orientado a inferencia en tiempo real sobre vídeo, con un rendimiento destacado en la detección de jugadores (mAP50 del 98,9 %) pero con margen de mejora en la detección del balón (recall del 63,3 %).

Su relevancia actual radica en que demuestra un caso de uso aplicado de visión por computador en el dominio deportivo, con pesos publicados abiertamente bajo AGPL-3.0 y un pipeline reproducible. No obstante, su alcance es acotado: está diseñado exclusivamente para retransmisiones de fútbol y no se ha validado en otros contextos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante small, `yolo26s.pt`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el modelo no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | pesos de Ultralytics (`.pt`), librería `ultralytics` |
| Tamaño de imagen de entrenamiento | 1280 px |
| Pipeline | object-detection |
| Clases detectadas | ball, goalkeeper, player, referee |
| Tamaño del repositorio | 0.0 GB (solo pesos) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26 en su variante small, una familia de detectores de objetos de una sola etapa orientada a inferencia en tiempo real. Se entrenó durante 100 épocas con parada temprana (paciencia de 20), tamaño de imagen de 1280 píxeles, tamaño de lote de 16, semilla 0 y probabilidad de volteo horizontal de 0,5. Los registros de entrenamiento se enviaron a Weights & Biases, que solo almacena métricas escalares sin subir imágenes del conjunto de datos.

El conjunto de entrenamiento es la versión 20 del dataset `roboflow-jvuqo/football-players-detection-3zvbc`, exportado en formato `yolo26`. Los fotogramas provienen del DFL Bundesliga Data Shootout de Kaggle, cuyos datos están marcados como "Competition-Use Only"; la licencia CC BY 4.0 cubre las anotaciones pero no modifica los términos de esos fotogramas. El repositorio solo contiene los pesos, no las imágenes. No se documenta el uso de técnicas de aumento de datos más allá del volteo horizontal, ni de entrenamiento con refuerzo o ajuste fino adicional.

## Capacidades

- Detección de objetos en vídeo de fútbol retransmitido: jugadores, porteros, árbitros y balón.
- Detección de puntos clave del campo (pitch keypoints), según la model card.
- Inferencia sobre fotogramas individuales o secuencias de vídeo mediante la librería `ultralytics`.
- Salida con cajas delimitadoras y etiquetas de clase para cada objeto detectado.
- Integración en pipelines de análisis deportivo (anotación de vídeo, generación de radar de posiciones, resúmenes).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo de visión puro.

## Casos de uso

- Anotación automática de vídeo de fútbol: el modelo detecta jugadores, árbitros y balón en cada fotograma y permite superponer cajas y etiquetas sobre el vídeo original, generando clips anotados para análisis posterior.
- Generación de radares de posición: a partir de las cajas detectadas y de los puntos clave del campo, se pueden proyectar las posiciones de los jugadores sobre un esquema táctico 2D, útil para visualizar la disposición de un equipo durante una jugada.
- Análisis táctico y scouting amateur: con un mAP50 del 98,9 % en jugadores, el modelo es adecuado para extraer métricas de ocupación de espacios y movimiento de jugadores en clips de retransmisión, aunque las velocidades calculadas aguas abajo no están validadas.
- Investigación en visión por computador deportiva: el modelo sirve como línea base reproducible para experimentos de detección de objetos en vídeo deportivo, con pesos abiertos y métricas publicadas sobre un split de test.
- Procesamiento de clips para resúmenes automáticos: integrado en el pipeline FutbolEye, alimenta la generación de resúmenes textuales de jugadas a partir de las detecciones.
- Detección de eventos puntuales (presencia del balón): aunque con un recall del 63,3 %, puede usarse para localizar fotogramas con balón en clips cortos, con la cautela de que se perderán detecciones en situaciones de oclusión o movimiento rápido.
- Docencia y demostraciones de despliegue de modelos Ultralytics: el modelo ilustra el flujo completo de entrenamiento, evaluación y publicación de un detector YOLO en Hugging Face.

## Benchmarks y rendimiento

Los resultados provienen del split de test reservado del dataset de entrenamiento.

| Métrica | Valor |
|---|---|
| mAP50 | 90,7 % |
| mAP50-95 | 61,3 % |
| Recall del balón | 63,3 % |

| Clase | mAP50 | mAP50-95 | Precisión | Recall |
|---|---|---|---|---|
| ball | 72,0 % | 31,5 % | 88,4 % | 63,3 % |
| goalkeeper | 93,1 % | 69,3 % | 91,4 % | 89,5 % |
| player | 98,9 % | 76,5 % | 96,9 % | 98,6 % |
| referee | 98,7 % | 67,8 % | 91,5 % | 96,4 % |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al tratarse de una variante small de YOLO26 con entrada de 1280 px, es esperable que quepa en GPUs de consumo, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible. Por el tamaño de la variante small, cabría esperar funcionamiento en GPUs de consumo como RTX 3060 o superiores, pero no está confirmado en la documentación.
- Cabe en GPU de consumo: probablemente sí, sin datos oficiales que lo confirmen.
- Opciones de despliegue: librería `ultralytics` (PyTorch); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, la familia YOLO (YOLOv8, YOLO11, YOLO26) comparte el mismo enfoque de detección en una etapa, pero no se han publicado comparativas numéricas en esta ficha. Otros detectores específicos de fútbol disponibles en Roboflow Universe o Hugging Face podrían ser alternativas, pero no se dispone de sus métricas para comparar.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FutbolEye detector (YOLO26s) | no disponible | no aplica | mAP50 90,7 % | AGPL-3.0 | Hugging Face |
| Alternativas YOLO genéricas | no disponible | no aplica | no disponible | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| Otros detectores de fútbol | no disponible | no aplica | no disponible | variable | Roboflow Universe |

## Limitaciones y advertencias

- Solo se ha validado en retransmisiones de fútbol; no se probaron configuraciones de cámara tácticas ni amateur.
- El conjunto de datos es pequeño, por lo que equipaciones poco frecuentes, condiciones de iluminación adversas y ángulos de cámara inusuales pueden degradar el rendimiento.
- No existe verdad de referencia para la velocidad, por lo que las velocidades calculadas aguas abajo son estimaciones no validadas.
- El recall del balón es bajo (63,3 %), lo que limita su uso en aplicaciones que dependan de la detección fiable del balón en todos los fotogramas.
- La licencia AGPL-3.0 de Ultralytics implica que, si el modelo se ejecuta en un servicio en red, se debe ofrecer el código fuente de ese servicio a sus usuarios.
- Los fotogramas de entrenamiento provienen de un dataset de Kaggle marcado como "Competition-Use Only"; la licencia CC BY 4.0 solo cubre las anotaciones, no las imágenes.
- Uso previsto limitado a portfolio e investigación; el autor desaconseja explícitamente su uso para apuestas, vigilancia de jugadores o toma de decisiones sobre personas reales.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la detección, especialmente en la clase balón.
- No se documentan sesgos específicos más allá de los derivados de la composición del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/FrankImLate/detector
- Repositorio del proyecto FutbolEye: https://github.com/francoMarini/futbol-eye
- Dataset de entrenamiento: https://universe.roboflow.com/roboflow-jvuqo/football-players-detection-3zvbc
- DFL Bundesliga Data Shootout (Kaggle): no disponible como enlace directo en la información proporcionada
