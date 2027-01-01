# kevin-nd/hrnet_w48-ms_in1k-soccernet26-sig_sn-calibration-2023

## Resumen

hrnet_w48-ms_in1k-soccernet26-sig_sn-calibration-2023 es un modelo de deteccion de puntos clave (keypoint detection) desarrollado por el usuario kevin-nd y entrenado con el framework cv_101. Se trata de un HRNet de 48 canales (hrnet_w48.ms_in1k) con backbone preentrenado en ImageNet-1k, afinado sobre el conjunto SoccerNet/SN-Calibration-2023 para estimar 26 puntos clave orientados a la calibracion de camaras en retransmisiones de futbol.

El modelo resuelve el problema de localizar puntos de referencia en imagenes aereas de campos de futbol (540x960) que despues permiten estimar una homografia y calibrar la camara. Con 67,7 millones de parametros y una cabeza de deteccion a stride 4 con mapas de calor gaussianos (sigma 3.0), reporta un error L2 de 11,689 px en test y un recall de 0,9884, lo que lo hace especialmente util en pipelines de analisis deportivo automatizado.

Es relevante ahora para desarrolladores que necesitan una pieza de vision por computador orientada a calibracion de camaras deportivas, con licencia MIT y pesos en safetensors, aunque no existen publicaciones, descargas ni validacion comunitaria que lo respalden por el momento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRNet-W48 (hrnet_w48.ms_in1k) con cabeza de deteccion de keypoints a output_stride 4, head_channels 256 |
| Parametros totales | 67.711.962 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de 960x540 px, pad_multiple 32) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch/safetensors) |
| Idiomas soportados | en (etiqueta de metadatos; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 0,3 GB) |

## Arquitectura y entrenamiento

HRNet-W48 mantiene representaciones de alta resolucion a lo largo de toda la red mediante ramas paralelas a distintos strides (4, 8, 16 y 32) que se intercambian informacion de forma repetida. Sobre esa columna vertebral, el modelo emplea una cabeza que proyecta a 256 canales con salida a stride 4 y genera mapas de calor para 26 puntos clave (`num_keypoints: 26`) usando `target_mode: soccernet26`, `sigma: 3.0`, `background: False`, `pos_weight: 5.0` y `conf_threshold: 0.1`.

El backbone parte de pesos preentrenados en ImageNet-1k (`pretrained: True`) con una tasa de aprendizaje multiplicada por 0,1 (`backbone_lr_mult: 0.1`). El ajuste fino se realizo durante 50 epocas con AdamW (weight_decay 0,01), scheduler coseno con warmup del 5 %, learning rate inicial de 3e-4 hasta un minimo de 1e-6, precision bf16-mixed, gradiente clipping de 1,0, EMA con decaimiento 0,999, `torch.compile` activado, tamano de lote 8 y early stopping con paciencia 8. Se aplico aumento geometrico con probabilidad 0,5 y el etiquetado de los keypoints usa el metodo `homography` como solver. El autor incluye metricas de campo receptivo efectivo (ERF) por stride, por ejemplo `erf/stride_4_area50` = 0,0326 y `erf/stride_32_area50` = 0,1104, que caracterizan la dispersion espacial de la red.

## Capacidades

- Deteccion de 26 puntos clave en imagenes de campos de futbol (resolucion de trabajo 540x960).
- Localizacion de puntos de referencia con mapas de calor gaussianos a stride 4.
- Soporte implicito para calibracion de camaras mediante homografias a partir de los keypoints detectados.
- Procesamiento de imagenes RGB de tres canales (`in_channels: 3`).
- Inferencia en PyTorch con soporte de `torch.compile` y precision bf16.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling ni agentes: es un modelo puramente de vision.

## Casos de uso

- Calibracion automatica de camaras en retransmisiones de futbol: los 26 keypoints predichos se usan para calcular la homografia con el solver configurado y obtener la matriz de proyeccion de cada plano de camara sin marcadores manuales.
- Analisis tactico en video: al proyectar las detecciones de jugadores a coordenadas del campo, el modelo permite generar mapas de posicionamiento y estadisticas espaciales automatizadas.
- Enriquecimiento de datasets deportivos: el modelo localiza keypoints en grandes volumenes de clips de SoccerNet para anotar automaticamente el conjunto SN-Calibration-2023 o similares.
- Pipelines de vision en produccion para medios deportivos: un cron de inferencia en lotes sobre capturas de 960x540 con el modelo en bf16 permite mantener calibradas las camaras de un estadio entre reinicios de señal.
- Investigacion academica en vision por computador: sirve como baseline reproducible de HRNet-W48 sobre SN-Calibration-2023 con configuracion completa (AdamW, coseno, EMA), util para comparar obliteraciones de resolucion, sigma o numero de keypoints.
- Deteccion de incidencias y cambio de plano: los puntos clave pueden usarse para verificar que la camara coincide con el plano esperado y disparar alertas cuando la homografia estimada se desvia demasiado.
- Sistemas de realidad aumentada sobre retransmisiones: con los keypoints y la homografia se pueden superponer grafismos, distancias o lineas sobre el campo en tiempo real.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card, sin verificar):

| Metrica | Test | Validacion (mejor checkpoint) |
|---|---|---|
| Loss | 0,0007 | 0,0007 |
| Keypoint L2 Error (px) | 11,6890 | 11,4913 |
| test/accuracy | 0,7247 | 0,7250 |
| Keypoint Precision | 0,7309 | 0,7306 |
| Keypoint Recall | 0,9884 | 0,9895 |
| PCK@2px | 0,4132 | 0,4154 |
| PCK@5px | 0,8517 | 0,8482 |
| PCK@10px | 0,9338 | 0,9324 |
| PCK@50px | 0,9646 | 0,9656 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 67,7 millones de parametros y entradas de 540x960, en bf16 el modelo deberia situarse en el entorno de 1-2 GB, pero es una estimacion orientativa.
- GPU recomendadas: no disponible; para un HRNet-W48 a 960x540 se requiere una GPU con capacidad de memoria adecuada, pero no hay mediciones en la model card.
- Cabe en consumer GPU: no disponible (no hay datos medidos publicados por el autor).
- Opciones de despliegue: PyTorch (mas PyTorch Lightning y TorchMetrics en entrenamiento); otros backends (ONNX, TensorRT, etc.) no estan documentados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hrnet_w48-ms_in1k-soccernet26-sig_sn-calibration-2023 | 67.711.962 | no disponible (vision, 540x960) | L2 11,689 px; recall 0,9884; PCK@10px 0,9338 | MIT | Hugging Face |
| Otros modelos de keypoint detection | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria o mismo tamano.

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente sobre SoccerNet/SN-Calibration-2023 y con 0 descargas y 0 likes, por lo que carece de validacion comunitaria.
- Requiere imagenes de campos de futbol con encuadres y condiciones similares a las de SoccerNet; en dominios o deportes distintos no se garantiza el rendimiento.
- Metrica de precision moderada (0,7309) y PCK@2px bajo (0,4132), aunque el recall es alto (0,9884); en aplicaciones con exigencias sub-pixel podria ser insuficiente.
- Riesgo de falsos positivos en mapas de calor fuera de la distribucion de entrenamiento.
- Licencia MIT, que permite uso comercial con atribucion y sin garantia; no hay restricciones adicionales conocidas, pero tampoco responsabilidad del autor.
- No hay informacion publica sobre cuantizacion, exportacion a ONNX o mediciones de latencia en produccion.
- El rendimiento depende de la homografia calculada a partir de los keypoints; errores de 11 px de media pueden propagarse a la calibracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevin-nd/hrnet_w48-ms_in1k-soccernet26-sig_sn-calibration-2023
- Framework de entrenamiento cv_101: https://github.com/K-bNd/cv_101
- Dataset SoccerNet/SN-Calibration-2023: https://huggingface.co/datasets/SoccerNet/SN-Calibration-2023
