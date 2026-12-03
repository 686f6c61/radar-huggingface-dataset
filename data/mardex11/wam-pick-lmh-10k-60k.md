# mardex11/wam-pick-lmh-10k-60k

## Resumen

wam-pick-lmh-10k-60k es un modelo de accion-mundo (world-action model, WAM) de 0,8 mil millones de parametros orientado a robotica, concretamente a tareas de picking en entornos simulados. Lo desarrolla el usuario mardex11 sobre el codigo de `purdue-mars/SimToolReal-mars` (rama `data-vla-pick-isaac-render`), dentro de la ejecucion `pick_lmh_10k_60k`, y se entrena en el cluster Purdue Anvil. El modelo combina prediccion de acciones motoras con prediccion de video futuro, lo que permite planificar y ejecutar movimientos de brazo roboticos a partir de observaciones visuales e instrucciones de texto.

El modelo es una continuacion de `mardex11/wam-pick-lmh-10k`, que se entreno con un schedule coseno hasta 25.800 pasos; este checkpoint retoma ese estado (optimizador incluido) y extiende el schedule coseno hasta 60.000 pasos con un learning rate que arranca en ~6e-5. Se entreno sobre 10.000 episodios agregados en 15 chunks de cache, usando el VAE de Wan 2.2 a 320x192 para las representaciones visuales y caracteristicas de texto SigLIP.

Es relevante porque ejemplifica el patron de world-action models aplicados a manipulacion robotica, un area donde los modelos de difusion de video se reutilizan como world models para guiar politicas de accion. Su licencia Apache 2.0 y su tamano contenido (9,6 GB en el repo) lo hacen accesible para investigacion en robotica con recursos moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (WAM); backbone no detallado en la model card, usa VAE de Wan 2.2 y features SigLIP |
| Parametros totales | 0,8B |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de texto se procesan con SigLIP; no se detalla cobertura linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | `ckpt.pt` (PyTorch, incluye modelo + cfg + metadatos de normalizacion), `config.json`, `metrics.jsonl`, `wam_policy.py` |

## Arquitectura y entrenamiento

El modelo es un world-action model: predice simultaneamente acciones motoras (en radianes) y fotogramas de video futuro, lo que le permite aprender una representacion del entorno que guia la politica de accion. La model card no detalla el backbone exacto (transformer, difusion u otro), pero si especifica el pipeline de datos: las observaciones se codifican con el VAE de Wan 2.2 a resolucion 320x192 y las instrucciones de texto con SigLIP. La cache se genero con `--mode window --stride 8` y un 5 % de cada chunk reservado como held-out.

El entrenamiento parte del checkpoint `pick_lmh_10k` en el paso 25.800, con el estado del optimizador conservado, y extiende el schedule coseno hasta 60.000 pasos. Se uso el preset `base`, batch global 16, learning rate 0,0001, warmup de 1.000 pasos, seed 0, `lambda_v` 1,0, una unica A100-40GB y activation checkpointing. Los datos son 10.000 episodios en 15 chunks: diez de `mardex11/simtoolreal-pick-lmh-10k` (low/c00-c02, mid/c00-c06) y cinco de `mardex11/simtoolreal-pick-wam-15k` (v2_lab/c00-c04). El entrenamiento completo tardo 412,6 minutos. No se menciona RLHF ni DPO; el objetivo combina error de accion y error de video (`video_mse`).

## Capacidades

- Prediccion de acciones motoras para manipulacion robotica (picking) en radianes, con error MAE held-out de 0,0739 rad en el paso 60.000.
- Prediccion de video futuro como world model auxiliar (`video_mse` de 0,249 en el paso 60.000).
- Condicionamiento por instrucciones de texto mediante caracteristicas SigLIP.
- Procesamiento de observaciones visuales a 320x192 a traves del VAE de Wan 2.2.
- Evaluacion en bucle cerrado mediante `wam/sim_eval_suite.sh` (la model card advierte que el MAE de accion no sirve para rankear modelos WAM).
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Investigacion en manipulacion robotica simulada: el modelo sirve como politica de picking en el simulador de SimToolReal, permitiendo comparar checkpoints (40k, 50k, 60k) con la suite de evaluacion en bucle cerrado.
- Estudio de world-action models: al predecir video futuro y acciones conjuntamente, es util para analizar como la prediccion visual mejora la planificacion motora en tareas de agarre.
- Fine-tuning sobre nuevos datasets de picking: su licencia Apache 2.0 y su tamano de 0,8B permiten reentrenar en una sola A100-40GB con activation checkpointing, como demuestra el propio entrenamiento.
- Generacion de datos sinteticos de trayectorias: las predicciones de video y accion pueden usarse para aumentar datasets de robotica en simulacion antes de transferir a hardware real.
- Baseline en benchmarks de robotica simulada: util para comparar tecnicas de cache de datos, schedules de learning rate o resoluciones de VAE frente a otros WAM.
- Docencia y prototipado en robotica: el repo incluye `wam_policy.py` como helper de inferencia y `metrics.jsonl` con trazas de entrenamiento, lo que facilita reproducir el pipeline en entornos academicos.

## Benchmarks y rendimiento

Resultados de evaluacion held-out reportados en la model card (paso 60.000):

| Metrica | Valor |
|---|---|
| action_mae_rad | 0,073858 |
| action_mae_last_rad | 0,106124 |
| hold_mae_rad | 0,173247 |
| hold_mae_last_rad | 0,243508 |
| action_mse_norm | 0,155442 |
| video_mse | 0,249107 |
| copy_obs_mse | 0,447183 |
| video_mse_last | 0,322555 |
| copy_obs_mse_last | 0,547868 |

Evolucion del MAE de accion held-out por checkpoint:

| Checkpoint | Paso | Action MAE (rad) |
|---|---|---|
| ckpt_40000.pt | 40.000 | 0,0805 |
| ckpt_50000.pt | 50.000 | 0,0765 |
| ckpt_60000.pt | 60.000 | 0,0739 |

No se han publicado comparaciones con otros modelos en la informacion disponible; la model card indica explicitamente que el MAE de accion no sirve para rankear modelos WAM y remite a la evaluacion en bucle cerrado.

## Requisitos de hardware

- Entrenamiento validado en 1 x A100-40GB con activation checkpointing; el repo ocupa 9,6 GB, por lo que la inferencia en precision completa requiere del orden de 3-4 GB de VRAM para los pesos mas overhead de activaciones y VAE.
- GPU recomendadas: A100-40GB para entrenamiento; para inferencia, GPUs consumer con 8-16 GB (RTX 3080/4080/4090) deberian ser suficientes, aunque no se documenta oficialmente.
- No se proporcionan datos de latencia ni throughput.
- Opciones de despliegue: el repo incluye `wam_policy.py` como helper de inferencia; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a LLM y este es un modelo de robotica con pesos `.pt`).
- La evaluacion en bucle cerrado se realiza con `wam/sim_eval_suite.sh` del repositorio SimToolReal-mars.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wam-pick-lmh-10k-60k | 0,8B | no disponible | World-action model para picking | Apache 2.0 | Hugging Face |
| wam-pick-lmh-10k | 0,8B (mismo backbone) | no disponible | World-action model para picking (25.800 pasos) | Apache 2.0 | Hugging Face |
| wam15k-pick-20261127 | no disponible | no disponible | World-action model para picking | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo esta especializado en tareas de picking en simulacion (SimToolReal); no es un modelo de proposito general ni un LLM conversacional.
- El MAE de accion held-out no es una metrica valida para rankear modelos WAM segun la propia model card; hay que usar la evaluacion en bucle cerrado.
- No se documentan sesgos, cobertura linguistica ni comportamiento fuera del dominio de entrenamiento (picking con los datasets low/mid/v2_lab).
- Riesgo de sobreajuste a la distribucion de los 10.000 episodios y a la resolucion 320x192 del VAE de Wan 2.2.
- Aunque la licencia es Apache 2.0, el uso comercial en robotica real requeriria validacion adicional fuera del simulador, no cubierta por la model card.
- El checkpoint final es `ckpt.pt`; los checkpoints intermedios (40k, 50k) usan el mismo formato, pero no se garantiza compatibilidad con otras versiones del codigo.
- No hay informacion sobre cuantizacion, por lo que el despliegue en GPUs consumer no esta oficialmente soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mardex11/wam-pick-lmh-10k-60k
- Checkpoint previo: https://huggingface.co/mardex11/wam-pick-lmh-10k
- Modelo relacionado: https://huggingface.co/mardex11/wam15k-pick-20261127
- Dataset: https://huggingface.co/datasets/mardex11/simtoolreal-pick-lmh-10k
- Dataset: https://huggingface.co/datasets/mardex11/simtoolreal-pick-wam-15k
- Repositorio de codigo: `purdue-mars/SimToolReal-mars`, rama `data-vla-pick-isaac-render` (no se proporciona URL directa en la informacion disponible)
