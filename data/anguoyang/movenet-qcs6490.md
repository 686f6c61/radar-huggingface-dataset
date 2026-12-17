# anguoyang/movenet-qcs6490

## Resumen

MoveNet es un modelo de estimacion de pose humana (single-pose) que predice 17 keypoints con su confianza a partir de una imagen RGB de 192x192 pixeles. Esta ficha no documenta el modelo original de Google, sino una medicion independiente de terceros publicada por el usuario anguoyang en Hugging Face, que reporta el rendimiento de MoveNet en el SoC Qualcomm QCS6490 (plataforma Dragonwing RB3 Gen 2 Vision Kit) bajo un protocolo uniforme de fp32 ONNX sin cuantizacion explicita.

El interes de esta publicacion es de caracter comparativo y de despliegue en edge: el autor forma parte de un barrido de 28 modelos en 14 categorias ejecutado con un mismo harness, lo que permite contrastar el punto de referencia fp32 con las entradas cuantizadas que ya existian en el `perf.yaml` de `qai-hub-models` 0.66.0 para RB3. El resultado medido es un tiempo de inferencia estimado de 17,7 ms por grafo, con entrada 1x3x192x192 y salida 1x1x17x3.

No se publican pesos ni artefactos compilados en esta ficha: unicamente numeros medidos y metodologia. El modelo upstream es MoveNet, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de estimacion de pose (single-pose, 17 keypoints); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | No disponible (tamano del ONNX exportado: 9.397.194 bytes) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 ONNX en esta medicion; el `perf.yaml` upstream lista variantes cuantizadas para RB3 |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | Apache-2.0 (upstream); la ficha de medicion no publica pesos |
| Formato de pesos | ONNX exportado con `qai-hub-models` 0.66.0; compilado a QNN para QCS6490 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de MoveNet ni su proceso de entrenamiento: no se especifica si emplea un backbone tipo MobileNet, un diseno multi-resolucion con heatmaps, ni el numero de tokens o imagenes de entrenamiento. Lo que si se documenta es el formato de entrada y salida en el despliegue medido: entrada 1x3x192x192 en formato NCHW y salida 1x1x17x3 correspondiente a 17 keypoints con coordenadas y confianza.

El detalle tecnico relevante de esta publicacion es el flujo de exportacion y perfilado: el ONNX se exporto desde la definicion `movenet` de `qai-hub-models` 0.66.0 y se compilo con las opciones por defecto de AI Hub (sin cuantizacion explicita). El primer intento de exportacion fallo porque las entradas de muestra se suministraban en formato channel-last (NHWC); se corrigio solicitando channel-first (NCHW), tras lo cual la exportacion se completo sin cambios adicionales. El perfilado se realizo con la API de Qualcomm AI Hub (`submit_inference_job(..., profile=True)`), tomando `execution_summary.estimated_inference_time` del job de perfilado.

## Capacidades

- Estimacion de pose humana single-pose con 17 keypoints y puntuacion de confianza por keypoint.
- Procesamiento de imagenes RGB de 192x192 pixeles en formato NCHW.
- Inferencia en dispositivos edge con aceleracion QNN sobre Qualcomm QCS6490.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, audio, tool calling ni agentes.
- No es un modelo multilingue ni soporta conversacion multi-turno.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Seguimiento de ejercicio en dispositivos vestibles o kioscos: el modelo estima 17 keypoints con un tiempo de inferencia estimado de 17,7 ms en QCS6490, lo que permite procesar video en tiempo real a tasas de 30 fps o superiores en el propio dispositivo sin enviar imagenes a la nube.
- Control por gestos en interfaces industriales o de realidad aumentada: la salida de keypoints con confianza permite mapear posturas de brazos y manos a comandos, con baja latencia en edge.
- Analisis ergonomico en puestos de trabajo: integrado en una camara IP con QCS6490, el modelo puede estimar posturas de forma continua y local, reduciendo el ancho de banda frente a transmitir video bruto.
- Monitorizacion de pacientes o personas mayores: deteccion de caidas y posturas anomalas mediante inferencia local, con la ventaja de privacidad de no salir del dispositivo.
- Deportes y biomecanica: captura de poses en entrenamientos con hardware embebido, usando los 17 keypoints como entrada para calculo de angulos articulares.
- Prototipado y benchmarking de despliegue edge: esta ficha sirve como referencia fp32 medible para comparar con variantes cuantizadas en el mismo SoC y bajo el mismo harness.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 17,7 ms (17.733 us) |
| Entrada | 1 x 3 x 192 x 192 imagen |
| Salida | 1 x 1 x 17 x 3 keypoints con confianza |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, opciones por defecto de AI Hub (sin cuantizacion explicita) |
| Fecha de medicion | 2026-11-19 |
| Job IDs | compile `j5ml7lx9g`, profile `jgnw4wvqg` |

No se han publicado resultados de benchmarks de precision (por ejemplo, mAP sobre COCO) en la informacion disponible. La cifra de 17,7 ms es una estimacion de perfil por grafo, no una latencia extremo a extremo de aplicacion.

## Requisitos de hardware

- Dispositivo de referencia: Qualcomm QCS6490 en la Dragonwing RB3 Gen 2 Vision Kit.
- Runtime: QNN, con compilacion via Qualcomm AI Hub.
- Tamano del modelo exportado: 9.397.194 bytes en ONNX fp32.
- VRAM estimada para inferencia: no disponible; el despliegue es sobre SoC edge, no sobre GPU de escritorio.
- GPU recomendadas: no aplica; el modelo esta orientado a NPU/DSP de Qualcomm. No se documenta ejecucion en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: QNN sobre QCS6490 mediante AI Hub; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: 17,7 ms por inferencia estimada en el perfilado; el throughput no se reporta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoveNet (esta medicion, fp32 en QCS6490) | No disponible (ONNX de 9,4 MB) | No aplica | 17,7 ms estimados en QCS6490 | Apache-2.0 (upstream) | Medicion publicada; sin pesos en esta ficha |
| MoveNet cuantizado (entradas RB3 en `perf.yaml` 0.66.0) | No disponible | No aplica | No disponible en esta informacion | Apache-2.0 | Referenciado en `qai-hub-models` |
| Otras variantes de estimacion de pose en el barrido qcs-model-zoo | No disponible | No aplica | No disponible en esta informacion | No disponible | Repositorio del autor |

La comparativa directa con otros modelos de estimacion de pose (por ejemplo, BlazePose o RTMPose) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La medicion es de un unico grafo en un unico dispositivo; no representa latencia extremo a extremo de una aplicacion real.
- El resultado es fp32 sin cuantizacion explicita y, segun el propio autor, no es directamente comparable con las entradas cuantizadas del `perf.yaml` upstream.
- No se publican pesos ni artefactos compilados en esta ficha; solo numeros y metodologia.
- No se reportan metricas de precision (mAP, PCK) sobre datasets de referencia, por lo que no se puede evaluar la calidad de la estimacion de keypoints a partir de esta informacion.
- No se detalla la arquitectura interna ni el proceso de entrenamiento del modelo upstream.
- La licencia Apache-2.0 corresponde al modelo upstream; el uso comercial de los artefactos derivados debe verificarse contra la licencia de MoveNet y de `qai-hub-models`.
- El modelo es single-pose: no maneja multiples personas en la misma imagen.
- La entrada esta fijada a 192x192 en NCHW; el autor documenta que el formato NHWC provoca fallo de exportacion.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/anguoyang/movenet-qcs6490
- Repositorio de la coleccion medida: https://github.com/anguoyang/qcs-model-zoo
- Repositorio del barrido de benchmarks: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluacion e integracion: https://forwarddeployedge.com/solutions/evaluation/
