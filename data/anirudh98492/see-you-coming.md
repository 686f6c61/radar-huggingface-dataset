# anirudh98492/see-you-coming

## Resumen

SEE YOU COMING es un paquete de dos modelos ONNX desarrollado por Kartikeya Anirudh Pisipati (University of Florida) como parte de un proyecto de coche autónomo simulado: un predictor de trayectorias peatonales basado en LSTM y un detector de personas basado en YOLO11n. El primero recibe 2,8 s de historial de un peatón (8 puntos a 0,4 s) junto con 33 características de contexto de la escena (aceras, pasos de cebra, semáforos, coches y los 3 peatones más cercanos) y predice su posición en los 3,2 s siguientes como una corrección a la estimación de velocidad constante.

El modelo se justifica como pieza de un simulador de conducción escrito en PyBullet y está pensado para ejecutarse en CPU con ONNX Runtime, sin PyTorch ni GPU. La parte de detección usa YOLO11n afinado sobre 2.717 imágenes sintéticas de simulador, con una variante día/noche a 960 px.

Es relevante como ejemplo de ingeniería de sistemas de IA de extremo a extremo (dataset, entrenamiento, exportación a ONNX, servicio Docker con Prometheus y Grafana), pero su alcance es exclusivamente de investigación y docencia: los resultados son de simulación y no hay validación en calles reales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM (predictor de trayectorias) + YOLO11n (detector de personas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | No es un modelo de lenguaje: entrada de 7 pasos (2,8 s) de historial y salida de 8 pasos (3,2 s) |
| Tipos de cuantizacion | no disponible (exportación en float32 a ONNX) |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`lstm_v3.onnx`, `yolo11n_sim_960_night.onnx`) |

## Arquitectura y entrenamiento

El componente de predicción es una LSTM que toma dos entradas: `x` de forma `(personas, 7, 35)` —los 7 intervalos entre 8 puntos de historial separados 0,4 s, más 33 características de contexto normalizadas— y `cv` de forma `(personas, 8, 2)` con la trayectoria de velocidad constante. La salida son `offsets` de forma `(personas, 8, 2)` en metros, es decir, posiciones futuras relativas al último punto observado. El modelo aprende una corrección sobre la hipótesis de velocidad constante y se entrenó con pistas ruidosas filtradas con Kalman y ruido de cámara de 0 a 0,3 m. La validación offline usó 56.021 ejemplos.

El detector es un YOLO11n entrenado con 2.717 imágenes autoetiquetadas del simulador y afinado después con imágenes de día, noche, sombras y ropa oscura. La entrada es una imagen RGB con letterbox a múltiplo de 32 y tamaño de 960 px. El repositorio incluye `export_report.txt`, que documenta que las salidas ONNX coinciden con los originales de PyTorch. No se indica el número de tokens, el uso de RLHF/DPO ni la composición detallada del dataset más allá de lo anterior.

## Capacidades

- Predicción de trayectorias futuras de peatones a 3,2 s (8 puntos, 0,4 s de separación) condicionada a 33 características de contexto de la escena.
- Detección de personas en imágenes RGB de simulador, con soporte de día y noche.
- Ejecución en CPU con ONNX Runtime, sin dependencias de PyTorch ni GPU.
- Corrección sobre línea base de velocidad constante; el repositorio incluye también la propia línea base y una "motion gate" y una bandera de "wobble".
- Pre y postprocesado de YOLO implementados solo con ONNX Runtime (letterbox y NMS) en `code/yolo_onnx.py`.
- Sin capacidades de generación de texto, razonamiento general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación sobre predicción de trayectorias: el modelo sirve como línea base reproducible (LSTM frente a velocidad constante) sobre un dataset sintético con DOI propio, útil para comparar métodos de predicción peatonal en entornos controlados.
- Enseñanza de sistemas de conducción autónoma: el paquete completo (predictor, detector, simulador PyBullet y evaluación) permite a estudiantes recorrer el ciclo completo de un sistema de percepción-planificación.
- Evaluación de planificación de movimiento en simulación: el coche simulado usa las trayectorias predichas para decidir frenadas y trayectorias, reduciendo los choques al 1–2 % frente al 52 % de un enfoque reactivo.
- Integración en pipelines de robótica sim-to-real (fase de prototipado): la exportación ONNX permite desplegar el predictor en un servicio CPU sin reescribir la inferencia.
- Monitorización de servicios de inferencia: el proyecto incluye un servicio Docker con Prometheus y Grafana, útil como caso de estudio de observabilidad para modelos ONNX.
- Detección de personas en imágenes nocturnas de simulador: la variante día/noche (recall 0,80 de noche) sirve para probar detectores en condiciones de iluminación adversas dentro del simulador.
- Prototipado de alertas de trayectoria en un demo interactivo en el navegador (Space del autor), sin necesidad de instalación.

## Benchmarks y rendimiento

Error de predicción a 3,2 s sobre 56.021 ejemplos de validación:

| Entrada | Velocidad constante | LSTM v3 |
|---|---|---|
| Pistas limpias | 1,245 m | 1,010 m |
| Ruido de cámara 0,3 m, filtrado Kalman | 2,563 m | 1,176 m |
| Errores reales de cámara del coche (held out) | 3,148 m | 1,866 m |

Evaluación en el coche (v6, 100 semillas nuevas, código congelado):

| Métrica | Resultado |
|---|---|
| Ejecuciones que tocan a una persona (posiciones de simulador) | 52 % reactivo, 1 % velocidad constante, 2 % LSTM |
| Ejecuciones exitosas con cámara propia | 94 (LSTM) frente a 97 (velocidad constante), p = 0,375 |
| Latencia LSTM | 0,48 ms (p95) |
| Latencia petición completa (1–8 personas) | 6,5 ms (p95) |

YOLO11n (detección de personas):

| Modelo | Métricas |
|---|---|
| Día, 960 px | Precisión 0,90, recall 0,84, mAP50 0,91 |
| Día + noche | Recall 0,88 de día, 0,80 de noche |
| LIME (ocultar 3 regiones top) | Confianza baja de 0,70 a 0,14 (0,68 con regiones aleatorias) |

Con contexto nulo (media de entrenamiento), el error a 3,2 s para una persona a 1,3 m/s oscila entre 0,55 y 2,88 m según la dirección; con contexto real de calle, entre 0,13 y 0,65 m.

## Requisitos de hardware

- Inferencia en CPU: ambos modelos están exportados a ONNX y se ejecutan con ONNX Runtime sin GPU.
- VRAM: no aplica; no se requiere GPU. No se publica el consumo de memoria RAM.
- Latencia medida: 0,48 ms (p95) para la LSTM y 6,5 ms (p95) para una petición completa con 1–8 personas.
- Opciones de despliegue: ONNX Runtime (Python, con `onnxruntime`, `numpy` y `opencv-python-headless`), servicio Docker con Prometheus y Grafana incluido en el repositorio del proyecto y demo en navegador mediante el Space del autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEE YOU COMING (este) | LSTM + YOLO11n, ONNX | no disponible | 2,8 s de historial, 33 features | no disponible | Hugging Face, repo GitHub y Space |
| Modelos de predicción peatonal tipo Social-LSTM / Trajectron++ | Redes sociales / grafos | no disponible en esta ficha | Trayectorias multiagente | Varía | Literatura y repos públicos; no comparado en la info disponible |
| YOLO11n estándar (Ultralytics) | Detector de objetos | ~2,6 M (referencia general) | Imagen | AGPL-3.0 / comercial (Ultralytics) | Ultralytics; no comparado en la info disponible |

No se han publicado comparaciones directas con modelos externos en la información disponible. Las cifras anteriores de modelos alternativos son referencias generales y no forman parte de la documentación del autor.

## Limitaciones y advertencias

- Solo simulación: personas, tráfico e imágenes provienen de un único pueblo de PyBullet y de una única cámara (1,3 m de altura, 90 grados). No hay validación en datasets públicos como ETH/UCY ni en imágenes reales.
- La ventaja offline de la LSTM no se trasladó a la conducción con cámara real: 94 ejecuciones exitosas frente a 97 de la velocidad constante (p = 0,375). El error de percepción, no el predictor, limita la seguridad.
- Una versión entrenada con errores de cámara reproducidos (v4) fue mejor offline pero peor en el coche y no se publica.
- No es un componente certificado para seguridad; es material de investigación y docencia.
- Dependencia crítica del contexto: con las 33 características a cero las predicciones empeoran de forma notable (hasta 2,88 m de error a 3,2 s).
- Licencia no disponible: debe consultarse con el autor antes de cualquier uso redistributivo o comercial.
- No hay información sobre sesgos, idiomas ni robustez fuera del dominio de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anirudh98492/see-you-coming
- Demo en navegador (Space): https://huggingface.co/spaces/anirudh98492/see-you-coming-demo
- Dataset de entrenamiento: https://huggingface.co/datasets/anirudh98492/see-you-coming-dataset
- DOI del dataset: https://doi.org/10.5281/zenodo.25507238
- Código y simulador: https://github.com/anirudhkartikeya/aisystems (carpeta `robot_nav_project/`)
