# anguoyang/yamnet-qcs6490

## Resumen

YamNet es un modelo de clasificacion de eventos de audio desarrollado originalmente por Google Research, disenado para etiquetar fragmentos de audio en 521 clases (voces, sonidos ambientales, musica, efectos, etc.). Esta ficha corresponde a `anguoyang/yamnet-qcs6490`, un repositorio de medicion independiente que publica resultados de rendimiento del modelo sobre el SoC Qualcomm QCS6490 en la placa Dragonwing RB3 Gen 2, no un paquete de pesos del modelo.

El repositorio documenta una estimacion de tiempo de inferencia de 2,18 ms (2.176 microsegundos) para un grafo ONNX en precision fp32 ejecutado con el runtime QNN de Qualcomm, usando la API de Qualcomm AI Hub. La entrada es un espectrograma log-mel de dimensiones 1 x 1 x 96 x 64 y la salida son puntuaciones para 521 clases de eventos de audio.

Su relevancia radica en que aporta datos de referencia sobre el rendimiento de YamNet en hardware edge de Qualcomm bajo un protocolo uniforme, util para desarrolladores que evaluan modelos de audio en dispositivos embebidos. El autor aclara que estas cifras no son directamente comparables con las entradas de `perf.yaml` de `qai-hub-models` 0.66.0 para RB3 Gen 2 (0,505-0,713 ms), porque esas usan rutas de runtime TFLite y QNN-DLC distintas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para clasificacion de audio (YamNet, arquitectura MobileNetV1-like) |
| Parametros totales | no disponible (el modelo exportado ONNX ocupa 14.946.832 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de espectrograma log-mel 1 x 1 x 96 x 64 |
| Tipos de cuantizacion | fp32 ONNX con opciones de compilacion por defecto de AI Hub (sin cuantizacion explicita) |
| Idiomas soportados | no aplica (clasificacion de audio, no texto) |
| Licencia | MIT (licencia del modelo upstream); la tarjeta publica solo mediciones y metodo, sin pesos |
| Formato de pesos | ONNX exportado desde la definicion `yamnet` de `qai-hub-models` 0.66.0; no se distribuyen pesos |

## Arquitectura y entrenamiento

YamNet es una red neuronal convolucional de tipo MobileNetV1 adaptada a clasificacion de audio, que opera sobre espectrogramas log-mel y produce puntuaciones para 521 clases de eventos sonoros. En esta ficha no se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens o ejemplos, ni sobre procesos de ajuste fino (RLHF/DPO no aplican a un modelo de audio).

La innovacion destacable de este repositorio no es arquitectonica sino metodologica: se realizo un perfilado de un unico grafo mediante la API de Qualcomm AI Hub (`submit_inference_job(..., profile=True)`), extrayendo el valor `execution_summary.estimated_inference_time`. Se trata de una estimacion por grafo, no de una latencia de aplicacion de extremo a extremo. El barrido se ejecuto con un arnes uniforme (tres rondas mas una ronda de reintento de limpieza, 14 categorias). Los identificadores de trabajo son `jgkw973yg` (compilacion) y `j5qxme37p` (perfilado).

## Capacidades

- Clasificacion de eventos de audio en 521 clases (voces, sonidos ambientales, musica, efectos, etc.).
- Procesamiento de espectrogramas log-mel de dimensiones fijas 1 x 1 x 96 x 64.
- Inferencia en hardware edge de Qualcomm (QCS6490) mediante el runtime QNN.
- Salida de puntuaciones por clase para cada fragmento de audio.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento ni capacidades de vision o audio generativo; es un clasificador discriminativo.

## Casos de uso

- Deteccion de eventos acusticos en dispositivos IoT: el modelo puede clasificar sonidos ambientales en tiempo real sobre el QCS6490 con una latencia estimada de 2,18 ms por grafo, adecuado para alertas locales de bajo consumo.
- Monitorizacion de seguridad en el hogar: clasificacion de sonidos como cristales rotos, alarmas o voces para activar notificaciones sin enviar audio a la nube.
- Analisis de calidad ambiental: etiquetado de paisajes sonoros en estaciones de sensores desplegadas en campo, aprovechando la eficiencia del modelo en hardware edge.
- Clasificacion de audio en aplicaciones industriales: deteccion de anomalias acusticas en maquinaria mediante el etiquetado de eventos sonoros en tiempo real.
- Prototipado de aplicaciones de audio en placas Dragonwing RB3 Gen 2: validacion de rendimiento antes de integrar YamNet en un pipeline de produccion.
- Investigacion en benchmarking edge: uso de las cifras publicadas como referencia reproducible para comparar rutas de runtime (QNN, TFLite) y precisiones en el QCS6490.
- Sistemas de accesibilidad: deteccion de sonidos relevantes (timbre, sirenas, llanto) para alertas visuales o hapticas en dispositivos asistivos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 2,18 ms (2.176 microsegundos) |
| Entrada | espectrograma log-mel 1 x 1 x 96 x 64 |
| Salida | puntuaciones para 521 clases de eventos de audio |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, opciones de compilacion por defecto de AI Hub (sin cuantizacion explicita) |
| Fecha de medicion | 2026-11-27 |

No se han publicado resultados de benchmarks de precision (accuracy, mAP, etc.) en la informacion disponible. Las cifras de `perf.yaml` de `qai-hub-models` 0.66.0 para RB3 Gen 2 (0,505-0,713 ms) no son directamente comparables porque usan rutas de runtime TFLite y QNN-DLC distintas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo exportado ONNX ocupa 14.946.832 bytes, lo que sugiere un consumo de memoria muy reducido, pero no se publica una cifra de VRAM.
- GPU recomendadas: no aplica GPU de escritorio; el objetivo es el SoC Qualcomm QCS6490 (Dragonwing RB3 Gen 2 Vision Kit).
- Cabe en consumer GPU: no se proporciona informacion sobre ejecucion en GPU de consumo; el modelo esta orientado a hardware edge de Qualcomm.
- Opciones de despliegue: runtime QNN de Qualcomm mediante la API de Qualcomm AI Hub; el modelo se exporta desde `qai-hub-models` 0.66.0 en formato ONNX.
- Latencia y throughput estimados: 2,18 ms por grafo (estimacion de perfilado, no latencia de extremo a extremo); no se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YamNet (esta medicion, QCS6490) | no disponible (ONNX de 14,9 MB) | Espectrograma log-mel 1 x 1 x 96 x 64 | 2,18 ms estimados en QNN fp32 | MIT (upstream); sin pesos en esta tarjeta | Medicion publicada en Hugging Face y GitHub |
| YamNet via `qai-hub-models` 0.66.0 (RB3 Gen 2) | no disponible | Espectrograma log-mel | 0,505-0,713 ms en TFLite y QNN-DLC | MIT | Disponible en `qai-hub-models` |
| Alternativas de clasificacion de audio edge | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de clasificacion de audio como PANNs, AST o YAMNet en otras plataformas.

## Limitaciones y advertencias

- La tarjeta publica solo mediciones y metodo; no incluye pesos ni artefactos compilados, por lo que no es directamente utilizable como modelo descargable.
- La cifra de 2,18 ms es una estimacion de perfilado por grafo, no una latencia de aplicacion de extremo a extremo; no debe interpretarse como rendimiento en produccion.
- Las cifras no son comparables con las de `perf.yaml` de `qai-hub-models` 0.66.0 para RB3 Gen 2, que usan rutas de runtime distintas (TFLite y QNN-DLC).
- No se publican metricas de precision (accuracy, mAP) del modelo, solo tiempos de inferencia.
- La licencia MIT corresponde al modelo upstream; los terminos de uso de los artefactos de Qualcomm AI Hub no se detallan en la informacion disponible.
- Al ser un modelo de clasificacion de audio, no soporta generacion de texto, tool calling ni agentes; los sesgos y riesgos de alucinacion propios de modelos de lenguaje no aplican, pero si posibles sesgos en la clasificacion de eventos sonoros segun el dataset de entrenamiento original de YamNet.
- La entrada tiene dimensiones fijas (1 x 1 x 96 x 64); no admite variabilidad de longitud de espectrograma sin preprocesado adicional.
- No se dispone de informacion sobre el proceso de entrenamiento ni sobre la composicion del dataset de YamNet en esta tarjeta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/yamnet-qcs6490
- Coleccion de mediciones qcs-model-zoo: https://github.com/anguoyang/qcs-model-zoo
- Seguimiento del barrido qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluacion: https://forwarddeployedge.com/solutions/evaluation/
- `qai-hub-models` (referencia upstream de la definicion YamNet): no disponible como enlace directo en la informacion proporcionada
