# helen9975/pi05_telearms_v5_exp_random_1000

## Resumen

pi05_telearms_v5_exp_random_1000 es un ajuste fino completo del modelo de robotica π₀.₅ (pi05_base) de Physical Intelligence, publicado por el usuario helen9975 en Hugging Face. Se trata de un modelo de politica visomotora (vision-language-action) entrenado para control bimanual de robots YAM en simulacion, orientado a la ejecucion de tareas de manipulacion de cubos y bloques sobre una mesa de trabajo. El modelo parte de la base preentrenada de π₀.₅ y se especializa mediante fine-tuning completo sobre un conjunto de 10.000 demostraciones simuladas.

El modelo resuelve el problema de generar acciones de robot a partir de observaciones visuales (tres camaras de 224×224) e instrucciones en lenguaje natural, produciendo chunks de 50 acciones a 30 Hz. Es relevante en el contexto de la investigacion en robotica porque forma parte de una familia de ocho experimentos (v5) entrenados con la misma receta y el mismo presupuesto de muestras (15,36 millones), lo que permite comparar estrategias de seleccion de datos (aleatoria, por ELO, por score, por diversidad de demostraciones).

Con 4.143.404.816 parametros (aproximadamente 4,14 mil millones), el modelo se distribuye en formato safetensors dentro de un repositorio de 18,7 GB. La model card reporta una tasa de exito del 87,5% en las 10 tareas entrenadas, evaluada en simulacion con 20 episodios por tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π₀.₅; transformer con experto de accion (no se detalla la configuracion interna en la informacion disponible) |
| Parametros totales | 4.143.404.816 (aproximadamente 4,14 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible (las instrucciones de tarea se gestionan via prompt variants, sin lista de idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model/` del checkpoint) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de π₀.₅ (`lerobot/pi05_base`), un modelo visomotoro que combina un backbone de lenguaje y vision con un experto de accion. El ajuste se realizo sobre las tres componentes (LLM, vision y experto de accion) en precision bf16 con gradient checkpointing. La salida son chunks de 50 acciones con acciones relativas y pinzas absolutas. El entrenamiento se ejecuto con LeRobot 0.6.1 (commit e40b58a8) mas un parche del repositorio, y el codigo de entrenamiento procede de `helen9975/RoboEval-telearms`, rama `PI05_training` (commit 9dc9e9f), con modificaciones locales (protecciones contra NaN, correccion de logging con PyAV para acelerar la carga de datos y configuracion de minimo de episodios por tarea).

El dataset de entrenamiento es `mliu48/telearms-yam-cube-v5-exp-random-1000` (revision 94fef4f3): 10.000 demostraciones simuladas bimanuales de 10 tareas, 9.488.515 frames a 30 Hz, tres camaras de 224×224 y sin domain randomization. La seleccion de datos fue aleatoria: 1.000 demostraciones por tarea extraidas de entre todas las exitosas que tuvieran demo score y ELO de jugador valorado; los conjuntos Random son anidados (Random-50 contenido en Random-100, etc., hasta Random-1500). El entrenamiento uso 8 GPU H100 en un nodo, batch 64 por GPU (global 512), 30.000 pasos (15,36 millones de muestras), AdamW (β = 0,9 y 0,95, weight decay 0,01), LR pico de 1e-4 (2,5e-5 × sqrt(512/32)), 1.000 pasos de warmup y decaimiento coseno hasta 1e-5. No se reservaron episodios para validacion, por lo que no existe validation loss. La perdida de entrenamiento reciente reportada es 0,023.

## Capacidades

- Generacion de acciones de robot bimanual a partir de observaciones visuales de tres camaras de 224×224 y una instruccion de tarea.
- Ejecucion de 10 tareas especificas de manipulacion de cubos y bloques: colocacion de parches, alineacion de lineas y filas de cubos, disposicion en L, alineacion de caras de letras, relaciones espaciales entre cubos de colores (rojo delante/izquierda de azul), colocacion semantica sobre parche y empuje secuencial de bloques.
- Produccion de chunks de accion de 50 pasos con acciones relativas y control absoluto de pinzas.
- Control a 30 Hz, adecuado para bucles de control de robot en simulacion.
- Soporte de variantes de prompt por tarea (`meta/task_prompt_variants.json`), lo que permite cierta variabilidad en la formulacion de instrucciones.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en seleccion de datos para robotica: el modelo es uno de ocho experimentos con el mismo presupuesto de entrenamiento, lo que permite comparar directamente el efecto de la estrategia de seleccion (aleatoria frente a ELO, score o diversidad) sobre la tasa de exito.
- Evaluacion de politicas bimanuales en simulacion: sirve como referencia para medir el rendimiento de un fine-tune completo de π₀.₅ sobre el benchmark de 10 tareas del dataset telearms-yam-cube-v5.
- Desarrollo de pipelines de manipulacion de cubos: las tareas de alineacion, apilado y empuje son representativas de operaciones pick-and-place y de ordenacion que se pueden reproducir en entornos simulados antes de transferir a hardware.
- Estudio de relaciones espaciales y semanticas: las tareas "Red Cube In Front Of Blue Cube", "Red Left Of Blue Placement" y "Semantic Cube On Red Patch A Up" permiten analizar como el modelo maneja referencias espaciales y atributos de color en instrucciones.
- Base para fine-tuning posterior: al ser un checkpoint completo en safetensors con la receta documentada, se puede reutilizar como punto de partida para nuevas tareas o para experimentar con otras selecciones de datos.
- Validacion de infraestructura de entrenamiento: la receta (8×H100, batch global 512, AdamW con LR escalado, gradient checkpointing) y los parches documentados sirven como referencia para reproducir entrenamientos de VLA a esa escala.
- Analisis de robustez y limites: la ausencia de domain randomization y de episodios de validacion lo convierte en un caso de estudio util para medir sobreajuste y generalizacion en simulacion.

## Benchmarks y rendimiento

Evaluacion en simulacion con `training/evaluate_pi.py suite` sobre las 10 tareas entrenadas, 20 episodios por tarea con semillas fijas (900000001+), hasta 5.400 pasos, chunks de 25 acciones y exito si la tarea se completa en cualquier momento.

| Metrica | Resultado |
|---|---|
| Exito global | 175/200 = 87,5% (intervalo de Wilson al 95%: 82-91%) |
| Cube Patch Placement | 19/20 |
| Front Edge Cube Row | 17/20 |
| Front To Back Cube Line | 18/20 |
| L Cube Arrangement | 16/20 |
| Letter Face Alignment | 14/20 |
| Red Cube In Front Of Blue Cube | 20/20 |
| Red Left Of Blue Placement | 20/20 |
| Semantic Cube On Red Patch A Up | 13/20 |
| Sequential Push Block to Target | 19/20 |
| Three Cube Wall Row | 19/20 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 4,14 mil millones de parametros, en bf16 los pesos ocupan aproximadamente 8,3 GB; en fp32, unos 16,6 GB. A ello hay que sumar el estado de inferencia y los buffers de las tres camaras de 224×224, por lo que se recomienda al menos 16 GB de VRAM en bf16.
- GPU recomendadas: el entrenamiento se realizo en 8×H100. Para inferencia, una GPU con 24 GB o mas (RTX 4090, L40S, A100) es una opcion razonable; no se documentan requisitos oficiales.
- Cabe en GPU de consumo: probablemente si en RTX 4090 (24 GB) en bf16, aunque no esta verificado en la informacion disponible.
- Opciones de despliegue: LeRobot 0.6.1 con el parche del repositorio; el modelo se carga desde la carpeta `pretrained_model/`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que ademas no son el marco habitual para modelos VLA.
- Latencia y throughput: no disponibles. El control opera a 30 Hz con chunks de 50 acciones, pero no se reportan tiempos de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_exp_random_1000 | 4,14 mil millones | no disponible | 87,5% en 10 tareas (simulacion) | no disponible | Hugging Face |
| pi05_base (lerobot/pi05_base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Otros runs v5 (Random-50/100/500/1500, Elo-1500, Score-1500, DemInf-1500) | misma receta y presupuesto | no disponible | no disponible en la informacion | no disponible | Hugging Face (mismo autor) |

La comparacion mas directa es con los otros siete runs de la familia v5, entrenados con la misma receta y el mismo presupuesto de 15,36 millones de muestras; sin embargo, no se han proporcionado sus resultados en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion y sin domain randomization: la transferencia a robots reales no esta demostrada y probablemente requiera ajuste adicional.
- Solo cubre 10 tareas concretas de manipulacion de cubos y bloques; no es un modelo generalista fuera de ese dominio.
- No se reservaron episodios de validacion, por lo que no hay validation loss ni estimacion independiente del sobreajuste.
- La evaluacion usa escenas fijas con semillas concretas (900000001+), lo que limita la generalizacion de la tasa de exito reportada.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- No se documentan sesgos, riesgos de alucinacion ni comportamiento multilingue; el modelo genera acciones, no texto libre, por lo que los riesgos tipicos de LLM no aplican de la misma forma.
- El repositorio ocupa 18,7 GB, lo que exige espacio en disco y ancho de banda considerables para su descarga.
- Depende de LeRobot 0.6.1 y de un parche especifico del repositorio; versiones distintas pueden no ser compatibles.
- El numero de descargas (64) y de likes (0) es bajo, lo que sugiere poca validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_random_1000
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-random-1000
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Codigo de entrenamiento: `helen9975/RoboEval-telearms`, rama `PI05_training`, commit `9dc9e9f` (no se proporciona URL directa en la informacion disponible)
- LeRobot 0.6.1: commit `e40b58a8` (no se proporciona URL directa en la informacion disponible)
