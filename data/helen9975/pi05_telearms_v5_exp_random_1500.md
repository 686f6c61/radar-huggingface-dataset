# helen9975/pi05_telearms_v5_exp_random_1500

## Resumen

pi05_telearms_v5_exp_random_1500 es un ajuste fino completo del modelo fundacional de robotica pi0.5 (`lerobot/pi05_base`) desarrollado por el usuario helen9975. Se trata de una politica visuomotora bimanual entrenada para controlar el robot YAM en tareas de manipulacion de cubos, y no de un modelo de lenguaje al uso: su salida son acciones motoras de 50 pasos, no texto. El modelo parte de pi0.5, una arquitectura vision-language-action (VLA) que combina un modelo de lenguaje preentrenado, un codificador visual y un experto de acciones, con 4.143 millones de parametros totales.

El entrenamiento se realizo sobre el dataset `mliu48/telearms-yam-cube-v5-exp-random-1500`, compuesto por 15.000 demostraciones simuladas bimanuales de 10 tareas (14.340.545 fotogramas a 30 Hz, tres camaras de 224x224, sin aleatorizacion de dominio). Este checkpoint es el paso 30.000 de una de las ocho ejecuciones del experimento v5, todas con la misma receta y el mismo presupuesto de 15,36 millones de muestras, disenadas para comparar estrategias de seleccion de datos (Random, Elo, Score, DemInf).

Su relevancia es doble: por un lado demuestra que el ajuste fino completo de pi0.5 sobre datos simulados alcanza un 88,5% de exito en las 10 tareas entrenadas; por otro, forma parte de un estudio controlado sobre como afecta la seleccion de demostraciones al rendimiento final de una politica robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5: LLM + codificador visual + experto de acciones |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de observacion multimodal; chunks de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible (entrenado en bf16) |
| Idiomas soportados | no disponible (modelo de robotica; prompts de tarea en el dataset) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`pretrained_model/`) |
| Libreria | lerobot 0.6.1 |
| Dataset de entrenamiento | mliu48/telearms-yam-cube-v5-exp-random-1500 (revision e13d8220) |
| Tamano del repo | 18,7 GB |
| Checkpoint | paso 30.000 (15,36M muestras vistas) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de pi0.5, la evolucion del modelo pi0 de Physical Intelligence. La arquitectura combina un modelo de lenguaje preentrenado con un codificador visual y un experto de acciones especializado que genera trayectorias motoras. En este ajuste se entrenaron los tres componentes (LLM, vision y experto de acciones) en bf16 con gradient checkpointing sobre 8 GPU H100 en un unico nodo, con batch de 64 por GPU (512 global), durante 30.000 pasos equivalentes a 15,36 millones de muestras. El optimizador fue AdamW (beta 0.9 y 0.95, weight decay 0.01) con LR pico de 1e-4, 1.000 pasos de warmup y decaimiento coseno hasta 1e-5. La perdida de entrenamiento reciente fue de 0,027.

Los datos provienen de 15.000 demostraciones simuladas bimanuales del robot YAM repartidas en 10 tareas, con 14.340.545 fotogramas a 30 Hz capturados por tres camaras de 224x224 y sin aleatorizacion de dominio. La seleccion de las 1.500 demostraciones por tarea se hizo de forma aleatoria entre todas las demostraciones exitosas que contaban con demo score y ELO de jugador valorado; los conjuntos Random son anidados (Random-50 contenido en Random-100, etc.). Se usaron variantes de prompt por tarea (`meta/task_prompt_variants.json`) y acciones relativas con pinzas absolutas en chunks de 50 pasos. No se reservaron episodios para validacion, por lo que no existe perdida de validacion.

## Capacidades

- Control visuomotor bimanual: genera secuencias de acciones de 50 pasos para el robot YAM a partir de observaciones de tres camaras de 224x224.
- Manipulacion de cubos: colocacion de parches, alineacion de caras con letras, construccion de filas y muros, empuje secuencial de bloques y relaciones espaciales semanticas (rojo delante de azul, rojo a la izquierda de azul).
- Seguimiento de instrucciones de tarea mediante prompts textuales con variantes por tarea.
- Acciones relativas con control absoluto de pinzas, adecuado para tareas de pick-and-place de precision.
- Ejecucion de tareas de hasta 5.400 pasos en evaluacion (con chunks de 25 pasos en test).
- No dispone de capacidades de generacion de texto, codigo, vision general, audio ni tool calling: es exclusivamente una politica de robotica.

## Casos de uso

- Manipulacion bimanual en simulacion: el modelo puede controlar el robot YAM en entornos simulados para las 10 tareas entrenadas, con un 88,5% de exito global; util para validar pipelines de robotica antes de trasladarlos a hardware real.
- Investigacion en seleccion de datos: al formar parte de las ocho ejecuciones v5 con la misma receta, permite comparar el efecto de la estrategia de seleccion (Random frente a Elo, Score o DemInf) sobre el exito final, con escenas y semillas fijas.
- Benchmark de politicas VLA: sirve como referencia base para comparar nuevos ajustes de pi0.5 sobre el mismo dataset y las mismas condiciones de evaluacion (20 episodios por tarea, semillas 900000001+).
- Automatizacion de tareas de ensamblaje simulado: las tareas de colocacion de parches, alineacion de letras y construccion de muros son representativas de operaciones de pick-and-place industrial que pueden probarse sin riesgo en simulacion.
- Generacion de datos sinteticos de comportamiento: las trayectorias generadas pueden usarse para aumentar datasets de robotica o para entrenar modelos de imitacion secundarios.
- Estudio de robustez sin aleatorizacion de dominio: al entrenarse sin domain randomization, permite medir la brecha simulacion-real y la sensibilidad a cambios de iluminacion, textura o posicion de camara en trabajos posteriores.

## Benchmarks y rendimiento

Evaluacion en simulacion con `training/evaluate_pi.py suite` sobre las 10 tareas entrenadas, 20 episodios por tarea con semillas fijas (900000001+), hasta 5.400 pasos, chunks de accion de 25 pasos y exito si la tarea se completa en cualquier momento. Resultado global: 177/200 = 88,5% (intervalo de Wilson al 95%: 83-92%).

| Tarea | Exito |
|---|---|
| Cube Patch Placement | 20/20 |
| Front Edge Cube Row | 16/20 |
| Front To Back Cube Line | 18/20 |
| L Cube Arrangement | 16/20 |
| Letter Face Alignment | 14/20 |
| Red Cube In Front Of Blue Cube | 20/20 |
| Red Left Of Blue Placement | 20/20 |
| Semantic Cube On Red Patch A Up | 13/20 |
| Sequential Push Block to Target | 20/20 |
| Three Cube Wall Row | 20/20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no son aplicables a una politica de robotica.

## Requisitos de hardware

- Entrenamiento: 8 GPU H100 en un nodo, bf16 con gradient checkpointing, batch global 512.
- VRAM estimada para inferencia: no disponible en la model card; con 4.143 millones de parametros, en bf16 los pesos ocupan aproximadamente 8,3 GB, a los que hay que sumar el estado del experto de acciones y los buffers de observacion de tres camaras de 224x224.
- GPU recomendadas: no especificadas por el autor; por tamano, una GPU con 16-24 GB (RTX 4090, A100 40 GB, H100) seria suficiente para inferencia en bf16, aunque no hay confirmacion oficial.
- Cabe en GPU de consumo: probablemente si en RTX 4090 (24 GB) en bf16, sin datos oficiales de latencia ni throughput.
- Opciones de despliegue: libreria LeRobot 0.6.1 con el parche del repositorio (`tools/install_lerobot_patch.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk de accion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_exp_random_1500 | 4.143 M | chunk de 50 pasos (25 en evaluacion) | 88,5% en 10 tareas simuladas | no disponible | Hugging Face (75 descargas) |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otras ejecuciones v5 (Random-50/100/500/1000, Elo-1500, Score-1500, DemInf-1500) | misma receta | mismo chunk | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion y sin aleatorizacion de dominio: es probable que el rendimiento caiga en hardware real o ante cambios de iluminacion, textura o camara.
- Limitado a las 10 tareas del dataset y al robot YAM bimanual; no generaliza a otras morfologias o tareas fuera de distribucion.
- No se reservaron episodios de validacion, por lo que no hay perdida de validacion y el 88,5% procede de la misma distribucion de tareas entrenadas.
- El intervalo de confianza del 88,5% es amplio (83-92%) con solo 20 episodios por tarea; tareas como Semantic Cube On Red Patch A Up (13/20) o Letter Face Alignment (14/20) muestran alta varianza.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de sobreajuste al conjunto de escenas fijas usado en la evaluacion (semillas 900000001+), comun a las ocho ejecuciones.
- Sin datos de sesgos, alucinacion o comportamiento multilingue, no aplicables a una politica motora, pero sin informacion sobre fallos seguros ante situaciones no vistas.
- El checkpoint depende de LeRobot 0.6.1 con un parche concreto y cambios locales del autor; la reproducibilidad requiere ese entorno exacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_random_1500
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-random-1500
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Codigo de entrenamiento y evaluacion: repositorio `helen9975/RoboEval-telearms`, rama `PI05_training` en el commit `9dc9e9f`
- Libreria LeRobot: https://github.com/huggingface/lerobot (version 0.6.1, commit `e40b58a8` con parche del repositorio)
