# mobilint/YOLOv8n-pose

## Resumen

YOLOv8n-pose es la variante de estimación de pose (keypoint detection) del modelo YOLOv8 en su tamano nano, publicada por Mobilint como un artefacto cuantizado y compilado para su plataforma de aceleracion Aries-RB. No es un modelo de lenguaje: se trata de un detector de personas con 17 puntos clave corporales, derivado de Ultralytics/YOLOv8 y convertido al formato propietario MXQv7 mediante un pipeline de cuantizacion tipo GPTQ y compilacion con la toolchain de Mobilint.

El modelo resuelve la tarea de localizar multiples personas en una imagen y estimar la posicion de sus articulaciones, con un mAP50-95 de 0,49032 sobre COCO val2017 (5000 muestras), lo que supone una retencion del 98,29 % respecto al modelo original. Su relevancia radica en que demuestra el flujo de despliegue end-to-end de Mobilint: cuantizacion, compilacion a MXQ y verificacion de release reproducible con hashes y metadatos de evaluacion.

El repositorio ocupa 0,0 GB segun Hugging Face y el artefacto MXQ pesa 5.048.136 bytes (aproximadamente 5 MB), lo que lo hace apto para inferencia en el borde y en hardware dedicado de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 nano (CNN de deteccion con cabeza de keypoints), compilada a MXQv7 |
| Parametros totales | No disponible (la variante nano de YOLOv8 tiene del orden de 3,3 M, dato no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | GPTQ (variante declarada en el manifiesto); modos de ejecucion single, multi, global4 y global8 |
| Idiomas soportados | No disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el repo tambien declara el tag onnx |

## Arquitectura y entrenamiento

YOLOv8n-pose es una red convolucional de una sola etapa con una cabeza de deteccion que predice simultaneamente cajas delimitadoras y 17 keypoints por persona. La variante nano reduce profundidad y anchura de canales para minimizar latencia, a costa de precision frente a variantes s, m, l y x. La model card no detalla la composicion del dataset de entrenamiento original; el modelo base es Ultralytics/YOLOv8, cuyo entrenamiento y datos son responsabilidad de Ultralytics.

La innovacion tecnica de esta publicacion no esta en la arquitectura sino en el pipeline de despliegue: cuantizacion GPTQ, compilacion con la toolchain de Mobilint (hash 2ce0bc8a4676) y verificacion de release (version 1.5.1, run 20261205T091459Z-1e06b8ff) con evaluacion reproducible sobre COCO val2017. El manifiesto incluye hashes SHA-256 tanto del artefacto como de las anotaciones y de la lista de muestras, lo que permite auditar la evaluacion.

## Capacidades

- Deteccion de personas con cajas delimitadoras y estimacion de 17 keypoints corporales por instancia.
- Deteccion multi-persona en una misma imagen (modo multi).
- Ejecucion en cuatro modos de compilacion: single, multi, global4 y global8, orientados a distintos esquemas de procesamiento por lotes o de reparto en el acelerador.
- Inferencia sobre imagenes estaticas; no se documentan capacidades de video, seguimiento temporal ni estimacion 3D.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Analisis de ergonomia y seguridad laboral: el modelo permite estimar posturas de trabajadores en imagenes de camara fija y detectar angulaciones articulares de riesgo, con la ventaja de un artefacto de 5 MB desplegable en el borde.
- Control de aforo y distanciamiento: la deteccion multi-persona con keypoints permite contar personas y estimar su posicion relativa en espacios cerrados sin enviar video a la nube.
- Rehabilitacion y fisioterapia asistida: el seguimiento de keypoints en imagenes capturadas por el paciente sirve para evaluar rangos de movimiento en ejercicios guiados.
- Deporte y analisis de movimiento: extraccion de poses en fotogramas clave para calcular angulos de rodilla, cadera o hombro en gestos tecnicos.
- Interaccion hombre-maquina: el modelo puede alimentar interfaces que reaccionan a la postura del usuario (por ejemplo, activacion por gesto o presencia) en dispositivos con el acelerador Aries-RB.
- Anotacion automatica de datasets: preetiquetado de keypoints sobre imagenes nuevas para acelerar la creacion de conjuntos de entrenamiento supervisados.
- Vigilancia de caidas: deteccion de posturas horizontales anomala en personas mayores mediante la geometria de los keypoints, con procesamiento local.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP50-95 (keypoints) | 0,49032 | COCO val2017, 5000 muestras | Release check 1.5.1, run 20261205T091459Z-1e06b8ff |
| Retencion de mAP50-95 | 98,29 % | Respecto al modelo base | Calculada en el manifiesto |

No se han publicado en la informacion disponible resultados de otros benchmarks (mAP50, velocidad, latencia) ni comparativas con modelos similares.

## Requisitos de hardware

- El artefacto MXQv7 pesa 5.048.136 bytes (aproximadamente 5 MB), por lo que la huella de memoria es minima.
- La ejecucion esta pensada para el acelerador Aries-RB de Mobilint; no se documenta soporte para GPU convencionales en la model card.
- Al estar en formato propietario MXQv7, no es desplegable directamente con vLLM, llama.cpp, Ollama ni TGI; requiere la runtime de Mobilint.
- El tag onnx sugiere la existencia de un artefacto ONNX exportado, que podria ejecutarse con ONNX Runtime en CPU o GPU, aunque la model card no detalla el fichero ni sus dimensiones.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv8n-pose | No disponible (variante nano) | No aplica | mAP50-95 0,49032 en COCO val2017 | AGPL-3.0 | Hugging Face, formato MXQv7 |
| Ultralytics/YOLOv8n-pose (base) | Del orden de 3,3 M (no confirmado) | No aplica | No disponible en la informacion | AGPL-3.0 | Ultralytics / GitHub |
| Otras variantes YOLOv8-pose (s, m, l, x) | No disponible | No aplica | No disponible en la informacion | AGPL-3.0 | Ultralytics / GitHub |

La comparativa se limita al modelo base declarado, ya que la informacion proporcionada no incluye datos de otros detectores de pose como MediaPipe Pose, OpenPose o RTMPose.

## Limitaciones y advertencias

- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso en servicios en red puede exigir la publicacion del codigo fuente modificado. Para uso comercial cerrado seria necesario contactar con Ultralytics o Mobilint para una licencia alternativa.
- El modelo esta cuantizado con GPTQ y compilado a un formato propietario (MXQv7); la precision puede degradarse en escenarios fuera de la distribucion de COCO, aunque la retencion medida sea del 98,29 %.
- La evaluacion se ha realizado unicamente sobre COCO val2017; no hay datos de robustez ante oclusiones, imagenes nocturnas, resolution baja o dominios distintos.
- El modelo es de vision y no procesa lenguaje; no debe usarse para tareas de texto ni se le debe atribuir soporte multilingue.
- No se documentan sesgos demograficos ni de genero en la estimacion de keypoints, un riesgo conocido en modelos de pose entrenados con COCO.
- El repositorio tiene 13 descargas y 0 likes, con un tamano declarado de 0,0 GB; la adopcion y el soporte de la comunidad son practicamente inexistentes.
- La dependencia de la runtime de Mobilint y del acelerador Aries-RB limita la portabilidad a otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/YOLOv8n-pose
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/pose_estimation/YOLOv8n_pose
- Codigo fuente de Ultralytics: https://github.com/ultralytics/ultralytics
