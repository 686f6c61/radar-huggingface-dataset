# mobilint/YOLOv8l-pose

## Resumen

YOLOv8l-pose es la variante de estimación de pose (detección de puntos clave) del modelo YOLOv8 en su escala "large", publicada por Mobilint como un artefacto cuantizado y compilado para su hardware Aries-RB. El modelo base es Ultralytics/YOLOv8, un detector de una sola etapa basado en arquitectura CNN con cabeza de detección de keypoints, orientado a localizar personas y sus articulaciones (17 puntos clave del esqueleto humano en el conjunto COCO).

El repositorio no distribuye los pesos originales de Ultralytics, sino un artefacto en formato MXQv7 (unos 49,3 MB) generado por su cadena de herramientas de compilación, con modos de ejecución `single`, `multi`, `global4` y `global8`. La relevancia práctica es acotada: sirve para desplegar estimación de pose en el acelerador Aries-RB de Mobilint con una pérdida de precisión mínima respecto al modelo de referencia (retención del 98,85 % en mAP50-95 según su release check).

La información disponible no incluye detalles sobre el entrenamiento original, el número de parámetros ni los idiomas; todo lo relativo a la arquitectura base procede del modelo Ultralytics/YOLOv8 referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de una etapa (YOLOv8, escala large) con cabeza de detección de keypoints |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | Cuantización propia de la cadena de herramientas Mobilint (formato MXQv7); no se detallan niveles |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB); etiquetado también como ONNX en los tags |

## Arquitectura y entrenamiento

El modelo deriva de Ultralytics/YOLOv8 en escala large con cabeza de pose: un backbone y neck convolucionales que producen, por cada persona detectada, un conjunto de puntos clave con sus coordenadas y confianza. El repositorio de Mobilint no aporta información sobre el número de tokens, la composición del dataset ni si hubo etapas de ajuste fino; el modelo base se entrenó sobre COCO, que es también el conjunto empleado en la evaluación publicada.

La innovación técnica del artefacto no está en la arquitectura sino en el pipeline de compilación: el modelo se transforma a MXQv7 y se ejecuta en el acelerador Aries-RB con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`). El release check 1.5.1 (run `20261205T102843Z-a75a4659`, toolchain `2ce0bc8a4676`) reporta un mAP50-95 de 0,66108 sobre 5000 muestras de COCO (protocolo `coco/coco-keypoint-map@1`, conjunto `coco/val2017/all`), con una retención del 98,85 % respecto al modelo de referencia.

## Capacidades

- Detección de personas y estimación de pose con puntos clave (keypoint detection) sobre imágenes.
- Localización de articulaciones del esqueleto humano según el esquema de keypoints de COCO.
- Ejecución en hardware Aries-RB de Mobilint en modos `single`, `multi`, `global4` y `global8`.
- Integración mediante la librería `mobilint` (library_name del repositorio).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, capacidades de agente ni multilingüismo: es un modelo puramente de visión para pose.

## Casos de uso

- Análisis de movimiento deportivo: el modelo detecta las articulaciones de los atletas en vídeo o secuencias de imágenes para calcular ángulos y trayectorias; su mAP50-95 de 0,661 en COCO lo hace adecuado para análisis biomecánico no crítico.
- Control de calidad ergonómico en entornos industriales: estimación de posturas de operarios para detectar posturas de riesgo, ejecutando el artefacto MXQv7 sobre el acelerador Aries-RB en el borde.
- Animación y captura de movimiento sin marcadores: extracción de esqueletos 2D a partir de vídeo para alimentar pipelines de rigging o retargeting.
- Interacción persona-máquina basada en gestos corporales: seguimiento de postura en tiempo real en aplicaciones de realidad aumentada o interfaces gestuales.
- Vigilancia y seguridad: detección de caídas o posturas anómalas en espacios monitorizados, con la ventaja de ejecutarse en hardware de bajo consumo Aries-RB.
- Investigación en visión por computador: punto de partida cuantizado para comparar la precisión del acelerador Aries-RB frente al modelo Ultralytics original (retención del 98,85 % en mAP50-95).
- Análisis de vídeo deportivo para entrenadores: extracción automática de poses por fotograma para generar informes de técnica.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP50-95 (keypoints) | 0,66108 | COCO val2017 (5000 muestras) | Release check 1.5.1, run `20261205T102843Z-a75a4659` |
| Retención mAP50-95 | 98,85 % | COCO | Respecto al modelo de referencia |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas adicionales (mAP50, precisión, recall, latencia).

## Requisitos de hardware

- El artefacto está compilado específicamente para el acelerador Aries-RB de Mobilint; no se indica compatibilidad con GPU convencionales.
- Tamaño del artefacto MXQv7: 49.296.126 bytes (aproximadamente 47 MB), con un repositorio total de 0,6 GB.
- VRAM estimada: no disponible (depende del acelerador Aries-RB, no de GPU).
- GPU recomendadas: no aplica; el despliegue previsto es sobre Aries-RB mediante la librería `mobilint`.
- Opciones de despliegue: librería `mobilint` con los modos `single`, `multi`, `global4` y `global8`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv8l-pose (MXQv7) | no disponible | no aplica | mAP50-95 0,661 en COCO | AGPL-3.0 | Hugging Face, compilado para Aries-RB |
| Ultralytics/YOLOv8l-pose (base) | no disponible en la información | no aplica | no disponible en la información | AGPL-3.0 | Ultralytics |
| Otras variantes YOLOv8-pose (n/s/m) | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |

No se dispone de datos comparativos con alternativas como MediaPipe Pose, OpenPose o RTMPose en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos distribuidos o como servicio en red puede obligar a liberar el código fuente; revisar implicaciones legales antes de producción.
- El artefacto está compilado para el acelerador Aries-RB; no es un checkpoint portable a GPU estándar sin reprocesado.
- No se documentan sesgos del modelo base (YOLOv8 sobre COCO), pero al tratarse de un detector de pose humano hereda los sesgos de COCO en cuanto a diversidad de cuerpos, ropa, iluminación y oclusiones.
- Riesgo de falsos positivos y puntos clave imprecisos en escenas con oclusiones severas, multitudes o personas parcialmente visibles, habitual en estimación de pose 2D.
- La información de entrenamiento (datos, épocas, aumentos) no está disponible en este repositorio; cualquier afirmación sobre robustez fuera de COCO es especulativa.
- No hay métricas de latencia ni de consumo energético publicadas para el hardware Aries-RB.
- El repositorio tiene 4 descargas y 0 likes; es un artefacto de publicación reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8l-pose
- Repositorio del artefacto (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/pose_estimation/YOLOv8l_pose
- Modelo base (Ultralytics): https://github.com/ultralytics/ultralytics
