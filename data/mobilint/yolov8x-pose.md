# mobilint/YOLOv8x-pose

## Resumen

YOLOv8x-pose es una version cuantizada del modelo de estimacion de pose Ultralytics YOLOv8x, publicada por Mobilint dentro de su coleccion de modelos verificados para su hardware Aries-RB. El modelo resuelve la deteccion de puntos clave (keypoints) de personas en imagenes, una tarea habitual en analisis de movimiento, vigilancia, deporte y realidad aumentada. Se trata de un modelo de vision por computador, no de un modelo de lenguaje: no genera texto ni mantiene conversaciones.

La ficha corresponde a un artefacto de despliegue concreto: un fichero MXQv7 de aproximadamente 80,6 MB (SHA-256 `80ab103871ab5c63909e1fd502da8ee20b7347d569a19c9929a160a1ae187663`) derivado de Ultralytics/YOLOv8 y empaquetado para ejecucion en el acelerador Aries-RB de Mobilint. El repositorio incluye tambien la carpeta `aries-rb/` con el MXQ generado por el release check 1.5.1 y soporta cuatro modos de ejecucion: `single`, `multi`, `global4` y `global8`.

Su relevancia actual es acotada pero practica: para desarrolladores que despliegan en hardware Aries-RB, ofrece una variante de pose estimation ya validada y con metrica publicada (mAP50-95 de 0,67653 sobre COCO val2017 con 5000 muestras, retencion del 98,89 % respecto al modelo de referencia segun el propio release check). No es un modelo para uso general en GPU convencionales sin el toolchain de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8x (detector de un solo estadio con cabeza de keypoints; variante cuantizada GPTQ del modelo Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | GPTQ (variante declarada en el manifiesto); formato de despliegue MXQv7 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (artefacto para Aries-RB); repo con tags `onnx` y libreria `mobilint` |

## Arquitectura y entrenamiento

YOLOv8x-pose es la variante "extra large" de la familia YOLOv8 de Ultralytics especializada en estimacion de pose. La red es un detector de un solo estadio (backbone CSP + cuello PAN-FPN + cabezas de deteccion y keypoints) que predice simultaneamente cajas delimitadoras de personas y sus puntos clave anatomicos. El modelo original se entrena sobre COCO con la tarea de keypoint detection; en esta publicacion no se documenta el proceso de entrenamiento propio, solo la cuantizacion posterior.

La innovacion tecnica de esta ficha no esta en la arquitectura, sino en el pipeline de despliegue: Mobilint aplica cuantizacion GPTQ y compila el grafo a un formato propietario MXQv7 (`inference_scheme: "all"`) con soporte para modos `single`, `multi`, `global4` y `global8`. El release check 1.5.1 (run `20261205T091501Z-b5a8ecaf`, toolchain `2ce0bc8a4676`) reporta una retencion del 98,89 % de mAP50-95 frente al modelo sin cuantizar, lo que indica una perdida de precision minima tras la cuantizacion. No se detalla el dataset de calibracion ni el numero de tokens (no aplica) ni si hubo tecnicas adicionales como destilacion o QAT.

## Capacidades

- Estimacion de pose humana: deteccion de personas y prediccion de keypoints anatomicos en imagenes.
- Deteccion de multiples instancias en una misma imagen (modo `multi`).
- Ejecucion en cuatro esquemas de inferencia (`single`, `multi`, `global4`, `global8`) orientados a distintos modos de batching o reparto en el acelerador.
- Integracion con el runtime de Mobilint (libreria `mobilint`) y despliegue sobre hardware Aries-RB.
- Exportacion/compilacion a MXQv7; el repo incluye tags `onnx`, lo que sugiere disponibilidad de artefactos ONNX en el ecosistema del proyecto.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Analisis deportivo y biomecanico: extraccion de keypoints por fotograma para calcular angulos articulares, postura y trayectorias de movimiento en videos de entrenamiento; el modelo es adecuado porque la cabeza de keypoints de YOLOv8x-pose esta entrenada especificamente sobre COCO keypoints.
- Vigilancia y seguridad: deteccion de personas y estimacion de postura para alertas de caidas o comportamientos anomalos en camaras fijas, desplegando el MXQ sobre un dispositivo Aries-RB en el borde.
- Realidad aumentada y filtros: seguimiento de puntos clave corporales en tiempo real para superponer elementos graficos sobre el usuario en aplicaciones moviles o de escritorio.
- Interaccion persona-ordenador sin marcadores: control gestual o corporal a partir de los keypoints de hombros, codos y manos detectados en cada frame.
- Analisis de ergonomia en entornos industriales: monitorizacion de posturas de operarios en lineas de produccion para detectar riesgos ergonomicos, aprovechando el modo `multi` para varias personas por imagen.
- Etiquetado asistido y generacion de datasets: uso del modelo como pre-anotador de keypoints sobre imagenes nuevas antes de una revision humana, acelerando la creacion de datos de entrenamiento.
- Investigacion en vision por computador: punto de partida cuantizado y reproducible (con SHA-256 y metrica de release check) para comparar el impacto de la cuantizacion GPTQ en tareas de pose estimation.

## Benchmarks y rendimiento

Datos publicados en el manifiesto del release check 1.5.1 sobre COCO val2017 (5000 muestras, protocolo `coco/coco-keypoint-map@1`):

| Metrica | Valor |
|---|---|
| mAP50-95 (keypoints) | 0,67653 |
| Retencion de mAP50-95 tras cuantizacion | 98,89 % |
| Dataset de evaluacion | COCO val2017 (5000 muestras) |
| Run / toolchain | `20261205T091501Z-b5a8ecaf` / `2ce0bc8a4676` |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (por ejemplo, YOLOv8x-pose sin cuantizar de Ultralytics, YOLOv11-pose o RTMPose) ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQ ocupa 80.634.630 bytes (unos 77 MiB), por lo que el peso en memoria es reducido, pero el consumo real depende del runtime de Mobilint.
- GPU recomendadas: el modelo esta empaquetado para el acelerador Aries-RB de Mobilint; no se documenta soporte en A100, H100, RTX 4090 ni otras GPU convencionales.
- Cabe en GPU de consumo: no hay informacion que confirme ejecucion en GPU consumer; el formato MXQv7 es propietario y requiere el runtime de Mobilint.
- Opciones de despliegue: libreria `mobilint` y runtime Aries-RB; el repo incluye tags `onnx`, lo que podria permitir despliegue via ONNX Runtime si se publica el artefacto correspondiente, aunque no se detalla en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (mAP50-95 keypoints) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv8x-pose (esta ficha) | no disponible | no aplica | 0,67653 en COCO val2017 (5000 muestras) | AGPL-3.0 | Hugging Face, formato MXQv7 para Aries-RB |
| Ultralytics YOLOv8x-pose (modelo base) | no disponible en la informacion | no aplica | no disponible en la informacion | AGPL-3.0 | GitHub Ultralytics |
| Otras variantes YOLOv8-pose (s, m, l) | no disponible en la informacion | no aplica | no disponible en la informacion | AGPL-3.0 | GitHub Ultralytics |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con alternativas como RTMPose o YOLOv11-pose.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en servicios en red exige cumplir las obligaciones de copyleft de la AGPL, lo que puede no ser aceptable en productos propietarios.
- Dependencia de hardware propietario: el artefacto MXQv7 esta pensado para el acelerador Aries-RB de Mobilint; fuera de ese entorno no hay garantia de ejecucion sin reconvertir el modelo.
- Modelo de vision sin capacidades linguisticas: no debe evaluarse como LLM ni esperar generacion de texto, razonamiento o tool calling.
- Rendimiento acotado a la tarea de keypoints: los 0,67653 de mAP50-95 corresponden a COCO val2017; el rendimiento en dominios distintos (camaras de vigilancia, imagenes medicas, condiciones de baja luz) no esta documentado y puede degradarse.
- Riesgo de sesgo: al derivar de YOLOv8 entrenado sobre COCO, hereda los sesgos de ese dataset en cuanto a distribucion de personas, posturas y condiciones de iluminacion; no se documenta ninguna mitigacion.
- Sin informacion sobre calibracion de la cuantizacion GPTQ: se desconoce que dataset se uso para calibrar y como afecta a dominios fuera de COCO.
- Repositorio con 34 descargas y 0 likes: ecosistema muy poco adoptado, con soporte comunitario limitado y documentacion reducida a la model card.
- No se documentan requisitos de memoria, latencia ni throughput, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8x-pose
- Repositorio de modelos verificados de Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/pose_estimation/YOLOv8x_pose
- Codigo fuente de Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
