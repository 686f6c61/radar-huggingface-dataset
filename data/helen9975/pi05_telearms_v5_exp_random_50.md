# helen9975/pi05_telearms_v5_exp_random_50

## Resumen

pi05_telearms_v5_exp_random_50 es un ajuste fino completo del modelo de robotica pi0.5 (π₀.₅, `lerobot/pi05_base`) publicado por el usuario helen9975. No es un modelo de lenguaje general, sino una politica visuomotora (vision-language-action, VLA) entrenada para controlar un robot bimanual YAM en diez tareas de manipulacion simuladas: colocacion de cubos, alineacion de letras, empuje secuencial de bloques y construccion de filas y muros. El modelo resuelve el problema de traducir instrucciones en lenguaje natural e imagenes de tres camaras en secuencias de acciones de 50 pasos.

El checkpoint final corresponde al paso 30.000 de entrenamiento, con un presupuesto fijo de 15,36 millones de muestras, sobre un dataset de 500 demostraciones simuladas (495.157 fotogramas a 30 Hz, tres camaras de 224×224). Forma parte de una familia de ocho experimentos v5 (Random-50/100/500/1000/1500, Elo-1500, Score-1500 y DemInf-1500) entrenados con la misma receta para comparar estrategias de seleccion de datos.

El modelo es relevante para investigadores en robotica que trabajan con LeRobot y quieran reproducir o comparar tecnicas de curacion de datos en politicas VLA. Su rendimiento declarado en simulacion es del 72,0% (144/200) en las diez tareas, con gran varianza entre tareas (desde 5/20 hasta 20/20). No esta pensado para uso comercial ni para despliegue fuera del entorno simulado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5: LLM + vision encoder + action expert |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 durante el entrenamiento; repo en safetensors) |
| Idiomas soportados | no disponible (instrucciones de tarea en ingles segun los prompts del dataset) |
| Licencia | no disponible |
| Formato de pesos | safetensors (directorio `pretrained_model/` de LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, una politica VLA que combina un modelo de lenguaje, un codificador visual y un "action expert" especializado en generar acciones. El ajuste fino es completo (LLM + vision + action expert) en bf16 con gradient checkpointing, sobre 8 GPU H100 en un solo nodo, batch de 64 por GPU (512 global) y 30.000 pasos, equivalentes a 15,36 millones de muestras. Se uso AdamW (β = 0,9 y 0,95, weight decay 0,01), LR pico de 1e-4 (2,5e-5 × sqrt(512/32)), 1.000 pasos de warmup y decaimiento coseno hasta 1e-5. La perdida de entrenamiento reciente reportada es 0,006.

Los datos provienen de `mliu48/telearms-yam-cube-v5-exp-random-50`: 500 demostraciones simuladas bimanuales de 10 tareas, 495.157 fotogramas a 30 Hz, tres camaras de 224×224, sin domain randomization. La seleccion de datos es la variable experimental: 50 demostraciones por tarea elegidas al azar entre todas las exitosas que tienen demo score y ELO de jugador calificado, con conjuntos anidados (Random-50 contenido en Random-100, etc.). No se reservaron episodios para validacion, por lo que no hay perdida de validacion. El entrenamiento emplea chunks de accion de 50 pasos y acciones relativas con pinzas absolutas, con variantes de prompt por tarea (`meta/task_prompt_variants.json`). El codigo corresponde a `helen9975/RoboEval-telearms` (rama `PI05_training`, commit `9dc9e9f`) con parches locales (protecciones NaN, correccion de logging PyAV, minimo configurable de episodios por tarea) y LeRobot 0.6.1 (`e40b58a8`) con el parche del repositorio.

## Capacidades

- Control visuomotor bimanual: genera acciones de robot a partir de tres vistas de camara de 224×224 y una instruccion de tarea.
- Generacion de chunks de accion de 50 pasos, con acciones relativas y pinzas absolutas.
- Ejecucion de diez tareas de manipulacion: colocacion de parches de cubos, filas y lineas de cubos, arreglos en L, alineacion de caras de letras, relaciones espaciales entre cubos (rojo delante/izquierda del azul), empuje secuencial de bloques y construccion de muros.
- Condicionamiento por prompt de tarea con variantes linguisticas (multiples formulaciones por tarea).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo ejecuta una tarea por episodio.
- Capacidades multilingues: no disponibles; los prompts del dataset estan en ingles.
- Capacidades especiales: ninguna declarada (sin vision general, audio ni modo thinking).

## Casos de uso

- Investigacion en curacion de datos para robotica: comparar este checkpoint Random-50 con los otros siete experimentos v5 (Random-100/500/1000/1500, Elo-1500, Score-1500, DemInf-1500) para medir el efecto del numero y la seleccion de demostraciones sobre la tasa de exito, usando las mismas semillas de evaluacion (900000001+).
- Reproduccion de experimentos VLA en simulacion: el checkpoint y la receta (LeRobot 0.6.1 con parche, 8×H100, 30.000 pasos) permiten replicar el entrenamiento y verificar la perdida final de 0,006.
- Evaluacion estandarizada de politicas bimanuales: el protocolo `training/evaluate_pi.py suite` con 20 episodios por tarea y hasta 5.400 pasos sirve como banco de pruebas para nuevas tecnicas de seleccion de datos.
- Estudio de tareas con alta y baja tasa de exito: tareas como "Red Cube In Front Of Blue Cube" (20/20) y "Three Cube Wall Row" (20/20) frente a "L Cube Arrangement" (5/20) permiten analizar donde falla la politica y que tipo de demostraciones adicionales ayudarian.
- Base para ajuste fino en nuevos entornos simulados: al ser un fine-tune completo de pi05_base, puede reutilizarse como inicializacion para otros datasets de manipulacion bimanual YAM, aunque requiere el mismo formato de tres camaras y chunks de 50 acciones.
- Docencia y divulgacion sobre VLA: sirve para ilustrar el flujo completo de LeRobot (dataset, entrenamiento, evaluacion en simulacion) con un caso reproducible y metricas publicadas.

## Benchmarks y rendimiento

Evaluacion en simulacion sobre las 10 tareas entrenadas, 20 episodios por tarea (semillas fijas 900000001+), hasta 5.400 pasos, chunks de 25 acciones; exito si la tarea se completa en algun momento. Total: 144/200 = 72,0% (intervalo de Wilson del 95%: 65-78%).

| Tarea | Exito |
|---|---|
| Cube Patch Placement | 19/20 |
| Front Edge Cube Row | 7/20 |
| Front To Back Cube Line | 15/20 |
| L Cube Arrangement | 5/20 |
| Letter Face Alignment | 13/20 |
| Red Cube In Front Of Blue Cube | 20/20 |
| Red Left Of Blue Placement | 19/20 |
| Semantic Cube On Red Patch A Up | 9/20 |
| Sequential Push Block to Target | 17/20 |
| Three Cube Wall Row | 20/20 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.143 millones de parametros, en bf16 los pesos ocupan aproximadamente 8,3 GB, a los que hay que sumar el estado de inferencia de LeRobot (camaras, buffers de accion) y el overhead del runtime.
- GPU recomendadas: el entrenamiento se realizo en 8×H100; para inferencia se requiere al menos una GPU con suficiente memoria para los pesos en bf16 (una RTX 4090 de 24 GB es un candidato razonable, aunque no esta confirmado en la model card).
- Cabe en GPU de consumo: probablemente si en tarjetas de 24 GB o mas en bf16; no confirmado por el autor.
- Opciones de despliegue: LeRobot 0.6.1 con el parche del repositorio (`tools/install_lerobot_patch.py`) y el codigo de `helen9975/RoboEval-telearms`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una politica VLA de robotica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_exp_random_50 | 4.143 M | no disponible | 72,0% (144/200) en 10 tareas simuladas | no disponible | Hugging Face (75 descargas) |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros experimentos v5 (Random-100/500/1000/1500, Elo-1500, Score-1500, DemInf-1500) | misma receta | no disponible | no disponible en la informacion | no disponible | Hugging Face (referenciados por el autor) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion: no hay evidencia de transferencia a un robot fisico ni de robustez ante cambios de iluminacion, textura o camara.
- Sin domain randomization: el modelo puede sobreajustar a las condiciones visuales del simulador.
- Sin episodios de validacion: no existe perdida de validacion ni garantia de generalizacion fuera de las semillas de evaluacion.
- Gran varianza entre tareas: del 25% (5/20) al 100% (20/20); tareas como "L Cube Arrangement" y "Front Edge Cube Row" son claramente debiles.
- Licencia no disponible: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no disponibles: los prompts del dataset estan en ingles; no se ha evaluado el modelo con instrucciones en castellano.
- Riesgo de alucinacion: no aplica en el sentido de texto generado, pero la politica puede ejecutar acciones incorrectas o quedar atascada en estados parciales.
- Sesgos conocidos: no documentados por el autor.
- Dependencia de un stack concreto (LeRobot 0.6.1 con parche, codigo en rama `PI05_training`): la reproducibilidad exige fijar versiones y commits.
- Repositorio de 18,7 GB: requiere espacio de almacenamiento considerable y descarga completa del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_random_50
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-random-50
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Codigo de entrenamiento y evaluacion: `helen9975/RoboEval-telearms`, rama `PI05_training`, commit `9dc9e9f`
- LeRobot 0.6.1: commit `e40b58a8`
