# mardex11/wam-pick-pnp-cotrain-20k

## Resumen

wam-pick-pnp-cotrain-20k es un modelo de accion y mundo (world-action model, WAM) de 0,8 mil millones de parametros desarrollado por mardex11, entrenado desde cero sobre el simulador SimToolReal. El modelo combina la prediccion de acciones de robot (pick-and-place, pnp) con la prediccion de video futuro, de ahi el termino world-action model: aprende simultaneamente a anticipar la evolucion visual de la escena y la trayectoria de acciones que la provoca. Esta publicado en Hugging Face bajo licencia Apache 2.0 y ocupa 3,2 GB en el repositorio.

La relevancia de esta publicacion es metodologica: documenta un pipeline completo de entrenamiento de un WAM pequeno (0,8B) sobre una unica GPU A100-40GB con activation checkpointing, a partir de datos crudos de Hugging Face y usando el VAE de Wan 2.2 para la representacion latente del video. El modelo se entreno con 20000 episodios agregados en 30 chunks de cache, con caracteristicas de texto SigLIP, y se detuvo a los 60000 pasos. Es un artefacto de investigacion orientado a evaluacion en bucle cerrado dentro de SimToolReal, no un modelo de produccion.

El checkpoint incluye pesos, configuracion, metadatos de normalizacion, registro de metricas y un helper de inferencia (`wam_policy.py`). El autor advierte explicitamente que el MAE de accion en datos retenidos no sirve para ordenar modelos WAM y que debe usarse la suite de evaluacion en simulacion (`wam/sim_eval_suite.sh`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (WAM) sobre backbone transformer con VAE de video Wan 2.2 y features de texto SigLIP |
| Parametros totales | 0,8B (segun model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `ckpt.pt`, sin variantes GGUF/cuantizadas publicadas) |
| Idiomas soportados | no disponible (las features de texto usan SigLIP; no se declara cobertura linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`ckpt.pt` con modelo + cfg + metadatos de normalizacion), `config.json` |

## Arquitectura y entrenamiento

El modelo es un WAM de 0,8B entrenado desde cero sobre la rama `data-vla-pick-isaac-render` del repositorio `purdue-mars/SimToolReal-mars` (directorio `wam/`). La representacion visual se obtiene con el VAE de Wan 2.2 a resolucion 320x192, con muestreo en modo ventana y stride 8, y las instrucciones de texto se codifican con features SigLIP. El entrenamiento uso el preset `base`, batch global 16, learning rate 1e-4, warmup de 1000 pasos y decaimiento coseno hasta 60000 pasos (donde se detuvo), semilla 0 y lambda_v 1.0. Se ejecuto en una unica A100-40GB con activation checkpointing.

Los datos proceden de tres conjuntos publicados por el mismo autor: `simtoolreal-pick-lmh-10k` (10 chunks: low/c00-c02 y mid/c00-c06), `simtoolreal-pick-wam-15k` (5 chunks v2_lab/c00-c04) y `simtoolreal-pnp-lmh-10k` (15 chunks: low/c00-c02, mid/c00-c06, high/c00-c04). En total, 30 chunks de cache y 20000 episodios, con un 5 % de cada chunk reservado como conjunto retenido. La perdida combina terminos de accion y de video, con peso lambda_v 1.0 sobre el termino visual.

## Capacidades

- Prediccion de acciones de robot para tareas de pick-and-place (pnp) en el entorno SimToolReal.
- Prediccion de video futuro (world modeling) condicionada a la observacion y a la instruccion, con VAE de Wan 2.2.
- Condicionamiento por instrucciones de texto mediante features SigLIP.
- Entrenamiento y evaluacion en simulacion con escenas de dificultad baja, media y alta (chunks low, mid, high).
- Inferencia mediante helper `wam_policy.py` incluido en el repositorio.
- Evaluacion en bucle cerrado mediante `wam/sim_eval_suite.sh`.
- No se declaran capacidades de tool calling, agentes multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Investigacion en world-action models: servir como punto de partida reproducible para estudiar el equilibrio entre perdida de accion y perdida de video en un WAM de 0,8B entrenado en una sola GPU.
- Benchmark de manipulacion pick-and-place en simulacion: evaluar politicas en bucle cerrado sobre SimToolReal con la suite `sim_eval_suite.sh` y comparar contra otros checkpoints de la misma familia.
- Estudio de co-entrenamiento de tareas pick y pnp: el dataset mezcla chunks de pick y de pick-and-place en tres niveles de dificultad, lo que permite analizar transferencia entre tareas.
- Generacion de video predictivo para planificacion: usar la cabeza de video del modelo para anticipar la evolucion de la escena antes de ejecutar una accion en simulacion.
- Base para fine-tuning con datos propios de robotica: al ser Apache 2.0 y 0,8B, se puede ajustar en una A100-40GB o en GPUs de gama alta con menos memoria usando tecnicas de ahorro.
- Reproduccion de pipelines de datos: los conjuntos de origen estan publicados, lo que permite reconstruir la cache y verificar el entrenamiento paso a paso.
- Docencia y prototipado en robotica simulada: el modelo y los scripts permiten montar un laboratorio de evaluacion sin infraestructura de robot real.

## Benchmarks y rendimiento

Resultados de evaluacion del autor en el paso 60000 sobre datos retenidos (formato literal de la model card):

| Metrica | Valor |
|---|---|
| action_mae_rad | 0,0831 |
| action_mae_last_rad | 0,1184 |
| hold_mae_rad | 0,1650 |
| hold_mae_last_rad | 0,2312 |
| action_mse_norm | 0,1834 |
| video_mse | 0,4176 |
| copy_obs_mse | 0,5847 |
| video_mse_last | 0,5001 |
| copy_obs_mse_last | 0,6863 |
| Tiempo de evaluacion | 719,66 minutos |

No se han publicado comparaciones con otros modelos en la informacion disponible. El autor advierte que el MAE de accion en datos retenidos no es un criterio valido para ordenar modelos WAM.

## Requisitos de hardware

- Entrenamiento validado en 1 x A100-40GB con activation checkpointing; el modelo de 0,8B es viable en GPUs consumer de gama alta con tecnicas de ahorro de memoria.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano (0,8B) y el VAE de Wan 2.2, se espera un consumo moderado, pero no se publican cifras.
- El repositorio ocupa 3,2 GB, por lo que el checkpoint completo cabe en discos de consumo.
- Opciones de despliegue: inferencia via `wam_policy.py` en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La familia del propio autor incluye `mardex11/wam15k-pick-20261127`, del que este checkpoint reutiliza el helper de inferencia, pero no se aportan metricas comparativas entre ambos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wam-pick-pnp-cotrain-20k | 0,8B | no disponible | Apache 2.0 | Hugging Face |
| mardex11/wam15k-pick-20261127 | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion entrenado en simulacion (SimToolReal); no hay evidencia de transferencia a robot real.
- El MAE de accion en datos retenidos no ordena correctamente los modelos WAM segun el propio autor; usar la evaluacion en bucle cerrado.
- No se declaran idiomas soportados ni cobertura multilingue.
- Riesgo de alucinacion visual y de accion no cuantificado; el modelo predice video futuro y puede generar escenas plausibles pero incorrectas.
- No se publican sesgos conocidos ni evaluaciones de seguridad.
- Sin datos de cuantizacion ni formatos ligeros; el despliegue requiere PyTorch y el VAE de Wan 2.2.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion fuera de simulacion desaconseja su uso en produccion robotica real.
- El checkpoint depende de la rama `data-vla-pick-isaac-render` del repositorio `purdue-mars/SimToolReal-mars`; cambios en esa rama pueden romper la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mardex11/wam-pick-pnp-cotrain-20k
- Dataset de origen pick lmh: https://huggingface.co/datasets/mardex11/simtoolreal-pick-lmh-10k
- Dataset de origen pick wam: https://huggingface.co/datasets/mardex11/simtoolreal-pick-wam-15k
- Dataset de origen pnp lmh: https://huggingface.co/datasets/mardex11/simtoolreal-pnp-lmh-10k
- Checkpoint previo con helper de inferencia: https://huggingface.co/mardex11/wam15k-pick-20261127
- Repositorio de codigo (rama `data-vla-pick-isaac-render`): https://github.com/purdue-mars/SimToolReal-mars
