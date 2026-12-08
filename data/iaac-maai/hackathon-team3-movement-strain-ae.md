# iaac-maai/hackathon-team3-movement-strain-ae

## Resumen

Movement-Strain Autoencoders es un paquete de dos autocodificadores publicados por el grupo 03 del hackathon IAAC MaAI (curso 2026-2027, Term 1, asignatura AI Methods I, track A1) bajo el paraguas del proyecto Motion Atlas. El repositorio contiene dos modelos independientes en formato ONNX: un autocodificador convolucional 1D que reconstruye ventanas de 200 pasos temporales y 18 canales de sensores inerciales (IMU) colocados en trabajadores de construccion, y un autocodificador denso que reconstruye ventanas de 48 fotogramas y 34 coordenadas de pose 2D extraidas de video. En ambos casos la senal de anomalia es el error cuadratico medio de reconstruccion, entrenado de forma no supervisada solo con actividades consideradas normales.

El modelo resuelve un problema acotado pero real: detectar movimientos atipicos en entornos de obra a partir de datos de sensores portatiles o de video, sin necesidad de etiquetas de anomalia durante el entrenamiento. Los dos modelos son deliberadamente pequenos (el denso declara 423.792 parametros; el convolucional no publica el recuento) y estan pensados para inferencia ligera en servidor o en el borde, no para competicion de benchmarks generales.

Es relevante ahora por dos motivos. Primero, porque ejemplifica el patron correcto de publicacion de un detector de anomalias: separa claramente el modelo de reconstruccion del umbral de decision, documenta el escalado fuera del grafo ONNX y reporta metricas honestas (incluida una matriz de confusion con recall bajo). Segundo, porque el propio autor advierte de forma explicita que, pese al nombre del proyecto, el error de reconstruccion no es una medida validada de tension fisica ni de riesgo de lesion, lo que lo convierte en un caso de estudio util sobre como comunicar limitaciones en modelos de salud y seguridad laboral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos: autocodificador convolucional 1D (IMU) y autocodificador denso (keypoints) |
| Parametros totales | 423.792 en el modelo denso de keypoints; no disponible en el convolucional IMU |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de 200 x 18 (IMU) y 48 x 34 (keypoints) |
| Tipos de cuantizacion | No disponible (solo se distribuye ONNX en float32) |
| Idiomas soportados | Ingles (metadatos y documentacion); el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`), con `config.json` y `scaler.npz` asociados por carpeta |

## Arquitectura y entrenamiento

El modelo IMU (`imu/`) es un autocodificador convolucional 1D con dimension latente 32. Recibe tensores float32 de forma `(batch, 200, 18)`, equivalentes a dos segundos a 100 Hz, con los ejes de acelerometro y giroscopio de sensores en pantalon, espalda y mano, en el orden exacto que fija `imu/config.json`. El escalado z-score por canal `(raw - mean) / std` se aplica fuera del grafo ONNX con los valores de `imu/scaler.npz`; la entrada se denomina `sensor_window` y la salida `reconstruction`. El entrenamiento usa solo actividades normales (tareas 13, 14 y 15) y reserva las tareas 7, 8, 11 y 12 como anomalias de test. Los splits son por trabajador: trabajadores 1-9 para entrenamiento, 10-11 para validacion y 12-13 para test (1.566 / 175 / 406 ventanas). La puntuacion de anomalia es el error cuadratico medio de reconstruccion, con umbral `anomaly_threshold = 1.6177`, el percentil 95 de los errores de validacion sobre actividad normal.

El modelo de keypoints (`keypoint/`) es un autocodificador denso que aplana cada ventana de 48 fotogramas x 34 coordenadas (17 articulaciones) en 1.632 valores, los proyecta mediante 128 unidades ocultas a un embedding de 16 valores y reconstruye la ventana original a traves de otras 128 unidades ocultas. Se entrena sobre datos de pose 2D del dataset VTT-ConIoT, con la misma particion por participantes (1-9 entrenamiento, 10-11 validacion, 12-13 test) y las mismas tareas de referencia y comparacion. La puntuacion es de nuevo el MSE de reconstruccion, y el umbral se fija como el percentil 90 de los errores de ventana en validacion (0,6588). No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; es aprendizaje no supervisado puro sobre reconstruccion.

Un detalle de empaquetado importante: en la raiz del repositorio, `model.onnx` es una copia del modelo de keypoints, mientras que `config.json` y `scaler.npz` de la raiz pertenecen a un baseline denso de IMU anterior. Los ficheros de la raiz no forman un conjunto funcional; hay que usar siempre los tres ficheros de una misma subcarpeta (`imu/` o `keypoint/`). La carpeta `imu/notebook_conv1d32/` conserva el export original del notebook.

## Capacidades

- Reconstruccion de ventanas de movimiento a partir de 18 canales IMU (acelerometro y giroscopio en tres ubicaciones) a 100 Hz.
- Reconstruccion de ventanas de pose 2D de 48 fotogramas y 17 articulaciones a partir de keypoints extraidos de video.
- Puntuacion de anomalia por error cuadratico medio de reconstruccion, con umbrales calibrados sobre validacion (1,6177 para IMU; 0,6588 para keypoints).
- Aprendizaje no supervisado: no requiere ejemplos etiquetados de anomalia para entrenar.
- Inferencia via ONNX Runtime, sin dependencias de frameworks de deep learning pesados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision mas alla del postprocesado de keypoints ya extraidos por un estimador externo.
- No dispone de modo thinking, audio ni modalidad generativa.

## Casos de uso

- Monitorizacion de seguridad en obra con IMU: desplegar el modelo convolucional sobre las lecturas de sensores portatiles de los operarios y marcar ventanas de dos segundos cuyo error de reconstruccion supere 1,6177, para revision posterior por un responsable de prevencion. El recall de 0,366 implica que debe usarse como filtro de triaje, no como sistema de alarma automatica.
- Analisis de video de obra con pose estimation: extraer keypoints 2D con un estimador externo (MediaPipe, OpenPose), agruparlos en ventanas de 48 fotogramas y puntuar cada ventana con el modelo denso para localizar secuencias de movimiento atipicas en grabaciones historicas.
- Investigacion ergonomica: usar el error de reconstruccion como caracteristica descriptiva para segmentar actividades y comparar tareas, siempre con la advertencia de que no es una medida validada de tension fisica.
- Deteccion de deriva de sensores o fallos de captura: un error de reconstruccion persistentemente alto en un canal puede indicar calibracion incorrecta o sensor descolocado, aprovechando que el modelo aprende la distribucion normal de las senales.
- Prototipado rapido en el borde: al ser ONNX y de tamano reducido (repositorio de 0,1 GB), ambos modelos caben en dispositivos con recursos limitados y permiten validar un pipeline completo de captura, escalado, inferencia y umbral antes de invertir en modelos mayores.
- Docencia y hackathons: el repositorio sirve como plantilla reproducible de detector de anomalias con particion por sujeto, escalado fuera del grafo y metricas honestas, util para ensenar buenas practicas de evaluacion.
- Integracion en la API Motion Atlas: el modelo IMU alimenta el analisis de CSV de sensores y el de keypoints el analisis de video, segun la tabla de layout del repositorio.

## Benchmarks y rendimiento

Modelo IMU (convolucional 1D, latente 32), test sobre trabajadores 12-13:

| Metrica | Valor |
|---|---:|
| ROC AUC | 0,839 |
| Precision | 0,934 |
| Recall | 0,366 |
| F1-score | 0,526 |

El detector es preciso pero pierde 147 de las 232 ventanas anomalas del test.

Modelo de keypoints (denso, 423.792 parametros):

| Split | Metrica | Valor |
|---|---|---:|
| Entrenamiento, actividades de referencia | MSE de reconstruccion en epoca 39 | 0,1039 |
| Validacion, actividades de referencia | MSE de reconstruccion en epoca 39 | 0,2079 |
| Validacion, actividades de referencia | Umbral (percentil 90 del MSE por ventana) | 0,6588 |
| Test, todas las ventanas | MSE medio de reconstruccion | 0,4320 |
| Test, todas las ventanas | ROC AUC entre umbrales | 0,784 |
| Test, en el umbral de validacion | Precision para actividades de comparacion | 0,846 |
| Test, en el umbral de validacion | Recall para actividades de comparacion | 0,419 |

Matriz de confusion en test (396 ventanas):

| Actividad real | No marcadas | Marcadas |
|---|---:|---:|
| Referencia | 129 (VN) | 19 (FP) |
| Comparacion | 144 (FN) | 104 (VP) |

De 123 ventanas marcadas, 104 corresponden a actividades de comparacion; el mismo umbral marco 104 de las 248 ventanas de comparacion y dejo pasar 144. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en ambos casos. El modelo denso tiene 423.792 parametros (aproximadamente 1,7 MB en float32); el convolucional es del mismo orden de magnitud. El repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no necesita GPU dedicada. Cualquier GPU consumer (GTX 1650, RTX 3050, RTX 4090) ejecuta la inferencia sin problemas; tambien es viable en CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos embebidos con ONNX Runtime (Raspberry Pi, Jetson Nano) para el modelo denso.
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript, movil), integracion en servidores FastAPI o Flask, y exportacion a TensorRT o OpenVINO si se requiere latencia minima. No aplica vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano y la naturaleza de la operacion (una pasada de encoder y decoder sobre ventanas fijas), se espera latencia de milisegundos en CPU moderna, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Metricas publicadas |
|---|---|---|---|---|---|
| Movement-Strain AE (IMU) | Conv1D AE | No disponible | 200 x 18 | MIT | ROC AUC 0,839; F1 0,526 |
| Movement-Strain AE (keypoints) | Dense AE | 423.792 | 48 x 34 | MIT | ROC AUC 0,784; precision 0,846; recall 0,419 |
| Autoencoders genericos de series temporales (p. ej. variantes LSTM/TCN) | No disponible | No disponible | Variable | Variable | No disponible |
| Estimadores de riesgo ergonomico basados en reglas (REBA, RULA) | Sistema experto | No aplica | Angulos articulares | No aplica | No disponible |

La comparacion con modelos publicos equivalentes no esta disponible en la informacion proporcionada. Frente a los metodos de reglas ergonomicas, la diferencia clave es que este modelo aprende la distribucion normal de los datos en lugar de aplicar umbrales angulares fijos, pero carece de validacion clinica o ergonomica.

## Limitaciones y advertencias

- El error de reconstruccion no es una medida validada de tension fisica ni de riesgo de lesion, pese al nombre "Movement-Strain" del proyecto. El propio autor lo advierte en la model card.
- Recall bajo en ambos modelos: 0,366 en IMU y 0,419 en keypoints. Detectan menos de la mitad de las ventanas anomalas, por lo que no son aptos como sistema de alarma automatica.
- Evaluacion con muy pocos sujetos: dos trabajadores en test para el modelo IMU y dos participantes en test para el de keypoints. La generalizacion a otras poblaciones, tareas y entornos no esta demostrada.
- Los umbrales (1,6177 y 0,6588) estan calibrados sobre los splits de validacion de este dataset concreto; reutilizarlos en otro contexto requiere recalibracion.
- Riesgo de confusion por empaquetado: los ficheros de la raiz del repositorio no forman un conjunto funcional y mezclar `model.onnx`, `config.json` y `scaler.npz` de carpetas distintas produce formas o escalados incorrectos.
- El escalado z-score se aplica fuera del grafo ONNX; olvidarlo o aplicarlo con estadisticos distintos invalida las puntuaciones.
- Sesgos conocidos: no documentados de forma explicita, pero la particion por sujeto y el reducido numero de participantes sugieren sensibilidad a caracteristicas individuales de movimiento, tipo de sensor y colocacion.
- El modelo de keypoints depende de la calidad de un estimador de pose externo; errores de keypoints se propagan directamente al error de reconstruccion.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin garantias. Aun asi, el uso en contextos de seguridad laboral exige validacion independiente y supervision humana.
- No apto para diagnosticos medicos, evaluaciones de riesgo de lesion ni decisiones disciplinarias o de salud sobre trabajadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/hackathon-team3-movement-strain-ae
- Repositorio del proyecto en GitHub: https://github.com/iaac-maai/2627-t1-aim1-g03-hackathon-motion-atlas
- Notebook de keypoints: https://github.com/iaac-maai/2627-t1-aim1-g03-hackathon-motion-atlas/blob/main/01_autoencoder/keypoint_anomaly.ipynb
- Modelo ONNX de keypoints (commit fijado): https://huggingface.co/iaac-maai/2627-t1-aim1-g03-motion-atlas-movement-autoencoder/blob/5cd945c7423785d8de38b26e1b7fbd0d04e78b91/keypoint/model.onnx
- Repositorio alternativo referenciado en la model card: https://huggingface.co/iaac-maai/2627-t1-aim1-g03-motion-atlas-movement-autoencoder
