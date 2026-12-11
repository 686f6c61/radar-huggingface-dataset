# CondadosAI/sportcv-ballnet

## Resumen

sportcv-ballnet es una cabeza de detección de balón perteneciente al proyecto sportcv, desarrollado por CondadosAI. Se trata de una red neuronal convolucional de tipo heatmap, de tamano reducido (ancho 32, stride de salida 4), cuyo objetivo es localizar la pelota en fotogramas de retransmisiones deportivas a 1080p. El modelo se distribuye con licencia Apache 2.0 y se enmarca en la tarea de detección de keypoints, con pesos en formato ONNX y PyTorch.

El modelo surge de una necesidad práctica: alternativas como WASB resultaban demasiado costosas computacionalmente (58,6 ms por fotograma, un 175% de un presupuesto de 33,37 ms), mientras que esta cabeza realiza la misma tarea en 9,88 ms en FP16 sobre una RTX 3060 y en 2,50 ms con TensorRT FP16 sobre una RTX A6000. Esto permite que un pipeline completo de análisis termine antes de que el clip se reproduzca, incluso en una GPU portátil de 6 GB.

La relevancia del modelo es doble: por un lado, demuestra que es posible entrenar un detector especializado con muy pocos datos anotados (396 fotogramas de una única ventana de 60 segundos, con un coste de 0,35 dólares en una A40); por otro, evidencia los límites del sobreajuste deliberado a un único partido, cámara e iluminación. Existe además una variante para baloncesto, `ballnet-hoop-v2`, entrenada sobre retransmisiones con cámara PTZ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BallNet, red convolucional de heatmap, ancho 32, stride de salida 4, heatmap unico mas offset subpixel |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16, TensorRT FP16; no se documentan otras |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`ballnet.pt`), ONNX (`ballnet-hoop-v2.peaks.onnx`) |

## Arquitectura y entrenamiento

BallNet es una red convolucional de tipo heatmap con ancho 32 y stride de salida 4. La entrada es un fotograma completo rellenado (padding) hasta un múltiplo de 32 (1920×1088 para 1080p), y la salida es un único heatmap que se decodifica a una posición de pico en píxeles junto con una puntuación de confianza. En la variante de baloncesto, el grafo ONNX integra el preprocesado y postprocesado: recibe tres fotogramas consecutivos en BGR tal como los decodifica OpenCV, aplica padding inferior hasta 1088, apila canales, normaliza a /255, ejecuta BallNet, aplica sigmoid, supresión de picos 3x3, filtra picos de al menos 0,03 y devuelve los 5 más fuertes con sus offsets subpíxel.

El entrenamiento de la versión de pickleball se realizó durante 80 épocas (checkpoint en la época 65), aproximadamente 30 minutos en una A40, con un coste de 0,35 dólares. Los datos consistieron en 396 fotogramas anotados de una única ventana de 60 segundos de un partido con licencia CC BY 3.0, lo que representa en torno al 1,2% de esa ventana. La variante de baloncesto se entrenó con 927 pilas de tres fotogramas a 25 fps, extraídas de dos tramos de un mismo partido, durante 60 épocas en una L4, con checkpoint en la época 25 seleccionado sobre el tramo reservado (fotogramas 22034-22283, 241 pilas nunca vistas en entrenamiento). No se documenta uso de RLHF ni DPO, al no tratarse de un modelo generativo.

## Capacidades

- Detección de la pelota de pickleball en fotogramas de retransmisión a 1080p, con salida de posición en píxeles y confianza.
- Detección de balón de baloncesto en retransmisiones con cámara PTZ, mediante la variante `ballnet-hoop-v2`.
- Salida de múltiples candidatos (hasta 5 picos) con offsets subpíxel en la variante ONNX, pensada para que el consumidor seleccione la trayectoria.
- Preprocesado y postprocesado integrados en el grafo ONNX, sin necesidad de código sportcv alrededor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y especializado.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Análisis táctico de partidos de pickleball: el modelo localiza la pelota fotograma a fotograma y permite reconstruir trayectorias y patrones de juego, con la ventaja de que el pipeline completo termina antes de que el clip se reproduzca en una GPU de 6 GB.
- Generación de estadísticas automáticas en retransmisiones: al detectar la pelota con 1,73 px de error mediano y un 94,5% de aciertos dentro de 8 px en un rally reservado, se pueden calcular velocidades, ángulos y zonas de impacto sin anotación manual.
- Edición y resumen de vídeo deportivo: la posición de la pelota permite recortar automáticamente planos centrados en la acción o generar clips de highlights.
- Seguimiento de balón en baloncesto con cámara PTZ: la variante `ballnet-hoop-v2` devuelve candidatos que un módulo posterior (búsqueda de Viterbi en la vista estabilizada) convierte en trayectoria, útil para análisis de posesiones y tiros.
- Prototipado e investigación en visión deportiva: con 0,35 dólares de coste de entrenamiento y 396 fotogramas anotados, sirve como referencia para estudiar cuánto dato mínimo hace falta para una tarea concreta.
- Despliegue en entornos de bajos recursos: con 2,50 ms por fotograma en TensorRT FP16 sobre una A6000 y 9,88 ms en FP16 sobre una RTX 3060, es viable en estaciones de trabajo modestas o incluso en portátiles con GPU de 6 GB.
- Integración en pipelines de análisis en tiempo real: al aceptar TensorRT un motor FP16 construido en 7 segundos y mantener una desviación de 0,19 px en el pico más fuerte respecto a la ruta PyTorch, encaja en sistemas de procesamiento en directo.

## Benchmarks y rendimiento

Resultados medidos en un rally reservado (pickleball):

| Metrica | Valor |
|---|---|
| Error mediano del pico | 1,73 px |
| Aciertos dentro de 8 px | 94,5% |
| Confianza con pelota presente (mediana) | 0,90 |
| Confianza con pelota ausente (mediana) | 0,07 |
| Error mediano contra todas las etiquetas (incluida ventana de entrenamiento) | 1,31 px |
| Aciertos dentro de 8 px (todas las etiquetas) | 97% |
| Cobertura de trayectoria en tramo de 25,6 minutos no entrenado | 76-89% de fotogramas en rally por minuto, mediana 80% |
| Tasa de detección bruta sobre todos los fotogramas | 47% (la pelota suele estar ausente) |

Comparativa de la variante de baloncesto sobre 241 fotogramas reservados:

| Metrica | v1 | v2 |
|---|---|---|
| Balón dentro de 8 px | 74,5% | 82,3% |
| Confianza en fotogramas sin balón (mediana, menor es mejor) | 0,24 | 0,18 |
| Error mediano del pico | 1,74 px | 2,67 px |

Nota del autor: 110 de las 221 posiciones etiquetadas en ese tramo provienen de una preanotación hecha con la propia ruta de v1, por lo que su error mediano está sesgado a favor de v1; la comparación válida es la proporción dentro de 8 px.

Latencia medida:

| Entorno | Tiempo por fotograma |
|---|---|
| FP16, RTX 3060 | 9,88 ms |
| TensorRT FP16, RTX A6000 | 2,50 ms |
| WASB (alternativa descartada) | 58,6 ms (175% de un presupuesto de 33,37 ms) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamano del modelo (ancho 32, stride 4) y el repo de 0,0 GB, es previsible que quepa holgadamente en cualquier GPU consumer, aunque no se publica una cifra concreta.
- GPU recomendadas según mediciones del autor: RTX 3060 (9,88 ms en FP16), RTX A6000 (2,50 ms con TensorRT FP16), A40 para entrenamiento (30 minutos), L4 para entrenamiento de la variante de baloncesto, RTX 5060 para construir el motor TensorRT FP16 (7 segundos con TensorRT 10.16).
- Cabe en GPU consumer: sí, el autor menciona explícitamente una GPU portátil de 6 GB.
- Opciones de despliegue: PyTorch (`ballnet.pt`), ONNX Runtime y TensorRT (motor FP16). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 9,88 ms/fotograma en FP16 sobre RTX 3060 y 2,50 ms/fotograma en TensorRT FP16 sobre RTX A6000; el motor TensorRT se construye en 7 segundos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sportcv-ballnet | Detector de balón por heatmap | no disponible | no aplica | 1,73 px error mediano; 9,88 ms/fotograma (RTX 3060 FP16) | Apache 2.0 | Hugging Face |
| WASB | Detector de balón (alternativa evaluada) | no disponible | no aplica | 58,6 ms/fotograma, 175% del presupuesto de 33,37 ms | no disponible | no disponible |
| ballnet-hoop-v2 | Detector de balón de baloncesto (misma arquitectura) | no disponible | no aplica | 82,3% dentro de 8 px en 241 fotogramas reservados | Apache 2.0 | Hugging Face (mismo repo) |

No se dispone de datos de otros modelos comparables de detección de balón en la información proporcionada.

## Limitaciones y advertencias

- Sobreajuste deliberado a un único partido, cámara, iluminación y pista: no es un detector general de balones deportivos y cualquier metraje distinto debe considerarse no medido hasta evaluarlo.
- Solo se ha probado con pickleball; ningún otro deporte ha pasado por el modelo (la variante de baloncesto es un entrenamiento separado).
- El público viste el color de la pelota y el recorte de pista fue incorrecto durante un tiempo porque la pelota vuela por encima de la pista; ambos son modos de fallo documentados en el DESIGN.md del proyecto.
- La cabeza siempre produce un pico, por lo que el umbral de confianza no es opcional: `sp-detect` usa 0,35 y la distribución es claramente bimodal (p25 0,047, p75 0,89).
- La variante de baloncesto devuelve candidatos, no el balón: el pico más fuerte de un fotograma individual falla con suficiente frecuencia como para que sea necesario un módulo posterior de selección de trayectoria.
- La forma de la entrada está fijada a la cámara con la que se entrenó (1080p, 1920×1080 con padding a 1088).
- La licencia Apache 2.0 permite uso comercial, pero el material de entrenamiento original tiene licencia CC BY 3.0 y requiere atribución al subidor en cualquier salida derivada.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí existe riesgo de falsos positivos: el modelo puede marcar un pico con confianza baja en fotogramas sin balón.
- No se documentan sesgos demográficos ni lingüísticos; el modelo no procesa lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/CondadosAI/sportcv-ballnet
- Repositorio del proyecto: https://github.com/CondadosAI/sportcv
- Vídeo de pickleball (CC BY 3.0): https://www.youtube.com/watch?v=T5rmWjvt8Os
- Vídeo de baloncesto (CC BY 3.0): https://www.youtube.com/watch?v=D4XdbDp0vz0
- Paper de referencia citado en los tags: arXiv:2311.05237
