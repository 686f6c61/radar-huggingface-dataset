# joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-diverse-25-full-ft-1k

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de politica (policy model) para control robotico desarrollado originalmente por NVIDIA, disenado para generar acciones motoras a partir de observaciones visuales e instrucciones de tarea. Este repositorio concreto, publicado por el usuario joonyeongs, es un ajuste fino del checkpoint base de NVIDIA sobre un subconjunto curado de demostraciones del dataset DROID, dentro de una campana experimental que compara 24 estrategias distintas de seleccion de datos de entrenamiento supervisado (SFT).

El modelo pertenece a la familia Cosmos3 y se distribuye como un checkpoint completo de aproximadamente 3.859 millones de parametros en formato safetensors, con el mismo esquema de pesos que el modelo base. Se entrena con el pipeline RoboLab DROID y se sirve mediante un servidor de inferencia especifico para evaluacion en robotica, prediciendo trozos (chunks) de 32 pasos de posiciones articulares.

Su relevancia es fundamentalmente metodologica: no es un modelo de proposito general, sino una pieza dentro de un estudio controlado sobre como la diversidad de las demostraciones de entrenamiento afecta al rendimiento de una politica de imitacion. El autor advierte explicitamente de que la evaluacion en bucle cerrado (closed-loop success) aun no se ha realizado, por lo que los datos publicados corresponden solo a una comprobacion de exportacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3 (familia cosmos3_omni, difusion para politica de accion); pesos del generador ajustados, torre de comprension congelada |
| Parametros totales | 3.859.003.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | OpenMDW License 1.1 (heredada del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de nvidia/Cosmos3-Edge-Policy-DROID (revision 0110e64ca982589f1a3d856cbdd7d465dccb79bc) y se ajusta mediante full fine-tuning del lado generador: se actualizan todos los pesos del generador mientras la torre de comprension permanece congelada con claves y valores (K/V) de texto en cache. El entrenamiento usa el generador DROID de RoboLab con tasa de aprendizaje 2e-5, calentamiento lineal de 50 pasos y decaimiento lineal hasta cero, durante 1000 actualizaciones.

Los datos de entrenamiento son un subconjunto curado de 25 demostraciones por tarea sobre 6 tareas, seleccionadas por criterio de diversidad (cercanas, diversas, aleatorias y lejanas respecto a la politica base) a partir de rollouts exitosos del modelo joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400. Cada ventana de trayectoria completa se muestrea de forma uniforme, sin curriculum ni reponderacion. El entrenamiento se ejecuto en 2 GPUs A100 de 80 GB durante 6,6 horas, con lote global de 64 (2 x 32 x acumulacion 1). El repositorio conserva exactamente la estructura del checkpoint base; solo difieren los fragmentos de pesos del transformer.

## Capacidades

- Generacion de acciones motoras: predice chunks de 32 pasos de posiciones articulares a partir de observaciones visuales e instruccion de tarea.
- Control robotico por imitacion: entrenado sobre demostraciones reales del dataset DROID.
- Manipulacion de objetos: las tareas de entrenamiento incluyen recoger objetos, apilar bloques por orden de colores y clasificar objetos en contenedores.
- Servido como servidor de politica: se expone mediante `action_policy_server_robolab` con formato de prompt JSON y guiado (`guidance-interval 960 1001`).
- Integracion con RoboLab: compatible con `RobolabPolicyService` para evaluacion.
- Capacidades de texto, vision general, tool calling, agentes o multilingues: no disponibles en la informacion proporcionada (el modelo esta especializado en accion).

## Casos de uso

- Investigacion en seleccion de datos de SFT: este checkpoint es una de las 24 ejecuciones que comparan criterios de curacion de demostraciones; sirve para medir como la diversidad del dataset afecta al error de prediccion de acciones.
- Evaluacion de politicas de imitacion en RoboLab: se puede cargar con `RobolabPolicyService` para lanzar evaluaciones en bucle cerrado sobre tareas de manipulacion (pendiente de ejecutar por el autor).
- Manipulacion robotica de picking and placing: entrenado en tareas como dejar objetos en contenedores, adecuado para entornos de laboratorio con instrucciones en lenguaje natural.
- Apilado de objetos con orden especifico: las tareas de stacking por colores permiten probar politicas que requieren secuenciacion.
- Reproduccion de experimentos de ajuste fino: el repositorio incluye el codigo de entrenamiento (rama `robolab-droid-train-edge-privileged-phases`) y el fichero de procedencia `robolab_finetune.json` para replicar el pipeline.
- Base para nuevos ajustes: al conservar el layout del checkpoint base, puede servir como punto de partida para fine-tunings posteriores sobre otros datasets DROID.

## Benchmarks y rendimiento

El autor no publica resultados de exito en tareas (closed-loop success). La unica metrica disponible es una comprobacion de exportacion que compara los chunks de 32 pasos predichos con las acciones demostradas, midiendo el error absoluto medio (MAE) en radianes:

| Episodio | Frame | Tarea | MAE (rad) |
|---|---|---|---|
| 0 | 0 | Guardar el lagarto en la papelera | 0.1124 |
| 0 | 69 | Guardar el lagarto en la papelera | 0.0464 |
| 25 | 0 | Poner la comida enlatada en la papelera gris | 0.0456 |
| 25 | 60 | Poner la comida enlatada en la papelera gris | 0.0512 |
| 50 | 0 | Apilar bloques en orden rojo, azul, verde, amarillo | 0.2177 |
| 50 | 292 | Apilar bloques en orden rojo, azul, verde, amarillo | 0.1079 |
| 75 | 0 | Poner todos los objetos rojos en la papelera gris | 0.1902 |
| 75 | 225 | Poner todos los objetos rojos en la papelera gris | 0.1522 |
| | | **Media** | **0.1155** |

El autor subraya que esta tabla no es una medida de exito de tarea. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un LLM de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 9,2 GB en safetensors (fp32/bf16 segun el base), por lo que se requiere al menos una GPU con capacidad suficiente para cargar los pesos completos mas el estado de inferencia.
- Entrenamiento: 2 GPUs A100 de 80 GB, 6,6 horas para 1000 pasos con lote global 64.
- GPU recomendadas: A100-80GB (usada en el entrenamiento); H100 probablemente valida pero no documentada.
- Cabe en GPU de consumo: no confirmado; el tamano del repo (9,2 GB) sugiere que podria caber en GPUs de 24 GB en bf16, pero no se documenta.
- Opciones de despliegue: servidor propio `cosmos_framework.scripts.action_policy_server_robolab` (puerto 8000, `--format-prompt-as-json True`, `--guidance-interval 960 1001`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (cosmos3-edge-policy-droid-pyrua-sol-...-1k) | 3.859 M | no disponible | OpenMDW 1.1 | Hugging Face (0 descargas) | Ajuste fino de 1k pasos, criterio de diversidad |
| nvidia/Cosmos3-Edge-Policy-DROID | no disponible | no disponible | OpenMDW 1.1 | Hugging Face (NVIDIA) | Modelo base sin ajuste |
| joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400 | no disponible | no disponible | OpenMDW 1.1 | Hugging Face | Checkpoint previo del mismo autor usado como fuente de rollouts |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. No se identifican alternativas de otras familias con datos verificables.

## Limitaciones y advertencias

- No se ha evaluado el exito en bucle cerrado (closed-loop success); los unicos datos son MAE de exportacion, que no miden rendimiento real de la politica.
- El modelo esta especializado en tareas concretas del dataset DROID; no es un modelo de proposito general ni un LLM conversacional.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-06); se trata de un artefacto experimental sin validacion externa.
- Requiere servir con el giro de pinza por defecto (no pasar `--no-flip-gripper`); omitirlo degrada la politica.
- La licencia OpenMDW 1.1 impone condiciones de uso comercial que deben revisarse en el enlace oficial antes de cualquier despliegue productivo.
- Riesgo de sobreajuste al subconjunto de 25 demostraciones por tarea; el propio autor lo enmarca como un experimento de comparacion de criterios de curacion.
- No se documentan sesgos, idiomas soportados ni cuantizaciones; no hay informacion sobre robustez ante condiciones fuera de distribucion.
- El codigo de entrenamiento vive en una rama especifica (`robolab-droid-train-edge-privileged-phases`, commit `95bad15`), lo que puede complicar la reproducibilidad a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-diverse-25-full-ft-1k
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de entrenamiento: https://huggingface.co/joonyeongs/pyrua-sol-collected-demo-finetuned-model-rollout-diverse-25
- Checkpoint fuente de rollouts: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400
- Dataset de frames para la comprobacion de exportacion: https://huggingface.co/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Codigo de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
