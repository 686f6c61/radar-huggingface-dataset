# anguoyang/depth-anything-v2-qcs6490

## Resumen

Esta ficha no describe un modelo nuevo, sino un repositorio de medicion independiente del modelo Depth Anything V2, un estimador de profundidad monocular, ejecutado sobre el SoC Qualcomm QCS6490 (kit Dragonwing RB3 Gen 2 Vision Kit). Lo publica el usuario anguoyang como parte de un barrido de rendimiento de 28 modelos en 14 categorias, con un protocolo uniforme de compilacion y perfilado.

El dato central es un tiempo de inferencia estimado de 1.589,6 ms para una entrada de 1 x 3 x 518 x 518 en precision fp32 ONNX, con runtime QNN y opciones de compilacion por defecto de Qualcomm AI Hub (sin cuantizacion explicita). El repositorio no contiene pesos ni artefactos compilados: solo publica numeros y metodologia. La licencia del modelo original es MIT.

Su relevancia es practica: aporta un punto de referencia fp32 reproducible para comparar con las entradas de RB3 que ya figuran en `perf.yaml` de `qai-hub-models` 0.66.0 (la mas rapida, 85,6 ms), aunque el propio autor advierte de que no son directamente comparables por diferir en precision y runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de estimacion de profundidad monocular; no se detalla la arquitectura en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 ONNX (medicion publicada); no se documentan otras precisiones en esta ficha |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (licencia del modelo original); la ficha solo publica mediciones y metodo |
| Formato de pesos | no se distribuyen pesos; el ONNX exportado ocupa 99.118.076 bytes |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de Depth Anything V2 ni su proceso de entrenamiento: no se indican numero de tokens, composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO. Lo que si se documenta es el flujo de exportacion y ejecucion: el ONNX se genero a partir de la definicion `depth_anything_v2` de `qai-hub-models` 0.66.0 y se ejecuto en QNN sobre el QCS6490.

El detalle tecnico destacable del metodo es el perfilado de grafo unico mediante la API de Qualcomm AI Hub (`submit_inference_job(..., profile=True)`), tomando el campo `execution_summary.estimated_inference_time`. Se trata de una estimacion por grafo, no de una latencia extremo a extremo de aplicacion. Un fallo relevante del primer intento fue que las entradas de muestra se pasaban en formato channel-last (NHWC); se corrigio solicitando channel-first (NCHW), tras lo cual la exportacion funciono sin cambios adicionales.

## Capacidades

- Estimacion de profundidad monocular a partir de una imagen RGB de 1 x 3 x 518 x 518.
- Salida de mapa de profundidad relativa.
- Ejecucion en hardware edge Qualcomm mediante runtime QNN.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes ni multilingues, por tratarse de un modelo especifico de profundidad.
- No se mencionan modos especiales (thinking, audio, etc.).

## Casos de uso

- Benchmarking de hardware edge: usar la medicion de 1.589,6 ms como referencia fp32 reproducible para comparar el QCS6490 frente a otras plataformas o precisiones bajo el mismo protocolo.
- Seleccion de precision en produccion: comparar el punto fp32 con las entradas de `perf.yaml` (85,6 ms en la variante mas rapida) para decidir si la perdida de precision justifica la ganancia de latencia.
- Validacion de pipelines de exportacion ONNX: el caso NHWC frente a NCHW documentado sirve como guia para depurar exportaciones de modelos de vision en Qualcomm AI Hub.
- Integracion en robots o drones con QCS6490: estimacion de profundidad relativa para navegacion o evitacion de obstaculos, sabiendo que a ~1,6 s por fotograma el uso es de baja frecuencia.
- Reproducibilidad de investigacion: el repositorio qcs-bench permite replicar el barrido de 28 modelos con un arnes uniforme.
- Control de calidad de despliegues edge: emplear los job IDs de compilacion (`jp2z1d8rp`) y perfilado (`jpyyl2e8p`) para auditar resultados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 1.589,6 ms (1.589.581 us) |
| Entrada | 1 x 3 x 518 x 518 |
| Salida | mapa de profundidad relativa |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, compilacion por defecto de AI Hub (sin cuantizacion explicita) |
| Fecha de medicion | 2026-11-19 |
| Referencia upstream `perf.yaml` 0.66.0 | 85,6 ms (variante mas rapida; no directamente comparable) |

No se han publicado resultados de benchmarks de calidad (por ejemplo, metricas de error de profundidad) en la informacion disponible.

## Requisitos de hardware

- Dispositivo medido: Dragonwing RB3 Gen 2 Vision Kit con SoC Qualcomm QCS6490.
- Runtime: QNN, con compilacion mediante Qualcomm AI Hub.
- VRAM estimada: no disponible.
- GPU recomendadas: no disponible (la medicion es sobre NPU/SoC edge, no sobre GPU de escritorio).
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: exportacion ONNX desde `qai-hub-models` y ejecucion via QNN en el dispositivo; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia estimada: 1.589,6 ms por inferencia en fp32; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Anything V2 (fp32 ONNX, QCS6490) | no disponible | no aplica | 1.589,6 ms (perfil de grafo) | MIT (upstream) | Medicion publicada; sin pesos en este repo |
| Depth Anything V2 (entradas RB3 en `perf.yaml` 0.66.0) | no disponible | no aplica | 85,6 ms (variante mas rapida) | MIT (upstream) | Disponible via `qai-hub-models` |
| Otros modelos del barrido qcs-bench (28 modelos, 14 categorias) | no disponible | no disponible | no disponible | no disponible | Repositorio qcs-bench |

La comparativa con modelos alternativos de estimacion de profundidad monocular (por ejemplo, MiDaS o Depth Anything V1) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni artefactos compilados; solo numeros y metodo.
- La cifra de 1.589,6 ms es una estimacion de perfilado por grafo, no una latencia extremo a extremo de aplicacion.
- No es directamente comparable con las entradas de `perf.yaml` (85,6 ms) porque difieren en precision y runtime.
- La medicion corresponde a una unica configuracion (fp32, compilacion por defecto) y a un unico dispositivo; no hay datos de variabilidad ni de otras precisiones.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma del modelo original en esta ficha.
- La licencia MIT del modelo upstream permite uso comercial, pero conviene verificar los terminos de Qualcomm AI Hub y del kit de hardware para el despliegue.
- El pipeline y los idiomas figuran como no disponibles en los metadatos de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/depth-anything-v2-qcs6490
- Coleccion de mediciones qcs-model-zoo: https://github.com/anguoyang/qcs-model-zoo
- Barrido qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluacion: https://forwarddeployedge.com/solutions/evaluation/
