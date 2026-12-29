# anatolicvs/diffusion-pusht-lerobot07-200k

## Resumen

Este repositorio contiene cuatro políticas de difusión (Diffusion Policy) entrenadas con el recetario de LeRobot 0.7.0 sobre el conjunto de datos `lerobot/pusht`, una tarea de manipulación robótica simulada de empujar un objeto en forma de T hasta una posición objetivo. Las cuatro variantes se diferencian únicamente en la semilla aleatoria (100000 a 100003) y se entrenaron durante 200.000 pasos, lo que permite evaluar la variabilidad del entrenamiento por semilla en un mismo pipeline.

El modelo resuelve el problema de imitación de políticas robóticas a partir de demostraciones: aprende una distribución de acciones condicionada al estado observado y genera trayectorias mediante un proceso de difusión. Es relevante porque publica resultados de éxito medidos sobre 500 episodios por semilla (67,6 %, 60,4 %, 63,2 % y 63,0 %), comparables al 64,4 % de la política de referencia `lerobot/diffusion_pusht`, y porque expone los logs de entrenamiento y los hashes de cada fichero para reproducibilidad.

El repositorio ocupa 4,2 GB y contiene 33 ficheros: cuatro directorios de checkpoint (uno por semilla) con sus logs de entrenamiento y un fichero de resultados agregados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para robótica, implementada en LeRobot) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de política, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

Datos adicionales del repositorio: 4 semillas (100000, 100001, 100002, 100003), 200.000 pasos de entrenamiento por semilla, 7 ficheros por checkpoint (1,1 GB cada uno), 1 fichero `train_log.jsonl` por semilla (1,8 MB) y `results/long.json` (577 B). El fichero `backup.json` lista el SHA-256 de cada fichero.

## Arquitectura y entrenamiento

El modelo es una Diffusion Policy, es decir, una política de imitación que modela la distribución de acciones futuras condicionada al estado del entorno mediante un proceso de difusión. En lugar de predecir una única acción determinista, muestrea trayectorias de acción a partir de ruido, lo que captura la multimodalidad de las demostraciones humanas. La implementación corresponde al recetario de LeRobot 0.7.0 para la tarea PushT.

El entrenamiento se realizó durante 200.000 pasos por semilla sobre el conjunto `lerobot/pusht`, ejecutado en 4 GPU H200 mediante un trabajo Slurm (ID 26395665, estado finalizado). Las cuatro variantes solo difieren en la semilla. Cada una se evaluó sobre los mismos 500 episodios, con tasas de éxito de 67,6 %, 60,4 %, 63,2 % y 63,0 % para las semillas 100000, 100001, 100002 y 100003 respectivamente; la política de referencia `lerobot/diffusion_pusht` obtiene 64,4 % en esos mismos episodios. La semilla 100000 corresponde además a la versión `v2` de `anatolicvs/diffusion-pusht`. No se detallan en la información disponible el número de tokens de entrenamiento (no aplica), la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplican a este tipo de modelo).

## Capacidades

- Generación de trayectorias de acción para control robótico en la tarea PushT (empujar un objeto en forma de T hasta una posición objetivo).
- Aprendizaje por imitación a partir de demostraciones del dataset `lerobot/pusht`.
- Muestreo multimodal de acciones mediante difusión, adecuado para tareas con múltiples soluciones válidas.
- Integración con la librería LeRobot 0.7.0 mediante `DiffusionPolicy.from_pretrained`.
- Evaluación reproducible: incluye logs de entrenamiento por semilla y hashes SHA-256 de todos los ficheros.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en imitación robótica: usar las cuatro semillas para estudiar la varianza del entrenamiento de Diffusion Policy bajo un mismo recetario, comparando tasas de éxito sobre los mismos 500 episodios.
- Reproducción de experimentos: el repositorio incluye logs de entrenamiento y hashes SHA-256, lo que permite verificar la reproducibilidad de cada checkpoint y comparar con la política de referencia `lerobot/diffusion_pusht`.
- Línea base para comparativas: servir como referencia de rendimiento (60,4 %–67,6 % de éxito) frente a nuevas variantes de política, cambios de recetario o ajustes de hiperparámetros en PushT.
- Desarrollo de pipelines de evaluación en LeRobot: cargar cada checkpoint con `DiffusionPolicy.from_pretrained` y ejecutar evaluaciones sobre el entorno PushT para medir el impacto de la semilla.
- Punto de partida para fine-tuning: reutilizar uno de los checkpoints de 200.000 pasos como inicialización en tareas de manipulación relacionadas dentro del ecosistema LeRobot.
- Docencia y formación en robótica: ilustrar el flujo completo de entrenamiento y evaluación de una política de difusión con LeRobot 0.7.0, incluyendo la gestión de semillas y el registro de resultados.

## Benchmarks y rendimiento

| Semilla | Tasa de éxito (500 episodios) |
|---|---|
| 100000 | 67,6 % |
| 100001 | 60,4 % |
| 100002 | 63,2 % |
| 100003 | 63,0 % |
| `lerobot/diffusion_pusht` (referencia) | 64,4 % |

Los resultados provienen de `results/long.json` según la model card. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de política robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; cada checkpoint ocupa 1,1 GB en disco (7 ficheros safetensors), por lo que la inferencia cabe previsiblemente en GPU consumer, aunque no se confirma el requisito exacto.
- GPU recomendadas: no disponible para inferencia; el entrenamiento se realizó en 4 GPU H200.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: librería LeRobot 0.7.0 (`DiffusionPolicy.from_pretrained`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Tasa de éxito en PushT (500 episodios) | Licencia |
|---|---|---|---|---|
| `anatolicvs/diffusion-pusht-lerobot07-200k` (4 semillas) | Diffusion Policy | 200.000 pasos, LeRobot 0.7.0 | 67,6 / 60,4 / 63,2 / 63,0 % | Apache-2.0 |
| `lerobot/diffusion_pusht` | Diffusion Policy | Recetario LeRobot | 64,4 % | no disponible en la información |
| `anatolicvs/diffusion-pusht` (v1) | Diffusion Policy | no disponible | no disponible (la semilla 100000 es su versión v2) | no disponible en la información |

No se dispone de datos de otros modelos comparables (parámetros, contexto, licencia) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea PushT del dataset `lerobot/pusht`; no generaliza a otras tareas sin reentrenamiento o fine-tuning.
- La varianza entre semillas es notable: la tasa de éxito oscila entre 60,4 % y 67,6 % sobre los mismos 500 episodios, una diferencia de 7,2 puntos porcentuales.
- No se dispone de información sobre sesgos, riesgo de alucinación (no aplica a un modelo de política) ni sobre el comportamiento fuera de la distribución de entrenamiento.
- La licencia del modelo es Apache-2.0, pero las licencias de las entradas son distintas: el código de LeRobot 0.7.0 es Apache-2.0 y las demostraciones de `lerobot/pusht` son MIT; conviene verificar el cumplimiento de ambas en uso comercial.
- No se especifican requisitos de hardware para inferencia ni latencias, lo que dificulta planificar despliegues en producción.
- Los checkpoints se publican sin cuantizaciones alternativas; el formato disponible es safetensors para LeRobot.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/diffusion-pusht-lerobot07-200k
- Versión v1 relacionada: https://huggingface.co/anatolicvs/diffusion-pusht
- Código de entrenamiento: https://github.com/anatolicvs/intelligentmachinevision/tree/main/imitation_learning/diffusion_pusht_rerun/lerobot07
- LeRobot: https://github.com/huggingface/lerobot
- Dataset `lerobot/pusht`: https://huggingface.co/datasets/lerobot/pusht
