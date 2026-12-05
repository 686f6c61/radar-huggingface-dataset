# joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-closest-10-full-ft-400

## Resumen

Cosmos3-Edge-Policy-DROID (variante `pyrua_sol_collected_demo_ft_rollout_closest_10_full_ft_400`) es un modelo de politica visomotora para robotica, obtenido mediante ajuste fino completo del checkpoint `nvidia/Cosmos3-Edge-Policy-DROID` de NVIDIA. Lo publica el usuario joonyeongs como parte de un experimento sistematico de seleccion de datos de entrenamiento supervisado (SFT): una de 24 ejecuciones que comparan distintas estrategias de curado de demostraciones. El modelo no es de proposito general, sino un controlador que, dada una observacion visual y un prompt de tarea, predice secuencias de posiciones articulares para un brazo robotico.

El modelo resuelve la generacion de acciones (action chunking) en el entorno RoboLab con el conjunto de datos DROID. Sobre el checkpoint base se ha entrenado con 10 demostraciones por tarea en 6 tareas, seleccionadas como el conjunto "mas cercano" (closest) respecto a la politica base a partir de rollouts exitosos. La arquitectura subyacente es la de Cosmos3 (familia de modelos de NVIDIA con torre de comprension y generador), con aproximadamente 3.859 millones de parametros en el checkpoint exportado.

Es relevante ahora porque documenta de forma reproducible el efecto de la seleccion de datos en el ajuste fino de politicas roboticas, e incluye codigo de entrenamiento, hashes de procedencia y una verificacion de exportacion. Aun no se ha evaluado el exito en bucle cerrado en RoboLab, por lo que su utilidad practica debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3 (modelo de politica visomotora con torre de comprension y generador; transformer) |
| Parametros totales | 3.859.003.312 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a instrucciones de tarea en robotica) |
| Licencia | OpenMDW License 1.1 |
| Formato de pesos | safetensors (repo de 9,2 GB; misma estructura que el checkpoint base, solo cambian los shards del transformer) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/Cosmos3-Edge-Policy-DROID` (revision `0110e64ca982589f1a3d856cbdd7d465dccb79bc`) y aplica ajuste fino completo del generador: se actualizan todos los pesos del lado generador, mientras que la torre de comprension permanece congelada con K/V de texto en cache. La salida son chunks de 32 pasos de posiciones articulares. No se dispone de detalles adicionales sobre el numero de capas, dimensiones ocultas ni mecanismos de atencion en la informacion proporcionada.

El entrenamiento uso el conjunto `joonyeongs/pyrua-sol-collected-demo-finetuned-model-rollout-closest-10` (revision `a189974`): 10 demostraciones por tarea en 6 tareas, seleccionadas como las mas cercanas a la politica base entre rollouts exitosos de un modelo previo. Se muestreo cada ventana de trayectoria completa de forma uniforme, sin curriculum ni reponderacion, en un unico pool. Configuracion: learning rate 2e-5 con warmup lineal de 20 pasos y decaimiento lineal, batch global 64 (2 GPU x 32 x acumulacion 1), 400 actualizaciones, sobre 2 A100-80GB durante 2,8 horas. El checkpoint final es `iter_000000400`. El codigo de entrenamiento esta en la rama `robolab-droid-train-edge-privileged-phases` del repositorio `joonyeongs/cosmos-framework` (commit `95bad15`).

## Capacidades

- Prediccion de acciones roboticas: genera chunks de 32 pasos de posiciones articulares a partir de observaciones visuales y un prompt de tarea.
- Control visomotor en el entorno RoboLab con el conjunto de datos DROID.
- Ejecucion de tareas manipulativas especificas: retirar objetos, apilar bloques en orden de color, clasificar objetos por color en contenedores.
- Servido como servidor de politica mediante `cosmos_framework.scripts.action_policy_server_robolab` con formato de prompt JSON y `--guidance-interval 960 1001`.
- Requiere el flip de gripper por defecto (no pasar `--no-flip-gripper`).
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues; es un modelo de politica, no un LLM de proposito general.

## Casos de uso

- Investigacion en seleccion de datos para SFT: sirve como una de las 24 ejecuciones del estudio que compara criterios de curado (closest, diverse, random, farthest); util para replicar el analisis del grupo W&B `data-curation-criterion-diversity-or-distribution-gap`.
- Evaluacion comparativa de politicas en RoboLab: desplegable con el servidor de evaluacion incluido para medir exito en bucle cerrado frente a otras variantes del mismo estudio.
- Manipulacion de objetos en entornos de laboratorio simulado: tareas como "guardar el lagarto en la papelera" o "poner la comida enlatada en la papelera gris", con MAE de exportacion entre 0,05 y 0,23 rad.
- Apilado de bloques por color: tarea de secuenciacion (rojo, azul, verde, amarillo) donde el modelo predice la trayectoria completa de 32 pasos.
- Clasificacion de objetos por atributo: tarea "poner todas las cosas rojas en la papelera gris", util como banco de pruebas de grounding visual.
- Base para ajustes finos posteriores: al conservar el layout exacto del checkpoint base, puede reutilizarse como punto de partida en nuevas recetas DROID.
- Verificacion de pipelines de exportacion: la comprobacion de exportacion con `RobolabPolicyService` permite validar que un checkpoint se carga y produce acciones coherentes antes de una evaluacion costosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de exito en tarea en la informacion disponible. La unica metrica reportada es la comprobacion de exportacion (error absoluto medio en radianes entre acciones predichas y demostradas), que el autor advierte explicitamente que no mide exito de tarea.

| Episodio | Frame | Tarea | MAE (rad) |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0,1023 |
| 0 | 69 | Put the lizard away in the bin | 0,0923 |
| 25 | 0 | Put the canned food in the grey bin | 0,0525 |
| 25 | 60 | Put the canned food in the grey bin | 0,0530 |
| 50 | 0 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,2314 |
| 50 | 292 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,0982 |
| 75 | 0 | Put all the red things in the grey bin | 0,2232 |
| 75 | 225 | Put all the red things in the grey bin | 0,1165 |
| | | Media | 0,1212 |

## Requisitos de hardware

- Entrenamiento: 2 GPU A100-80GB (batch global 64, 400 pasos, 2,8 horas).
- Inferencia: no se documenta VRAM estimada en la informacion disponible; el checkpoint pesa 9,2 GB en safetensors, por lo que en precision completa supera la memoria de GPU de consumo de 16 GB y requiere al menos una GPU de 24 GB o cuantizacion.
- GPU recomendadas: A100-80GB o H100 para servido sin cuantizar; RTX 4090 (24 GB) como minimo probable en consumer, sin confirmacion del autor.
- Despliegue: servidor de politica `cosmos_framework.scripts.action_policy_server_robolab` con `--checkpoint-path`, `--port 8000`, `--format-prompt-as-json True` y `--guidance-interval 960 1001`.
- No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI; no aplican a un modelo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (closest 10, 400 pasos) | 3.859.003.312 | no disponible | MAE export 0,1212 rad; sin exito en bucle cerrado | OpenMDW 1.1 | Hugging Face, 0 descargas |
| nvidia/Cosmos3-Edge-Policy-DROID (base) | no disponible | no disponible | no disponible | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| Otras 23 variantes del estudio (diverse, random, farthest) | mismo layout | no disponible | no disponible | OpenMDW 1.1 | Hugging Face (joonyeongs) |

No se dispone de datos de rendimiento comparables entre variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No se ha evaluado el exito en bucle cerrado en RoboLab; la unica metrica es una comprobacion de exportacion que el autor califica de no equivalente a exito de tarea.
- El MAE de exportacion varia notablemente entre tareas (de 0,0525 a 0,2314 rad), lo que sugiere mayor dificultad en tareas de apilado y clasificacion por color.
- Entrenado con solo 10 demostraciones por tarea en 6 tareas; la generalizacion a tareas o entornos no vistos es incierta.
- Requiere servir con el flip de gripper por defecto; omitirlo produce acciones incorrectas.
- Licencia OpenMDW 1.1: revisar sus terminos antes de uso comercial, ya que no es una licencia permisiva estandar.
- Sesgos, riesgo de alucinacion y limitaciones de idioma: no documentados; al ser un modelo de politica, los riesgos relevantes son de seguridad fisica en el robot, no de contenido textual.
- Repositorio con 0 descargas y 0 likes; sin validacion de la comunidad.
- No se documentan cuantizaciones ni soporte de frameworks de inferencia estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-closest-10-full-ft-400
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de entrenamiento: https://huggingface.co/joonyeongs/pyrua-sol-collected-demo-finetuned-model-rollout-closest-10
- Modelo previo de rollouts: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400
- Dataset de verificacion: https://huggingface.co/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Codigo de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia: https://openmdw.ai/license/1-1/
