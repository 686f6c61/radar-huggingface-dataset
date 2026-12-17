# anguoyang/segformer-base-qcs6490

## Resumen

`anguoyang/segformer-base-qcs6490` es una ficha de medicion independiente, no un modelo entrenado por el autor. Reproduce el modelo SegFormer Base para segmentacion semantica de 150 clases (exportado a ONNX con 15.173.068 bytes de pesos) y publica el tiempo de inferencia medido en un dispositivo Qualcomm QCS6490 (Dragonwing RB3 Gen 2 Vision Kit) bajo un protocolo uniforme en fp32.

El aporte es la referencia fp32 bajo el protocolo del barrido: perfil de grafo unico mediante la API de Qualcomm AI Hub, con compilacion por defecto y sin cuantizacion explicita. El resultado es 97,6 ms (97.599 µs) para una entrada de 1 x 3 x 512 x 512 y una salida de logits de 1 x 150 x 128 x 128. La model card advierte que estas cifras no son directamente comparables con las entradas cuantizadas de `perf.yaml` (0.66.0) del repositorio `qai-hub-models`.

El repositorio no contiene pesos ni artefactos compilados: solo numeros y metodo. La licencia del modelo original es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer Base (transformer jerarquico para segmentacion semantica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 512 x 512) |
| Tipos de cuantizacion | fp32 ONNX (sin cuantizacion explicita en esta medicion) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo original); la ficha no declara licencia propia |
| Formato de pesos | ONNX (15.173.068 bytes); no se publican los pesos en el repositorio |

## Arquitectura y entrenamiento

SegFormer es un transformer jerarquico para segmentacion semantica que combina un encoder tipo Mix Transformer (MiT) con un decoder ligero basado en MLP. El modelo evaluado produce logits para 150 clases sobre una entrada de 512 x 512, con salida de 128 x 128.

No se proporciona informacion sobre el entrenamiento del modelo original en la ficha: ni numero de tokens, ni composicion del dataset, ni si hubo ajuste con RLHF o DPO. El trabajo publicado consiste en la exportacion a ONNX desde la definicion `segformer_base` de `qai-hub-models` 0.66.0 y el perfilado en el dispositivo con QNN.

## Capacidades

- Segmentacion semantica densa de imagenes con 150 clases.
- Entrada de imagen RGB de 512 x 512 y salida de logits por pixel a 128 x 128.
- Ejecucion en hardware Qualcomm QCS6490 mediante el runtime QNN.
- Exportacion a ONNX para despliegue en edge.
- No se documentan capacidades de generacion de texto, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Segmentacion de escenas en dispositivos edge: el modelo procesa una imagen de 512 x 512 en 97,6 ms en un QCS6490, lo que permite clasificar regiones en tiempo casi interactivo en camaras o kits de vision integrados.
- Vision por computador en robotica movil: la salida de 150 clases a 128 x 128 sirve para distinguir superficies, obstaculos y objetos en plataformas con presupuesto de computo limitado.
- Analisis de imagenes en drones o dispositivos de campo: al ejecutarse con QNN sobre un SoC de bajo consumo, es adecuado para tareas de segmentacion donde no hay GPU dedicada.
- Pipeline de preprocesado para modelos posteriores: los mapas de segmentacion pueden alimentar etapas de deteccion, conteo o medicion de areas en aplicaciones industriales.
- Evaluacion comparativa de despliegue: la ficha sirve como referencia fp32 para comparar variantes cuantizadas del mismo modelo en el mismo dispositivo.
- Prototipado de aplicaciones de vision en Qualcomm AI Hub: el flujo de compilacion y perfilado documentado permite reproducir la medicion y validar latencias antes de integrar el modelo en una aplicacion final.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 97,6 ms (97.599 µs) |
| Entrada | 1 x 3 x 512 x 512 |
| Salida | logits de clase 1 x 150 x 128 x 128 |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, compilacion por defecto de AI Hub |
| Fecha de medicion | 2026-11-20 |
| IDs de job | compilacion `j578qmvqp`, perfilado `j5mlj7vyg` |

La cifra corresponde a `execution_summary.estimated_inference_time` de un perfil de grafo unico, no a la latencia extremo a extremo de una aplicacion. No se publican resultados de benchmarks de calidad (mIoU, MMLU u otros) en la informacion disponible.

## Requisitos de hardware

- Dispositivo de referencia: Dragonwing RB3 Gen 2 Vision Kit con SoC Qualcomm QCS6490.
- Runtime: QNN, con compilacion mediante la API de Qualcomm AI Hub.
- Precision evaluada: fp32 ONNX sin cuantizacion explicita.
- VRAM estimada: no disponible (el modelo se ejecuta en un SoC edge, no en GPU de escritorio).
- GPU recomendadas: no disponible; el caso de uso documentado es el acelerador integrado del QCS6490.
- Opciones de despliegue: Qualcomm AI Hub (compilacion y perfilado), runtime QNN; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 97,6 ms por imagen de 512 x 512 en el dispositivo de referencia. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SegFormer Base (esta medicion, fp32) | no disponible | imagen 512 x 512 | 97,6 ms en QCS6490 | Apache-2.0 | ficha de medicion, sin pesos |
| SegFormer Base cuantizado (entradas de `perf.yaml` 0.66.0) | no disponible | imagen 512 x 512 | no disponible en esta ficha | Apache-2.0 | `qai-hub-models` |
| Otras variantes de SegFormer (B0-B5) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face / `qai-hub-models` |

La model card indica que las entradas cuantizadas de `perf.yaml` no son directamente comparables con esta medicion fp32. No se dispone de cifras de otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La ficha no publica pesos ni artefactos compilados; solo numeros y metodo.
- La medicion es un perfil de grafo unico y no representa la latencia extremo a extremo de una aplicacion.
- El resultado en fp32 no es comparable con las entradas cuantizadas de `perf.yaml`.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma.
- La licencia Apache-2.0 corresponde al modelo original; la ficha no declara una licencia propia para los datos publicados.
- El modelo esta orientado a segmentacion semantica de 150 clases; no cubre generacion de texto ni otras tareas.
- El rendimiento depende del dispositivo y del runtime QNN; no se garantizan las mismas cifras en otro hardware.

## Enlaces

- Hugging Face: https://huggingface.co/anguoyang/segformer-base-qcs6490
- Repositorio de la coleccion medida: https://github.com/anguoyang/qcs-model-zoo
- Seguimiento del barrido: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluacion: https://forwarddeployedge.com/solutions/evaluation/
