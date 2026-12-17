# anguoyang/mediapipe-hand-qcs6490

## Resumen

`anguoyang/mediapipe-hand-qcs6490` no es un modelo de lenguaje, sino una ficha de medición publicada por el usuario `anguoyang` que documenta el rendimiento del detector de palma de mano de MediaPipe (MediaPipe Hand Detection) ejecutado sobre el SoC Qualcomm QCS6490 en el kit Dragonwing RB3 Gen 2 Vision Kit. El objetivo es cubrir un hueco en la información pública: la versión 0.66.0 de `qai-hub-models` no incluye una entrada de rendimiento para este modelo en el hardware mencionado.

La medición se obtuvo con la API de Qualcomm AI Hub mediante un perfilado de grafo único (`submit_inference_job(..., profile=True)`), con el runtime QNN y el modelo ONNX en precisión fp32 sin cuantización explícita. El resultado es un tiempo de inferencia estimado de 26,9 ms para una entrada de imagen de 1 × 3 × 256 × 256 píxeles.

La relevancia es acotada pero práctica: sirve como referencia reproducible para desarrolladores que despliegan visión por computador en el QCS6490 y necesitan una cifra orientativa antes de compilar y perfilar su propia variante. No se publican pesos ni artefactos compilados, solo números y metodología.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de detección de palma (MediaPipe Hand Detection, palm detector) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32 (ONNX); sin cuantización explícita en la medición |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 (licencia del modelo upstream; la ficha no distribuye pesos) |
| Formato de pesos | ONNX (7.115.600 bytes); no se publican los pesos en la ficha |

## Arquitectura y entrenamiento

El modelo subyacente es el detector de palma de MediaPipe Hand Detection, una red convolucional que recibe una imagen RGB de 256 × 256 píxeles y devuelve cajas de detección de palma con coordenadas y puntuaciones de confianza. Es la primera etapa del pipeline de seguimiento de manos de MediaPipe, encargada de localizar la mano antes de aplicar los modelos de landmarks.

La ficha no documenta detalles de entrenamiento (número de tokens o imágenes, composición del dataset, técnicas de aumento de datos ni proceso de optimización). Tampoco se describe ninguna innovación técnica propia del autor: la contribución se limita a la medición de rendimiento en el QCS6490 mediante el perfilado de Qualcomm AI Hub, con el modelo ONNX exportado desde la definición `mediapipe_hand` de `qai-hub-models` 0.66.0.

## Capacidades

- Detección de palma de mano sobre imágenes RGB de 256 × 256 píxeles.
- Salida de cajas delimitadoras con coordenadas y puntuaciones de confianza.
- Ejecución en el runtime QNN de Qualcomm sobre el SoC QCS6490.
- Perfilado de grafo único mediante la API de Qualcomm AI Hub.
- No incluye capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.
- No dispone de modo de razonamiento ni de procesamiento de audio.

## Casos de uso

- Detección de manos en aplicaciones de visión embebida: el modelo permite localizar palmas en tiempo real sobre el QCS6490 con un coste estimado de 26,9 ms por inferencia, adecuado para pipelines de seguimiento de manos en dispositivos de borde.
- Control por gestos en interfaces de usuario: al ejecutarse en el runtime QNN del QCS6490, puede integrarse en aplicaciones de interacción sin contacto en paneles, kioscos o dispositivos industriales.
- Primer eslabón de un pipeline de landmarks: la detección de palma alimenta las etapas posteriores de MediaPipe Hand Landmark, de modo que la cifra de 26,9 ms ayuda a presupuestar el coste total del pipeline.
- Validación de despliegue en hardware Qualcomm: sirve como referencia para comparar el rendimiento de variantes cuantizadas (por ejemplo, int8) frente a la línea base fp32 en el mismo SoC.
- Planificación de capacidad en el Dragonwing RB3 Gen 2 Vision Kit: el dato de 26,9 ms permite estimar el número máximo de inferencias por segundo antes de perfilar la aplicación completa.
- Reproducción de mediciones: la ficha documenta los identificadores de job de compilación (`jp08ek095`) y perfilado (`jp8dw8yk5`), lo que facilita repetir la medición con el mismo arnés y comparar resultados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 26,9 ms (26.891 µs) |
| Entrada | 1 × 3 × 256 × 256 imagen |
| Salida | cajas de detección de palma (coordenadas + puntuaciones) |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precisión | fp32 ONNX, opciones de compilación por defecto de AI Hub (sin cuantización explícita) |
| Fecha de medición | 2026-11-25 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, precisión o mAP) en la información disponible. La cifra de 26,9 ms corresponde a una estimación de perfilado por grafo (`execution_summary.estimated_inference_time`), no a la latencia extremo a extremo de una aplicación.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para ejecución en el NPU/SoC QCS6490, no en GPU de escritorio.
- GPU recomendadas: no aplica; el hardware de referencia es el Dragonwing RB3 Gen 2 Vision Kit con QCS6490.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime QNN mediante Qualcomm AI Hub (`submit_inference_job`); el modelo ONNX se exporta desde `qai-hub-models` 0.66.0.
- Latencia estimada: 26,9 ms por inferencia de grafo único en el QCS6490 con fp32.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en QCS6490 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MediaPipe Hand Detection (esta medición) | no disponible | no aplica | 26,9 ms (fp32, QNN) | Apache-2.0 (upstream) | Medición pública; sin pesos en la ficha |
| Otras entradas de `qai-hub-models` 0.66.0 | no disponible | no aplica | Sin entrada en `perf.yaml` para este modelo | Variable según modelo | Disponibles en el repositorio upstream |
| Alternativas de detección de mano en borde | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos alternativos.

## Limitaciones y advertencias

- La ficha no publica pesos ni artefactos compilados; solo números y metodología. No es un modelo descargable listo para usar.
- La cifra de 26,9 ms es una estimación de perfilado por grafo, no una latencia extremo a extremo de aplicación.
- La medición se realizó en fp32 sin cuantización explícita; variantes cuantizadas pueden ofrecer cifras distintas.
- No se documentan sesgos, tasas de error ni métricas de precisión del detector.
- No se especifican limitaciones de idioma ni de contexto porque el modelo no procesa lenguaje.
- La licencia Apache-2.0 corresponde al modelo upstream; la ficha en sí solo publica mediciones.
- Cualquier uso comercial debe verificar la licencia del modelo MediaPipe subyacente y de los artefactos de `qai-hub-models`.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/anguoyang/mediapipe-hand-qcs6490
- Repositorio qcs-model-zoo: https://github.com/anguoyang/qcs-model-zoo
- Repositorio qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluación: https://forwarddeployedge.com/solutions/evaluation/
