# anguoyang/posenet-mobilenet-qcs6490

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una ficha de medicion independiente del modelo de vision PoseNet MobileNet, una red de estimacion de pose humana que predice 17 keypoints mediante mapas de calor (heatmaps) y desplazamientos (offsets). El autor, anguoyang, publica en esta model card los resultados de un benchmark propio ejecutado sobre el SoC Qualcomm QCS6490 (placa Dragonwing RB3 Gen 2 Vision Kit) bajo un protocolo uniforme de fp32 ONNX, sin cuantizacion explicita.

El dato principal es un tiempo de inferencia estimado de 23,0 ms (22.975 microsegundos) para una entrada de imagen de 1 x 3 x 513 x 257, ejecutada con el runtime QNN de Qualcomm. La relevancia de esta ficha es acotada: sirve como punto de referencia fp32 dentro de un barrido mas amplio de 28 modelos en 14 categorias, y no como un modelo entrenado o distribuido por el autor.

Conviene subrayar que el repositorio no publica pesos ni artefactos compilados, solo numeros medidos y metodologia. Cualquier uso real del modelo PoseNet MobileNet debe obtenerse del proyecto upstream (qai-hub-models, licencia Apache-2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PoseNet MobileNet (estimacion de pose, backbone MobileNet) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp32 ONNX en esta medicion; variantes cuantizadas listadas en el perf.yaml upstream (0.66.0) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache-2.0 (upstream); la model card solo publica mediciones |
| Formato de pesos | no se distribuyen pesos; definicion ONNX exportada de qai-hub-models 0.66.0 (13.280.141 bytes) |

## Arquitectura y entrenamiento

PoseNet MobileNet es un modelo de vision por computador para estimacion de pose humana de una sola persona, que produce 17 mapas de calor (salida 1 x 17 x 33 x 17) y 34 canales de offsets (salida 1 x 34 x 33 x 17) a partir de una imagen RGB de 513 x 257 pixeles. El backbone es MobileNet, disenado para inferencia eficiente en dispositivos de borde.

No se proporcionan datos sobre el entrenamiento del modelo (tokens, dataset, tecnicas de aumento, perdidas o fine-tuning) en la informacion disponible. Esta ficha tampoco documenta innovaciones tecnicas propias del autor: la contribucion es unicamente la medicion del modelo upstream en el QCS6490 con el runtime QNN y opciones de compilacion por defecto de AI Hub, sin cuantizacion explicita.

## Capacidades

- Estimacion de pose humana de una persona con 17 keypoints.
- Prediccion mediante heatmaps y offsets (formato tipico de PoseNet).
- Inferencia en dispositivo de borde (Qualcomm QCS6490) con runtime QNN.
- Entrada de imagen RGB de resolucion fija 513 x 257.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Vision por computador en dispositivos de borde: el modelo puede ejecutarse en el QCS6490 con un tiempo de inferencia estimado de 23,0 ms por fotograma, lo que permite procesar video en tiempo real (entorno a 43 fps teoricos) en una placa empotrada de bajo consumo.
- Seguimiento de ejercicios y rehabilitacion: la salida de 17 keypoints con heatmaps y offsets permite reconstruir la postura del usuario en aplicaciones de fitness o fisioterapia ejecutadas localmente sin enviar video a la nube.
- Analisis de ergonomia en puestos de trabajo: integrado en una camara de borde, el modelo detecta posturas y permite generar alertas cuando se mantienen posiciones de riesgo durante periodos prolongados.
- Control por gestos en interfaces: los keypoints de brazos y manos (aunque limitados a 17 puntos) permiten implementar gestos basicos en quioscos o paneles interactivos sin hardware adicional.
- Benchmarking de plataformas de IA en el borde: la ficha sirve como referencia fp32 para comparar el rendimiento de distintas variantes (cuantizadas frente a fp32) del mismo modelo en el QCS6490 bajo un protocolo uniforme.
- Monitorizacion de aforo y presencia: combinado con un detector de personas, PoseNet puede emplearse para estimar orientacion y actividad de individuos en espacios controlados, con procesamiento completamente local.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 23,0 ms (22.975 microsegundos) |
| Entrada | 1 x 3 x 513 x 257 imagen |
| Salida | 17 heatmaps (1 x 17 x 33 x 17) + offsets (1 x 34 x 33 x 17) |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX (opciones por defecto de AI Hub, sin cuantizacion explicita) |
| Fecha de medicion | 2026-11-20 |
| Metodo | Perfil de grafo unico via Qualcomm AI Hub API (submit_inference_job con profile=True) |
| Job IDs | compilacion j5qdjn6og, perfil jglqjd4mp |

No se han publicado resultados de benchmarks de precision (por ejemplo, mAP o PCKh) en la informacion disponible. El dato de 23,0 ms es una estimacion por grafo, no una latencia de aplicacion de extremo a extremo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (modelo de vision de borde, no requiere GPU de escritorio).
- GPU recomendadas: no aplica; el modelo esta orientado a aceleradores NPU/Hexagon del QCS6490.
- Cabe en GPU de consumo: no es el caso de uso previsto; el modelo se ejecuta en el SoC de la placa RB3 Gen 2.
- Opciones de despliegue: runtime QNN de Qualcomm, compilacion via Qualcomm AI Hub (qai-hub-models 0.66.0) y exportacion ONNX.
- Latencia y throughput estimados: 23,0 ms por inferencia en QCS6490, equivalente a unos 43 fotogramas por segundo en condiciones ideales de grafo unico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PoseNet MobileNet (fp32, QCS6490) | no disponible | no aplica | 23,0 ms en QCS6490 | Apache-2.0 (upstream) | Medicion publicada; pesos en qai-hub-models |
| Variantes cuantizadas de PoseNet MobileNet (perf.yaml 0.66.0) | no disponible | no aplica | Entradas RB3 en perf.yaml (no comparables directamente) | Apache-2.0 (upstream) | Listadas en qai-hub-models |
| Otros modelos del barrido qcs-model-zoo (28 modelos, 14 categorias) | no disponible | no aplica | Mediciones en el repositorio qcs-model-zoo | no disponible | Publicados en GitHub |

No se dispone de datos comparativos adicionales con otros estimadores de pose (por ejemplo, OpenPose o HRNet) en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio no contiene pesos ni artefactos compilados; solo publica numeros medidos y metodologia. No es directamente utilizable como modelo.
- La medicion corresponde a fp32 ONNX, por lo que no es directamente comparable con las entradas cuantizadas del perf.yaml upstream.
- El dato de 23,0 ms es una estimacion de perfil por grafo, no una latencia de aplicacion de extremo a extremo (no incluye preprocesado, postprocesado ni transferencia de datos).
- PoseNet MobileNet esta limitado a estimacion de pose de una sola persona; no maneja escenas con multiples individuos.
- La resolucion de entrada es fija (513 x 257) y la salida tiene baja resolucion espacial (33 x 17), lo que limita la precision en poses complejas u oclusiones.
- No se documentan sesgos conocidos, pero al ser un modelo de vision entrenado con datasets no especificados, puede presentar sesgos de genero, edad o tono de piel no cuantificados en la informacion disponible.
- La licencia Apache-2.0 corresponde al modelo upstream; la model card no especifica licencia propia para las mediciones publicadas.
- El riesgo de alucinacion no aplica a un modelo de vision, pero si existe riesgo de predicciones erroneas de keypoints en condiciones de iluminacion deficiente u oclusion.

## Enlaces

- Hugging Face: https://huggingface.co/anguoyang/posenet-mobilenet-qcs6490
- Repositorio qcs-model-zoo: https://github.com/anguoyang/qcs-model-zoo
- Repositorio qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluacion: https://forwarddeployedge.com/solutions/evaluation/
