# Myungkyu/pi05_b2d_ur5_rh56dfx_3_b128_60k

## Resumen

pi05_b2d_ur5_rh56dfx_3_b128_60k es un ajuste fino (fine-tuning) del modelo base lerobot/pi05_base, publicado por el usuario Myungkyu en Hugging Face. Se trata de un modelo de vision-lenguaje-accion (VLA) orientado a robotica manipulativa, entrenado como baseline "vanilla" de Pi0.5 sobre tres configuraciones del benchmark Bench2Dex: carga de frutero (06), caja de destornillador y martillo (12) y eliminacion de basura (42), sobre un robot UR5 equipado con manos RH56DFX de 24 articulaciones activas.

El modelo resuelve el problema de generar acciones motoras de 24 dimensiones (objetivos articulares absolutos) a partir de cuatro vistas de camara de 480x640, el estado articular de 24 dimensiones y una instruccion de tarea en lenguaje natural. Es relevante porque sirve como referencia reproducible para evaluar tecnicas de generalizacion en Bench2Dex (canales none, cov_only, inv_only e inv_cov) y porque demuestra el flujo completo de LeRobot 0.5.2 para politicas Pi0.5 con flow matching.

El checkpoint final corresponde a 60.000 pasos de entrenamiento con batch 128, sin estado del optimizador. El repositorio incluye checkpoints intermedios en los pasos 15.000, 30.000 y 45.000, lo que permite analizar la evolucion del rendimiento. El modelo tiene 4.143.404.816 parametros en formato safetensors y ocupa 37,4 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pi0.5 (vision-lenguaje-accion, transformer con flow matching; chunk 50, n_action_steps 50, 10 pasos de flow matching, max_state_dim 32) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento y checkpoint en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo se basa en Pi0.5, una politica VLA que combina un backbone vision-lenguaje (referenciado por hub id, con tokenizer google/paligemma-3b-pt-224) con un cabezal de accion entrenado mediante flow matching. La configuracion declara chunk de 50 acciones, n_action_steps 50, 10 pasos de flow matching, max_state_dim 32 y entrenamiento en bf16. Las entradas son cuatro vistas de 480x640 (cam_stereo_left, cam_stereo_right, cam_wrist_left, cam_wrist_right), el vector observation.state de 24 dimensiones (articulaciones activas en el orden del registro de robots de Bench2Dex) y una instruccion de tarea que consiste en la descripcion de la escena. La salida son 24 objetivos articulares absolutos en el mismo orden.

El entrenamiento se realizo con optimizador de batch 128 durante 60.000 pasos, usando los datos de replay-generalization de Bench2Dex (dataset Bench2Dex/teleopdata, exportado a LeRobot v3.0 como Myungkyu/bench2dex_ur5_rh56dfx_3_lerobot_v30). No se menciona en la informacion disponible el uso de RLHF, DPO ni el numero total de tokens o episodios de entrenamiento. El checkpoint final no incluye el estado del optimizador; los checkpoints intermedios (15k, 30k, 45k) se distribuyen como subconjuntos de inferencia con su propio SHA256SUMS.

## Capacidades

- Generacion de acciones motoras de 24 dimensiones (objetivos articulares absolutos) para un robot UR5 con manos RH56DFX.
- Percepcion visual multi-camara: procesa cuatro vistas simultaneas de 480x640 (estereo y munecas).
- Condicionamiento por instruccion en lenguaje natural: la tarea se especifica mediante una descripcion de escena.
- Control a 20 Hz en el protocolo de evaluacion de Bench2Dex.
- Ejecucion parcial de chunks: permite ejecutar 25 de las 50 acciones de cada chunk (PI05_EXEC_STEPS=25).
- Soporte de evaluacion con distintos canales de generalizacion (none, cov_only, inv_only, inv_cov).
- No se dispone de informacion sobre tool calling, function calling, agentes multi-paso, capacidades multilingues, modo thinking, vision general o audio.

## Casos de uso

- Evaluacion de referencia en Bench2Dex: el modelo sirve como baseline vanilla de Pi0.5 para comparar tecnicas de generalizacion en los canales none, Equi., Inv. y Full sobre las tres configuraciones (06, 12, 42), con protocolo reproducible de 50 episodios por canal.
- Investigacion en generalizacion visual: los cuatro canales de evaluacion permiten medir la robustez ante cambios de apariencia (cov_only), de disposicion (inv_only) o ambos (inv_cov), usando el mismo checkpoint y el mismo entorno Isaac Sim.
- Analisis de curvas de entrenamiento: los checkpoints intermedios en 15k, 30k y 45k permiten estudiar la evolucion del exito por etapa (LSCR) y por canal sin reentrenar.
- Desarrollo de pipelines de robotica con LeRobot: el paquete bench2dex/ (deploy_policy.py, deploy_policy.yml, bench2dex_settings.py) sirve como plantilla para desplegar politicas Pi0.5 en un servidor de politica separado del simulador.
- Estudio de ejecucion parcial de chunks: comparar 50 de 50 frente a 25 de 50 acciones ejecutadas muestra el efecto del horizonte de ejecucion en la tasa de exito (47,0 frente a 51,7 de SR en el checkpoint final).
- Reproduccion de experimentos en Isaac Sim: el modelo se integra con Isaac Sim 5.1 e Isaac Lab 2.3.2 mediante el protocolo de doble entorno de Bench2Dex, util para validar configuraciones de simulacion antes de transferir a hardware.
- Base para fine-tuning en tareas de manipulacion bimanual: al partir de lerobot/pi05_base y estar ajustado a 24 articulaciones, puede servir de inicializacion para tareas similares con manos RH56DFX.

## Benchmarks y rendimiento

Resultados de exito (%) por canal sobre 150 episodios (3 configuraciones x 50), medidos en NVIDIA L40S. SR es la media de los cuatro canales; LSCR es la tasa de completado de etapas con latch.

| Checkpoint | Acciones ejecutadas | None | Equi. | Inv. | Full | SR | LSCR |
|---|---|---|---|---|---|---|---|
| final (60k) | 50 de 50 | 68,67 | 34,67 | 42,00 | 42,67 | 47,0 | 68,2 |
| final (60k) | 25 de 50 | 68,00 | 38,00 | 48,67 | 52,00 | 51,7 | 73,3 |
| checkpoints/step-30000 | 50 de 50 | 59,33 | 32,00 | 34,00 | 41,33 | 41,7 | 65,8 |
| checkpoints/step-30000 | 25 de 50 | 68,00 | 42,67 | 52,00 | 48,67 | 52,8 | 73,6 |

Versiones de referencia: Bench2Dex fd90dcc, Isaac Sim 5.1 / Isaac Lab 2.3.2, lerobot 0.5.2 en 09808183. No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.143.404.816 parametros en bf16 el peso ronda los 8,3 GB, mas el backbone visual y el tokenizer referenciados por hub id, por lo que se requiere margen adicional no cuantificado en la informacion.
- GPU recomendadas: la evaluacion publicada se realizo en NVIDIA L40S, una GPU por configuracion ejecutando el servidor de politica y el simulador.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: servidor de politica con lerobot 0.5.2 (commit 09808183) en un entorno uv con Python 3.12; el cliente es Isaac Sim 5.1 con Isaac Lab 2.3.2. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica VLA.
- Latencia y throughput: politica ejecutada a 20 Hz en el protocolo de Bench2Dex; no se publican cifras de latencia por inferencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_b2d_ur5_rh56dfx_3_b128_60k | 4.143.404.816 | no disponible | SR 47,0 (50/50) y 51,7 (25/50) en Bench2Dex | no disponible | Hugging Face, 28 descargas |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Bench2Dex baseline (paper) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | GitHub Bench2Dex/Bench2Dex |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otras politicas VLA de la misma categoria (por ejemplo, variantes de Pi0 o de OpenVLA) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo esta ajustado especificamente a tres configuraciones de Bench2Dex (06, 12, 42) y al robot UR5 con manos RH56DFX de 24 articulaciones; no se garantiza su transferencia a otras morfologias, tareas o entornos.
- El rendimiento cae de forma notable en los canales de generalizacion: del 68,67 % en None al 34,67 % en Equi. con el checkpoint final y 50 de 50 acciones, lo que indica sensibilidad a cambios de apariencia y disposicion.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial ni las condiciones de redistribucion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en el sentido linguistico ni limitaciones de idioma; el modelo no es un modelo de lenguaje general.
- El checkpoint final no incluye el estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde ese punto.
- El tokenizer google/paligemma-3b-pt-224 esta restringido (gated): es necesario aceptar su licencia y autenticarse con hf auth login antes de la primera ejecucion.
- La version de lerobot esta fijada a 0.5.2 en el commit 09808183; otras versiones no han sido probadas y pueden romper la carga del checkpoint.
- El paquete de despliegue elimina claves de config.json que la version instalada de lerobot no reconoce y carga los pesos desde el directorio del checkpoint, no desde lerobot/pi05_base.
- No se han publicado cifras de latencia, throughput ni consumo de VRAM detalladas, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Myungkyu/pi05_b2d_ur5_rh56dfx_3_b128_60k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento (export LeRobot v3.0): https://huggingface.co/datasets/Myungkyu/bench2dex_ur5_rh56dfx_3_lerobot_v30
- Dataset original Bench2Dex: https://huggingface.co/datasets/Bench2Dex/teleopdata
- Assets de Bench2Dex: https://huggingface.co/datasets/Bench2Dex/Assets
- Repositorio Bench2Dex: https://github.com/Bench2Dex/Bench2Dex
- Paper Bench2Dex (arXiv 2609.15726): no disponible como enlace directo en la informacion proporcionada
- LeRobot (commit de referencia): https://github.com/huggingface/lerobot/tree/09808183ca72c30cbb41b653586f6d0632a4bcca
- Tokenizer PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
