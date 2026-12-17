# anguoyang/midas-qcs6490

## Resumen

`anguoyang/midas-qcs6490` no es un modelo de lenguaje, sino una ficha de medicion independiente del modelo MiDaS (estimacion de profundidad monoculo, variante small) ejecutado sobre el SoC Qualcomm QCS6490 en la placa Dragonwing RB3 Gen 2 Vision Kit. El repositorio publica unicamente numeros medidos y metodologia: no contiene pesos ni artefactos compilados.

La medicion se realizo bajo un protocolo uniforme (ONNX en fp32, compilacion por defecto de AI Hub, perfil de grafo unico) como parte de un barrido de 28 modelos en 14 categorias. El resultado principal es un tiempo de inferencia estimado de 36,6 ms para una entrada de 1 x 3 x 256 x 256 y una salida de mapa de profundidad relativa de 1 x 256 x 256.

Su relevancia es acotada pero util: sirve como punto de referencia fp32 frente a las cifras W8A8 publicadas en el `perf.yaml` upstream (3,9-4,3 ms), una diferencia de aproximadamente 9x que refleja el coste de la precision fp32 frente a la cuantizacion de 8 bits, no una discrepancia de rendimiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiDaS (estimacion de profundidad monoculo, variante small); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible (el ONNX exportado ocupa 66.396.920 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 en esta medicion; upstream reporta W8A8 |
| Idiomas soportados | no aplica |
| Licencia | MIT (licencia del modelo upstream; esta ficha solo publica mediciones) |
| Formato de pesos | ONNX (exportado desde `qai-hub-models` 0.66.0); no se distribuyen pesos en el repositorio |

## Arquitectura y entrenamiento

MiDaS es un modelo de vision para estimacion de profundidad monoculo que produce un mapa de profundidad relativa a partir de una unica imagen RGB. La ficha no describe la arquitectura interna ni los datos de entrenamiento del modelo upstream; se limita a documentar el proceso de exportacion y perfilado.

El flujo de medicion parte de la definicion `midas` de `qai-hub-models` version 0.66.0, se exporta a ONNX (66.396.920 bytes) y se compila con las opciones por defecto de Qualcomm AI Hub sin cuantizacion explicita. El perfilado se ejecuta con `submit_inference_job(..., profile=True)` y el valor reportado es `execution_summary.estimated_inference_time`. Se trata de una estimacion por grafo, no de una latencia extremo a extremo de aplicacion. Los identificadores de trabajo son `jpx8kxd35` (compilacion) y `j5m1n8dd5` (perfilado), con fecha 2026-11-21.

## Capacidades

- Estimacion de profundidad relativa monoculo a partir de una imagen RGB de 256 x 256.
- Salida de mapa de profundidad de 256 x 256 en una sola pasada.
- Ejecucion en NPU del QCS6490 mediante el runtime QNN.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue: es un modelo puramente visual.
- No se documentan modos especiales (thinking, audio, vision multimodal) en la informacion disponible.

## Casos de uso

- Robotica movil de bajo consumo: el modelo permite obtener un mapa de profundidad relativa a 256 x 256 en decenas de milisegundos sobre el QCS6490, suficiente para navegacion reactiva y evitacion de obstaculos en robots de interior con presupuesto termico y energetico reducido.
- Dispositivos de vision vestible o camaras inteligentes: la inferencia en NPU con runtime QNN libera la CPU y permite integrar estimacion de profundidad en pipelines de captura continua en hardware embebido.
- Prototipado en AI Hub: las cifras de perfilado por grafo permiten estimar el coste de despliegue antes de compilar la aplicacion completa, comparando fp32 frente a W8A8.
- Seleccion de variante de precision: la ficha sirve para decidir entre fp32 (36,6 ms) y W8A8 (3,9-4,3 ms segun runtime) en funcion de los requisitos de exactitud del caso de uso.
- Benchmarking reproducible de hardware: al emplear un arnés uniforme, los numeros son comparables con los otros 27 modelos del barrido qcs-bench, lo que facilita priorizar modelos para una placa concreta.
- Validacion de terceros: equipos que necesitan una medicion independiente del rendimiento de MiDaS en RB3 Gen 2 pueden citar esta ficha como referencia metodologica y de resultados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 36,6 ms (36.569 µs) |
| Entrada | 1 x 3 x 256 x 256 imagen |
| Salida | 1 x 256 x 256 mapa de profundidad relativa |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, opciones por defecto de AI Hub (sin cuantizacion explicita) |
| Referencia upstream W8A8 | 3,9-4,3 ms segun runtime, todas las capas en NPU |
| Fecha de medicion | 2026-11-21 |

La diferencia de aproximadamente 9x entre ambas cifras corresponde al coste esperado de fp32 frente a W8A8 y no son directamente comparables. No se han publicado resultados de benchmarks de calidad (por ejemplo, metricas de error de profundidad) en la informacion disponible.

## Requisitos de hardware

- Hardware de referencia: Dragonwing RB3 Gen 2 Vision Kit con SoC Qualcomm QCS6490, ejecutando en NPU mediante QNN.
- VRAM: no aplica; el modelo se ejecuta en memoria del SoC, no en GPU dedicada. El artefacto ONNX ocupa 66.396.920 bytes.
- GPU recomendadas: no aplica para esta medicion; no se documentan requisitos para GPU de escritorio.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime QNN a traves de Qualcomm AI Hub; el modelo upstream puede exportarse a ONNX desde `qai-hub-models` 0.66.0. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: 36,6 ms por inferencia estimada en perfil de grafo unico con fp32; 3,9-4,3 ms segun la referencia W8A8 upstream. No se reporta throughput extremo a extremo.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de estimacion de profundidad medidos bajo el mismo protocolo en la informacion proporcionada. La unica comparacion disponible es interna, entre la medicion fp32 de esta ficha y la referencia W8A8 upstream del mismo modelo:

| Variante | Precision | Runtime | Tiempo estimado |
|---|---|---|---|
| MiDaS small (esta ficha) | fp32 ONNX | QNN | 36,6 ms |
| MiDaS small (upstream `perf.yaml` 0.66.0) | W8A8 | QNN, todas las capas en NPU | 3,9-4,3 ms |

## Limitaciones y advertencias

- La ficha no publica pesos ni artefactos compilados: solo numeros y metodo. No es un repositorio de modelo utilizable directamente para inferencia.
- El valor de 36,6 ms es una estimacion de perfilado por grafo (`estimated_inference_time`), no una latencia extremo a extremo de aplicacion; el coste real incluira preprocesado, copias de memoria y postprocesado.
- Los numeros corresponden a una unica placa (RB3 Gen 2, QCS6490) y a una fecha concreta (2026-11-21); no se documenta variabilidad entre ejecuciones ni intervalos de confianza.
- La comparacion con las cifras W8A8 upstream no es directa: distinta precision y posiblemente distinto runtime y configuracion de compilacion.
- No se reportan metricas de calidad de la profundidad estimada (error absoluto, delta, etc.), por lo que no se puede evaluar la exactitud del modelo a partir de esta ficha.
- La licencia MIT corresponde al modelo upstream; esta ficha no aclara si los datos medidos tienen restricciones adicionales de uso o atribucion.
- No se documentan sesgos del modelo de vision ni limitaciones de dominio (por ejemplo, escenas nocturnas o dominios no representados en el entrenamiento de MiDaS).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/midas-qcs6490
- Coleccion de mediciones qcs-model-zoo: https://github.com/anguoyang/qcs-model-zoo
- Seguimiento del barrido qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluacion: https://forwarddeployedge.com/solutions/evaluation/
