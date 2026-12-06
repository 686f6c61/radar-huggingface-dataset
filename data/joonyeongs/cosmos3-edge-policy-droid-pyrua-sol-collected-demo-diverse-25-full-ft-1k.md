# joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-diverse-25-full-ft-1k

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de politica (policy model) para control robótico desarrollado originalmente por NVIDIA, sobre el que el usuario joonyeongs ha realizado un ajuste fino supervisado (SFT) completo. El checkpoint aquí documentado es uno de los 24 experimentos de un estudio que compara criterios de seleccion de datos de entrenamiento (cercania, diversidad, aleatoriedad y distancia relativa a la politica base). El modelo parte de la arquitectura Cosmos3 Omni, integrada en el ecosistema `cosmos` y `diffusers`, y transforma observaciones visuales y consignas de tarea en secuencias de acciones articulares para un brazo robótico.

El ajuste se realizo sobre el dataset `joonyeongs/pyrua-sol-collected-demo-diverse-25`, que contiene 25 demostraciones por tarea en 6 tareas DROID, seleccionadas por diversidad a partir de un conjunto mayor de demos PyRUA-Lean. El entrenamiento consistio en 1.000 pasos con learning rate 2e-5, batch global de 64 sobre 2 GPU A100-80GB durante 6,7 horas. El resultado es un checkpoint de aproximadamente 3.859 millones de parametros (9,2 GB en safetensors) pensado para servir predicciones de chunks de 32 pasos de posiciones articulares.

Su relevancia es doble: por un lado, demuestra el flujo completo de ajuste fino de un policy model de NVIDIA para tareas de manipulacion robotica con datos escasos (25 demos por tarea); por otro, forma parte de un experimento metodologico sobre como seleccionar datos de demostracion afecta al rendimiento final de la politica. No obstante, el autor advierte explicitamente de que no se ha evaluado el exito en bucle cerrado (closed-loop success) en RoboLab, por lo que las metricas disponibles son solo de error de reconstruccion de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3 Omni (policy model, transformer; torre de entendimiento congelada) |
| Parametros totales | 3.859.003.312 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License 1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Cosmos3 Omni, un policy model multimodal que combina una torre de entendimiento (encoder de lenguaje/vision) con un generador de acciones. En este ajuste fino se entrenaron todos los pesos del generador, mientras que la torre de entendimiento permanecio congelada y se uso con cache de claves/valores de texto (text K/V). La salida es un chunk de 32 pasos de posiciones articulares (joint positions), servido mediante `cosmos_framework.scripts.action_policy_server_robolab`.

El entrenamiento se realizo con el recipe RoboLab DROID sobre el dataset `droid_plus_lerobot_640x360_20260412`. Se usaron 25 demostraciones por tarea en 6 tareas, seleccionadas por el criterio de diversidad (diverse set) a partir de demos PyRUA-Lean. La configuracion fue: 1.000 updates, batch global 64 (2 GPU x 32 x grad-accum 1), learning rate 2e-5 con 50 pasos de warmup lineal y decaimiento lineal hasta 0, sin curriculum ni reponderacion de muestras. El entrenamiento consumio 6,7 horas en 2x A100-80GB. El checkpoint corresponde al paso `iter_000001000`. El repositorio conserva exactamente el layout del checkpoint base; solo difieren los shards de pesos del transformer.

## Capacidades

- Generacion de politicas de accion: produce chunks de 32 pasos de posiciones articulares a partir de observaciones visuales y consignas de tarea.
- Manipulacion robotica: entrenado para tareas DROID como apilar bloques, depositar objetos en contenedores o recoger objetos.
- Seguimiento de instrucciones en lenguaje natural para definir la tarea (formato de prompt JSON).
- Inferencia en servidor dedicado (`action_policy_server_robolab`) con intervalo de guidance configurable.
- Integracion con el ecosistema Cosmos3 y RoboLab para evaluacion.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Modo thinking o vision/audio adicional: no disponible (la capacidad principal es la prediccion de acciones).

## Casos de uso

- Manipulacion robotica de laboratorio: servir el modelo con `action_policy_server_robolab` para que un brazo DROID ejecute tareas de pick-and-place a partir de instrucciones en lenguaje natural, usando el chunk de 32 pasos como trayectoria de referencia.
- Investigacion en seleccion de datos de SFT: este checkpoint es uno de los 24 del estudio que compara criterios de curacion (diverse, closest, random, farthest); sirve como punto de comparacion reproducible para medir el efecto de la diversidad de demos.
- Evaluacion de recetas de ajuste fino: al conservar el layout del checkpoint base y documentar hiperparametros y hashes (`robolab_finetune.json`), permite reproducir el entrenamiento y comparar configuraciones.
- Prototipado de politicas con pocos datos: demuestra que 25 demos por tarea y 1.000 pasos bastan para obtener un error medio absoluto de 0,1026 rad en reconstruccion de acciones, util como linea base para nuevos datasets.
- Tareas de apilado y clasificacion de objetos: el modelo cubre tareas como apilar bloques en orden de color o depositar objetos rojos en un contenedor, adecuado para entornos de benchmark tipo RoboLab.
- Servicio de inferencia con guidance: el servidor permite configurar `--guidance-interval 960 1001` y `--format-prompt-as-json True`, lo que facilita desplegar el modelo en pipelines de evaluacion automatizada.
- Estudio de robustez ante instrucciones: al estar entrenado con demos diversas, puede usarse para analizar como la variabilidad de las demostraciones afecta a la prediccion ante consignas ligeramente distintas.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) ni evaluacion de exito en bucle cerrado. Solo se reporta un "export check" (no es una evaluacion de politica) que compara los chunks predichos de 32 pasos con las acciones demostradas, midiendo error absoluto medio (MAE) en radianes:

| Episodio | Frame | Tarea | MAE (rad) |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0,1124 |
| 0 | 69 | Put the lizard away in the bin | 0,0677 |
| 25 | 0 | Put the canned food in the grey bin | 0,0671 |
| 25 | 60 | Put the canned food in the grey bin | 0,0540 |
| 50 | 0 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,0867 |
| 50 | 292 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,0749 |
| 75 | 0 | Put all the red things in the grey bin | 0,2195 |
| 75 | 225 | Put all the red things in the grey bin | 0,1386 |
| | | **Media** | **0,1026** |

No se han publicado resultados de benchmarks de exito de tarea en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3.859 millones de parametros en safetensors (9,2 GB de repo), la inferencia en precision completa requiere del orden de 8-16 GB de VRAM, dependiendo del overhead del servidor y del cache de claves/valores. No se dispone de cifras oficiales de cuantizacion.
- GPU recomendadas: el entrenamiento se realizo en 2x A100-80GB; para inferencia se recomienda al menos una GPU con 16-24 GB (A100, L40S, RTX 4090).
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en precision completa; en tarjetas de 8-12 GB requeriria cuantizacion, para la que no hay soporte documentado.
- Opciones de despliegue: servidor oficial `cosmos_framework.scripts.action_policy_server_robolab` con el checkpoint local; integracion con RoboLab `RobolabPolicyService`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (joonyeongs, diverse-25, 1k) | 3.859 M | no disponible | Policy model DROID ajustado | OpenMDW 1.1 | Hugging Face |
| nvidia/Cosmos3-Edge-Policy-DROID (base) | no disponible | no disponible | Policy model DROID original | OpenMDW 1.1 | Hugging Face |
| Otros 23 checkpoints del estudio (closest / random / farthest, etc.) | 3.859 M (mismo layout) | no disponible | Misma receta, distinto criterio de seleccion | OpenMDW 1.1 | Repositorios del autor |

No se dispone de datos de rendimiento comparativo entre estos checkpoints en la informacion proporcionada; el estudio de 24 ejecuciones sugiere que esa comparacion existe, pero sus resultados no se incluyen aqui.

## Limitaciones y advertencias

- No se ha evaluado el exito en bucle cerrado (closed-loop success) en RoboLab; el unico dato de rendimiento es el MAE de reconstruccion de acciones, que no mide si la tarea se completa.
- El MAE varia notablemente entre tareas (de 0,0540 a 0,2195 rad), lo que sugiere un rendimiento desigual segun la tarea; la tarea "Put all the red things in the grey bin" muestra el error mas alto.
- Entrenado con solo 25 demos por tarea en 6 tareas; la generalizacion a nuevas tareas, objetos o entornos no esta garantizada.
- Requiere servir con el flip de gripper por defecto (no pasar `--no-flip-gripper`); un uso incorrecto puede degradar las predicciones.
- Licencia OpenMDW 1.1: es necesario revisar sus terminos para uso comercial; no es una licencia permisiva estandar tipo Apache o MIT.
- Sesgos conocidos y riesgo de alucinacion en el sentido de predicciones de accion no validas: no documentados por el autor.
- Idiomas soportados: no disponible; el modelo esta orientado a consignas de tarea en ingles en el dataset DROID.
- Checkpoint subido automaticamente al final del entrenamiento; no hay garantia de validacion manual por parte del autor mas alla del export check.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-diverse-25-full-ft-1k
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de entrenamiento: https://huggingface.co/datasets/joonyeongs/pyrua-sol-collected-demo-diverse-25
- Dataset de export check: https://huggingface.co/datasets/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Codigo de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
