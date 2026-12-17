# Myungkyu/pi0_5_jax_robodojo_vanilla_b128_60k

## Resumen

`pi0_5_jax_robodojo_vanilla_b128_60k` es un checkpoint de ajuste fino completo del modelo de vision-lenguaje-accion (VLA) Pi0.5, entrenado por el usuario Myungkyu sobre la implementacion JAX de openpi. El modelo parte del checkpoint base `pi05_base` liberado por Physical Intelligence y se ha entrenado especificamente para el banco de pruebas de robotica RoboDojo Sim, con un brazo dual ARX X5 y 35 tareas de simulacion (100 episodios por tarea).

El modelo resuelve el problema de control robotico guiado por instrucciones en lenguaje natural: recibe imagenes de tres camaras (cabeza y munecas izquierda y derecha), un vector de estado articular de 14 dimensiones y una instruccion textual, y devuelve un chunk de 50 acciones de articulaciones absolutas. Su relevancia radica en que sirve como linea base reproducible ("vanilla baseline") para el leaderboard de RoboDojo Sim, con protocolo de evaluacion detallado y checkpoints intermedios publicados.

La arquitectura es Pi0.5 en JAX (openpi), con un horizonte de ejecucion de 25 acciones por chunk y 10 pasos de flow-matching en muestreo. El repositorio ocupa 49,8 GB e incluye pesos EMA (0,99) en formato orbax, junto con checkpoints intermedios en los pasos 15000, 30000 y 45000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pi0.5 (VLA, vision-lenguaje-accion) sobre openpi en JAX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en orbax, sin cuantizacion documentada) |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | orbax (checkpoint JAX); repo de 49,8 GB |
| Modelo base | `pi05_base` (openpi, JAX, Physical Intelligence) |
| Entrada | 3 imagenes RGB (camara cabeza + 2 munecas, 224x224), estado articular 14-d, instruccion textual |
| Salida | chunk de 50 x 14 acciones de articulaciones absolutas |
| Pasos de flow-matching | 10 (por defecto de openpi) |
| Horizonte de ejecucion evaluado | 25 acciones por chunk |
| Entrenamiento | batch 128, 60000 pasos, semilla 0, EMA 0,99 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `pi05_base` de openpi (JAX), siguiendo la receta oficial de RoboDojo `pi05_base_aloha_full_sim_arx-x5_seed_0` con batch 128 (la oficial usa 256). Se entrena sobre el conjunto RoboDojo Sim en configuracion co-train: 35 tareas x 100 episodios, con robot dual ARX X5 y exportacion oficial de LeRobot. La salida se configura con chunk de 50, articulaciones delta con pinzas absolutas y normalizacion por cuantiles (`assets/arx_x5_sim/norm_stats.json`). Los pesos finales son los EMA 0,99 almacenados en `params/` (orbax), sin estado del optimizador.

El checkpoint base no tiene repositorio en el Hub; el autor aclara que `lerobot/pi05_base` es la version PyTorch de Pi0.5 y no es el origen de este checkpoint. El ajuste fino equivalente en LeRobot sobre los mismos datos es `Myungkyu/pi05_robodojo_vanilla_b128_60k`. La carga se realiza con `policy_config.create_trained_policy` de openpi usando la config `pi05_base_aloha_full_sim_arx-x5_seed_0`, que referencia el backbone y el tokenizador por hub id. El batch de entrenamiento no afecta a la inferencia.

## Capacidades

- Control robotico guiado por instrucciones en lenguaje natural (VLA) en simulacion RoboDojo con brazo dual ARX X5.
- Generacion de chunks de acciones articulares (50 x 14) a partir de observaciones multimodales (3 camaras + estado articular).
- Razonamiento viso-motor implicito para tareas de generalizacion, precision, horizonte largo, memoria y tareas abiertas.
- Soporte de instrucciones textuales por episodio (prompt del entorno).
- Inferencia con flow-matching (10 pasos) y ejecucion parcial de chunks (horizonte 25).
- No se documentan capacidades de tool calling, agentes multi-paso, vision general fuera de robotica, audio ni modo de razonamiento explicito.

## Casos de uso

- Linea base reproducible para el leaderboard de RoboDojo Sim: permite comparar nuevas politicas VLA frente a un baseline con protocolo fijo (42 tareas, 5 grupos, 150 episodios por tarea con semillas 0-2).
- Investigacion en aprendizaje por imitacion robotico: sirve como punto de partida para ajustes finos adicionales o para estudiar el efecto del batch, el horizonte de ejecucion o el numero de pasos.
- Evaluacion de tecnicas de chunking y ejecucion parcial: el modelo documenta que ejecutar 25 de 50 acciones mejora el Avg.-3 en 6,6 puntos frente a ejecutar el chunk completo (26,41 vs 19,77), util para disenar controladores.
- Desarrollo de pipelines de entrenamiento VLA en JAX/openpi: el checkpoint y su configuracion (`openpi.json`, `norm_stats.json`) sirven de referencia para reproducir recetas de co-train en simulacion.
- Benchmarking de generalizacion viso-motora: los grupos Generalization (standard y `_random`), Precision, Long-Horizon, Memory y Open permiten medir degradacion ante variaciones de layout.
- Analisis de checkpoints intermedios: los pasos 15000, 30000 y 45000 permiten estudiar curvas de aprendizaje (Avg.-3: 18,81 / 26,27 / 25,06) y seleccionar el mejor punto de parada.
- Prototipado en simulacion Isaac Sim 5.1 con robot dual ARX X5 antes de transferir politicas a hardware real.

## Benchmarks y rendimiento

Resultados del checkpoint final con horizonte de ejecucion 25, media sobre semillas de evaluacion 0-2 (150 episodios por tarea):

| Grupo | Score | SR (%) |
|---|---:|---:|
| Generalization, standard | 25,21 | 17,78 |
| Generalization, `_random` | 8,49 | 3,33 |
| Precision | 16,11 | 7,58 |
| Long-Horizon | 37,30 | 24,00 |
| Memory | 8,13 | 6,78 |
| Open | 3,64 | 3,17 |
| Avg.-3 = (0,5 Gen. standard + Precision + Long-Horizon) / 2,5 | 26,41 | 16,19 |
| Avg. = media de los cinco grupos (Generalization = standard y `_random`) | 16,41 | 10,42 |

Avg.-3 por semilla: 27,07 / 25,97 / 26,19. Ejecucion del chunk completo (50): Avg.-3 19,77 (SR 11,16). Checkpoints intermedios con horizonte 25, Avg.-3: paso 15000 18,81, paso 30000 26,27, paso 45000 25,06.

## Requisitos de hardware

- Evaluado en NVIDIA L40S (48 GB), con un entorno por servidor de politica.
- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 49,8 GB (incluye checkpoints intermedios), por lo que la huella en memoria depende del checkpoint cargado y del backend JAX.
- GPU recomendadas: L40S (usada en la evaluacion); no se documentan otras.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: openpi (JAX) con `policy_config.create_trained_policy`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un VLA de robotica).
- Latencia y throughput: no disponibles; se documenta 10 pasos de flow-matching por llamada y ejecucion de 25 acciones por chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pi0_5_jax_robodojo_vanilla_b128_60k` | no disponible | no disponible | Avg.-3 26,41 (SR 16,19) en RoboDojo Sim | no disponible | Hugging Face (Myungkyu) |
| `pi05_base` (openpi, JAX) | no disponible | no disponible | no disponible | no disponible | `gs://openpi-assets/checkpoints/pi05_base` (sin repo en Hub) |
| `Myungkyu/pi05_robodojo_vanilla_b128_60k` (LeRobot/PyTorch) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `lerobot/pi05_base` (PyTorch) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base `pi05_base` y de RoboDojo antes de produccion.
- Rendimiento bajo en tareas abiertas (Open: SR 3,17 %) y de memoria (Memory: SR 6,78 %), y fuerte caida en Generalization `_random` (SR 3,33 % frente a 17,78 % en standard).
- El modelo esta especializado en simulacion RoboDojo con robot dual ARX X5; no hay evidencia de transferencia a hardware real ni a otras morfologias.
- Requiere el pipeline de openpi con la configuracion `pi05_base_aloha_full_sim_arx-x5_seed_0` y el `norm_stats.json` incluido; un uso incorrecto de la normalizacion o del orden de estado articular invalida las salidas.
- El checkpoint final no incluye estado del optimizador, por lo que no es directamente reanudable para entrenamiento.
- El repositorio de 49,8 GB incluye checkpoints intermedios; descargar solo el final requiere `ignore_patterns="checkpoints/*"`.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos; al ser un modelo de accion robotica, los fallos se manifiestan como acciones incorrectas, no como texto.
- El horizonte de ejecucion afecta de forma notable al rendimiento (25 vs 50 acciones); usar el valor evaluado en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Myungkyu/pi0_5_jax_robodojo_vanilla_b128_60k
- Modelo LeRobot equivalente: https://huggingface.co/Myungkyu/pi05_robodojo_vanilla_b128_60k
- Modelo base LeRobot: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/RoboDojo-Benchmark/RoboDojo
- Checkpoint base openpi (JAX): `gs://openpi-assets/checkpoints/pi05_base` (sin repositorio en el Hub)
