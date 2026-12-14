# ericng17/traffic-dstfgcn-28cam

## Resumen

DSTFGCN (Dynamic Spatio-Temporal Fusion Graph Convolutional Network) es un modelo de previsión de tráfico aplicado a 28 cámaras de la ciudad de Ho Chi Minh (HCMC). Lo publica el usuario ericng17 en Hugging Face como adaptación de tesis del trabajo original de Pan et al. (Neural Networks, 2026). No es un modelo de lenguaje: es una red neuronal espaciotemporal para series temporales multivariantes sobre un grafo de sensores.

El modelo predice la presencia media de vehículos dentro de una región de interés (ROI) para cada cámara, no el flujo de cruce. Trabaja con historial de 60 pasos de un minuto y genera 60 pasos futuros separados, con horizontes de reporte destacados a 15, 30 y 60 minutos. El conjunto de datos consta de 39.650 pasos de un minuto, 28 cámaras y cuatro grupos de vehículos, con particiones cronológicas idénticas a las usadas por STGCN, DCRNN y GraphWaveNet.

La relevancia es limitada y muy específica: se trata de un checkpoint en fase temprana (el autor indica que el entrenamiento completo acaba de empezar y no hay puntuación de test todavía). Cuenta con 1.714.062 parámetros, licencia no declarada y cero descargas en el momento de la consulta. Es útil como referencia reproducible de una adaptación de DSTFGCN a un dataset urbano concreto, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSTFGCN (Dynamic Spatio-Temporal Fusion Graph Convolutional Network), basada en Pan et al., Neural Networks 201 (2026) 108989 |
| Parametros totales | 1.714.062 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 60 pasos de un minuto de historial; salida de 60 pasos futuros de un minuto |
| Tipos de cuantizacion | no disponible (entrenamiento en FP32; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de series temporales, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | checkpoint de PyTorch (pytorch); no se especifica safetensors ni GGUF |
| Tamano del repositorio | 0.3 GB |
| Entradas | 28 camaras, cuatro grupos de vehiculos, grafo kNN4 de 64 aristas no dirigidas |
| Dataset | 39.650 pasos de un minuto; ID `3ff01b6a916b9243ece0cff19eb44fac5b47626fa442a846bc3e8bf23cd0a081` |
| Entrenamiento | seed42, batch32, FP32, Adam, maximo 100 epocas, paciencia 15 |
| Hardware de entrenamiento | RTX 2000 Ada 16 GB, PyTorch 2.8.0+cu129 |

## Arquitectura y entrenamiento

DSTFGCN combina convoluciones graficas espaciales y temporales con grafos adicionales dependientes de la entrada: un grafo espacial dinamico y grafos temporales aprendidos a nivel de nodo y de calendario. Sobre esa base se anade un grafo fijo gaussiano de tipo walking kNN4 con 64 aristas no dirigidas, que actua como prior de proximidad por distancia y no como conectividad vial dirigida. El objetivo es la presencia media de vehiculos dentro de la ROI, no el flujo de cruce, y solo se puntuan las etiquetas originales elegibles: las etiquetas ausentes se enmascaran y los ceros reales se conservan.

El autor declara una implementacion independiente verificada contra el repositorio original (commit `85d8659ad04782611356a1a959dcbca07025a3b1`), con paridad comprobada en forward en CPU a tamano original y en el gradiente respecto a la entrada. El entrenamiento usa Adam en FP32 con batch 32, semilla 42 y un maximo de 100 epocas con paciencia 15; el mejor checkpoint se selecciona por MAE medio de vehiculos totales en validacion en los tres horizontes de reporte. No se documentan datos de RLHF ni de ajuste por preferencias, algo esperable en un modelo de regresion sobre series temporales. El autor advierte que se trata de una adaptacion de tesis y no de una reproduccion de las puntuaciones de los papers sobre PeMS.

## Capacidades

- Prevision de presencia media de vehiculos por camara a 15, 30 y 60 minutos.
- Modelado espaciotemporal multivariante sobre un grafo de 28 nodos con aristas kNN4.
- Prediccion multi-horizonte: 60 pasos futuros de un minuto generados de forma separada.
- Manejo de etiquetas ausentes mediante enmascaramiento, conservando ceros reales.
- Grafos dinamicos dependientes de la entrada, ademas de grafos temporales aprendidos por nodo y calendario.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues, de vision, audio ni modo de razonamiento.
- No es un modelo generativo de texto: su salida son valores numericos de presencia de trafico.

## Casos de uso

- Prediccion de ocupacion viaria a corto plazo: el modelo estima la presencia media de vehiculos en cada ROI para los proximos 15, 30 y 60 minutos, lo que permite alimentar paneles de monitorizacion urbana con antelacion suficiente para gestionar la demanda.
- Planificacion de semaforos adaptativos: con horizontes de 15 minutos y una resolucion de un minuto, se pueden ajustar ciclos semaforicos en corredores concretos usando las predicciones por camara como senal de entrada.
- Evaluacion comparativa de arquitecturas: al compartir dataset y particiones con STGCN, DCRNN y GraphWaveNet, sirve como referencia reproducible en estudios academicos que comparen modelos espaciotemporales.
- Investigacion sobre grafos dinamicos: la incorporacion de grafos espaciales dependientes de la entrada y grafos temporales aprendidos permite estudiar el efecto de priors de distancia frente a conectividad real en redes de sensores.
- Deteccion de anomalias de trafico: comparando la prediccion con la observacion real se pueden identificar desviaciones (incidentes, cortes) en camaras individuales, siempre que el checkpoint final este disponible.
- Prototipado de sistemas de alerta temprana: con 1,7 millones de parametros, el modelo es lo bastante pequeno para ejecutarse en infraestructura modesta y servir como componente de un pipeline de alertas en tiempo casi real.
- Docencia y replicacion: el paquete incluye fuente preparada, dataset, grafo y preflight de GPU, lo que facilita reproducir el experimento en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el entrenamiento completo acaba de empezar y que todavia no hay puntuacion de test. Los artefactos de metricas finales se referencian en el repositorio (`runs/dstfgcn-knn4-seed42-v1/final`), pero no se incluyen valores en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamano del modelo (1,7 millones de parametros); el entrenamiento se realizo en una RTX 2000 Ada de 16 GB, pero la inferencia cabe holgadamente en GPUs consumer de gama baja.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060, RTX 4060 o superior es mas que suficiente. Tambien es viable en CPU para inferencia puntual.
- Cabe en GPU consumer: si, practicamente en cualquier modelo actual.
- Opciones de despliegue: PyTorch nativo (el modelo se distribuye como checkpoint de PyTorch); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El autor verifico un forward en CPU a tamano original, pero no publica cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (historial) | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSTFGCN (ericng17) | 1.714.062 | 60 pasos de 1 min | 28 camaras HCMC, 39.650 pasos | no disponible | Hugging Face |
| STGCN | no disponible en la informacion | mismo dataset y particiones segun el autor | 28 camaras HCMC | no disponible | referencia comparativa citada |
| DCRNN | no disponible en la informacion | mismo dataset y particiones segun el autor | 28 camaras HCMC | no disponible | referencia comparativa citada |
| GraphWaveNet | no disponible en la informacion | mismo dataset y particiones segun el autor | 28 camaras HCMC | no disponible | referencia comparativa citada |

El autor indica que STGCN, DCRNN y GraphWaveNet usan el mismo dataset inmutable y las mismas particiones cronologicas, lo que permite una comparacion limpia, pero no se aportan cifras de rendimiento de ninguno de ellos en la informacion disponible.

## Limitaciones y advertencias

- Checkpoint en fase temprana: el autor afirma que el entrenamiento completo acaba de empezar y que no hay puntuacion de test, por lo que el rendimiento real es desconocido.
- Licencia no declarada: no se especifican condiciones de uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Adaptacion de tesis, no reproduccion: el autor advierte que no reproduce las puntuaciones de los papers sobre PeMS, sino que adapta la arquitectura a un dataset urbano concreto.
- Grafo de proximidad, no de conectividad vial: el grafo kNN4 es un prior de distancia, no una representacion de la red de carreteras, lo que puede limitar la interpretacion fisica de las predicciones.
- Objetivo distinto del flujo: se predice presencia media en ROI, no flujo de cruce; no es directamente comparable con metricas de trafico convencionales.
- Etiquetas enmascaradas: las etiquetas ausentes se enmascaran y solo se puntuan las originales elegibles, lo que puede introducir sesgo en la evaluacion si la ausencia no es aleatoria.
- Ambito geografico y temporal restringido: 28 camaras de una sola ciudad y un unico dataset; la generalizacion a otras ciudades o redes de sensores no esta demostrada.
- Sin capacidades linguisticas ni multimodales: no aplica a tareas de texto, codigo, vision o audio.
- Riesgo de sobreajuste al calendario: los grafos temporales aprendidos por nodo y calendario pueden capturar patrones estacionales del dataset concreto y no transferirse bien.
- Artefactos sin credenciales ni imagenes originales: el paquete no incluye datos sensibles, pero tampoco imagenes, lo que limita la inspeccion cualitativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ericng17/traffic-dstfgcn-28cam
- Repositorio del autor original de DSTFGCN: https://github.com/SYLan2019/DSTFGCN (commit `85d8659ad04782611356a1a959dcbca07025a3b1`)
- Fuente preparada, dataset, grafo y preflight de GPU: `prepared/yolov8-28cam-1min-v1` (dentro del repositorio del modelo)
- Puntero de recuperacion del checkpoint verificado: `runs/dstfgcn-knn4-seed42-v1/latest.json` (dentro del repositorio del modelo)
- Archivo final completo y metricas de test: `runs/dstfgcn-knn4-seed42-v1/final` (dentro del repositorio del modelo)
- Paper de referencia: Pan et al., Neural Networks 201 (2026) 108989 (no se proporciona URL directa en la informacion disponible)
