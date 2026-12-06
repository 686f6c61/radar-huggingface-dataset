# joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-random-25-full-ft-1k

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de politica (policy model) para control robotico desarrollado originalmente por NVIDIA dentro de la familia Cosmos3. Esta ficha concreta es un ajuste fino (fine-tuning) realizado por el usuario joonyeongs sobre el checkpoint base `nvidia/Cosmos3-Edge-Policy-DROID`, entrenado con la receta RoboLab DROID para el benchmark de manipulacion robotica RoboLab. El modelo resuelve el problema de generar acciones motoras (chunks de posiciones articulares) a partir de observaciones visuales y descripciones de tarea en lenguaje natural.

El ajuste fino se realizo sobre un subconjunto de datos denominado `pyrua-sol-collected-demo-ft-rollout-random-25`, compuesto por 25 demostraciones por tarea en 6 tareas (150 trayectorias en total), seleccionadas aleatoriamente de rollouts exitosos de un modelo anterior. Forma parte de un experimento mas amplio de 24 ejecuciones que compara criterios de seleccion de datos para SFT (supervised fine-tuning). El entrenamiento consistio en 1000 actualizaciones con batch global de 64 sobre 2 GPU A100-80GB durante 6,7 horas.

Arquitectonicamente es un modelo de 3.859.003.312 parametros (aproximadamente 3,86 mil millones) basado en la libreria `cosmos` y `diffusers`, con pesos en formato safetensors. El repositorio ocupa 9,2 GB y mantiene exactamente la estructura del checkpoint base, difiriendo unicamente en los shards de pesos del transformer. La licencia es OpenMDW 1.1, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (policy model Cosmos3, libreria `cosmos`/`diffusers`) |
| Parametros totales | 3.859.003.312 (~3,86 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License 1.1 |
| Formato de pesos | safetensors |
| Modelo base | nvidia/Cosmos3-Edge-Policy-DROID (revision 0110e64ca982589f1a3d856cbdd7d465dccb79bc) |
| Tamano del repositorio | 9,2 GB |
| Salida | chunks de 32 pasos de posiciones articulares (joint positions) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del policy model Cosmos3-Edge de NVIDIA, con una torre de generacion (generator) que produce acciones y una torre de comprension (understanding tower) que procesa las observaciones. En este ajuste fino se entrenaron todos los pesos del lado del generador, mientras que la torre de comprension permanecio congelada (con cache de claves/valores de texto). El entrenamiento empleo la receta RoboLab DROID sobre el dataset `droid_plus_lerobot_640x360_20260412`, con muestreo uniforme de todas las ventanas de trayectoria completa, sin curriculum ni reponderacion.

Los hiperparametros fueron: learning rate 2e-05 con 50 pasos de warmup lineal y decaimiento lineal hasta 0, batch global de 64 (2 GPU x 32 x acumulacion de gradiente 1), durante 1000 actualizaciones (checkpoint `iter_000001000`). El hardware fueron 2 GPU A100-80GB con un tiempo de 6,7 horas. Los datos de entrenamiento consisten en 25 demostraciones por tarea en 6 tareas, seleccionadas aleatoriamente del conjunto de rollouts exitosos del modelo `cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400`. El codigo de entrenamiento esta disponible en la rama `robolab-droid-train-edge-privileged-phases` del repositorio `joonyeongs/cosmos-framework` (commit `95bad15`).

## Capacidades

- Generacion de acciones roboticas: produce chunks de 32 pasos de posiciones articulares (joint positions) a partir de observaciones visuales y una descripcion de tarea en lenguaje natural.
- Control de manipulacion robotica en tareas de tipo pick-and-place y apilamiento (DROID/RoboLab).
- Procesamiento multimodal: combina entrada visual (frames de camara) con instrucciones textuales de tarea.
- Integracion con el servidor de evaluacion RoboLab (`action_policy_server_robolab`) mediante el servicio `RobolabPolicyService`.
- Soporte de prompt en formato JSON (`--format-prompt-as-json True`).
- Configuracion de intervalo de guia (`--guidance-interval 960 1001`) para el proceso de generacion.
- Manejo del gripper: requiere el flip por defecto (no pasar `--no-flip-gripper`).
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Manipulacion robotica en laboratorio (RoboLab): el modelo sirve como politica de control para tareas como "guardar el lagarto en el cubo", "poner la comida enlatada en el cubo gris", "apilar los bloques en orden rojo, azul, verde, amarillo" y "poner todas las cosas rojas en el cubo gris", generando chunks de 32 acciones articulares a partir de frames de camara.
- Evaluacion de seleccion de datos para SFT: este checkpoint forma parte de un experimento de 24 ejecuciones que compara criterios de seleccion de datos (mas cercano, diverso, aleatorio, mas lejano respecto a la politica base), por lo que es util como referencia para estudiar como afecta la curacion de datos al rendimiento de la politica.
- Investigacion en aprendizaje por imitacion: con 150 demostraciones (25 por tarea en 6 tareas), sirve como punto de partida para estudiar el ajuste fino de policy models con datos limitados.
- Servicio de inferencia robotica: se despliega con `python -m cosmos_framework.scripts.action_policy_server_robolab` en el puerto 8000, integrable en pipelines de evaluacion cerrada (closed-loop) de RoboLab.
- Reproducibilidad de experimentos: al conservar exactamente el layout del checkpoint base y publicar el codigo de entrenamiento y los hashes de procedencia (`robolab_finetune.json`), permite reproducir el ajuste fino con la receta DROID.
- Base para nuevos ajustes finos: el checkpoint puede reutilizarse como punto de partida para entrenar politicas en tareas DROID adicionales o con otros subconjuntos de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de exito de tarea en la informacion disponible. La model card incluye unicamente una comprobacion de exportacion (no una evaluacion de politica) que compara los chunks de 32 pasos predichos con las acciones demostradas mediante error absoluto medio (MAE) en radianes:

| Episodio | Frame | Tarea | MAE (rad) |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0,0615 |
| 0 | 69 | Put the lizard away in the bin | 0,0501 |
| 25 | 0 | Put the canned food in the grey bin | 0,0512 |
| 25 | 60 | Put the canned food in the grey bin | 0,0490 |
| 50 | 0 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,2195 |
| 50 | 292 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,1031 |
| 75 | 0 | Put all the red things in the grey bin | 0,2134 |
| 75 | 225 | Put all the red things in the grey bin | 0,1299 |
| | | **Media** | **0,1097** |

El exito en bucle cerrado (closed-loop success) de RoboLab no ha sido evaluado todavia, segun la propia model card.

## Requisitos de hardware

- Entrenamiento realizado en 2 GPU A100-80GB durante 6,7 horas (batch global 64).
- VRAM estimada para inferencia: no disponible de forma explicita; con ~3,86 mil millones de parametros en precision completa (fp32) serian necesarios aproximadamente 15,4 GB solo para pesos, y en bf16 unos 7,7 GB, sin contar activaciones ni el resto del pipeline.
- GPU recomendadas: A100-80GB (usada en entrenamiento); H100 y RTX 4090 no estan documentadas para este modelo concreto.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano de pesos en bf16 podria ser viable en GPUs con 16 GB o mas, pero no hay validacion publicada.
- Opciones de despliegue: servidor de evaluacion RoboLab (`action_policy_server_robolab`) en el puerto 8000; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-random-25-full-ft-1k (este) | 3,86 B | no disponible | OpenMDW 1.1 | Hugging Face, 0 descargas |
| nvidia/Cosmos3-Edge-Policy-DROID (base) | no disponible en la informacion | no disponible | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400 | no disponible en la informacion | no disponible | no disponible | Hugging Face (mismo autor) |
| joonyeongs/pyrua-sol-collected-demo-finetuned-model-rollout-random-25 (dataset fuente) | no aplica (dataset) | no disponible | no disponible | Hugging Face (mismo autor) |

No se dispone de datos de rendimiento comparativo entre estos checkpoints en la informacion proporcionada; el autor indica que este modelo es una de 24 ejecuciones que comparan criterios de seleccion de datos, pero no se publican los resultados de esa comparacion.

## Limitaciones y advertencias

- El exito en bucle cerrado (closed-loop success) de RoboLab no ha sido evaluado; la unica metrica publicada es el MAE de exportacion, que no mide exito de tarea.
- El MAE es notablemente alto en tareas de apilamiento (0,2195 y 0,2134 rad en el primer frame de los episodios 50 y 75), lo que sugiere mayor dificultad o menor precision en tareas de apilamiento ordenado y recogida multiple.
- Entrenado con solo 150 demostraciones (25 por tarea en 6 tareas), lo que limita la generalizacion a tareas fuera de ese conjunto.
- El modelo esta especializado en el dominio DROID/RoboLab; no es un modelo de proposito general ni un LLM conversacional.
- Requiere servir con el flip de gripper por defecto; pasar `--no-flip-gripper` produce un comportamiento incorrecto.
- Licencia OpenMDW 1.1: es necesario revisar sus terminos para uso comercial, ya que la model card la etiqueta como "other" y remite al texto de la licencia.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion en la informacion disponible; al ser un policy model, el riesgo relevante es la generacion de acciones fisicas incorrectas o inseguras.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-random-25-full-ft-1k
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de entrenamiento: https://huggingface.co/joonyeongs/pyrua-sol-collected-demo-finetuned-model-rollout-random-25
- Modelo previo usado para generar los rollouts: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400
- Dataset de frames de validacion: https://huggingface.co/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Codigo de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
