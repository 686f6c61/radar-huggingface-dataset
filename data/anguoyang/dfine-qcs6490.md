# anguoyang/dfine-qcs6490

## Resumen

El repositorio `anguoyang/dfine-qcs6490` no contiene un modelo de lenguaje generativo, sino el registro de una medición de rendimiento del detector de objetos D-FINE sobre el SoC Qualcomm QCS6490, ejecutado en el kit de desarrollo Dragonwing RB3 Gen 2 Vision Kit. La model card documenta exclusivamente una estimación de tiempo de inferencia (214,3 ms para una imagen de entrada de 1 × 3 × 640 × 640 píxeles) obtenida mediante el runtime QNN y la API de Qualcomm AI Hub, sin publicar pesos ni artefactos compilados.

El interés del repositorio es de tipo benchmark: la versión 0.66.0 de `qai-hub-models` no incluía una entrada de D-FINE para el Dragonwing RB3 Gen 2 Vision Kit en su `perf.yaml`, por lo que esta ficha cubre ese hueco con un perfil de grafo único. El modelo D-FINE subyacente es un detector de objetos de la familia DETR, con licencia upstream Apache-2.0, y el autor lo integra en una colección más amplia de mediciones (`qcs-model-zoo` y `qcs-bench`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos D-FINE (familia DETR); grafo ONNX exportado desde `qai-hub-models` 0.66.0 |
| Parametros totales | No disponible (tamaño del ONNX exportado: 15.483.564 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32 (opciones de compilación por defecto de AI Hub, sin cuantización explícita) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (modelo upstream); la ficha no publica pesos ni artefactos |
| Formato de pesos | ONNX exportado; artefactos compilados con QNN no publicados |
| Entrada | Imagen 1 × 3 × 640 × 640 |
| Salida | Cajas de detección, puntuaciones y clases |
| Dispositivo medido | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN (Qualcomm AI Hub) |
| Tiempo de inferencia estimado | 214,3 ms (214.337 µs) |

## Arquitectura y entrenamiento

D-FINE es un detector de objetos de la familia DETR, orientado a detección end-to-end sin necesidad de supresión de no máximos (NMS) posterior. El grafo evaluado en este repositorio se exportó a ONNX desde la definición `dfine` de `qai-hub-models` 0.66.0 y se perfiló con las opciones de compilación por defecto de Qualcomm AI Hub en precisión fp32, sin cuantización explícita.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes, ni sobre técnicas de ajuste fino o destilación empleadas en el modelo original. La medición se realizó mediante un perfil de grafo único con la API `submit_inference_job(..., profile=True)`, tomando el valor `execution_summary.estimated_inference_time`. Se trata de una estimación por grafo, no de una latencia de aplicación extremo a extremo. Los identificadores de trabajo son `j571729l5` (compilación) y `jpx8d9x15` (perfilado), y la medición forma parte de un barrido de 14 categorías con tres rondas más una ronda de reintento.

## Capacidades

- Detección de objetos en imágenes: devuelve cajas delimitadoras, puntuaciones de confianza y clases.
- Inferencia sobre imágenes de 640 × 640 píxeles en un SoC de borde (Qualcomm QCS6490).
- Ejecución mediante el runtime QNN de Qualcomm, orientada a despliegue en dispositivos embebidos.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.
- No se documentan modos especiales (thinking, visión multimodal, audio) más allá de la detección visual descrita.

## Casos de uso

- Detección de objetos en dispositivos de borde: el modelo puede ejecutarse en el kit Dragonwing RB3 Gen 2 Vision Kit con una estimación de 214,3 ms por imagen de 640 × 640, adecuado para aplicaciones de visión por computador con requisitos de latencia moderados.
- Automatización industrial con cámaras embebidas: integración en líneas de inspección donde se requiere detección de piezas o defectos sin depender de la nube, aprovechando la ejecución local con QNN.
- Robótica y vehículos autónomos de baja potencia: detección de obstáculos o elementos del entorno en plataformas con SoC Qualcomm, usando el perfil de rendimiento medido como referencia de planificación.
- Retransmisión de vídeo con análisis en el borde: procesamiento de fotogramas a 640 × 640 en el dispositivo, con una tasa teórica aproximada de 4,6 imágenes por segundo según la estimación de 214,3 ms.
- Selección de hardware para proyectos de visión: la medición sirve como referencia para decidir si el QCS6490 cumple los requisitos de latencia frente a alternativas como CPU, GPU o NPU de otros SoC.
- Reproducción de benchmarks en Qualcomm AI Hub: el método documentado (perfil de grafo único con `submit_inference_job`) permite replicar la medición bajo condiciones propias o comparar con otras categorías del barrido `qcs-bench`.
- Evaluación de precisión fp32 frente a cuantización: al haberse medido sin cuantización explícita, sirve como línea base para comparar futuras compilaciones cuantizadas en el mismo dispositivo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 214,3 ms (214.337 µs) |
| Entrada | 1 × 3 × 640 × 640 |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, opciones por defecto de AI Hub |
| Fecha de medicion | 2026-11-27 |

No se han publicado resultados de benchmarks de precisión (mAP, recall, etc.) ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- Dispositivo objetivo: Dragonwing RB3 Gen 2 Vision Kit con SoC Qualcomm QCS6490.
- Runtime: QNN mediante Qualcomm AI Hub; no se documentan alternativas como vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- VRAM estimada: no disponible; el modelo se ejecuta en un SoC embebido con memoria compartida, no en GPU de escritorio.
- GPU recomendadas: no aplica; el despliegue documentado es sobre el SoC QCS6490.
- Compatibilidad con GPU de consumo: no disponible.
- Latencia estimada: 214,3 ms por imagen de 640 × 640 en el dispositivo medido (estimación por grafo, no latencia extremo a extremo).
- Throughput estimado: aproximadamente 4,6 imágenes por segundo, derivado de la latencia anterior.
- Los artefactos compilados no se publican; sería necesario recompilar el ONNX con Qualcomm AI Hub para reproducir la medición.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros detectores de objetos (por ejemplo, variantes de DETR, YOLO o RT-DETR) en la información proporcionada. La model card únicamente señala que no existía entrada previa de D-FINE para el Dragonwing RB3 Gen 2 Vision Kit en `qai-hub-models` 0.66.0, por lo que esta es la primera medición pública conocida en ese dispositivo.

## Limitaciones y advertencias

- El repositorio no publica pesos ni artefactos compilados; solo documenta números medidos y el método.
- La cifra de 214,3 ms es una estimación de perfil de grafo, no una latencia de aplicación extremo a extremo; el rendimiento real dependerá del preprocesado, postprocesado y del pipeline completo.
- La medición se realizó en fp32 sin cuantización explícita; una compilación cuantizada podría ofrecer latencias distintas no documentadas aquí.
- No se han publicado métricas de precisión del detector (mAP, recall) en esta ficha, por lo que no es posible evaluar la calidad de las detecciones a partir de la información disponible.
- La licencia del modelo upstream es Apache-2.0, pero la ficha no aclara las condiciones de uso de los números publicados ni de los artefactos derivados.
- Al tratarse de un modelo de visión, no es aplicable para tareas de generación de texto, razonamiento o agentes.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas, al no ser un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/dfine-qcs6490
- Colección de mediciones: https://github.com/anguoyang/qcs-model-zoo
- Seguimiento del barrido de benchmarks: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluación: https://forwarddeployedge.com/solutions/evaluation/
- Qualcomm AI Hub (referenciado en la model card, sin URL explícita): no disponible
