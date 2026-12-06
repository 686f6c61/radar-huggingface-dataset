# helen9975/pi05_telearms_v5_exp_random_500

## Resumen

pi05_telearms_v5_exp_random_500 es un fine-tune completo del modelo fundacional de robotica π₀.₅ (`lerobot/pi05_base`), desarrollado por el usuario helen9975 y publicado en Hugging Face dentro del ecosistema LeRobot. El modelo resuelve tareas de manipulacion bimanual sobre el simulador de brazos YAM, aprendiendo a partir de 5.000 demostraciones simuladas repartidas en 10 tareas distintas. Con 4.143 millones de parametros y pesos en safetensors, se distribuye como checkpoint de investigacion para evaluar recetas de entrenamiento en robotica.

El checkpoint corresponde al paso 30.000 de un entrenamiento con un presupuesto fijo de 15,36 millones de muestras, y forma parte de un conjunto de ocho experimentos v5 disenados para comparar estrategias de seleccion de datos (Random, Elo, Score, DemInf). Este run concreto emplea 500 demostraciones por tarea seleccionadas aleatoriamente de entre las exitosas del dataset completo. Es relevante ahora porque permite comparar de forma controlada como afecta la seleccion de datos al rendimiento final de un modelo de politica visomotora, un problema abierto en el aprendizaje por imitacion a escala.

El modelo opera con tres camaras de 224x224 a 30 Hz, genera chunks de 50 acciones con acciones relativas y pinzas absolutas, y alcanza un 87,0% de exito en simulacion sobre las 10 tareas entrenadas (174/200 episodios). No incluye randomizacion de dominio ni episodios de validacion reservados, por lo que su uso previsto es la evaluacion en simulacion y la investigacion comparativa, no el despliegue directo en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π₀.₅ (vision-language-action, transformer con experto de accion; fine-tune completo de LLM, vision y action expert) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (observacion de 3 camaras 224x224; chunks de 50 acciones) |
| Tipos de cuantizacion | no disponible (entrenado y publicado en bf16) |
| Idiomas soportados | no disponible (modelo de robotica; prompts de tarea en el dataset) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model/` de LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π₀.₅, un modelo vision-language-action que combina un backbone de lenguaje y vision con un experto de accion dedicado. El fine-tune es completo (LLM, vision y action expert) en bf16 con gradient checkpointing, partiendo de `lerobot/pi05_base`. La politica consume tres camaras de 224x224 a 30 Hz y emite chunks de 50 acciones, con acciones relativas y valores absolutos de pinza. Se emplean variantes de prompt por tarea definidas en `meta/task_prompt_variants.json`.

El entrenamiento uso 8 GPU H100 en un nodo, con batch de 64 por GPU (global 512) y AdamW (beta 0.9 y 0.95, weight decay 0.01), LR pico de 1e-4, 1.000 pasos de warmup y decaimiento coseno hasta 1e-5 en 30.000 pasos, lo que suma 15,36 millones de muestras. El dataset de partida contiene 5.000 demostraciones bimanuales simuladas de 10 tareas, 4.706.102 frames a 30 Hz, sin randomizacion de dominio. La seleccion de este run toma 500 demostraciones por tarea al azar entre las exitosas con demo score y ELO de jugador registrados; los conjuntos Random son anidados (Random-50 contenido en Random-100, etc.). No se reservaron episodios para validacion, por lo que no existe perdida de validacion. La perdida de entrenamiento reciente reportada es 0.015.

## Capacidades

- Generacion de trayectorias de accion bimanual para manipulacion de cubos y bloques en simulacion.
- Control visomotor a partir de tres camaras de 224x224 y prompts de tarea.
- Ejecucion de 10 tareas especificas: colocacion de parches de cubo, filas y lineas de cubos, arreglo en L, alineacion de caras de letras, relaciones espaciales rojo-azul, colocacion semantica sobre parche y empuje secuencial a objetivo.
- Prediccion de chunks de 50 acciones con acciones relativas y pinzas absolutas.
- Condicionamiento por variantes de prompt de tarea.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking: es un modelo de politica robotica, no un asistente conversacional.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion comparativa de seleccion de datos: este checkpoint sirve como referencia del regimen Random-500 dentro de los ocho experimentos v5 con el mismo presupuesto de 15,36 millones de muestras, permitiendo aislar el efecto de la estrategia de seleccion sobre el exito final.
- Evaluacion de politicas bimanuales en simulacion: usar `training/evaluate_pi.py suite` con semillas fijas (900000001+) para reproducir el 87,0% de exito y comparar contra otros checkpoints bajo escenas identicas.
- Estudio de aprendizaje por imitacion a escala: analizar como 500 demostraciones por tarea bastan para resolver tareas como Cube Patch Placement (20/20) frente a tareas mas dificiles como Semantic Cube On Red Patch A Up (12/20).
- Base para fine-tune en robot real: al ser un fine-tune completo de π₀.₅, puede servir de inicializacion para adaptar la politica a un setup fisico YAM, aunque requeriria datos reales y validacion propia.
- Analisis de robustez y generalizacion: al no incluir randomizacion de dominio, es util para medir la brecha simulacion-real y el sobreajuste a las escenas de entrenamiento.
- Docencia y divulgacion en robotica: ejemplo reproducible de pipeline LeRobot 0.6.1 con dataset, receta y evaluacion publicados, adecuado para cursos de VLA y aprendizaje por imitacion.
- Benchmark interno de infraestructura: con 4.143 millones de parametros y 18,7 GB de repo, sirve para medir throughput y latencia de inferencia de politicas VLA en H100 y GPUs consumer.

## Benchmarks y rendimiento

Evaluacion en simulacion con `training/evaluate_pi.py suite`, 20 episodios por tarea con semillas fijas (900000001+), hasta 5.400 pasos, chunks de 25 acciones y exito si la tarea se completa en cualquier momento. Resultado global: 174/200 = 87,0% (intervalo de Wilson al 95%: 82-91%).

| Tarea | Exito |
|---|---|
| Cube Patch Placement | 20/20 |
| Front Edge Cube Row | 16/20 |
| Front To Back Cube Line | 18/20 |
| L Cube Arrangement | 13/20 |
| Letter Face Alignment | 17/20 |
| Red Cube In Front Of Blue Cube | 20/20 |
| Red Left Of Blue Placement | 20/20 |
| Semantic Cube On Red Patch A Up | 12/20 |
| Sequential Push Block to Target | 19/20 |
| Three Cube Wall Row | 19/20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un modelo de robotica. No se proporcionan resultados de los otros siete experimentos v5 para comparar directamente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,3 GB en bf16 solo para pesos (4.143 millones de parametros); con activaciones y tres camaras de 224x224, se recomienda al menos 16-24 GB.
- GPU recomendadas: H100 o A100 para entrenamiento y evaluacion a escala; RTX 4090 (24 GB) viable para inferencia en bf16.
- Cabe en GPU consumer: si, en RTX 4090 y modelos con 24 GB o mas; en GPUs de 16 GB puede requerir cuantizacion, aunque no se documentan pesos cuantizados.
- Opciones de despliegue: LeRobot 0.6.1 con el parche del repositorio (`tools/install_lerobot_patch.py`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para politicas VLA.
- Latencia y throughput: no disponibles. El entrenamiento uso 8 H100 con batch global 512 durante 30.000 pasos, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_exp_random_500 | 4.143 M | 3 camaras 224x224, chunks de 50 acciones | 87,0% en 10 tareas (simulacion) | no disponible | Hugging Face, 69 descargas |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros runs v5 (Random-50/100/1000/1500, Elo-1500, Score-1500, DemInf-1500) | mismo backbone | misma receta | no publicados en la informacion disponible | no disponible | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion con brazos YAM; no hay evidencia de transferencia a robot real.
- Sin randomizacion de dominio: alta probabilidad de sobreajuste a las escenas y condiciones del dataset.
- Sin episodios de validacion reservados: no existe perdida de validacion ni estimacion de generalizacion fuera de las semillas de evaluacion.
- Evaluacion con solo 20 episodios por tarea: el intervalo de confianza del 87,0% es amplio (82-91%) y tareas como Semantic Cube On Red Patch A Up (12/20) muestran alta varianza.
- Riesgo de alucinacion de acciones: como toda politica generativa, puede producir trayectorias no validas fisicamente, especialmente fuera de distribucion.
- Sesgos conocidos: no disponibles; el dataset puede reflejar sesgos de las demostraciones simuladas y de la seleccion aleatoria.
- Limitaciones de idioma: no disponible; los prompts de tarea estan definidos en el dataset y no se documenta soporte multilingue.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Dependencia de una version concreta de LeRobot (0.6.1 con parche) y de cambios locales en el codigo de entrenamiento, lo que puede dificultar la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_random_500
- Dataset: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-random-500
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Codigo de entrenamiento y evaluacion: `helen9975/RoboEval-telearms`, rama `PI05_training` en el commit `9dc9e9f`
- LeRobot 0.6.1: commit `e40b58a8`
