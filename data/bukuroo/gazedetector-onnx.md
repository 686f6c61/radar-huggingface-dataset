# bukuroo/GazeDetector-ONNX

## Resumen

GazeDetector-ONNX es un paquete de pesos ONNX que reempaqueta cuatro modelos de la Open Model Zoo de Intel (OpenVINO) para su uso con el wrapper GazeDetector de la librería ezonnx. No se trata de un modelo de lenguaje ni de un modelo generativo: es un conjunto de componentes de visión por computador especializados en estimación de mirada, pose de cabeza, landmarks faciales y estado de ojos (abiertos/cerrados). Lo publica el usuario bukuroo en Hugging Face bajo licencia Apache-2.0.

El objetivo es facilitar la integración de un pipeline clásico de gaze estimation en Python sin depender del runtime de OpenVINO: los modelos originales en formato IR FP32 se han convertido a ONNX opset 19 con nombres de salida compatibles con Open Model Zoo, y el modelo de estado de ojos se distribuye como ONNX upstream sin modificar. El wrapper aplica la normalización de entrada (media y escala) definida en la configuración original de OMZ.

Es relevante para desarrolladores que necesitan estimar la dirección de la mirada y si el sujeto mira a cámara en aplicaciones de interacción, análisis de atención o sistemas de conducción, con un stack ligero basado en onnxruntime. No hay información sobre arquitectura interna, número de parámetros ni contexto, ya que son modelos convolucionales pequeños de OMZ cuyo detalle no se incluye en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelos convolucionales de Open Model Zoo; detalle no especificado) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de texto) |
| Tipos de cuantización | No disponible (los pesos distribuidos son FP32 convertidos a ONNX; el modelo de ojos es ONNX upstream) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 19 para los tres modelos convertidos; ONNX upstream para eye-state) |

## Arquitectura y entrenamiento

El paquete agrupa cuatro modelos independientes: `gazedetector_default_gaze.onnx` (derivado de gaze-estimation-adas-0002), `gazedetector_default_head-pose.onnx` (head-pose-estimation-adas-0001), `gazedetector_default_landmarks.onnx` (facial-landmarks-35-adas-0002) y `gazedetector_default_eye-state.onnx` (open-closed-eye-0001). Los tres primeros se convirtieron desde el IR FP32 oficial de OpenVINO a ONNX opset 19 con nombres de salida compatibles con OMZ usando `openvino2onnx==1.1.0` y `onnx==1.18.0`; el cuarto es el ONNX upstream sin cambios bajo un nuevo nombre de fichero. La detección de caras se delega en YuNet (ezonnx), cuyos pesos no se duplican en este repositorio.

No se proporciona información sobre arquitecturas internas, datasets de entrenamiento, número de tokens ni procesos de alineación (RLHF/DPO), ya que son modelos de visión preexistentes de Intel. La validación realizada por el autor consiste en una comparación numérica de los modelos convertidos frente al IR original en CPU. El wrapper aplica la media y escala de entrada del modelo de estado de ojos según su configuración de OMZ.

## Capacidades

- Estimación de vectores de mirada a partir de recortes faciales.
- Estimación de pose de cabeza (ángulos de orientación).
- Detección de 35 landmarks faciales.
- Clasificación de estado de ojos (abiertos/cerrados).
- Flag configurable `looking_at_camera` basado en un umbral de ángulo (`camera_angle_threshold_deg`), no en una probabilidad calibrada.
- Invalidación de la estimación de mirada cuando los ojos están cerrados o no son utilizables (`result.valid`).
- Integración como pipeline único mediante la clase `GazeDetector` de ezonnx.
- Ejecución sobre onnxruntime, sin dependencia del runtime de OpenVINO.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Análisis de atención en entornos de investigación: el pipeline permite registrar si el sujeto mira a cámara y la dirección de mirada en grabaciones, usando el flag configurable y los vectores de mirada para estudios de atención visual.
- Sistemas de interacción hombre-máquina: detección de mirada como señal de entrada en interfaces, activando acciones cuando el usuario mira a cámara durante un tiempo determinado.
- Monitorización de fatiga o somnolencia en conducción: combinación de estado de ojos (abiertos/cerrados) y pose de cabeza para detectar distracciones o microsueños en cabinas.
- Analítica de audiencia en señalización digital: estimación agregada de cuántos viandantes miran a una pantalla, usando el flag de cámara y la validez de la estimación.
- Telemetría en aplicaciones de videollamada: estimación de si el participante mantiene contacto visual con la cámara para métricas de engagement.
- Preprocesado para sistemas de eye-tracking de bajo coste: los landmarks y la pose de cabeza pueden alimentar etapas posteriores de calibración o modelos más complejos.
- Automatización de pruebas de UX: registro de la dirección de mirada de usuarios durante sesiones para analizar zonas de interés en pantalla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo menciona una comparación numérica de los modelos convertidos frente al IR original de OpenVINO en CPU, sin cifras.

## Requisitos de hardware

- VRAM estimada: no disponible; son modelos convolucionales pequeños de OMZ, pero no se especifican tamaños ni consumo.
- GPU recomendadas: no disponible; al ejecutarse sobre onnxruntime, puede usar CPU o GPU compatible con los execution providers de ONNX Runtime.
- Cabe en GPU de consumo: previsiblemente sí por el tipo de modelos, pero no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: onnxruntime (librería declarada); el wrapper ezonnx y la conversión documentada con `openvino2onnx` y `onnx`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa con alternativas de estimación de mirada.

## Limitaciones y advertencias

- El flag `looking_at_camera` es un test de ángulo configurable, no una probabilidad calibrada ni evidencia de atención; debe validarse el umbral en el setup concreto.
- Ojos cerrados o no utilizables invalidan la estimación de mirada (`result.valid`).
- La posición de la cámara, recortes faciales pequeños, la iluminación, las gafas y la pose afectan a los resultados.
- No se especifican sesgos conocidos ni tasas de alucinación (no es un modelo generativo), pero la precisión depende fuertemente de las condiciones de captura.
- La licencia Apache-2.0 permite uso comercial, pero se debe respetar la atribución de los modelos originales de Open Model Zoo y OpenVINO Training Extensions recogida en LICENSE, LICENSE.eye-state y NOTICE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.
- La detección de caras depende de YuNet (ezonnx), cuyos pesos no se incluyen en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/bukuroo/GazeDetector-ONNX
- Repositorio ezonnx: https://github.com/ikeboo/ezonnx
- Pesos YuNet de ezonnx: https://huggingface.co/bukuroo/YuNet-ONNX
- gaze-estimation-adas-0002 (OMZ): https://github.com/openvinotoolkit/open_model_zoo/tree/master/models/intel/gaze-estimation-adas-0002
- head-pose-estimation-adas-0001 (OMZ): https://github.com/openvinotoolkit/open_model_zoo/tree/master/models/intel/head-pose-estimation-adas-0001
- facial-landmarks-35-adas-0002 (OMZ): https://github.com/openvinotoolkit/open_model_zoo/tree/master/models/intel/facial-landmarks-35-adas-0002
- open-closed-eye-0001 (OMZ): https://github.com/openvinotoolkit/open_model_zoo/tree/master/models/public/open-closed-eye-0001
