# iaac-maai/hackathon-team3-movement-strain-ae

## Resumen

Movement-strain autoencoders es un paquete de dos autoencoders desarrollado por el grupo 3 (iaac-maai) para el hackathon IAAC AI Methods I y el proyecto Motion Atlas. El modelo reconstruye movimiento de trabajadores de la construccion a partir de sensores inerciales portables (IMU) o de keypoints de pose extraidos de video, y emplea el error de reconstruccion como puntuacion de anomalia. Se distribuye en formato ONNX con licencia MIT.

El repositorio contiene dos modelos independientes: un autoencoder convolucional 1D con latente de 32 dimensiones para ventanas de 200 pasos temporales por 18 canales IMU (dos segundos a 100 Hz), y un autoencoder denso con latente de 16 dimensiones y 423.792 parametros para ventanas de 48 fotogramas por 34 coordenadas de pose (17 articulaciones). Ambos se entrenaron de forma no supervisada solo con actividades normales y detectan desviaciones mediante el error cuadratico medio de reconstruccion.

Es relevante como ejemplo reproducible de deteccion de anomalias en series temporales con datos de movimiento, pero conviene subrayar que, pese al nombre del proyecto, el error de reconstruccion no constituye una medida validada de esfuerzo fisico ni de riesgo de lesion. Los resultados en test son moderados: ROC AUC de 0,839 en IMU y 0,784 en keypoints, con recall bajo (0,366 y 0,419 respectivamente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos autoencoders: Conv1D (IMU) y denso (keypoints) |
| Parametros totales | 423.792 (modelo de keypoints); no disponible para el modelo IMU |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 200 pasos x 18 canales (IMU) o 48 fotogramas x 34 coordenadas (keypoints) |
| Tipos de cuantizacion | no disponible (pesos ONNX en float32) |
| Idiomas soportados | no disponible (ingles en la documentacion; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`) con `config.json` y `scaler.npz` asociados |

## Arquitectura y entrenamiento

El modelo IMU es un autoencoder convolucional 1D con latente de 32 dimensiones que recibe tensores float32 de forma (batch, 200, 18), correspondientes a dos segundos de datos a 100 Hz de acelerometro y giroscopio de sensores en pantalon, espalda y mano. El preprocesado aplica z-score por canal con media y desviacion tipica de `imu/scaler.npz`, fuera del grafo ONNX. La entrada se denomina `sensor_window` y la salida `reconstruction` con la misma forma.

El modelo de keypoints es un autoencoder denso que aplana cada ventana de 48 fotogramas x 34 coordenadas (1.632 valores) y la proyecta mediante 128 unidades ocultas a un embedding de 16 valores; el decodificador invierte el proceso a traves de otras 128 unidades. El entrenamiento es no supervisado, solo con actividades de referencia (tareas 13, 14 y 15), y la evaluacion usa tareas 7, 8, 11 y 12 como clase positiva de comparacion. La particion es por participantes: 1-9 entrenamiento, 10-11 validacion, 12-13 test. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; la innovacion principal es el uso del error de reconstruccion como puntuacion de anomalia con umbral fijado por percentil sobre validacion.

## Capacidades

- Deteccion de anomalias en series temporales de movimiento mediante error de reconstruccion.
- Procesamiento de ventanas IMU de 200 x 18 canales (acelerometro y giroscopio, tres sensores).
- Procesamiento de secuencias de pose 2D de 48 fotogramas x 34 coordenadas (17 articulaciones).
- Puntuacion continua de anomalia (MSE) con umbral configurable.
- Inferencia via ONNX Runtime, sin dependencia de frameworks de deep learning completos.
- Entrenamiento no supervisado: no requiere etiquetas de anomalia.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general, audio ni generacion de texto.
- Capacidades multilingues: no aplica.

## Casos de uso

- Monitorizacion ergonomica en obra: analizar flujos de datos IMU de wearables para marcar ventanas con patrones de movimiento atipicos respecto a las actividades de referencia, como senal de alerta para revision humana.
- Analisis de video de seguridad laboral: extraer keypoints de pose con un estimador externo y puntuar ventanas de 48 fotogramas para detectar posturas o secuencias fuera de lo habitual.
- Investigacion en deteccion de anomalias: servir de baseline reproducible con metricas documentadas (ROC AUC, precision, recall) para comparar con metodos mas complejos.
- Prototipado de pipelines ONNX: integrar los modelos en servicios ligeros de inferencia con ONNX Runtime, dado el reducido tamano (repo de 0,1 GB) y la ausencia de dependencias pesadas.
- Filtrado previo en anotacion de datos: priorizar ventanas con alta puntuacion de anomalia para revision manual, reduciendo el coste de etiquetado en estudios de movimiento.
- Docencia y hackathons: ejemplo completo de autoencoder no supervisado con particion por sujetos, preprocesado con scaler y evaluacion honesta de limitaciones.
- Control de calidad de sensores: detectar ventanas con senal corrupta o fuera de distribucion comparando el error de reconstruccion con el umbral de validacion.

## Benchmarks y rendimiento

Modelo IMU (Conv1D-32), test sobre trabajadores retenidos (406 ventanas):

| Metrica | Valor |
|---|---:|
| ROC AUC | 0,839 |
| Precision | 0,934 |
| Recall | 0,366 |
| F1-score | 0,526 |

Modelo de keypoints (denso, 423.792 parametros), test sobre participantes 12-13 (396 ventanas):

| Metrica | Valor |
|---|---:|
| MSE de reconstruccion en entrenamiento (epoca 39) | 0,1039 |
| MSE de reconstruccion en validacion (epoca 39) | 0,2079 |
| Umbral de marcado (percentil 90 en validacion) | 0,6588 |
| MSE medio en test | 0,4320 |
| ROC AUC en test | 0,784 |
| Precision (actividades de comparacion) | 0,846 |
| Recall (actividades de comparacion) | 0,419 |

Matriz de confusion en test (396 ventanas): 129 verdaderos negativos, 19 falsos positivos, 144 falsos negativos y 104 verdaderos positivos. No se han publicado resultados comparativos con modelos de referencia en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en ambos modelos; el de keypoints tiene 423.792 parametros y el de IMU es igualmente pequeno.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente para inferencia en tiempo real de ventanas individuales.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) y en dispositivos embebidos con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion en servicios Python, contenedores ligeros. No se distribuyen pesos GGUF ni formatos para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | ROC AUC en test | Licencia | Formato |
|---|---|---:|---:|---|---|
| Movement-strain AE (IMU) | no disponible | 200 x 18 IMU | 0,839 | MIT | ONNX |
| Movement-strain AE (keypoints) | 423.792 | 48 x 34 pose | 0,784 | MIT | ONNX |
| Alternativas genericas de deteccion de anomalias (Isolation Forest, LSTM-AE) | no disponible | series temporales | no disponible | variable | variable |

No se dispone de comparaciones publicadas con modelos equivalentes de deteccion de anomalias en movimiento en la informacion proporcionada.

## Limitaciones y advertencias

- El error de reconstruccion no es una medida validada de esfuerzo fisico ni de riesgo de lesion, pese al nombre del proyecto.
- Recall bajo: el detector IMU omite 147 de 232 ventanas anomalas en test; el de keypoints omite 144 de 248.
- Evaluacion limitada a dos participantes retenidos en el caso de keypoints y a dos trabajadores en IMU; la generalizacion es incierta.
- Los ficheros de la raiz del repositorio no forman un conjunto funcional: `model.onnx` es el de keypoints mientras que `config.json` y `scaler.npz` pertenecen a un baseline IMU denso anterior. Deben usarse exclusivamente los de `imu/` o `keypoint/`.
- El escalado se aplica fuera del grafo ONNX; omitirlo o mezclar ficheros de carpetas distintas produce resultados incorrectos.
- Riesgo de falsos positivos por cambios de sensor, colocacion o sujeto no representados en entrenamiento.
- Licencia MIT permite uso comercial, pero no hay garantias ni validacion clinica o ergonomica.
- No procesa texto ni dispone de capacidades generativas, de razonamiento o multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/hackathon-team3-movement-strain-ae
- Repositorio del proyecto en GitHub: https://github.com/iaac-maai/2627-t1-aim1-g03-hackathon-motion-atlas
- Notebook de keypoints: https://github.com/iaac-maai/2627-t1-aim1-g03-hackathon-motion-atlas/blob/main/01_autoencoder/keypoint_anomaly.ipynb
- Carpeta del modelo IMU: https://huggingface.co/iaac-maai/2627-t1-aim1-g03-motion-atlas-movement-autoencoder/tree/main/imu
- Carpeta del modelo de keypoints: https://huggingface.co/iaac-maai/2627-t1-aim1-g03-motion-atlas-movement-autoencoder/tree/main/keypoint
- ONNX de keypoints (commit fijado): https://huggingface.co/iaac-maai/2627-t1-aim1-g03-motion-atlas-movement-autoencoder/blob/5cd945c7423785d8de38b26e1b7fbd0d04e78b91/keypoint/model.onnx
