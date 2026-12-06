# helen9975/pi05_telearms_v5_exp_deminf_1500

## Resumen

pi05_telearms_v5_exp_deminf_1500 es un ajuste fino completo del modelo de robotica pi05_base (π0.5) de Physical Intelligence, entrenado por el usuario helen9975 sobre un conjunto de 15.000 demostraciones bimanuales simuladas del robot YAM. El modelo resuelve tareas de manipulacion robotica de dos brazos a partir de tres camaras de 224×224 y consignas de tarea, generando trozos de accion de 50 pasos. Con 4.143.404.816 parametros y un repositorio de 18,7 GB en safetensors, se distribuye a traves de la libreria LeRobot.

El checkpoint corresponde al paso 30.000 de entrenamiento, equivalente a 15,36 millones de muestras vistas, y forma parte de una familia de ocho experimentos v5 con el mismo presupuesto de entrenamiento (Random-50/100/500/1000/1500, Elo-1500, Score-1500, DemInf-1500). La variable experimental es la estrategia de seleccion de demostraciones: en este caso se eligen 1.500 por tarea muestreadas del tercio superior segun DemInf (Hejna et al., 2025), calculado sobre el estado del simulador y trozos de accion de 8 pasos.

Su relevancia es metodologica: permite comparar de forma controlada el efecto de la seleccion de datos por dificultad o calidad sobre el rendimiento final de un modelo de politica visuomotora. La evaluacion en simulacion reporta 176/200 exitos (88,0%, intervalo de Wilson al 95%: 83-92%) sobre las 10 tareas entrenadas, sin datos de validacion por no reservar episodios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) pi05, basada en transformer con experto de accion; ajuste fino completo de LLM, vision y experto de accion |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16) |
| Idiomas soportados | no disponible (las consignas de tarea son texto; no se documenta cobertura linguistica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model/`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `lerobot/pi05_base`, un modelo vision-lenguaje-accion que combina un LLM, un codificador visual y un experto de accion. La entrada son tres camaras de 224×224 junto con una consigna de tarea (con variantes de prompt por tarea en `meta/task_prompt_variants.json`), y la salida son trozos de accion de 50 pasos con acciones relativas y pinzas absolutas. El entrenamiento se realizo en bf16 con gradient checkpointing, en 8 GPU H100 (un nodo), batch de 64 por GPU (512 global), durante 30.000 pasos (15,36 millones de muestras). El optimizador fue AdamW (beta 0,9 y 0,95, weight decay 0,01), con LR pico de 1e-4 (2,5e-5 × sqrt(512/32)), 1.000 pasos de calentamiento y decaimiento coseno hasta 1e-5. La perdida de entrenamiento reciente reportada es 0,021.

El conjunto de datos contiene 15.000 demostraciones bimanuales simuladas del robot YAM repartidas en 10 tareas, con 12.739.478 fotogramas a 30 Hz y tres camaras de 224×224, sin aleatorizacion de dominio. La seleccion de datos es el eje del experimento: 1.500 demostraciones por tarea tomadas al azar del tercio superior de la tarea segun DemInf, calculado sobre el estado del simulador y trozos de accion de 8 pasos, restringido a demostraciones exitosas con puntuacion de demostracion y ELO de jugador valorado. No se reservaron episodios para validacion, por lo que no existe perdida de validacion. El codigo procede de `helen9975/RoboEval-telearms`, rama `PI05_training` en el commit `9dc9e9f`, con cambios locales (protecciones contra NaN, correccion de logging con PyAV para acelerar la carga de datos y minimo configurable de episodios por tarea), sobre LeRobot 0.6.1 en `e40b58a8` con el parche del repositorio (`tools/install_lerobot_patch.py`).

## Capacidades

- Generacion de acciones motoras bimanuales para manipulacion robotica a partir de observaciones visuales de tres camaras y una consigna textual de tarea.
- Ejecucion de 10 tareas concretas de ensamblaje y colocacion de cubos y bloques (colocacion de parches, filas y lineas de cubos, alineacion de caras de letras, empuje secuencial de bloques, construccion de muros de tres cubos).
- Control de pinzas con valores absolutos y desplazamientos relativos de efector final en trozos de 50 pasos.
- Condicionamiento por prompt de tarea con variantes por tarea, lo que permite cambiar la instruccion sin reentrenar.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso simbolico, vision general, audio ni modo de pensamiento; el uso previsto es exclusivamente robotico.

## Casos de uso

- Evaluacion comparativa de estrategias de seleccion de datos: usar este checkpoint junto con los otros siete experimentos v5 (mismo recetario y mismo presupuesto de 15,36 millones de muestras) para medir el efecto de DemInf frente a seleccion aleatoria, por ELO o por puntuacion en el exito final de la politica.
- Manipulacion bimanual en simulacion con robot YAM: desplegar la politica sobre las 10 tareas entrenadas en el simulador para estudiar el comportamiento de ensamblaje de cubos y bloques con dos brazos y tres camaras.
- Investigacion en aprendizaje por imitacion: servir como referencia de ajuste fino completo de pi05_base sobre un dataset de 12,7 millones de fotogramas a 30 Hz, con receta reproducible y commits fijados.
- Generacion de datos sinteticos de trayectorias: emplear los trozos de accion de 50 pasos como generador de rollouts para aumentar datasets de manipulacion o para inicializar otras politicas.
- Estudio de robustez sin aleatorizacion de dominio: al no haber domain randomization, el checkpoint permite analizar la brecha simulacion-real y el sobreajuste a condiciones visuales fijas.
- Benchmark interno de infraestructura: con 4,14 mil millones de parametros y 18,7 GB de pesos, sirve para validar pipelines de entrenamiento e inferencia en LeRobot con 8 H100 y batch global de 512.
- Analisis de fallos por tarea: las tareas con menor exito (Semantic Cube On Red Patch A Up con 13/20, Front Edge Cube Row y L Cube Arrangement con 15/20) permiten focalizar estudios de error y de sensibilidad a la consigna.

## Benchmarks y rendimiento

Evaluacion en simulacion con `training/evaluate_pi.py suite` sobre las 10 tareas entrenadas, 20 episodios por tarea con semillas fijas (900000001 en adelante, las mismas escenas para los ocho modelos del experimento), hasta 5.400 pasos, trozos de accion de 25 pasos y exito si la tarea se completa en cualquier momento.

| Tarea | Exitos |
|---|---|
| Cube Patch Placement | 20/20 |
| Front Edge Cube Row | 15/20 |
| Front To Back Cube Line | 17/20 |
| L Cube Arrangement | 15/20 |
| Letter Face Alignment | 16/20 |
| Red Cube In Front Of Blue Cube | 20/20 |
| Red Left Of Blue Placement | 20/20 |
| Semantic Cube On Red Patch A Up | 13/20 |
| Sequential Push Block to Target | 20/20 |
| Three Cube Wall Row | 20/20 |
| Total | 176/200 (88,0%; IC 95% de Wilson 83-92%) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje en la informacion disponible, ni comparaciones numericas con los otros siete modelos del experimento.

## Requisitos de hardware

- VRAM estimada para inferencia: los 4,14 mil millones de parametros en bf16 ocupan aproximadamente 8,3 GB solo en pesos; con activaciones y tres flujos de camara de 224×224 se recomienda al menos 16-24 GB de VRAM.
- GPU recomendadas: H100 o A100 para entrenamiento y evaluacion a gran escala; en inferencia, RTX 4090 (24 GB) es la opcion consumer mas segura.
- Cabe en GPU consumer de 24 GB en bf16; en tarjetas de 12-16 GB requeriria cuantizacion, que no esta documentada para este checkpoint.
- Opciones de despliegue: LeRobot 0.6.1 con el parche del repositorio (`tools/install_lerobot_patch.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento se realizo en 8 H100 con batch 64 por GPU y 30.000 pasos para 15,36 millones de muestras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_exp_deminf_1500 | 4.143.404.816 | no disponible | 88,0% (176/200) en 10 tareas simuladas | no disponible | Hugging Face, 88 descargas |
| pi05_telearms_v5_exp_random_1500 | mismos (misma receta) | no disponible | no disponible en la informacion | no disponible | mismo autor, experimento v5 |
| pi05_telearms_v5_exp_elo_1500 | mismos (misma receta) | no disponible | no disponible en la informacion | no disponible | mismo autor, experimento v5 |
| pi05_telearms_v5_exp_score_1500 | mismos (misma receta) | no disponible | no disponible en la informacion | no disponible | mismo autor, experimento v5 |

Los otros siete experimentos v5 se entrenaron con la misma receta y el mismo presupuesto de 15,36 millones de muestras, por lo que constituyen la comparativa natural; sus resultados numericos no se han publicado en la informacion disponible. Como alternativa externa cabe citar el modelo base `lerobot/pi05_base`, del que este checkpoint es un ajuste fino.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion con el robot YAM y sin aleatorizacion de dominio; no hay evidencia de transferencia a robot real ni a otras morfologias.
- Sin episodios de validacion reservados: no existe perdida de validacion y el 88,0% procede de las mismas tareas entrenadas, con posible sobreajuste a las escenas y semillas de evaluacion.
- El exito se define como completar la tarea en cualquier momento durante hasta 5.400 pasos, criterio mas laxo que una evaluacion por estado final.
- Las tareas con menor rendimiento (13/20 y 15/20) indican sensibilidad a la variante de consigna y a la geometria de la escena.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas y cobertura linguistica de las consignas no documentados.
- Riesgo de alucinacion en el sentido de generar trayectorias plausibles pero incorrectas ante escenas fuera de distribucion; no se han medido tasas de fallo fuera de las 10 tareas.
- Los pesos son la carpeta `pretrained_model/` del checkpoint, no un paquete listo para produccion; requiere LeRobot 0.6.1 con el parche del repositorio y cambios locales del autor.
- Repositorio de 18,7 GB y solo 88 descargas: ecosistema reducido y poca validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_deminf_1500
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-deminf-1500
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Codigo de entrenamiento y evaluacion: repositorio `helen9975/RoboEval-telearms`, rama `PI05_training`, commit `9dc9e9f` (no se dispone de URL directa en la informacion proporcionada)
- Referencia metodologica de DemInf: Hejna et al., 2025 (no se dispone de URL en la informacion proporcionada)
