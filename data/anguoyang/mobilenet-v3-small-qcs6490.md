# anguoyang/mobilenet-v3-small-qcs6490

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una ficha de medicion de rendimiento de MobileNetV3-Small, un clasificador de imagenes convolutional de 1.000 clases, ejecutado sobre el SoC Qualcomm QCS6490 en la placa Dragonwing RB3 Gen 2 Vision Kit. El autor, anguoyang, publica el primer dato publico de inferencia de esta combinacion modelo-dispositivo, ausente en el `perf.yaml` de `qai-hub-models` 0.66.0.

El resultado principal es un tiempo de inferencia estimado de 3,7 ms (3.744 microsegundos) para una entrada de 1 x 3 x 224 x 224, con salida de 1 x 1000 logits, en precision fp32 ONNX y runtime QNN. La medicion procede de una unica ejecucion de perfilado (`submit_inference_job(..., profile=True)`) dentro de un barrido de 28 modelos y 14 categorias.

Su relevancia es acotada: sirve como referencia de latencia para quien despliegue vision por computador en hardware Qualcomm de borde, pero el repositorio no distribuye pesos ni artefactos compilados, solo numeros y metodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV3-Small (clasificacion de imagenes, 1.000 clases) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp32 ONNX; sin cuantizacion explicita en la compilacion (opciones por defecto de AI Hub) |
| Idiomas soportados | no aplica |
| Licencia | BSD-3-Clause (modelo upstream, pytorch/vision); la ficha no declara licencia propia |
| Formato de pesos | ONNX exportado (10.183.200 bytes); no se publican pesos ni artefactos compilados |

## Arquitectura y entrenamiento

MobileNetV3-Small es una red neuronal convolucional disenada para eficiencia en dispositivos moviles, con bloques invertidos con activaciones h-swish y atencion por squeeze-and-excitation. El repositorio no describe el entrenamiento del modelo base; la definicion utilizada proviene de `qai-hub-models` 0.66.0 (`mobilenet_v3_small`), exportada a ONNX.

La innovacion del trabajo no esta en el modelo sino en el metodo de medicion: un perfilado de grafo unico mediante la API de Qualcomm AI Hub, tomando `execution_summary.estimated_inference_time` como metrica. Se ejecuto con un arnes uniforme en un barrido nocturno de 28 modelos, con IDs de trabajo de compilacion `jgnd04orp` y de perfilado `jp1k29v2g`.

## Capacidades

- Clasificacion de imagenes en 1.000 clases (ImageNet) sobre entradas RGB de 224 x 224.
- Inferencia de baja latencia en hardware de borde Qualcomm QCS6490 mediante el runtime QNN.
- Ejecucion en precision fp32 con opciones de compilacion por defecto de AI Hub.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No incluye modo de vision generativo ni audio; es un clasificador discriminativo.

## Casos de uso

- Clasificacion de imagenes en camaras de borde: el modelo procesa fotogramas de 224 x 224 en 3,7 ms estimados, lo que permite clasificar decenas de imagenes por segundo en el propio QCS6490 sin depender de la nube.
- Control de calidad industrial en linea de produccion: con latencia sub-5 ms, se puede inspeccionar cada pieza en una cinta transportadora y descartar defectos en tiempo real.
- Clasificacion de residuos o productos en dispositivos de bajo consumo: el modelo cabe en el presupuesto de computo de un SoC movil y se integra en flujos de vision embebida.
- Referencia de latencia para seleccion de hardware: el dato de 3,7 ms sirve para decidir si el QCS6490 cumple el presupuesto temporal de una aplicacion antes de invertir en integracion.
- Validacion de pipelines QNN: permite comprobar que la exportacion ONNX y la compilacion en AI Hub producen un grafo ejecutable en el Dragonwing RB3 Gen 2.
- Benchmark comparativo entre dispositivos: al existir datos de otros objetivos Dragonwing y Snapdragon en `perf.yaml`, este numero completa la comparativa para el RB3 Gen 2.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 3,7 ms (3.744 microsegundos) |
| Entrada | 1 x 3 x 224 x 224 |
| Salida | 1 x 1000 logits |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, opciones por defecto de AI Hub |
| Fecha de medicion | 2026-11-21 |

No se han publicado resultados de exactitud (top-1, top-5) ni comparativas con otros modelos en la informacion disponible. El dato es una estimacion de perfilado por grafo, no una latencia de aplicacion extremo a extremo.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 en la placa Dragonwing RB3 Gen 2 Vision Kit.
- Runtime: QNN (Qualcomm Neural Network), con compilacion a traves de Qualcomm AI Hub.
- VRAM: no disponible; el modelo se ejecuta en el acelerador del SoC, no en GPU de escritorio.
- GPU de escritorio: no aplica; no hay datos de ejecucion en A100, H100 ni RTX 4090.
- Opciones de despliegue: exportacion ONNX desde `qai-hub-models` 0.66.0 y compilacion con AI Hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 3,7 ms estimados por inferencia en el dispositivo indicado; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileNetV3-Small (este repositorio) | no disponible | no aplica | 3,7 ms estimados en QCS6490 (fp32, QNN) | BSD-3-Clause (upstream) | Solo ficha de medicion; sin pesos |
| MobileNetV3-Small en otros objetivos Dragonwing/Snapdragon | no disponible | no aplica | no disponible en esta informacion | BSD-3-Clause | Listado en `perf.yaml` de `qai-hub-models` 0.66.0 |
| Otros modelos del barrido qcs-model-zoo (28 modelos, 14 categorias) | no disponible | no aplica | no disponible | no disponible | Repositorio `qcs-model-zoo` |

No hay datos suficientes para comparar exactitud ni latencia con alternativas concretas.

## Limitaciones y advertencias

- El repositorio no publica pesos ni artefactos compilados; solo numeros y metodo.
- La metrica es una estimacion de perfilado por grafo (`estimated_inference_time`), no una latencia de aplicacion extremo a extremo.
- Se midio una unica configuracion: fp32 ONNX sin cuantizacion explicita; no hay datos de int8 ni de otras precisiones.
- No se reportan metricas de exactitud, por lo que no se puede evaluar la calidad de la clasificacion.
- La licencia del modelo upstream es BSD-3-Clause, pero el repositorio no declara licencia propia para la ficha.
- El modelo es un clasificador de 1.000 clases; no es adecuado para tareas generativas, de razonamiento ni de lenguaje.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/mobilenet-v3-small-qcs6490
- Coleccion de mediciones: https://github.com/anguoyang/qcs-model-zoo
- Seguimiento del barrido: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluacion: https://forwarddeployedge.com/solutions/evaluation/
