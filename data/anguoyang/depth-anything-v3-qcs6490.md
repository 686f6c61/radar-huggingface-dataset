# anguoyang/depth-anything-v3-qcs6490

## Resumen

Depth Anything V3 es un modelo de estimacion de profundidad monocular (monocular depth estimation) que, en esta ficha, se documenta a traves de una medicion publica realizada sobre el SoC Qualcomm QCS6490 integrado en el Dragonwing RB3 Gen 2 Vision Kit. El repositorio `anguoyang/depth-anything-v3-qcs6490` no distribuye pesos ni artefactos compilados: publica unicamente el resultado de una medicion de inferencia (1.709,1 ms por grafo) obtenida con el runtime QNN de Qualcomm AI Hub, junto con la metodologia empleada.

El modelo original procede del proyecto Depth Anything (estimacion de profundidad densa a partir de una unica imagen RGB), y en este caso se exporto a ONNX desde la definicion `depth_anything_v3` de `qai-hub-models` 0.66.0, con un tamano de fichero de 100.587.116 bytes. El interes de esta ficha es practico: aporta el primer dato publico de rendimiento de esta variante sobre el hardware de referencia de Qualcomm para vision en el borde, un dato que no existia en el `perf.yaml` upstream de `qai-hub-models` 0.66.0.

La relevancia actual radica en que permite a desarrolladores de sistemas embebidos de vision estimar el coste de inferencia de Depth Anything V3 en un QCS6490 antes de integrarlo en una aplicacion, y compararlo con otras alternativas del catalogo de modelos optimizados para ese SoC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de estimacion de profundidad monocular; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible (el artefacto ONNX exportado ocupa 100.587.116 bytes en fp32) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 ONNX con opciones de compilacion por defecto de AI Hub, sin cuantizacion explicita |
| Idiomas soportados | No aplica (entrada de imagen, salida de mapa de profundidad) |
| Licencia | Apache-2.0 (licencia upstream del modelo; la model card no distribuye pesos) |
| Formato de pesos | ONNX (exportado desde `qai-hub-models` 0.66.0); no se publican pesos en el repositorio |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de Depth Anything V3, ni los datos de entrenamiento, ni si hubo fases de ajuste fino o refuerzo. Lo unico que se documenta es el flujo de despliegue: exportacion a ONNX desde la definicion `depth_anything_v3` de `qai-hub-models` 0.66.0 y compilacion para el runtime QNN de Qualcomm AI Hub con las opciones por defecto del compilador (sin cuantizacion explicita, precision fp32).

La innovacion tecnica destacable en esta ficha no es del modelo en si, sino del metodo de medicion: un perfil de grafo unico (`submit_inference_job(..., profile=True)`) sobre el Dragonwing RB3 Gen 2 Vision Kit, del que se extrae `execution_summary.estimated_inference_time`. Se trata de una estimacion por grafo, no de una latencia extremo a extremo de una aplicacion real. Los identificadores de trabajo publicados son `jp8dw7mq5` (compilacion) y `j5qx92rep` (perfilado).

## Capacidades

- Estimacion de profundidad monocular densa a partir de una imagen RGB de entrada.
- Entrada de 1 x 3 x 518 x 518 (imagen RGB de 518 x 518 pixeles, tres canales).
- Salida de 1 x 1 x 518 x 518 (mapa de profundidad con la misma resolucion espacial que la entrada).
- Ejecucion en el borde sobre el SoC Qualcomm QCS6490 mediante el runtime QNN.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingue, ya que no es un modelo de lenguaje.

## Casos de uso

- Robotica movil en el borde: el modelo genera un mapa de profundidad a 518 x 518 a partir de una unica camara RGB, lo que permite a un robot del Dragonwing RB3 Gen 2 Vision Kit estimar distancias a obstaculos sin sensores de profundidad dedicados.
- Deteccion de obstaculos en vehiculos autonomos de baja velocidad: con una inferencia de ~1,7 s por grafo en QCS6490, es adecuado para planificacion reactiva de baja frecuencia o como capa de percepcion auxiliar, no para control en tiempo real.
- Realidad aumentada y reconstruccion 3D en dispositivos empotrados: el mapa de profundidad de 518 x 518 sirve para ocluir objetos virtuales con geometria real en aplicaciones de AR sobre hardware Qualcomm.
- Analisis de escenas en camaras de vigilancia: la estimacion de profundidad permite segmentar primer plano y fondo sin modelos adicionales, util en pipelines de analitica de video en el borde.
- Prototipado y evaluacion de hardware: el dato de 1.709,1 ms por grafo permite dimensionar presupuestos de latencia antes de comprometer una integracion en produccion sobre QCS6490.
- Benchmarking comparativo de modelos en el borde: forma parte de un barrido uniforme de 14 categorias con tres rondas, lo que permite comparar Depth Anything V3 con otros modelos del catalogo `qcs-model-zoo` bajo el mismo arnes.
- Validacion de pipelines de compilacion ONNX a QNN: los identificadores de trabajo publicados y el metodo de perfilado sirven como referencia reproducible para equipos que integren modelos de vision en Qualcomm AI Hub.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 1.709,1 ms (1.709.091 us) |
| Entrada | 1 x 3 x 518 x 518 |
| Salida | 1 x 1 x 518 x 518 |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, opciones por defecto de AI Hub (sin cuantizacion explicita) |
| Fecha de medicion | 2026-11-25 |
| Metodo | Perfil de grafo unico via Qualcomm AI Hub API (`submit_inference_job(..., profile=True)`) |

No se han publicado resultados de benchmarks de calidad (por ejemplo, metricas de error de profundidad como AbsRel o delta) en la informacion disponible. El unico dato de rendimiento es el tiempo de inferencia estimado por grafo, que no equivale a la latencia extremo a extremo de una aplicacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto ONNX en fp32 ocupa 100.587.116 bytes (~100,6 MB), por lo que el requisito de memoria es del orden de cientos de MB incluyendo activaciones.
- GPU recomendadas: el dato medido corresponde al SoC Qualcomm QCS6490 (Dragonwing RB3 Gen 2 Vision Kit) con runtime QNN. No se han publicado mediciones en A100, H100, RTX 4090 ni otras GPU.
- Cabe en hardware de borde: si, es precisamente el escenario medido (QCS6490). No se dispone de datos para GPU de consumo.
- Opciones de despliegue: Qualcomm AI Hub (compilacion y perfilado), runtime QNN. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: 1.709,1 ms por grafo en QCS6490 con fp32 y opciones por defecto. No se publica throughput ni latencia extremo a extremo.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con otros modelos de estimacion de profundidad monocular (por ejemplo, variantes de Depth Anything, MiDaS o ZoeDepth). La model card indica unicamente que no existia entrada para el Dragonwing RB3 Gen 2 Vision Kit en el `perf.yaml` de `qai-hub-models` 0.66.0 para este modelo, y que la medicion forma parte de un barrido de 14 categorias con un arnes uniforme, pero no se publican los resultados de las otras categorias en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento en QCS6490 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Anything V3 (esta ficha) | No disponible | No aplica | 1.709,1 ms por grafo (fp32, QNN) | Apache-2.0 (upstream) | Medicion publica; sin pesos en el repositorio |
| Alternativas de profundidad monocular | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no distribuye pesos ni artefactos compilados: solo publica numeros medidos y el metodo. No es un modelo listo para descargar y ejecutar.
- La medicion es una estimacion por grafo (`estimated_inference_time`), no una latencia extremo a extremo de una aplicacion; el coste real de un pipeline completo sera mayor.
- Precision fp32 sin cuantizacion explicita: el tiempo de 1.709,1 ms corresponde a esa configuracion y no debe extrapolarse a variantes cuantizadas.
- No se han publicado metricas de calidad de la estimacion de profundidad (error absoluto relativo, delta, etc.), por lo que no se puede evaluar la precision del modelo con los datos disponibles.
- La licencia Apache-2.0 corresponde al modelo upstream; la model card no aclara los terminos de uso de los numeros publicados ni de los artefactos derivados.
- No se documentan sesgos conocidos ni riesgos de alucinacion, al no ser un modelo generativo de texto.
- Al tratarse de una medicion unica en un dispositivo concreto (Dragonwing RB3 Gen 2 Vision Kit), los resultados no son necesariamente extrapolables a otras revisiones de hardware o versiones de runtime QNN.
- La fecha de publicacion (2026-11-25) y los identificadores de trabajo deben verificarse si se quiere reproducir la medicion, ya que el entorno de Qualcomm AI Hub puede cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/anguoyang/depth-anything-v3-qcs6490
- Repositorio qcs-model-zoo: https://github.com/anguoyang/qcs-model-zoo
- Repositorio qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluacion: https://forwarddeployedge.com/solutions/evaluation/
