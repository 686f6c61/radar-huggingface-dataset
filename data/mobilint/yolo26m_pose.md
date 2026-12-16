# mobilint/YOLO26m_pose

## Resumen

YOLO26m_pose es un modelo de estimación de pose (detección de puntos clave) derivado de Ultralytics/YOLO26 y publicado por Mobilint. Se trata de una versión cuantizada del modelo base YOLO26m en su variante de pose, exportada al formato propietario MXQ (MXQv7) para su despliegue en el acelerador Aries-RB de Mobilint. El modelo resuelve la tarea de detección de keypoints sobre personas en imágenes, devolviendo las coordenadas de los puntos clave del esqueleto humano.

Su relevancia radica en que ofrece una implementación optimizada y verificada (release check 1.5.1) con una retención de precisión del 99,04 % respecto al modelo original, lo que permite desplegar estimación de pose en hardware de borde con un consumo de recursos reducido (el artefacto MXQ ocupa 26.168.872 bytes, aproximadamente 25 MB). La evaluación se realizó sobre el conjunto COCO val2017 completo (5000 muestras) con una métrica map50_95 de 0,67549.

El modelo está pensado para pipelines de visión por computador en producción, especialmente en escenarios donde se requiere inferencia eficiente en dispositivos con aceleración específica. No se proporcionan datos sobre arquitectura interna detallada, parámetros totales ni longitud de contexto, ya que no es un modelo de lenguaje sino un detector de keypoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante pose), cuantizada a MXQv7 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | variante asym-min16 (cuantización asimétrica, presumiblemente int16 mínima); formato MXQv7 |
| Idiomas soportados | no aplica (visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQ (MXQv7); también se menciona ONNX en los tags |

## Arquitectura y entrenamiento

El modelo se basa en YOLO26 de Ultralytics, una arquitectura de detección de objetos en una sola etapa (single-stage detector) adaptada a la tarea de estimación de pose mediante la predicción de mapas de calor o coordenadas de keypoints. La variante "m" corresponde al tamaño medio de la familia YOLO26. La versión publicada por Mobilint es una cuantización del modelo base (base_model_relation: quantized) realizada con su toolchain propietario (hash 2ce0bc8a4676) y verificada mediante un release check (versión 1.5.1, run 20261205T091500Z-f277d70e).

No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento original ni si hubo etapas de RLHF/DPO (no aplica a un modelo de visión). La innovación técnica destacable es la cuantización asimétrica (variante asym-min16) que preserva el 99,04 % de la precisión del modelo original en map50_95, y el soporte de múltiples modos de ejecución en el acelerador Aries-RB: single, multi, global4 y global8. El modelo se compila con inference_scheme "all".

## Capacidades

- Detección de puntos clave (keypoints) sobre personas en imágenes, típicamente 17 keypoints del esqueleto humano según el protocolo COCO.
- Estimación de pose multi-persona en una sola pasada de inferencia.
- Ejecución optimizada en el acelerador Aries-RB de Mobilint en cuatro modos: single, multi, global4 y global8.
- Inferencia en formato MXQv7 con cuantización asimétrica de precisión reducida pero con retención del 99,04 % de la métrica original.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general (captioning/VQA), tool calling, agentes ni multilingüismo, al ser un modelo especializado en keypoint detection.
- No se menciona modo de pensamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Análisis de movimiento deportivo: el modelo puede procesar secuencias de vídeo para extraer las coordenadas de los keypoints de atletas y calcular ángulos articulares, velocidades y trayectorias, aprovechando su baja huella de memoria (25 MB) para ejecutarse en dispositivos de borde junto a la cámara.
- Control de calidad ergonómico en líneas de montaje: integrado en cámaras industriales, detecta posturas de los operarios y alerta sobre posturas forzadas o repetitivas, con inferencia en tiempo real gracias a los modos multi/global del acelerador Aries-RB.
- Monitorización de seguridad en entornos laborales: detección de caídas o posturas anómalas mediante el seguimiento de keypoints, con despliegue en hardware de bajo consumo y sin necesidad de enviar vídeo a la nube.
- Rehabilitación y fisioterapia asistida: el modelo puede estimar la pose del paciente frente a una cámara y comparar rangos de movimiento con plantillas de referencia, funcionando en dispositivos locales por su reducido tamaño.
- Animación y captura de movimiento de bajo coste: extracción de esqueletos 2D a partir de vídeo para alimentar pipelines de rigging o avatares, usando el modelo como etapa de percepción en un sistema mayor.
- Análisis de interacción persona-objeto en retail: combinando la detección de pose con detección de objetos, el modelo permite inferir si un cliente está cogiendo o mirando un producto, en un despliegue de borde con latencia baja.
- Investigación en visión por computador: como baseline cuantizado para comparar el impacto de la cuantización MXQ frente al modelo YOLO26 original en tareas de pose estimation.

## Benchmarks y rendimiento

Los datos disponibles provienen del release check 1.5.1 sobre COCO val2017 (5000 muestras), protocolo coco/coco-keypoint-map@1:

| Metrica | Valor |
|---|---|
| map50_95 (COCO keypoint) | 0,67549 |
| Retencion de map50_95 respecto al modelo base | 99,0411 % |
| Conjunto de evaluacion | coco/val2017/all (5000 muestras) |
| Release check | 1.5.1, run 20261205T091500Z-f277d70e |
| Toolchain hash | 2ce0bc8a4676 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos de pose) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQ ocupa 26.168.872 bytes (aproximadamente 25 MB), por lo que el consumo de memoria es reducido y apto para dispositivos de borde.
- GPU recomendadas: el modelo está compilado para el acelerador Aries-RB de Mobilint; no se especifican GPU convencionales (A100, H100, RTX 4090) en la información disponible.
- Cabe en consumer GPU: no disponible; el formato MXQv7 es propietario y no se indica compatibilidad con GPUs de consumo estándar.
- Opciones de despliegue: librería `mobilint` con el acelerador Aries-RB; se mencionan modos single, multi, global4 y global8. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (map50_95 COCO) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO26m_pose | no disponible | no aplica | 0,67549 (cuantizado MXQ) | AGPL-3.0 | Hugging Face (formato MXQ) |
| Ultralytics/YOLO26 (base) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | Repositorio Ultralytics |
| Otros modelos de pose (p. ej. YOLOv8-pose, YOLO11-pose) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |

La comparativa se limita al modelo base YOLO26 y a la familia Ultralytics, ya que no se proporcionan datos de benchmarks de alternativas en la información disponible. La ventaja diferencial de esta versión es la cuantización MXQ con retención del 99,04 % de precisión y el soporte para el acelerador Aries-RB.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al derivar de COCO, hereda los sesgos de dicho dataset (predominio de personas en contextos urbanos y occidentales, diversidad limitada de poses y vestimenta).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos o keypoints mal localizados en oclusiones, poses atípicas o imágenes de baja resolución.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); la precisión depende de la calidad de la imagen y de la visibilidad de las articulaciones.
- Restricciones de licencia: AGPL-3.0, lo que implica obligaciones de copyleft para uso en red y distribución; es necesario revisar el cumplimiento antes de uso comercial propietario.
- Caveats para producción: el formato MXQv7 es propietario de Mobilint y requiere el acelerador Aries-RB y la librería `mobilint`; no hay evidencia de compatibilidad con GPUs estándar ni de exportación a ONNX operativa en esta ficha (aunque ONNX aparece en los tags). El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un despliegue muy reciente o de nicho. La fecha de creación (2026-12-16) y el release check (20261205) indican un artefacto muy nuevo, sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO26m_pose
- Repositorio Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
- Repositorio de artefactos Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/pose_estimation/YOLO26m_pose
