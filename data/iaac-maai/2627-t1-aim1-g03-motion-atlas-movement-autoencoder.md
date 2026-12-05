# iaac-maai/2627-t1-aim1-g03-motion-atlas-movement-autoencoder

## Resumen

Motion Atlas es un conjunto de dos autoencoders desarrollados por el Grupo 3 del programa IAAC MAAI (Master in Advanced Architecture) para el hackathon AI Methods I y el proyecto Motion Atlas. El objetivo es reconstruir el movimiento de trabajadores de la construccion a partir de sensores inerciales portables (IMU) o de keypoints de pose extraidos de video, y utilizar el error de reconstruccion como puntuacion de anomalia. La premisa es que las actividades normales se reconstruyen con bajo error y las anomalias (movimientos atipicos o de riesgo) con error alto.

El repositorio contiene dos modelos independientes: un autoencoder convolucional 1D para ventanas de 200 pasos temporales y 18 canales IMU, y un autoencoder denso para ventanas de 48 fotogramas y 34 coordenadas de pose. Ambos se distribuyen en formato ONNX con sus ficheros de configuracion y escalado, lo que facilita su integracion en servicios de inferencia ligeros. Los modelos se entrenaron exclusivamente con actividades normales (aprendizaje no supervisado) y se evaluaron contra actividades de comparacion etiquetadas como anomalas.

Es relevante por su enfoque practico: demuestra un pipeline completo de deteccion de anomalias en series temporales de sensores corporales con resultados medibles (ROC AUC 0.839 en IMU y 0.784 en keypoints) y con una licencia permisiva MIT. No obstante, los propios autores advierten que el error de reconstruccion no constituye una medida validada de esfuerzo fisico ni de riesgo de lesion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder Conv1D (IMU) y autoencoder denso (keypoint) |
| Parametros totales | 423.792 (modelo keypoint); no disponible (modelo IMU) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de 200 pasos x 18 canales (IMU) y 48 fotogramas x 34 coordenadas (keypoint) |
| Tipos de cuantizacion | no disponible (se distribuye en float32 ONNX) |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx) con config.json y scaler.npz |

## Arquitectura y entrenamiento

El modelo IMU es un autoencoder convolucional 1D con dimension latente de 32. Recibe ventanas float32 de forma (batch, 200, 18), equivalentes a dos segundos a 100 Hz, con los ejes de acelerometro y giroscopio de los sensores de pantalon, espalda y mano en el orden exacto definido en `imu/config.json`. El preprocesado aplica z-score por canal con media y desviacion de `imu/scaler.npz` fuera del grafo ONNX. La entrada se denomina `sensor_window` y la salida `reconstruction`. Se entreno solo con actividades normales (tareas 13, 14 y 15) y se probo con actividades anomalas (tareas 7, 8, 11 y 12), con particion por trabajadores: 1-9 entrenamiento, 10-11 validacion y 12-13 test (1.566 / 175 / 406 ventanas). El umbral de anomalia es 1,6177, el percentil 95 del error de validacion normal.

El modelo keypoint es un autoencoder denso que aplana ventanas de 48 fotogramas x 34 coordenadas (17 articulaciones) en 1.632 valores, los proyecta mediante 128 unidades ocultas a un embedding de 16 valores y los reconstruye a traves de otras 128 unidades ocultas. Tiene 423.792 parametros. Se entreno con los participantes 1-9 (validacion 10-11, test 12-13) usando las tareas 13, 14 y 15 como referencia y las tareas 7, 8, 11 y 12 como clase de comparacion. El umbral de marcado es el percentil 90 del MSE de ventana en validacion (0,6588). No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; es aprendizaje no supervisado puro basado en error de reconstruccion.

## Capacidades

- Reconstruccion de ventanas temporales de movimiento a partir de senales IMU (18 canales, 200 pasos) y de keypoints de pose 2D (34 coordenadas, 48 fotogramas).
- Deteccion de anomalias no supervisada mediante error cuadratico medio de reconstruccion, con umbrales calibrados sobre validacion.
- Extraccion de embeddings latentes compactos (32 dimensiones en IMU, 16 en keypoint) utiles para clustering o visualizacion.
- Inferencia ligera en formato ONNX, compatible con ONNX Runtime y despliegue en servidor.
- Integracion con la API de Motion Atlas para analisis de CSV de sensores y de pose extraida de video.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling ni agentes multi-paso.
- Capacidad multilingue limitada a etiquetas en ingles; no es un modelo de lenguaje.

## Casos de uso

- Monitorizacion ergonomica en obra: analizar ventanas de 2 segundos de IMU de trabajadores y marcar aquellas cuyo error de reconstruccion supera 1,6177 para revision manual por parte de un prevencionista.
- Analisis de video de seguridad laboral: extraer keypoints de pose con un estimador externo, agruparlos en ventanas de 48 fotogramas y usar el autoencoder denso para identificar secuencias de movimiento atipicas.
- Control de calidad de datos de sensores: detectar ventanas corruptas o fuera de distribucion en pipelines de captura IMU usando el error de reconstruccion como filtro previo al etiquetado.
- Investigacion en reconocimiento de actividades: emplear los embeddings latentes de 16 o 32 dimensiones como caracteristicas compactas para clasificadores posteriores o estudios de clustering de tareas.
- Prototipado rapido en entornos con recursos limitados: desplegar el ONNX en CPU o en dispositivos edge gracias al reducido tamano del repositorio (0,1 GB) y al bajo numero de parametros del modelo keypoint.
- Educacion y demostraciones: servir como ejemplo reproducible de pipeline no supervisado de deteccion de anomalias en series temporales con particion por sujeto y umbrales calibrados.
- Preprocesado para sistemas de alerta temprana: combinar la puntuacion de anomalia con reglas de negocio para priorizar revisiones de fragmentos de video o de registros de sensores.

## Benchmarks y rendimiento

Modelo IMU (test sobre trabajadores 12-13, 406 ventanas):

| Metrica | Valor |
|---|---:|
| ROC AUC | 0,839 |
| Precision | 0,934 |
| Recall | 0,366 |
| F1-score | 0,526 |

El detector es preciso pero omite muchas anomalias: 147 de 232 ventanas anomalas de test no se marcan.

Modelo keypoint (test sobre participantes 12-13, 396 ventanas):

| Split / metrica | Valor |
|---|---:|
| Train, actividades de referencia, MSE en epoca 39 | 0,1039 |
| Validacion, actividades de referencia, MSE en epoca 39 | 0,2079 |
| Validacion, umbral (percentil 90 del MSE) | 0,6588 |
| Test, todas las ventanas, MSE medio | 0,4320 |
| Test, ROC AUC entre umbrales | 0,784 |
| Test, en umbral de validacion, precision (comparacion) | 0,846 |
| Test, en umbral de validacion, recall (comparacion) | 0,419 |

Matriz de confusion en test (396 ventanas): 129 verdaderos negativos, 19 falsos positivos, 144 falsos negativos y 104 verdaderos positivos. De 123 ventanas marcadas, 104 corresponden a actividades de comparacion; se marcan 104 de 248 ventanas de comparacion y se omiten 144.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en ambos modelos; el keypoint tiene 423.792 parametros y el IMU es igualmente compacto, por lo que caben en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; funciona en CPU con ONNX Runtime. Cualquier GPU con soporte CUDA (GTX 1650, RTX 3060, RTX 4090, A100, H100) acelera la inferencia pero no es necesaria.
- Cabe en GPU consumer: si, en todas las gamas, incluidas integradas, dado el reducido tamano.
- Opciones de despliegue: ONNX Runtime (CPU/CUDA), servidores compatibles con ONNX, integracion en la API de Motion Atlas; no se distribuyen pesos GGUF ni se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de una comparativa publicada con otros autoencoders de deteccion de anomalias en la informacion proporcionada. Como referencia cualitativa, la model card menciona dos baselines internos comparados en las curvas ROC de test, pero no se detallan sus especificaciones ni resultados numericos.

| Modelo | Parametros | Contexto / ventana | ROC AUC test | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Motion Atlas IMU (Conv1D-32) | no disponible | 200 x 18 | 0,839 | MIT | Hugging Face (ONNX) |
| Motion Atlas keypoint (denso) | 423.792 | 48 x 34 | 0,784 | MIT | Hugging Face (ONNX) |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El error de reconstruccion no es una medida validada de esfuerzo fisico ni de riesgo de lesion; los propios autores lo advierten explicitamente.
- Recall bajo: 0,366 en IMU y 0,419 en keypoint, lo que implica que se pierden la mayoria de anomalias reales en produccion.
- Evaluacion limitada: solo dos sujetos en test (trabajadores 12-13 o participantes 12-13), lo que reduce la generalizacion a otras poblaciones y condiciones.
- Los ficheros de la raiz del repositorio no forman un conjunto funcional: `model.onnx` es una copia del modelo keypoint, mientras que `config.json` y `scaler.npz` pertenecen a un baseline IMU denso anterior. Debe usarse siempre el conjunto completo de `imu/` o de `keypoint/`.
- Mezclar ficheros de carpetas distintas produce formas o escalados incorrectos; el preprocesado z-score debe aplicarse fuera del grafo ONNX con el `scaler.npz` correspondiente.
- Sesgos conocidos: no documentados, pero el entrenamiento con pocos sujetos y tareas concretas puede introducir sesgo hacia esos patrones de movimiento.
- Riesgo de alucinacion: no aplica al no ser un modelo generativo; el riesgo equivalente es el falso negativo o falso positivo en la deteccion.
- Limitaciones de idioma: etiquetas y documentacion solo en ingles; no procesa texto.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin restricciones adicionales documentadas.
- En produccion conviene calibrar el umbral sobre datos propios y combinar la puntuacion con revision humana, dado el bajo recall.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g03-motion-atlas-movement-autoencoder
- Carpeta IMU: https://huggingface.co/iaac-maai/2627-t1-aim1-g03-motion-atlas-movement-autoencoder/tree/main/imu
- Carpeta keypoint: https://huggingface.co/iaac-maai/2627-t1-aim1-g03-motion-atlas-movement-autoencoder/tree/main/keypoint
- ONNX keypoint (commit 5cd945c): https://huggingface.co/iaac-maai/2627-t1-aim1-g03-motion-atlas-movement-autoencoder/blob/5cd945c7423785d8de38b26e1b7fbd0d04e78b91/keypoint/model.onnx
- Notebook keypoint ejecutado: https://github.com/iaac-maai/2627-t1-aim1-g03-hackathon-motion-atlas/blob/main/01_autoencoder/keypoint_anomaly.ipynb
- Repositorio del hackathon: https://github.com/iaac-maai/2627-t1-aim1-g03-hackathon-motion-atlas
