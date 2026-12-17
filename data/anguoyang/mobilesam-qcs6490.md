# anguoyang/mobilesam-qcs6490

## Resumen

`anguoyang/mobilesam-qcs6490` no es un modelo nuevo, sino una ficha de medicion publicada por el usuario anguoyang sobre el encoder de imagen de MobileSAM ejecutado en el SoC Qualcomm QCS6490 del kit Dragonwing RB3 Gen 2 Vision Kit. El repositorio documenta el primer perfil publico de inferencia de este modelo en dicha plataforma, usando el runtime QNN de Qualcomm AI Hub.

El dato central es un tiempo de inferencia estimado de 1.482,2 ms para una entrada de imagen de 1 x 3 x 1024 x 1024 y una salida de embeddings de 1 x 256 x 64 x 64, en precision fp32 sin cuantizacion explicita. El ONNX exportado ocupa 28.017.096 bytes y proviene de la definicion `mobilesam` de `qai-hub-models` 0.66.0.

Su relevancia es practica para desarrolladores de vision por computador en el borde: aporta una referencia reproducible de latencia en hardware Qualcomm donde la tabla `perf.yaml` oficial no tenia entrada para este modelo. El repositorio no contiene pesos ni artefactos compilados, solo numeros y metodologia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileSAM (encoder de imagen, variante destilada de SAM) |
| Parametros totales | no disponible (ONNX de 28.017.096 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible; medicion en fp32 sin cuantizacion explicita |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (licencia del modelo original); la ficha no publica pesos |
| Formato de pesos | ONNX (exportado desde `qai-hub-models` 0.66.0); sin pesos en el repositorio |

## Arquitectura y entrenamiento

MobileSAM es una version destilada de Segment Anything (SAM) disenada para segmentacion de imagenes en entornos con recursos limitados. El repositorio solo mide el encoder de imagen: recibe una imagen RGB de 1024 x 1024 y produce embeddings de 256 canales con resolucion espacial 64 x 64. No se documenta en la ficha el proceso de destilacion, el dataset de entrenamiento ni el numero de tokens o imagenes utilizadas.

La innovacion relevante de esta ficha es operativa, no arquitectonica: se exporta la definicion `mobilesam` de `qai-hub-models` 0.66.0 a ONNX y se compila y perfila con el runtime QNN de Qualcomm AI Hub mediante `submit_inference_job(..., profile=True)`. El valor reportado corresponde a `execution_summary.estimated_inference_time`, es decir, una estimacion por grafo y no una latencia extremo a extremo de aplicacion. Los identificadores de trabajo son `jgkw97yog` (compilacion) y `j5qxme2mp` (perfilado).

## Capacidades

- Extraccion de embeddings de imagen para segmentacion: el encoder produce representaciones 1 x 256 x 64 x 64 a partir de imagenes de 1024 x 1024.
- Segmentacion de objetos guiada por prompts (puntos, cajas) cuando se combina con el decoder de mascaras de MobileSAM, aunque la ficha solo perfila el encoder.
- Ejecucion en hardware de borde Qualcomm QCS6490 mediante el runtime QNN.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Segmentacion interactiva en dispositivos de borde: el encoder de MobileSAM puede ejecutarse en el QCS6490 del Dragonwing RB3 Gen 2 Vision Kit para generar embeddings de imagen que alimenten un decoder de mascaras en aplicaciones de camara o robotica.
- Vision artificial industrial: usar los embeddings 256 x 64 x 64 como entrada a un cabezal de segmentacion o clasificacion en lineas de inspeccion con hardware Qualcomm de bajo consumo.
- Prototipado de pipelines de segmentacion en IA Hub: la medicion de 1.482,2 ms permite dimensionar si un flujo de segmentacion cabe en el presupuesto de tiempo de un caso de uso concreto antes de invertir en cuantizacion o compilacion optimizada.
- Seleccion de hardware para vision en el borde: comparar la latencia estimada del encoder en QCS6490 frente a otras plataformas para decidir si se despliega en el kit RB3 Gen 2 o se requiere un SoC superior.
- Investigacion de rendimiento en dispositivos Qualcomm: el metodo reproducible (ONNX desde `qai-hub-models`, perfilado con `profile=True`) sirve de plantilla para medir otros modelos de la coleccion `qcs-model-zoo`.
- Integracion en aplicaciones de realidad aumentada o asistencia visual: los embeddings de imagen pueden reutilizarse en tareas de segmentacion de objetos en tiempo casi real si el presupuesto de latencia lo permite.
- Benchmarking interno de cuantizacion: la medicion en fp32 sin cuantizacion explicita actua como linea base para evaluar mejoras con cuantizacion posterior en QNN.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 1.482,2 ms (1.482.195 us) |
| Entrada | 1 x 3 x 1024 x 1024 imagen |
| Salida | embeddings 1 x 256 x 64 x 64 |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, opciones de compilacion por defecto de AI Hub (sin cuantizacion explicita) |
| Fecha de medicion | 2026-11-27 |

No se han publicado resultados de benchmarks de calidad (mIoU, precision de segmentacion) en la informacion disponible.

## Requisitos de hardware

- Hardware medido: Dragonwing RB3 Gen 2 Vision Kit con SoC Qualcomm QCS6490, runtime QNN.
- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en un SoC de borde, no en GPU de escritorio.
- GPU recomendadas: no aplica para la medicion publicada; el destino es el acelerador NPU/GPU integrado del QCS6490.
- Cabe en GPU de consumo: no disponible; no se han publicado mediciones en GPU consumer.
- Opciones de despliegue: Qualcomm AI Hub con runtime QNN; el ONNX exportado puede compilarse con `qai-hub-models` 0.66.0. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un encoder de vision.
- Latencia y throughput estimados: 1.482,2 ms por imagen de 1024 x 1024 en fp32; el throughput equivalente es de aproximadamente 0,67 imagenes por segundo en ese perfil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en QCS6490 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileSAM (encoder) | no disponible (ONNX 28 MB) | no aplica | 1.482,2 ms (fp32, QNN) | Apache-2.0 | Medido en esta ficha |
| SAM (original) | no disponible | no aplica | no disponible | Apache-2.0 | Upstream publico |
| SAM 2 | no disponible | no aplica | no disponible | no disponible | Upstream publico |

No se dispone de datos comparativos de latencia en QCS6490 para SAM o SAM 2 en la informacion proporcionada.

## Limitaciones y advertencias

- La ficha no contiene pesos ni artefactos compilados; solo publica numeros y metodo. No es un modelo listo para descargar y ejecutar.
- El tiempo de 1.482,2 ms es una estimacion por grafo (`estimated_inference_time`), no una latencia extremo a extremo de aplicacion.
- La medicion es en fp32 sin cuantizacion explicita; con cuantizacion en QNN la latencia podria variar, pero no se ha medido en esta ficha.
- Solo se perfila el encoder de imagen; no se mide el decoder de mascaras ni el pipeline completo de segmentacion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no es linguistico.
- La licencia Apache-2.0 corresponde al modelo original MobileSAM; la ficha no especifica terminos adicionales para los numeros publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria de los resultados.
- La fecha de creacion (2026-11-27) y la de publicacion de la ficha (2026-11-28) son coherentes con la medicion, pero el ecosistema `qai-hub-models` 0.66.0 puede cambiar y alterar la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/mobilesam-qcs6490
- Coleccion de mediciones qcs-model-zoo: https://github.com/anguoyang/qcs-model-zoo
- Seguimiento del barrido qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluacion: https://forwarddeployedge.com/solutions/evaluation/
