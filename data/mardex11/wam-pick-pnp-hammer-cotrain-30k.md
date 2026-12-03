# mardex11/wam-pick-pnp-hammer-cotrain-30k

## Resumen

wam-pick-pnp-hammer-cotrain-30k es un world-action model (WAM) de aproximadamente 0,8B parametros desarrollado por el usuario mardex11, entrenado sobre el codigo `wam/` del repositorio purdue-mars/SimToolReal-mars. El modelo combina prediccion de video futuro con generacion de acciones motoras para control de robots manipuladores en tareas de pick, pick-and-place y manejo de martillo, entrenado de forma conjunta (co-training) sobre tres datasets de 10.000 episodios cada uno.

La relevancia del modelo reside en su enfoque de world model aplicado a robotica: en lugar de mapear directamente observacion a accion, aprende a predecir la evolucion visual del entorno (video MSE) y a partir de ella derivar acciones (action MAE), lo que permite un razonamiento implicito sobre la dinamica fisica del mundo. Se entreno en el cluster Purdue Anvil y en una H100 80GB con activation checkpointing, con un total de 90.000 pasos y batch global de 16.

El checkpoint final reporta un error absoluto medio (MAE) de accion en held-out de 0,0719 radianes y un video MSE de 0,3343. El autor advierte explicitamente que el MAE de accion en held-out no sirve para rankear modelos WAM y que debe usarse la evaluacion en bucle cerrado (`wam/sim_eval_suite.sh`). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (WAM) sobre backbone de difusion de video Wan 2.2 VAE; prediccion conjunta de video y acciones |
| Parametros totales | ~0,8B (segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en `ckpt.pt`, sin versiones GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible (las instrucciones de lenguaje son por episodio en los datasets de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | `ckpt.pt` (PyTorch, incluye modelo + config + metadatos de normalizacion); checkpoints intermedios cada 10.000 pasos |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura WAM del repositorio SimToolReal-mars, que acopla un VAE de video (Wan 2.2) con un cabezal de prediccion de acciones. El VAE procesa observaciones a 320x192 con modo ventana (`--mode window`) y stride 8, reteniendo un 5 % de cada chunk como held-out. El entrenamiento co-train mezcla los tres datasets (pick, pick-and-place y hammer, 10.000 episodios cada uno) muestreando chunks de cada uno y preservando la instruccion de lenguaje propia de cada episodio.

La configuracion de entrenamiento fue preset `base`, batch global 16, learning rate 1e-4, warmup de 1.000 pasos y decaimiento coseno hasta 90.000 pasos, semilla 0. Se ejecuto en 1x H100 80GB HBM3 con activation checkpointing (tiempo total registrado: ~531 minutos). Los checkpoints intermedios cada 10.000 pasos permiten evaluar el efecto de la longitud de entrenamiento en bucle cerrado. No se especifican en la informacion disponible el numero total de tokens ni si hubo RLHF/DPO.

## Capacidades

- Prediccion de acciones motoras para robots manipuladores (valores en radianes) a partir de observaciones visuales e instrucciones de lenguaje.
- Prediccion de video futuro del entorno (world modeling) como tarea auxiliar, con metrica video MSE reportada.
- Ejecucion de tres familias de tareas: pick, pick-and-place y manejo de martillo (hammer).
- Condicionamiento por instruccion de lenguaje por episodio (cada episodio conserva su propia instruccion).
- Evaluacion en bucle cerrado mediante `wam/sim_eval_suite.sh`.
- Inferencia via helper `wam_policy.py`.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Manipulacion robotica en simulacion: el modelo genera acciones articulares para tareas de pick sobre objetos, integrable en pipelines de SimToolReal para evaluar politicas antes de transferir a hardware real.
- Pick-and-place automatizado: adecuado para escenarios de recogida y colocacion en almacen simulado, donde el world model predice la evolucion visual y deriva acciones coherentes con la instruccion.
- Manejo de herramientas (martillo): entrenado especificamente en la tarea hammer, sirve para investigar control de herramientas con contacto fisico y prediccion de video de impacto.
- Investigacion en world models: la prediccion conjunta de video y accion permite estudiar hasta que punto el modelo captura dinamica fisica, comparando video MSE frente a action MAE.
- Evaluacion de longitud de entrenamiento: los checkpoints cada 10.000 pasos permiten analizar la curva de aprendizaje en bucle cerrado y elegir el punto optimo para despliegue simulado.
- Base para co-training multi-tarea: al mezclar tres datasets, sirve como inicializacion para fine-tuning en nuevas tareas de manipulacion con el mismo backbone Wan 2.2 VAE.
- Benchmark interno de politicas roboticas: utilizable como referencia en suites de evaluacion cerrada frente a otras politicas de manipulacion.

## Benchmarks y rendimiento

Metricas de held-out reportadas por el autor en el paso 90.000 (final):

| Metrica | Valor |
|---|---|
| action_mae_rad | 0,0719 |
| action_mae_last_rad | 0,0993 |
| hold_mae_rad | 0,1593 |
| hold_mae_last_rad | 0,2227 |
| action_mse_norm | 0,1286 |
| video_mse | 0,3343 |
| copy_obs_mse | 0,5080 |
| video_mse_last | 0,3928 |
| copy_obs_mse_last | 0,5954 |

Evolucion del MAE de accion en held-out por checkpoint:

| Paso | action MAE (rad) | video MSE |
|---|---|---|
| 10.000 | 0,1088 | 0,4778 |
| 20.000 | 0,1006 | 0,3760 |
| 30.000 | 0,0950 | 0,3702 |
| 40.000 | 0,0866 | 0,3835 |
| 50.000 | 0,0847 | 0,3898 |
| 60.000 | 0,0804 | 0,3419 |
| 70.000 | 0,0751 | 0,3380 |
| 80.000 | 0,0725 | 0,3351 |
| 90.000 | 0,0719 | 0,3343 |

El autor advierte que el MAE de accion en held-out no rankea modelos WAM; debe usarse la evaluacion en bucle cerrado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de ~0,8B en precision completa ocupa del orden de 3-4 GB de pesos, pero el VAE de video Wan 2.2 y las activaciones elevan el consumo.
- GPU de entrenamiento documentada: 1x H100 80GB HBM3 con activation checkpointing.
- GPU recomendadas: H100/A100 para reproducir el entrenamiento; para inferencia, GPU con suficiente VRAM para el VAE de video (no cuantificado en la model card).
- Cabe en GPU consumer: no confirmado; el tamano del repo (28,8 GB) incluye checkpoints intermedios y VAE, por lo que el checkpoint individual podria caber en GPUs de 24 GB, pero no se documenta.
- Opciones de despliegue: inferencia via `wam_policy.py` y evaluacion via `wam/sim_eval_suite.sh`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (world-action models para manipulacion robotica) con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El MAE de accion en held-out no es una metrica valida para rankear modelos WAM; el autor insiste en usar evaluacion en bucle cerrado.
- Entrenado solo en tres tareas (pick, pick-and-place, hammer) sobre simulacion SimToolReal; no se documenta transferencia a hardware real.
- Idiomas soportados no disponibles; el condicionamiento por lenguaje depende de las instrucciones de los datasets de entrenamiento.
- Longitud de contexto no disponible.
- Sin versiones cuantizadas publicadas; el despliegue requiere PyTorch y el helper propio.
- Riesgo de alucinacion visual y de prediccion de acciones fisicamente invalidas fuera de la distribucion de entrenamiento.
- Sesgos conocidos no documentados.
- Aunque la licencia es Apache 2.0 (permite uso comercial), la dependencia del VAE Wan 2.2 y del codigo SimToolReal-mars puede imponer condiciones adicionales que conviene revisar antes de produccion.
- El repositorio incluye checkpoints intermedios (28,8 GB), lo que requiere espacio de almacenamiento considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mardex11/wam-pick-pnp-hammer-cotrain-30k
- Dataset pick: https://huggingface.co/datasets/mardex11/simtoolreal-pick-lmh-10k
- Dataset pick-and-place: https://huggingface.co/datasets/mardex11/simtoolreal-pnp-lmh-10k
- Dataset hammer: https://huggingface.co/datasets/mardex11/simtoolreal-hammer-lmh-10k
- Repositorio de codigo referenciado: purdue-mars/SimToolReal-mars (ruta `wam/`)
- Modelo previo relacionado: mardex11/wam15k-pick-20261127
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
