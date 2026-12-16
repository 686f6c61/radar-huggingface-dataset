# Bing-lin/act_r12

## Resumen

`act_r12` es un checkpoint de política robótica basado en ACT (Action Chunking with Transformers), entrenado con LeRobot 0.4.4 por el autor Bing-lin para la tarea de apilado de vasos (cup stacking). Forma parte del proyecto de curso "Robot Learning from Evaluation Feedback" de NYCU (Group 8) y se ha entrenado sobre el dataset `Qian0203/cup_stacking_r12`, compuesto por 369 demostraciones generadas por script (219.555 fotogramas a 60 fps).

El modelo resuelve el problema de generar secuencias de acciones (chunks) para un brazo robótico a partir de observaciones visuales, empleando una arquitectura transformer con encoder ResNet-18 preentrenado en ImageNet y un VAE auxiliar. Es relevante porque publica una evaluación sistemática en simulación (Isaac Sim) con 50 episodios y compara el efecto de distintos ajustes de inferencia (horizonte de acción y temporal ensembling) frente a una política Diffusion Policy de referencia.

El checkpoint corresponde al paso 100.000 de entrenamiento, con un tamaño de pesos de 51.673.736 parámetros y un repositorio de 0,2 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con encoder visual ResNet-18 preentrenado en ImageNet y VAE auxiliar (kl_weight 10) |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk_size = 100 pasos de acción; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una política de imitación que predice bloques de acciones futuras (chunks) en lugar de acciones individuales, lo que reduce el error de acumulación en tareas de manipulación. En esta configuración, el modelo usa un encoder visual ResNet-18 preentrenado en ImageNet, un VAE auxiliar con `kl_weight` 10 y un `chunk_size` de 100 con `n_action_steps` de 100. El entrenamiento se realizó con LeRobot 0.4.4 sobre el dataset `Qian0203/cup_stacking_r12` (commit `c151349`), que contiene 369 demostraciones scripted y 219.555 fotogramas a 60 fps.

Los hiperparámetros son los valores por defecto de LeRobot: learning rate constante de 1e-5, batch size 8, semilla 1000 y 100.000 pasos. El entrenamiento se ejecutó en una RTX 5080 durante 2 h 21 min, con una pérdida final de 0,032 (run de W&B `3deem3wa`). El checkpoint subido corresponde al paso 100.000.

## Capacidades

- Generación de acciones robóticas en chunks de hasta 100 pasos a partir de observaciones visuales.
- Ejecución de la tarea específica de apilado de vasos (cup stacking) en el entorno de evaluación Isaac Sim.
- Soporte de inferencia con temporal ensembling (solo en inferencia, configurando `temporal_ensemble_coeff` y `n_action_steps` en `config.json`).
- Compatible con el pipeline de LeRobot (`lerobot-act`) y con el script de rollout `scripts/rollout.py`.
- No dispone de capacidades de lenguaje, tool calling, agentes, visión general ni multilingüismo; es una política de control motor especializada.

## Casos de uso

- Apilado de vasos en simulación: el modelo ejecuta la tarea de cup stacking en Isaac Sim con una tasa de éxito de 25/50 en la configuración por defecto y 29/50 con temporal ensembling, lo que lo hace útil como línea base reproducible para comparar políticas.
- Evaluación comparativa de políticas de imitación: sirve como referencia ACT frente a Diffusion Policy (`dp_r12`, 35/50) sobre el mismo dataset y los mismos 50 layouts, permitiendo medir el efecto de la arquitectura en una tarea concreta.
- Estudio del efecto del horizonte de acción: al permitir cambiar `n_action_steps` (100 frente a 25), se puede analizar cómo afecta el horizonte de ejecución a la tasa de éxito (25/50 frente a 21/50).
- Análisis de temporal ensembling en inferencia: la configuración con `temporal_ensemble_coeff=0.01` y `n_action_steps=1` mejora el éxito a 29/50, por lo que el modelo es adecuado para experimentos sobre agregación temporal de acciones.
- Diagnóstico de cobertura de datos: los fallos se concentran donde los datos de entrenamiento son escasos (0/16 de éxito con menos de 3 inicios de entrenamiento a menos de 2 cm del vaso azul), lo que permite usar el modelo para estudiar la relación entre densidad del dataset y robustez.
- Proyecto académico y docencia: forma parte del curso NYCU Physical AI, por lo que es un ejemplo reproducible de entrenamiento y evaluación de políticas robóticas con LeRobot y Isaac Sim.

## Benchmarks y rendimiento

Evaluación en `eval/cup_stacking_eval.py`, semilla 42, 50 episodios, `--num_envs 4` (mismos 50 layouts para todas las filas):

| Configuracion de inferencia | Exito |
|---|---|
| `n_action_steps=100` (tal como se sube) | 25/50 |
| `n_action_steps=25` (`--policy_action_horizon=25`) | 21/50 |
| Temporal ensembling (`temporal_ensemble_coeff=0.01`, `n_action_steps=1`) | 29/50 |
| Referencia: Diffusion Policy `dp_r12`, mismos datos | 35/50 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 0,2 GB en safetensors y la evaluación se ejecutó con `--num_envs 4` en GPU CUDA.
- GPU de entrenamiento documentada: RTX 5080 (2 h 21 min para 100.000 pasos con batch size 8).
- GPU recomendadas: no disponible; por el tamaño del modelo (51,7 M de parámetros) es plausible que quepa en GPUs de consumo, pero no se documenta una lista concreta.
- Opciones de despliegue: LeRobot (`lerobot-act`) mediante `scripts/rollout.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento (cup stacking) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Bing-lin/act_r12` (ACT) | 51.673.736 | chunk_size 100, n_action_steps 100 | 25/50 (por defecto), 29/50 (temporal ensembling) | no disponible | Hugging Face, librería lerobot |
| `dp_r12` (Diffusion Policy) | no disponible | no disponible | 35/50 (mismos datos y layouts) | no disponible | referenciado en la model card, sin enlace directo |
| Otros modelos ACT de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos y cobertura de datos: con menos de 3 inicios de entrenamiento a menos de 2 cm del vaso azul, el éxito es 0/16 en la configuración por defecto; el modelo falla sistemáticamente en regiones poco representadas del dataset.
- Modo de fallo principal: el gripper golpea y desplaza el vaso; el temporal ensembling recupera parte de estos fallos, pero no todos.
- Riesgo de sobreajuste al entorno de simulación: la evaluación se realiza en Isaac Sim con layouts fijos (50 episodios, semilla 42); no se documenta transferencia a robot real.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial queda sin garantías legales claras.
- Restricciones de uso: es una política especializada en una única tarea (cup stacking); no es un modelo generalista ni soporta lenguaje, tool calling ni agentes.
- Caveat de configuración: `train_config.json` lista `policy.repo_id=Qian0203/act_r12`, el nombre por defecto en el momento del entrenamiento, mientras que el checkpoint reside en `Bing-lin/act_r12`; hay que tenerlo en cuenta al cargar rutas.
- El temporal ensembling es solo de inferencia: requiere copiar la carpeta y editar `config.json` (`temporal_ensemble_coeff` y `n_action_steps`), no viene activado por defecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bing-lin/act_r12
- Dataset de entrenamiento: https://huggingface.co/datasets/Qian0203/cup_stacking_r12
- Script de evaluación: `eval/cup_stacking_eval.py` (incluido en el repositorio del modelo)
- Script de rollout: `scripts/rollout.py` (incluido en el repositorio del modelo)
- Run de W&B: `3deem3wa` (referenciado en la model card, sin URL directa)
- Paper de ACT (Action Chunking with Transformers): no disponible en la información proporcionada
- Repositorio de LeRobot: no disponible en la información proporcionada
