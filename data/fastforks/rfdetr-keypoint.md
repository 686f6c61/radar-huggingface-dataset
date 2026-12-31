# fastforks/rfdetr-keypoint

## Resumen

RF-DETR Keypoint (fastforks) es un modelo de estimación de poses humanas del tipo *keypoint detection* publicado por el usuario fastforks, que empaqueta la arquitectura Roboflow RF-DETR Keypoint Preview. El modelo emplea un backbone DINOv2-small con atención por ventanas y un decoder transformer deformable que predice personas y 17 puntos clave COCO directamente sobre la imagen completa, sin necesidad de detector de personas, cajas ni NMS en la inferencia.

Cuenta con 40,7 millones de parámetros, entradas cuadradas de 576 x 576 y consultas condicionales de keypoints. La confianza de persona incluye la fusión de incertidumbre de localización del upstream y la confianza de cada articulación corresponde a su "findability". Se distribuye bajo licencia Apache-2.0, con uso comercial permitido según la evidencia de licencia recogida en la model card.

Este repositorio de Hugging Face es solo una model card: no aloja pesos. fastforks descarga los pesos de los autores y los verifica mediante SHA-256 contra el fichero `card.toml`. Es relevante para desarrolladores que necesitan un pipeline de pose estimation de bajo coste computacional (12,9 ms portable y 4,58 ms con kernels a 1080x1920 en RTX 5060 Ti) y con salida directa de keypoints, cajas y puntuaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2-small backbone con atencion por ventanas + decoder transformer deformable (RF-DETR) |
| Parametros totales | 40,7M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (vision; entrada 576 x 576, cualquier H x W >= 32 con padding a multiplo de 32) |
| Tipos de cuantizacion | fp16 y fp32 (portable); TensorRT fp16; no disponible GGUF/INT8 |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache-2.0 (pesos y codigo; evidencia en README de roboflow/rf-detr) |
| Formato de pesos | `.pth` (PyTorch); soporte ONNX + engine TensorRT |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RF-DETR de Roboflow: backbone DINOv2-small preentrenado sobre LVD-142M, combinado con atención por ventanas y un decoder transformer deformable que genera consultas condicionales de keypoints. Según la model card, se predicen directamente personas y 17 articulaciones COCO sobre la imagen completa, sin pasar por un detector de personas separado ni aplicar NMS. La confianza de persona incorpora la fusión de incertidumbre de localización del modelo upstream y la confianza de cada joint refleja su "findability".

El entrenamiento se realizó con COCO 2017 (train, anotaciones de instancia), según indica la model card, aunque la proveniencia completa del entrenamiento intermedio no está declarada por los autores. La card no especifica número de tokens ni uso de RLHF/DPO; al tratarse de un modelo visual, estas métricas no aplican del mismo modo. En cuanto a innovaciones, destaca la eliminación del detector de personas y del NMS, el uso de consultas condicionales de keypoints y la integración con modelos de malla corporal (`sam-3d-body-dinov3-h` y `gem-x-body`) para colocar personas en cámara mediante `model(image, boxes=..., intrinsics=K)`.

## Capacidades

- Detección de keypoints humanos: 17 articulaciones COCO por persona con puntuación de confianza.
- Predicción de cajas y puntuación de persona junto con los keypoints (`keypoints`, `keypoint_scores`, `boxes`, `scores`).
- Inferencia bottom-up sin detector de personas, sin cajas de entrada y sin NMS obligatorios.
- Entrada de imagen RGB con tamaño flexible (H x W >= 32, padding a múltiplo de 32); probado hasta 3000x4000.
- Integración con mallas corporales 3D mediante intrínsecos de cámara opcionales (`intrinsics=K`) y modelos `sam-3d-body-dinov3-h` y `gem-x-body`.
- Dos backends de ejecución: `portable` y `kernels`, además de `torch.compile` y TensorRT.
- No soporta texto, razonamiento, tool calling, agentes ni multilingüismo: es un modelo exclusivamente visual de pose.

## Casos de uso

- Análisis deportivo y biomecánico: el modelo devuelve 17 joints con confianza y caja por persona sobre la imagen completa, lo que permite calcular ángulos articulares en vídeo o secuencias de imágenes sin un detector previo.
- Vigilancia de seguridad industrial: detección de posturas anómalas (caídas, posiciones forzadas) con latencias de 12,9 ms a 1080x1920 en portable o 4,58 ms con kernels, adecuadas para procesado en tiempo real.
- Reconstrucción 3D de personas en cámara: combinando keypoints con `intrinsics=K` y los modelos de malla `sam-3d-body-dinov3-h` o `gem-x-body` se obtiene la pose tridimensional de cada persona en el espacio.
- Generación de datos de entrenamiento: extracción de anotaciones de pose sobre imágenes propias en 3000x4000 (0,5 GiB de pico asignado) para construir datasets o augmentar datasets existentes.
- Robótica y captura de movimiento de bajo coste: estimación de pose en tiempo real con modelos pequeños (40,7M parámetros) desplegables en GPUs de consumo como RTX 5060 Ti 16 GB.
- Aplicaciones de UX y realidad aumentada: superposición de efectos o avatares sobre las articulaciones detectadas en flujos de vídeo, usando la salida de keypoints y cajas sin etapas intermedias.
- Evaluación de modelos de pose: el repositorio sirve como envoltorio reproducible con verificación SHA-256 de pesos y paridad frente al código original, útil en pipelines de evaluación comparativa.

## Benchmarks y rendimiento

| Variante | Dataset / protocolo | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels | Nota |
|---|---|---|---|---|---|---|---|
| rf-detr-keypoint-preview | COCO val2017, personas predichas, keypoint AP (5000 imagenes) | 71,8 | 71,8 | 71,8 | - | 71,8 | - |
| rf-detr-keypoint-preview | COCO val2017, cada 10ª imagen, personas predichas, keypoint AP | 72,7 | 72,9 | 72,9 | 72,7 | 72,8 | - |

Rendimiento a 1080x1920 (sintético, RTX 5060 Ti 16 GB, sm_120):

| Metrica | Original fp32 | Original | Portable | Kernels |
|---|---|---|---|---|
| Tiempo (ms) | 29,4 | 19,3 | 12,9 | 4,58 |
| Pico memoria (MiB alloc / reserved) | 186 / 244 | - | 150 / 190 | 175 / 232 |

Aceleración de kernels: 4,2x frente a original fp32 y 2,8x frente a portable. Con `torch.compile` a 1080x1920 el tiempo baja a 7,82 ms; con TensorRT fp16 (red solo sobre crops de persona) a 4,28 ms (construcción ONNX + engine: 67,2 s). Tiempos de carga: 1,49 s original, 0,17 s portable, 0,39 s kernels; primera llamada: 0,08 s original, 0,58 s portable, 0,31 s kernels.

## Requisitos de hardware

- VRAM: pico de 150 MiB asignados / 190 MiB reservados en portable a 1080x1920, y hasta 0,5 GiB asignados / 0,6 GiB reservados a 3000x4000 con fp16.
- GPUs recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks); no se especifican A100, H100 ni RTX 4090, pero por tamaño del modelo debería caber en cualquier GPU consumer con al menos ~2 GB de VRAM libre.
- Cabe sobradamente en GPUs consumer (RTX 3060, RTX 4060, RTX 4090, RTX 5060 Ti, entre otras) gracias a sus 40,7M parámetros.
- Backends de despliegue: `portable` y `kernels` de fastforks, `torch.compile`, TensorRT (ONNX + engine) y el código original de Roboflow. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos visuales).
- Latencia: 12,9 ms (portable) y 4,58 ms (kernels) a 1080x1920; 7,82 ms con `torch.compile`; 4,28 ms con TensorRT fp16 limitado a crops de persona. El throughput no se reporta explícitamente.

## Comparativa con modelos similares

No se han incluido en la información disponible modelos comparables con datos propios. La model card cita `sam-3d-body-dinov3-h` y `gem-x-body` como modelos de malla corporal que se usan junto a RF-DETR Keypoint, pero no ofrece benchmarks de comparación con otros estimadores de pose (por ejemplo, ViTPose o HRNet). No disponible para una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni evaluación de robustez en poblaciones diversas; la fuente de entrenamiento principal es COCO 2017, con los sesgos de composición que ello implica.
- Riesgo de alucinación de articulaciones: la confianza de cada keypoint es "findability", no una probabilidad calibrada de existencia; en personas ocluidas o de baja resolución puede asignar joints erróneos con confianza moderada.
- Solo se ha validado en keypoints de personas; no cubre animales, objetos ni poses no humanas.
- El modelo no procesa texto ni idiomas, por lo que no aplica una evaluación multilingüe.
- El repositorio de Hugging Face no contiene pesos: el despliegue depende de descargar los ficheros `.pth` de Roboflow y verificar su SHA-256, lo que añade un paso de operación y una dependencia externa.
- La model card advierte de que los strings originales del código se registran "as they are" como paquete de investigación y deben revisarse antes de cualquier otro uso; aunque la licencia declarada es Apache-2.0 con uso comercial permitido, conviene revisar el fichero `LICENSE` del upstream.
- La proveniencia completa del entrenamiento intermedio no está declarada por los autores, y LVD-142M no se ha publicado.
- En TensorRT el tiempo reportado (4,28 ms) corresponde solo a la red sobre crops de persona, no al pipeline completo, por lo que no es directamente comparable con las demás cifras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/rfdetr-keypoint
- Repositorio de código de fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernel-libs
- Código original de Roboflow RF-DETR: https://github.com/roboflow/rf-detr (commit `5b22dfc09406`)
- Evidencia de licencia en README de roboflow/rf-detr: https://github.com/roboflow/rf-detr/blob/5b22dfc0940697ce1abdfa681a5f7392b3eddbfb/README.md#keypoints
- Fichero `card.toml` con hashes SHA-256: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/pose/models/rfdetr_keypoint/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos del modelo (hosting de Roboflow): https://repo.roboflow.com/rfdetr/rf-detr-keypoint-preview-xlarge.pth
