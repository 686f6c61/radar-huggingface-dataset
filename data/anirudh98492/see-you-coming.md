# anirudh98492/see-you-coming

## Resumen

SEE YOU COMING es un conjunto de dos redes neuronales publicadas en formato ONNX por Kartikeya Anirudh Pisipati (Universidad de Florida) como parte de un proyecto de simulacion de conduccion autonoma. El paquete incluye un predictor de trayectorias peatonales basado en LSTM (`lstm_v3.onnx`) y un detector de personas derivado de YOLO11n (`yolo11n_sim_960_night.onnx`) afinado sobre imagenes de un simulador PyBullet. El objetivo es predecir donde caminara un peaton en los proximos 3,2 segundos a partir de su historial de 2,8 segundos y 33 caracteristicas de contexto (bordillo, paso de cebra, coches cercanos, otras personas).

La relevancia del paquete es practica: ambos modelos se exportan a ONNX y funcionan solo con ONNX Runtime, sin PyTorch ni GPU, lo que facilita su despliegue en servicios ligeros y en el navegador (existe una demo en Hugging Face Spaces). El LSTM no predice posiciones absolutas sino una correccion sobre la hipotesis de velocidad constante, entrenada con pistas filtradas por Kalman y ruido de camara de 0 a 0,3 m.

Es importante subrayar que todo el desarrollo se ha realizado en simulacion: un unico pueblo, una unica camara (1,3 m de altura, 90 grados) y ningun conjunto de datos publico real como ETH/UCY. El propio autor lo etiqueta como material de investigacion y docencia, no como componente certificado de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM (predictor de trayectorias) + YOLO11n (detector de personas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Historial de 2,8 s (8 puntos, 0,4 s de separacion) y horizonte de prediccion de 3,2 s (8 puntos); entrada LSTM (personas, 7, 35) |
| Tipos de cuantizacion | no disponible (exportado en ONNX float32) |
| Idiomas soportados | no aplica (modelos de vision y trayectoria, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`lstm_v3.onnx`, `yolo11n_sim_960_night.onnx`) |

## Arquitectura y entrenamiento

El predictor de trayectorias es una LSTM que recibe dos tensores: `x` de forma (personas, 7, 35), que contiene los 7 desplazamientos entre los 8 puntos de historial normalizados por `scale` mas 33 caracteristicas de contexto normalizadas (bordillo, paso de cebra y su semaforo, coche mas cercano, coche robot y las 3 personas mas cercanas), y `cv` de forma (personas, 8, 2), la estimacion por velocidad constante. La salida `offsets` de forma (personas, 8, 2) expresa en metros la correccion respecto a la ultima posicion observada. Se entreno sobre pistas ruidosas filtradas con Kalman, con ruido de camara simulado de 0 a 0,3 m. El wrapper `code/predictor.py` incluye ademas una puerta de movimiento y un indicador de oscilacion.

El detector de personas es un YOLO11n afinado en dos fases: primero sobre 2.717 imagenes autoetiquetadas del simulador y despues sobre imagenes de dia, noche, sombra y ropa oscura. La entrada es una imagen RGB con letterbox a un multiplo de 32 (forma dinamica, 960 px en la version publicada). El pre y postprocesado (letterbox y NMS) estan implementados en `code/yolo_onnx.py` usando solo ONNX Runtime. El repositorio incluye un `export_report.txt` que verifica que las salidas ONNX coinciden con los originales de PyTorch.

## Capacidades

- Prediccion de trayectorias peatonales a 3,2 s vista con 8 puntos de salida a intervalos de 0,4 s.
- Deteccion de personas en imagenes RGB de simulador, con precision 0,90 y recall 0,84 de dia (mAP50 0,91) y recall 0,88 de dia / 0,80 de noche en el modelo dia+noche.
- Correccion sobre velocidad constante: el modelo aprende el residuo respecto a la hipotesis CV, lo que reduce el error en pistas ruidosas.
- Uso de contexto estructurado (33 caracteristicas) para mejorar la prediccion en cruces y situaciones con trafico.
- Inferencia ligera solo con ONNX Runtime (sin PyTorch ni GPU), con latencia p95 de 0,48 ms para el LSTM y 6,5 ms para una peticion completa con 1 a 8 personas.
- Ejecucion en navegador mediante la demo de Hugging Face Spaces.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un componente de vision y prediccion de movimiento.

## Casos de uso

- Simulacion de conduccion autonoma: integrar el LSTM y el detector en un bucle de PyBullet para evaluar politicas de navegacion segura; el autor reporta que con posiciones del simulador los choques bajan del 52 % (reactivo) al 1-2 % con prediccion.
- Investigacion academica en prediccion de trayectorias: usar el modelo como linea base reproducible en ONNX para comparar con metodos de velocidad constante u otros predictores en entornos simulados.
- Prototipado de sistemas de evitacion de peatones en robotica movil: el wrapper `predictor.py` expone una API sencilla (`predict`) con historial `[t, x, y]` y contexto opcional.
- Servicio de inferencia sin GPU: desplegar el LSTM en un contenedor CPU con ONNX Runtime para un servicio de prediccion de bajo coste (el autor incluye un servicio Docker con Prometheus y Grafana).
- Deteccion de personas en imagenes nocturnas simuladas: el modelo dia+noche mantiene recall 0,80 de noche, util para probar pipelines de vision en condiciones de baja luz antes de pasar a datos reales.
- Docencia y formacion: el paquete incluye codigo de pre/postprocesado YOLO en ONNX, verificacion de exportacion y una demo en navegador, lo que lo hace adecuado para explicar el ciclo completo de entrenamiento, exportacion y despliegue.
- Evaluacion de robustez ante ruido de camara: el modelo fue entrenado con ruido de 0 a 0,3 m y filtrado Kalman, por lo que sirve para estudiar como el ruido de percepcion afecta a la seguridad (el autor muestra que con la camara real del coche el LSTM no supera a velocidad constante: 94 vs 97 ejecuciones exitosas, p = 0,375).

## Benchmarks y rendimiento

Error de prediccion a 3,2 s vista sobre 56.021 ejemplos de validacion:

| Entrada | Velocidad constante | LSTM v3 |
|---|---|---|
| Pistas limpias | 1,245 m | 1,010 m |
| Ruido de camara 0,3 m, filtrado Kalman | 2,563 m | 1,176 m |
| Errores reales de la camara del coche (held out) | 3,148 m | 1,866 m |

Evaluacion final en el coche (v6, 100 semillas nuevas, codigo congelado, emparejadas por semilla):

| Metrica | Resultado |
|---|---|
| Ejecuciones que tocan a una persona (posiciones del simulador) | 52 % reactivo, 1 % velocidad constante, 2 % LSTM |
| Ejecuciones exitosas con camara del coche | 94 (LSTM) vs 97 (velocidad constante), p = 0,375 |
| Latencia LSTM (p95) | 0,48 ms |
| Latencia peticion completa 1-8 personas (p95) | 6,5 ms |

Detector YOLO11n:

| Modelo | Precision | Recall | mAP50 |
|---|---|---|---|
| Dia, 960 px | 0,90 | 0,84 | 0,91 |
| Dia + noche | no disponible | 0,88 dia / 0,80 noche | no disponible |

Verificacion LIME: ocultar las 3 regiones mas importantes de la imagen reduce la confianza de 0,70 a 0,14, frente a 0,68 con 3 regiones aleatorias.

## Requisitos de hardware

- Inferencia solo con ONNX Runtime en CPU; no requiere GPU ni PyTorch.
- VRAM estimada: no disponible; el paquete esta pensado para ejecucion en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente para las latencias reportadas (0,48 ms p95 para el LSTM, 6,5 ms p95 para peticiones de 1 a 8 personas).
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (Python), navegador via Hugging Face Spaces, servicio Docker con Prometheus y Grafana incluido en el repositorio de GitHub.
- Throughput estimado: no disponible de forma explicita; las latencias p95 indicadas implican capacidad de miles de peticiones por segundo en CPU para el LSTM.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos de prediccion de trayectorias (por ejemplo, basados en ETH/UCY) en la informacion disponible. El unico punto de comparacion interno es la linea base de velocidad constante, con los resultados de la tabla de benchmarks. Frente a detectores YOLO11n genericos, el modelo aqui publicado esta afinado exclusivamente sobre imagenes del simulador PyBullet y no se ha validado en imagenes reales, por lo que no es directamente comparable con pesos preentrenados en COCO.

## Limitaciones y advertencias

- Entrenado y evaluado solo en simulacion: un unico pueblo, una unica camara (1,3 m de altura, 90 grados). No validado en calles reales ni en conjuntos publicos como ETH/UCY.
- La ventaja offline del LSTM no se traslada a la conduccion con camara real: con la camara del coche, el LSTM no supera a velocidad constante (p = 0,375).
- Una version v4 entrenada con errores reales de camara reinyectados fue mejor offline pero peor en el coche, y no se publica.
- El contexto es critico: con las 33 caracteristicas a cero (media de entrenamiento), el error a 3,2 s vista es de 0,55 a 2,88 m segun la direccion de marcha, frente a 0,13-0,65 m con contexto real de calle.
- No es un componente certificado de seguridad; el autor lo destina a investigacion y docencia.
- Licencia no disponible: no se puede confirmar el uso comercial.
- El detector esta afinado en imagenes de simulador (dia, noche, sombra, ropa oscura) y no se ha probado en camaras reales.
- No hay informacion sobre sesgos, alucinacion (no aplica a un modelo de vision/prediccion) ni soporte multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/anirudh98492/see-you-coming
- Demo en navegador: https://huggingface.co/spaces/anirudh98492/see-you-coming-demo
- Codigo, simulador, evaluacion y servicio Docker: https://github.com/anirudhkartikeya/aisystems (carpeta `robot_nav_project/`)
