# iaac-maai/2627-t1-aim1-g03-motion-atlas-movement-autoencoder

## Resumen

Motion Atlas Movement Autoencoder es un conjunto de dos autocodificadores (autoencoders) desarrollados por el grupo 03 del programa MaAI del IAAC (Institute for Advanced Architecture of Catalonia) para el hackathon "Motion Atlas" del curso 2026-2027, asignatura AI Methods I. El modelo resuelve un problema de deteccion de anomalias no supervisada sobre series temporales de movimiento de trabajadores de la construccion: reconstruye ventanas de datos de sensores inerciales (IMU) o de keypoints de pose 2D extraidos de video, y utiliza el error de reconstruccion como puntuacion de anomalia. Se distribuye en formato ONNX con licencia MIT y un tamano de repositorio de 0,1 GB.

El repositorio contiene dos modelos independientes: un autocodificador convolucional 1D con latente de 32 dimensiones para senales IMU (ventanas de 200 pasos temporales x 18 canales, es decir, 2 segundos a 100 Hz) y un autocodificador denso con latente de 16 dimensiones para keypoints de pose (48 fotogramas x 34 coordenadas, 423.792 parametros). Ambos se entrenaron exclusivamente con actividades consideradas normales y se evaluan contra actividades anomalas reservadas para test.

La relevancia del proyecto es doble: por un lado, demuestra un flujo completo de deteccion de anomalias no supervisada en dominios con escasez de etiquetas (ergonomia y seguridad laboral); por otro, la propia model card advierte explicitamente de que el error de reconstruccion no constituye una medida validada de esfuerzo fisico ni de riesgo de lesion, lo que lo convierte en un ejemplo util de comunicacion rigurosa de limitaciones en modelos de investigacion aplicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autocodificador convolucional 1D (IMU, latente 32) y autocodificador denso (keypoints, latente 16) |
| Parametros totales | 423.792 (modelo de keypoints); no disponible para el modelo IMU |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de 200 pasos temporales (IMU) o 48 fotogramas (keypoints) |
| Tipos de cuantizacion | No disponible (pesos ONNX en float32) |
| Idiomas soportados | Ingles (documentacion y metadatos); el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx), con config.json y scaler.npz asociados por carpeta |

## Arquitectura y entrenamiento

El modelo IMU es un autocodificador convolucional 1D con espacio latente de 32 dimensiones. Recibe tensores float32 de forma (batch, 200, 18), correspondientes a 2 segundos de datos a 100 Hz de los ejes de acelerometro y giroscopio de sensores situados en pantalon, espalda y mano, en el orden exacto indicado en `imu/config.json`. El preprocesado aplica z-score por canal con media y desviacion tipica de `imu/scaler.npz`, fuera del grafo ONNX. La entrada ONNX se denomina `sensor_window` y la salida `reconstruction`, con la misma forma que la entrada. El entrenamiento utilizo unicamente actividades normales (tareas 13, 14 y 15), con particion por trabajadores: 1-9 para entrenamiento (1.566 ventanas), 10-11 para validacion (175 ventanas) y 12-13 para test (406 ventanas). Las actividades anomalas de test fueron las tareas 7, 8, 11 y 12. El umbral de anomalia se fijo en 1,6177, el percentil 95 de los errores de validacion sobre datos normales.

El modelo de keypoints es un autocodificador denso que aplana cada ventana de 48 fotogramas x 34 coordenadas (17 articulaciones) en 1.632 valores, los proyecta mediante 128 unidades ocultas a un embedding de 16 valores y reconstruye la ventana original a traves de otra capa de 128 unidades. La particion sigue el mismo esquema por participantes (1-9 entrenamiento, 10-11 validacion, 12-13 test) y las actividades de referencia fueron las tareas 13, 14 y 15, mientras que las tareas 7, 8, 11 y 12 formaron la clase de comparacion positiva. El umbral de marcado se establecio en 0,6588, el percentil 90 del error MSE de ventana en validacion. No se documenta el uso de RLHF, DPO ni tecnicas de refinamiento posteriores; el entrenamiento es puramente no supervisado por reconstruccion.

## Capacidades

- Reconstruccion de ventanas de senales IMU de 18 canales (acelerometro y giroscopio en tres ubicaciones corporales) a partir de 2 segundos de datos a 100 Hz.
- Reconstruccion de ventanas de pose 2D de 48 fotogramas con 17 articulaciones (34 coordenadas) procedentes de video.
- Deteccion de anomalias no supervisada mediante error cuadratico medio de reconstruccion, con umbrales calibrados sobre validacion (percentil 95 en IMU, percentil 90 en keypoints).
- Puntuacion continua de desviacion respecto a patrones de movimiento normales, util para ranking de ventanas.
- Exportacion ONNX lista para inferencia en servidor, con ficheros de escalado separados por carpeta.
- Capacidades multilingues: no aplica; el modelo no procesa lenguaje natural.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento, vision, audio ni generacion de texto.

## Casos de uso

- Monitorizacion ergonomica en obra: el modelo IMU puntua ventanas de 2 segundos de sensores vestibles y marca aquellas cuyo error de reconstruccion supera 1,6177, lo que permite priorizar revisiones de ergonomos sobre segmentos de movimiento atipicos sin necesidad de etiquetas.
- Analisis de video de seguridad laboral: el modelo de keypoints procesa ventanas de 48 fotogramas de pose 2D extraidas de grabaciones y genera una puntuacion de desviacion por ventana, util para seleccionar clips que revisar manualmente.
- Preprocesado para anotacion activa: dado que el detector es de alta precision (0,934 en IMU), las ventanas marcadas pueden enviarse a etiquetado humano con alta probabilidad de contener eventos relevantes, reduciendo el coste de anotacion.
- Investigacion en deteccion de anomalias con pocas etiquetas: el par de modelos sirve como linea base reproducible (particiones por sujeto, umbrales por percentil) para comparar nuevas arquitecturas en dominios de sensores vestibles y pose.
- Integracion en pipelines de analisis de CSV de sensores: la API Motion Atlas del proyecto usa el modelo IMU para analisis de ficheros CSV, lo que permite incorporarlo a herramientas de escritorio o servicios web que procesen registros de obra.
- Docencia y prototipado rapido: al ser ONNX de 0,1 GB y licencia MIT, el modelo se puede desplegar en entornos docentes con ONNX Runtime para ilustrar flujos completos de autoencoder, escalado y evaluacion por umbral.
- Auditoria de calidad de datos de captura de movimiento: errores de reconstruccion elevados pueden indicar tambien fallos de sensor o calibracion, por lo que el score sirve como filtro de calidad previo a otros analisis.

## Benchmarks y rendimiento

Resultados del modelo IMU en trabajadores reservados para test:

| Metrica | Valor |
|---|---:|
| ROC AUC | 0,839 |
| Precision | 0,934 |
| Recall | 0,366 |
| F1-score | 0,526 |

El detector IMU no marco 147 de las 232 ventanas anomalas de test. Resultados del modelo de keypoints:

| Particion | Metrica | Valor |
|---|---|---:|
| Entrenamiento, actividades de referencia | MSE de reconstruccion en epoca 39 | 0,1039 |
| Validacion, actividades de referencia | MSE de reconstruccion en epoca 39 | 0,2079 |
| Validacion, actividades de referencia | Umbral de marcado (percentil 90) | 0,6588 |
| Test, todas las ventanas | MSE medio de reconstruccion | 0,4320 |
| Test, todas las ventanas | ROC AUC entre umbrales | 0,784 |
| Test, en el umbral de validacion | Precision para actividades de comparacion | 0,846 |
| Test, en el umbral de validacion | Recall para actividades de comparacion | 0,419 |

Matriz de confusion en test (396 ventanas): 129 verdaderos negativos, 19 falsos positivos, 144 falsos negativos y 104 verdaderos positivos. De las 123 ventanas marcadas, 104 correspondian a actividades de comparacion. La evaluacion cubre solo dos participantes reservados.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en ambos modelos; el repositorio completo ocupa 0,1 GB y los pesos son de tamano reducido (423.792 parametros en el modelo de keypoints).
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime, incluidas GTX 1050, RTX 3050, RTX 4090, A100 o H100; el modelo no requiere aceleracion dedicada.
- Cabe en GPU de consumo y tambien en CPU; la inferencia por lotes pequenos es viable en portatiles sin GPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript), servidores de inferencia compatibles con ONNX, o integracion directa en la API Motion Atlas del proyecto.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Motion Atlas IMU (este repositorio) | No disponible | 200 x 18 (2 s a 100 Hz) | Autocodificador Conv1D, deteccion de anomalias | MIT | Hugging Face, ONNX |
| Motion Atlas keypoints (este repositorio) | 423.792 | 48 x 34 | Autocodificador denso, deteccion de anomalias | MIT | Hugging Face, ONNX |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El error de reconstruccion no es una medida validada de esfuerzo fisico ni de riesgo de lesion; la model card lo advierte de forma explicita.
- El recall es bajo en ambos modelos: 0,366 en IMU y 0,419 en keypoints, por lo que se pierden muchas anomalias reales (147 de 232 ventanas anomalas en IMU; 144 de 248 en keypoints).
- La evaluacion se realizo con muy pocos sujetos reservados (dos trabajadores en IMU, dos participantes en keypoints), lo que limita la generalizacion a otras poblaciones, tareas y condiciones de captura.
- Los ficheros de la raiz del repositorio no forman un conjunto funcional: `model.onnx` es una copia del modelo de keypoints mientras que `config.json` y `scaler.npz` pertenecen a una linea base IMU densa anterior; mezclar ficheros de carpetas distintas produce formas o escalados incorrectos.
- El modelo solo procesa datos numericos de sensores o pose; no admite texto, audio ni imagenes en bruto, y no tiene capacidades de razonamiento, tool calling ni agentes.
- La licencia MIT permite uso comercial, pero no se ofrecen garantias de idoneidad para aplicaciones de seguridad laboral; cualquier despliegue en produccion requeriria validacion adicional con datos propios y supervision experta.
- Riesgo de falsos positivos por cambios de sensor, calibracion o colocacion de los dispositivos, que alteran la distribucion de entrada respecto al escalado original.
- La documentacion y los metadatos estan en ingles; no hay version en castellano ni soporte multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g03-motion-atlas-movement-autoencoder
- Carpeta del modelo IMU: https://huggingface.co/iaac-maai/2627-t1-aim1-g03-motion-atlas-movement-autoencoder/tree/main/imu
- Repositorio del hackathon en GitHub: https://github.com/iaac-maai/2627-t1-aim1-g03-hackathon-motion-atlas
- Notebook de evaluacion de keypoints: https://github.com/iaac-maai/2627-t1-aim1-g03-hackathon-motion-atlas/blob/main/01_autoencoder/keypoint_anomaly.ipynb
- ONNX del modelo de keypoints: https://huggingface.co/iaac-maai/2627-t1-aim1-g03-motion-atlas-movement-autoencoder/blob/5cd945c7423785d8de38b26e1b7fbd0d04e78b91/keypoint/model.onnx
