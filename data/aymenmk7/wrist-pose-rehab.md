# aymenmk7/wrist-pose-rehab

## Resumen

Wrist Pose Rehab es un modelo de vision por computador para deteccion de pose y keypoints, desarrollado por el autor de Hugging Face aymenmk7 (Mokhtari Aymen Az Islem) y publicado en el repositorio `aymenmk7/wrist-pose-rehab`. Se basa en la arquitectura YOLOv8s-Pose de Ultralytics y se ha entrenado desde cero para detectar tres keypoints relacionados con la muneca, con el objetivo de apoyar el seguimiento de movimiento, el analisis de movimiento y la investigacion en asistencia a la rehabilitacion.

El modelo resuelve una tarea acotada: localizar una mano y estimar tres puntos clave de la muneca en una imagen. Frente a los modelos de pose generalistas (17 keypoints corporales o 21 keypoints de mano de MediaPipe), esta especializacion reduce la salida a tres coordenadas, lo que simplifica el postprocesado en prototipos de rehabilitacion. Es relevante ahora como ejemplo de fine-tuning ligero de YOLOv8-Pose en un dominio sanitario concreto, aunque su madurez es experimental: 99 descargas, 0 likes y repo de 0.0 GB.

No es un modelo de lenguaje: no tiene parametros de lenguaje, contexto de texto ni capacidades de generacion. La ficha se adapta a su naturaleza de modelo de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s-Pose (Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 640 x 640) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en PyTorch; no se documentan variantes ONNX, TensorRT ni INT8) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | `best.pt` (PyTorch / Ultralytics) |
| Tarea | Pose estimation / keypoint detection |
| Numero de keypoints | 3 |
| Framework | PyTorch / Ultralytics |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El modelo emplea YOLOv8s-Pose, un detector de una etapa con cabeza de keypoints que predice simultaneamente cajas delimitadoras y coordenadas de puntos clave. La variante "s" (small) es la version pequena de la familia YOLOv8-Pose, pensada para un equilibrio entre precision y coste computacional. El modelo se inicializo desde el fichero de configuracion `yolov8s-pose.yaml` con pesos aleatorios, es decir, entrenamiento desde cero sin transfer learning desde los checkpoints preentrenados de Ultralytics.

La configuracion de entrenamiento documentada es: 100 epocas, imagenes de 640 x 640, batch size 32, optimizador SGD con learning rate inicial de 0.01 y precision mixta (AMP) activada. No se especifican el numero de imagenes del dataset, su composicion, el origen de las anotaciones ni si hubo aumento de datos o validacion cruzada. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.), lo cual es coherente con un proyecto de entrenamiento estandar sobre Ultralytics.

## Capacidades

- Deteccion de una mano en imagen y prediccion de tres keypoints de muneca.
- Salida de coordenadas de keypoints accesible via `result.keypoints.xy` en la API de Ultralytics.
- Integracion directa con el ecosistema Ultralytics (entrenamiento, validacion, exportacion a otros formatos mediante la CLI de la libreria).
- Procesamiento de imagen individual; no se documenta soporte de video, tracking multi-objeto ni procesamiento por lotes mas alla del estandar de Ultralytics.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues.
- No se documenta modo "thinking", audio ni ninguna capacidad adicional.

## Casos de uso

- Seguimiento de movimiento de muneca en prototipos de rehabilitacion: el modelo estima tres puntos clave por fotograma y permite calcular angulos o desplazamientos relativos entre ellos para medir rangos de movimiento en sesiones guiadas.
- Analisis de movimiento en investigacion: al reducir la salida a tres coordenadas, facilita la construccion de series temporales de posicion de muneca a partir de video grabado, sin el coste de postprocesar 17 o 21 keypoints.
- Prototipos de asistencia a la rehabilitacion: integrado en una aplicacion de escritorio o web que capture imagen de camara y muestre feedback visual al paciente sobre la posicion de la muneca.
- Experimentos docentes de vision por computador: sirve como ejemplo reproducible de entrenamiento from scratch de YOLOv8-Pose con un dataset propio y pocos keypoints.
- Validacion de pipelines de keypoint detection: util para comparar el comportamiento de YOLOv8s-Pose especializado frente a modelos generalistas en una tarea acotada.
- Filtrado previo en sistemas de captura: como etapa rapida que localiza la mano y la muneca antes de pasar la region de interes a un modelo mas costoso de analisis de mano completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo se probo cargandolo desde Hugging Face y ejecutando inferencia sobre una imagen de test, con deteccion de una mano y prediccion de tres keypoints. No hay metricas de precision (mAP, PCK, OKS), ni curvas de entrenamiento, ni comparacion cuantitativa con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Por la arquitectura YOLOv8s-Pose y la entrada de 640 x 640, es esperable un consumo bajo (del orden de cientos de MB a 1-2 GB en FP32/FP16), pero no hay dato publicado.
- GPU recomendadas: no disponible. Al ser un modelo pequeno de deteccion, cabe en GPU consumer; no se documenta ninguna GPU concreta.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM; no confirmado por el autor.
- Opciones de despliegue: Ultralytics (PyTorch) es la via documentada. La exportacion a ONNX, TensorRT, OpenVINO o TFLite es posible a traves de la propia libreria Ultralytics, pero no se documenta en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Keypoints | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrist Pose Rehab (YOLOv8s-Pose) | no disponible | 3 (muneca) | imagen 640 x 640 | no disponible | Hugging Face, `best.pt` |
| YOLOv8s-Pose preentrenado (Ultralytics) | no disponible | 17 (cuerpo) | imagen configurable | AGPL-3.0 (Ultralytics) | Ultralytics / GitHub |
| MediaPipe Hands | no disponible | 21 (mano) | imagen RGB | Apache 2.0 | Google / pip |
| YOLO11-Pose (Ultralytics) | no disponible | 17 (cuerpo) | imagen configurable | AGPL-3.0 (Ultralytics) | Ultralytics / GitHub |

La comparativa es cualitativa: no hay metricas publicadas del modelo de Wrist Pose Rehab que permitan comparar precision frente a estas alternativas. La diferencia principal es el numero de keypoints (3 frente a 17 o 21) y el entrenamiento from scratch sobre un dataset propio no documentado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al entrenarse from scratch con un dataset propio no descrito, el sesgo dependera de la distribucion de imagenes, iluminacion, camaras y sujetos usados en el entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos o keypoints mal localizados en imagenes fuera de dominio.
- Limitaciones de contexto o idioma: no aplica idioma; la limitacion es de dominio visual. El rendimiento depende de calidad de imagen, iluminacion y posicion de camara, segun el propio autor.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en el repositorio. Ademas, al derivar de Ultralytics YOLOv8, es previsible que apliquen las condiciones de la licencia AGPL-3.0 de Ultralytics, lo que condiciona el uso comercial; conviene verificarlo antes de produccion.
- Caveat sanitario: el autor indica explicitamente que es un modelo experimental de investigacion y no un dispositivo medico certificado; no debe sustituir una evaluacion medica profesional.
- Caveat de produccion: el modelo se ha validado solo con una prueba de inferencia sobre una imagen; no hay validacion sistematica, ni metricas, ni pruebas de robustez. No es apto para uso clinico ni para decisiones automatizadas sin validacion adicional.
- El dataset de entrenamiento no esta documentado (tamano, origen, anotadores, consentimiento), lo que impide evaluar su generalizacion y sus implicaciones eticas.

## Enlaces

- Hugging Face: https://huggingface.co/aymenmk7/wrist-pose-rehab
- Repositorio del proyecto en GitHub: https://github.com/aymen0770/Wrist-Pose-Rehab
- Perfil del autor en GitHub: https://github.com/aymen0770
