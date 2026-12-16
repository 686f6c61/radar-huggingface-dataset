# mobilint/YOLO26s_pose

## Resumen

YOLO26s_pose es una versión cuantizada y adaptada para el hardware ARIES-RB de Mobilint del modelo de estimación de pose YOLO26 en su variante "s" (small), desarrollado originalmente por Ultralytics. El modelo realiza detección de puntos clave (keypoint detection) sobre personas, una tarea fundamental para aplicaciones de visión por computador como análisis deportivo, control de calidad industrial, interacción persona-máquina y vigilancia.

La ficha corresponde a un artefacto de despliegue en formato MXQv7 (formato propietario de Mobilint) generado mediante el flujo de "release check" de la herramienta de compilación de Mobilint, versión 1.5.1. El modelo base es Ultralytics/YOLO26 y la variante cuantizada se denomina "asym-min16". El repositorio incluye el directorio `aries-rb/` con los pesos MXQ y metadatos de evaluación sobre el conjunto COCO keypoints (5000 muestras), con un mAP50-95 de 0,61769 y una retención del 99,19 % respecto al modelo sin cuantizar.

Es relevante porque muestra el ecosistema de despliegue de modelos de visión en aceleradores específicos (edge/SoC), donde la cuantización y el formato propietario permiten ejecutar modelos de pose estimation en dispositivos con recursos limitados manteniendo prácticamente el rendimiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante small, "s") para keypoint detection; modelo base Ultralytics/YOLO26 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | Cuantización asimétrica de 16 bits ("asym-min16") en formato MXQv7 |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el modelo base está disponible en formato Ultralytics (PyTorch/ONNX) |
| Tamano del artefacto | 14 626 170 bytes (aproximadamente 14 MB) |
| Modos soportados | single, multi, global4, global8 |
| SHA-256 | 5805b09421a11fed94bcdd95f0390bb2e58b6b3bc058c71aa2ea024fc7f629e3 |

## Arquitectura y entrenamiento

El modelo deriva de YOLO26 de Ultralytics, una arquitectura de detección de objetos de una sola etapa (single-stage detector) orientada a tareas de visión como detección, segmentación y estimación de pose. En esta variante "pose", la cabeza de detección predice puntos clave (keypoints) sobre las personas detectadas, siguiendo el protocolo COCO keypoints.

No se dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento ni si hubo etapas de ajuste fino o destilación en la información proporcionada. El artefacto publicado es el resultado de un proceso de cuantización asimétrica a 16 bits ("asym-min16") y compilación al formato MXQv7 mediante el toolchain de Mobilint (hash 2ce0bc8a4676), con un esquema de inferencia "all". La evaluación se realizó sobre COCO val2017 (5000 muestras) con el protocolo `coco/coco-keypoint-map@1`, obteniendo un mAP50-95 de 0,61769 y una retención del 99,19 % respecto al modelo de referencia.

## Capacidades

- Estimación de pose humana: detección de puntos clave (keypoints) sobre personas en imágenes, con evaluación sobre el protocolo COCO keypoints.
- Detección de múltiples instancias: soporta modos `single`, `multi`, `global4` y `global8`, que permiten procesar una o varias instancias por imagen según la configuración del acelerador.
- Ejecución en hardware ARIES-RB de Mobilint: el artefacto está compilado y optimizado para el acelerador ARIES-RB.
- Inferencia en formato MXQv7: carga y ejecución mediante la librería `mobilint`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües (es un modelo exclusivamente de visión).
- No dispone de modo "thinking" ni capacidades de audio.

## Casos de uso

- Análisis deportivo automatizado: el modelo puede detectar y seguir las articulaciones de deportistas en vídeo o secuencias de imágenes para calcular ángulos, posturas y métricas de movimiento, aprovechando la inferencia de baja latencia en el acelerador ARIES-RB.
- Control de calidad industrial: en líneas de montaje, se puede usar para verificar la postura de operarios o la posición de componentes humanos en tareas de ergonomía y seguridad, desplegando el modelo en dispositivos edge con el formato MXQv7.
- Interacción persona-máquina: aplicaciones de reconocimiento gestual o corporal en tiempo real (por ejemplo, control por gestos en pantallas interactivas) donde la cuantización a 16 bits reduce el consumo energético sin pérdida apreciable de precisión (retención del 99,19 %).
- Vigilancia y seguridad: detección de posturas anómalas (caídas, agachamientos) en entornos monitorizados, con procesamiento local en el dispositivo para preservar la privacidad.
- Rehabilitación y fisioterapia: seguimiento de ejercicios y corrección postural mediante la estimación de keypoints, con despliegue en equipos compactos.
- Robótica y drones: estimación de la pose de personas para navegación segura o seguimiento de objetivos, aprovechando los modos `multi`, `global4` y `global8` para ajustar el rendimiento según el presupuesto computacional.
- Análisis de multitudes: conteo y caracterización postural de personas en escenas con múltiples instancias, usando el modo `multi`.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP50-95 (keypoints) | 0,61769 | COCO val2017 (5000 muestras) | Protocolo `coco/coco-keypoint-map@1` |
| Retención de mAP50-95 | 99,19 % | COCO val2017 | Respecto al modelo de referencia sin cuantizar |
| Release check | 1.5.1 | — | Run `20261205T091500Z-7be640c4`, toolchain `2ce0bc8a4676` |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos de pose estimation) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: acelerador ARIES-RB de Mobilint (el artefacto está compilado específicamente para este dispositivo).
- VRAM estimada: no disponible; el tamaño del artefacto MXQv7 es de aproximadamente 14 MB, lo que sugiere un requisito de memoria muy reducido, pero no se especifica la VRAM necesaria.
- GPU recomendadas: no aplica para el artefacto MXQv7 (orientado a ARIES-RB); para el modelo base Ultralytics/YOLO26 en GPU convencional, no se proporcionan requisitos específicos.
- Cabe en GPU consumer: no disponible para el artefacto MXQv7; el modelo base YOLO26s, por su tamaño (variante small), es presumiblemente ejecutable en GPUs consumer, pero no se confirma en la información disponible.
- Opciones de despliegue: librería `mobilint` para el formato MXQv7; para el modelo base, el ecosistema Ultralytics (PyTorch, exportación a ONNX, TensorRT, etc.) aunque no se detalla en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (COCO keypoints) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO26s_pose (MXQv7) | no disponible | no aplica | mAP50-95 0,61769 | AGPL-3.0 | Hugging Face (Mobilint) |
| Ultralytics/YOLO26 (base) | no disponible | no aplica | no disponible en la ficha | AGPL-3.0 | Ultralytics / Hugging Face |
| Otros modelos de pose estimation (p. ej. YOLOv8-pose, YOLO11-pose) | no disponible | no aplica | no disponible en la ficha | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |

No se dispone de datos comparativos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos propietarios requiere evaluar cuidadosamente el cumplimiento o contactar con el titular de los derechos.
- Modelo especializado exclusivamente en estimación de pose humana; no sirve para otras tareas de visión ni para procesamiento de lenguaje.
- La cuantización a 16 bits ("asym-min16") introduce una pérdida de precisión del 0,81 % en mAP50-95 respecto al modelo de referencia; en escenarios exigentes puede ser necesario validar el impacto.
- El artefacto está compilado para el hardware ARIES-RB de Mobilint; no es directamente portable a otras GPUs o aceleradores sin recompilación.
- No se dispone de información sobre sesgos del modelo (por ejemplo, sesgos de género, edad o etnia en la detección de keypoints), riesgo de alucinación (no aplica en el sentido de modelos generativos, pero sí posibles falsos positivos en detección) ni limitaciones de contexto o idioma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- No se proporcionan detalles sobre el dataset de entrenamiento, la composición demográfica de las imágenes ni posibles limitaciones en condiciones de poca luz, oclusiones o poses atípicas.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO26s_pose
- Repositorio de modelos de Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/pose_estimation/YOLO26s_pose
- Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
