# anguoyang/quicksrnet-medium-qcs6490

## Resumen

QuickSRNet Medium es un modelo de superresolucion de imagen con factor 4x, orientado a ejecucion en dispositivos de borde con aceleracion NPU. Esta ficha corresponde a una medicion independiente de terceros publicada por el usuario anguoyang sobre el SoC Qualcomm QCS6490 (plataforma Dragonwing RB3 Gen 2 Vision Kit), no a una publicacion de pesos del modelo. El autor original del modelo es Qualcomm (definicion disponible en `qai-hub-models` 0.66.0), y la licencia upstream indicada es BSD-3-Clause.

La relevancia de esta entrada es metodologica: aporta un punto de referencia en fp32 ONNX bajo un protocolo uniforme (compilacion por defecto, perfil de grafo unico) que permite comparar el modelo con el resto de un barrido de 28 modelos y 14 categorias. El resultado medido es de 12,9 ms de tiempo de inferencia estimado para una entrada de 1x3x128x128 y una salida de 1x3x512x512. No se publican pesos, artefactos compilados ni datos de entrenamiento en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de superresolucion de imagen (QuickSRNet Medium, factor 4x); detalles internos no disponibles |
| Parametros totales | no disponible (el ONNX exportado ocupa 248.942 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 ONNX medido; el `perf.yaml` upstream 0.66.0 incluye variantes cuantizadas para RB3 |
| Idiomas soportados | no aplica |
| Licencia | BSD-3-Clause (upstream); la ficha publica solo mediciones, sin pesos |
| Formato de pesos | ONNX (exportado desde `qai-hub-models` 0.66.0); no se distribuyen pesos en esta ficha |

## Arquitectura y entrenamiento

QuickSRNet Medium es una red de superresolucion de imagen que transforma una entrada RGB de 128x128 en una salida de 512x512, es decir, con un factor de escala 4x. La arquitectura concreta (bloques, capas, mecanismos de atencion o convoluciones) no se detalla en la informacion disponible. El modelo forma parte del catalogo `qai-hub-models` de Qualcomm AI Hub en su version 0.66.0, lo que implica que esta pensado para compilacion y despliegue sobre el stack QNN de Qualcomm.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes vistas, ni sobre tecnicas de ajuste como RLHF o DPO (no aplicables en un modelo de vision de este tipo). La innovacion destacable de esta entrada no es arquitectonica sino de evaluacion: se ha medido el modelo en fp32 bajo un protocolo uniforme de perfilado de grafo unico mediante la API de Qualcomm AI Hub (`submit_inference_job(..., profile=True)`), extrayendo `execution_summary.estimated_inference_time`. El autor advierte explicitamente que esta cifra no es directamente comparable con las entradas cuantizadas del `perf.yaml` upstream.

## Capacidades

- Superresolucion de imagen 4x: amplia imagenes RGB de 128x128 a 512x512.
- Inferencia en dispositivo de borde: ejecucion sobre QCS6490 con runtime QNN.
- Perfilado de rendimiento: el modelo se ha medido con la API de Qualcomm AI Hub, obteniendo tiempos de inferencia estimados por grafo.
- Compatibilidad con el catalogo `qai-hub-models`: la definicion del modelo esta disponible en la version 0.66.0 del paquete.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, por ser un modelo de vision puro.
- No se documentan modos especiales como thinking mode, vision adicional, audio ni decodificacion especulativa.

## Casos de uso

- Reescalado de imagenes en camaras de borde: el modelo puede ampliar capturas de 128x128 a 512x512 en 12,9 ms estimados sobre QCS6490, adecuado para pipelines de vision en tiempo real en dispositivos con NPU.
- Preprocesado para modelos de vision posteriores: usar la salida 512x512 como entrada de mayor resolucion para un detector o clasificador que se beneficie de mas detalle.
- Vision kits y prototipos con Dragonwing RB3 Gen 2: el modelo esta medido sobre este hardware concreto, por lo que sirve como referencia para decidir si el coste de 12,9 ms encaja en el presupuesto de latencia de una aplicacion.
- Comparacion de modelos en barridos de evaluacion: al formar parte de un barrido uniforme de 28 modelos y 14 categorias, permite comparar el coste de superresolucion frente a otras tareas en el mismo dispositivo.
- Seleccion de variante fp32 frente a cuantizada: el autor indica que el `perf.yaml` upstream incluye variantes cuantizadas para RB3; esta medicion fp32 sirve como punto de referencia para decidir si merece la pena cuantizar.
- Documentacion de rendimiento para integradores: los job IDs de compilacion (`j5qdjnreg`) y perfilado (`jglqjd22p`) permiten reproducir o auditar la medicion en Qualcomm AI Hub.
- Evaluacion de despliegue en produccion: el modelo puede integrarse en un flujo QNN sobre QCS6490, aunque la cifra de 12,9 ms es una estimacion por grafo y no una latencia end-to-end de aplicacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 12,9 ms (12.928 µs) |
| Entrada | 1 x 3 x 128 x 128 |
| Salida | 1 x 3 x 512 x 512 |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, opciones de compilacion por defecto de AI Hub (sin cuantizacion explicita) |
| Fecha de medicion | 2026-11-20 |
| Tamano del ONNX exportado | 248.942 bytes |
| Job de compilacion | j5qdjnreg |
| Job de perfilado | jglqjd22p |

No se han publicado resultados de benchmarks adicionales (PSNR, SSIM, LPIPS u otras metricas de calidad de imagen) en la informacion disponible. La cifra de 12,9 ms es una estimacion de perfil por grafo, no una latencia end-to-end de aplicacion.

## Requisitos de hardware

- Dispositivo medido: Dragonwing RB3 Gen 2 Vision Kit con SoC Qualcomm QCS6490 y runtime QNN.
- Precision evaluada: fp32 ONNX con compilacion por defecto de Qualcomm AI Hub; no se ha medido la variante cuantizada en esta ficha.
- VRAM: no disponible (el modelo se ejecuta en un SoC de borde con memoria compartida, no en GPU de escritorio).
- GPU recomendadas: no aplica; el despliegue objetivo es la NPU del QCS6490.
- Cabe en GPU consumer: no disponible; no se documenta ejecucion en GPU de escritorio.
- Opciones de despliegue: Qualcomm AI Hub (compilacion y perfilado), runtime QNN en el dispositivo; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia estimada: 12,9 ms por inferencia de 128x128 a 512x512 en QCS6490 en fp32.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuickSRNet Medium (fp32, medicion RB3) | no disponible (ONNX de 248.942 bytes) | no aplica | 12,9 ms estimados en QCS6490 | BSD-3-Clause (upstream) | Medicion publicada; pesos no incluidos en esta ficha |
| QuickSRNet Medium cuantizado (entradas del `perf.yaml` 0.66.0) | no disponible | no aplica | Listado en `perf.yaml` para RB3; no comparable directamente con la medicion fp32 | BSD-3-Clause (upstream) | Disponible en `qai-hub-models` 0.66.0 |
| Otros modelos del barrido qcs-bench (28 modelos, 14 categorias) | no disponible | no aplica | Medidos bajo el mismo protocolo uniforme | no disponible | Repositorio qcs-bench |

No se dispone de datos de otros modelos de superresolucion comparables en la informacion proporcionada, por lo que la comparativa se limita a las variantes y al barrido mencionados por el autor.

## Limitaciones y advertencias

- La ficha no publica pesos ni artefactos compilados: solo contiene numeros medidos y metodo.
- La cifra de 12,9 ms es una estimacion de perfil por grafo (`execution_summary.estimated_inference_time`), no una latencia end-to-end de aplicacion; el rendimiento real en produccion puede diferir.
- La medicion en fp32 no es directamente comparable con las entradas cuantizadas del `perf.yaml` upstream, segun advierte el propio autor.
- No se han publicado metricas de calidad de imagen (PSNR, SSIM, LPIPS), por lo que no se puede evaluar la fidelidad de la superresolucion a partir de esta ficha.
- No se detalla la arquitectura interna ni el dataset de entrenamiento, lo que limita la evaluacion de sesgos o de generalizacion a dominios distintos.
- La licencia BSD-3-Clause corresponde al modelo upstream; esta ficha de medicion no redistribuye pesos, por lo que las condiciones de uso comercial deben verificarse en el repositorio upstream de `qai-hub-models`.
- El rendimiento esta medido exclusivamente en QCS6490 con QNN; no hay datos de otros SoC, GPUs o runtimes.
- No se documentan sesgos conocidos ni riesgos de alucinacion, al no ser un modelo generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/anguoyang/quicksrnet-medium-qcs6490
- Repositorio qcs-model-zoo: https://github.com/anguoyang/qcs-model-zoo
- Repositorio qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluacion: https://forwarddeployedge.com/solutions/evaluation/
- Qualcomm AI Hub (referenciado en la model card): no se proporciona URL directa en la informacion disponible.
