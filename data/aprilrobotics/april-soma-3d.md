# aprilrobotics/april-soma-3d

## Resumen

april-soma-3d es un modelo de estimación de pose de mano en 3D desarrollado por April Robotics, obtenido mediante ajuste fino (fine-tuning) del modelo EgoHand-v1 de NVIDIA sobre manos que llevan el guante April Glove, capturadas desde una cámara montada en la cabeza (visión egocéntrica). El modelo toma como entrada un recorte RGB de 256×256 píxeles de una mano junto con los parámetros intrínsecos de la cámara, y regresa la pose y forma del modelo paramétrico SOMA-Hand, así como la traslación de la mano respecto a la cámara.

Su principal novedad respecto al modelo base es un módulo adicional de visibilidad: para cada uno de los 25 keypoints 2D de SOMA-Hand, predice la probabilidad de que el punto sea visible frente a que esté oculto por la propia mano, por un objeto o por el borde de la imagen. Esto resulta relevante para pipelines de captura de movimiento de manos en entornos reales, donde la oclusión es frecuente y la fiabilidad de cada keypoint condiciona la calidad de la reconstrucción posterior.

El repositorio ocupa 3,6 GB e incluye el checkpoint en formato `.ckpt` (compatible con el layout de `egohand_s060000.ckpt` de NVIDIA), un paquete wheel con el código de inferencia y el módulo de visibilidad, y un fichero de sumas SHA-256. La licencia es OpenMDW 1.1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de regresión de pose basada en backbone DINOv3 (inicializado desde pesos de SAM 3D Body), integrada en el pipeline EgoHand de NVIDIA |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | `.ckpt` (checkpoint compatible con `egohand_s060000.ckpt`), empaquetado además como wheel Python (`egohand-1.0.0-py3-none-any.whl`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de EgoHand-v1 de NVIDIA: un backbone DINOv3 (inicializado a partir de los pesos de SAM 3D Body de Meta) que procesa un recorte RGB de 256×256 píxeles de una mano y regresa los parámetros de pose y forma del modelo SOMA-Hand junto con la traslación de la mano en el espacio de la cámara. Sobre esta base, April Robotics ha realizado un fine-tuning específico sobre imágenes de manos con el guante April Glove capturadas desde una cámara montada en la cabeza.

La innovación técnica añadida es el módulo de visibilidad (`april_visibility`), cuyos tensores se almacenan bajo la clave `april_visibility` en el checkpoint. Este módulo produce, para cada uno de los 25 keypoints de SOMA-Hand, una probabilidad en el intervalo [0, 1] de que el keypoint sea visible. El paquete wheel incluye el código de inferencia de EgoHand (módulos `egohand` e `inference`, con IsaacCapture en el commit `2b72b3aa`) y el código que engancha el readout de visibilidad al `EgoHandPredictor` de NVIDIA. No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de visión de este tipo).

## Capacidades

- Estimación de pose 3D de manos: regresión de la pose y forma del modelo paramétrico SOMA-Hand a partir de un recorte RGB de 256×256 píxeles.
- Estimación de traslación de la mano respecto a la cámara, usando los intrínsecos de cámara como entrada.
- Predicción de visibilidad por keypoint: probabilidad en [0, 1] para cada uno de los 25 keypoints de SOMA-Hand de que sea visible (no ocluido por la mano, un objeto o el borde de la imagen). El umbral sugerido por el autor para marcar un keypoint como ocluido es 0,5.
- Detección de keypoints 2D (pipeline `keypoint-detection`).
- Diseñado específicamente para el escenario de guante April Glove con cámara montada en la cabeza (visión egocéntrica).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión puro).

## Casos de uso

- Captura de movimiento de manos con guante en primera persona: el modelo permite reconstruir la pose y forma 3D de la mano a partir de recortes de vídeo egocéntrico, integrándose en el pipeline de inferencia de EgoHand de NVIDIA (IsaacCapture) sustituyendo el checkpoint original.
- Teleoperación de robots con guantes: en escenarios de control de manipuladores mediante guantes instrumentados, la pose 3D estimada y la traslación respecto a la cámara proporcionan la señal de entrada para el mapeo a la cinemática del robot.
- Análisis de interacción mano-objeto en vídeo egocéntrico: la predicción de visibilidad por keypoint permite filtrar keypoints ocluidos (umbral 0,5) antes de ajustar la reconstrucción, mejorando la robustez en escenas con oclusiones frecuentes.
- Reconstrucción 3D de manos en entornos de realidad aumentada o asistencia industrial: el modelo devuelve parámetros SOMA-Hand directamente utilizables para renderizar o superponer una mano virtual sobre la imagen de cámara.
- Evaluación de calidad de captura con guantes: las probabilidades de visibilidad pueden usarse como métrica para detectar frames con oclusiones severas y descartarlos o marcarlos en un dataset de entrenamiento.
- Investigación en estimación de pose de manos egocéntrica: el modelo sirve como punto de partida (fine-tuning) para otros guantes o configuraciones de cámara, ya que hereda la arquitectura y el pipeline de EgoHand.
- Integración en pipelines de análisis de vídeo con Python: el wheel instalable (`egohand-1.0.0-py3-none-any.whl`) permite desplegar el predictor con `EgoHandPredictor.from_checkpoint` y activar el readout de visibilidad con `april_visibility.install`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 3,6 GB, lo que da una cota superior del tamaño del checkpoint y del paquete, pero no se especifica el consumo de memoria en inferencia.
- GPU recomendadas: no disponible. Al estar basado en un backbone DINOv3 (familia de modelos de visión de Meta) y en el pipeline EgoHand de NVIDIA, es previsible que requiera una GPU con soporte CUDA, pero no se detallan modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: pipeline de inferencia de EgoHand de NVIDIA (IsaacCapture, módulo `isaaccapture_egopost`), con instalación del wheel `egohand-1.0.0-py3-none-any.whl` y de DINOv3 desde el repositorio de Meta (`facebookresearch/dinov3`, commit `5aa7e93ab42ae3526291f6b4e3fcd22637e03326`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| april-soma-3d (April Robotics) | Fine-tuning de EgoHand-v1 | Recorte RGB 256×256 + intrínsecos de cámara | Pose y forma SOMA-Hand, traslación, visibilidad por keypoint (25) | OpenMDW 1.1 | Hugging Face (aprilrobotics/april-soma-3d) |
| EgoHand-v1 (NVIDIA) | Modelo base | Recorte RGB 256×256 + intrínsecos de cámara | Pose y forma SOMA-Hand, traslación | OpenMDW 1.1 | Hugging Face (nvidia/EgoHand-v1) |
| SOMA-X (NVIDIA) | Assets del modelo paramétrico SOMA-Hand | no aplica (assets) | Malla y parámetros de mano | no disponible | Hugging Face (nvidia/SOMA-X) |

La comparación directa con otros modelos de estimación de pose de manos con guante no está disponible en la información proporcionada. La diferencia principal frente a EgoHand-v1 es el dominio de entrenamiento (guante April Glove, cámara en cabeza) y la adición del readout de visibilidad por keypoint.

## Limitaciones y advertencias

- Dominio de entrenamiento restringido: entrenado para el guante April Glove con cámara montada en la cabeza; manos desnudas, otros guantes y otros puntos de vista quedan fuera de la distribución de entrenamiento.
- La visibilidad se predice por keypoint con un umbral sugerido de 0,5; no se documenta la calibración de esas probabilidades ni su fiabilidad en escenarios de oclusión severa.
- No se han publicado benchmarks ni métricas de error (MPJPE, PA-MPJPE u otras) en la información disponible, por lo que no se puede evaluar su precisión frente al modelo base.
- Restricciones de licencia: los pesos y el código del wheel se distribuyen bajo OpenMDW 1.1, igual que los pesos y código de EgoHand de NVIDIA de los que derivan. El wheel incluye avisos de terceros (`egohand/THIRD_PARTY_LICENSES.md`). El backbone DINOv3 de EgoHand se inicializó desde pesos de SAM 3D Body de Meta, cuyos términos se remiten a la model card de EgoHand.
- Dependencia de DINOv3 no disponible en PyPI: la instalación requiere apuntar a un commit concreto del repositorio de Meta, lo que puede complicar la reproducibilidad.
- El checkpoint no incluye estado de entrenamiento, por lo que no es directamente reanudable para fine-tuning sin el código y los datos originales.
- Repositorio con muy pocas descargas (3) y sin likes en el momento de la consulta, lo que sugiere un uso limitado y poca validación comunitaria.
- No se dispone de información sobre sesgos, alucinaciones (no aplica en sentido estricto a un modelo de regresión de pose) ni comportamiento en idiomas (no aplica).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aprilrobotics/april-soma-3d
- Modelo base EgoHand-v1 (NVIDIA): https://huggingface.co/nvidia/EgoHand-v1
- Assets SOMA-X (NVIDIA): https://huggingface.co/nvidia/SOMA-X
- Pipeline de inferencia EgoHand en IsaacCapture (NVIDIA): https://github.com/NVIDIA/IsaacCapture/tree/main/src/python/isaaccapture_egopost
- Repositorio DINOv3 (Meta): https://github.com/facebookresearch/dinov3
- Wheel de inferencia: https://huggingface.co/aprilrobotics/april-soma-3d/resolve/main/egohand-1.0.0-py3-none-any.whl
