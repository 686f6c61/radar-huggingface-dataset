# helen9975/pi05_telearms_v5_exp_score_1500

## Resumen

pi05_telearms_v5_exp_score_1500 es un fine-tune completo del modelo fundacional de robotica π₀.₅ (pi05_base) de Physical Intelligence, adaptado por el autor helen9975 al dominio concreto de manipulacion bimanual con robots YAM en simulacion. El modelo parte de los pesos de `lerobot/pi05_base` y se entrena sobre un dataset de 15.000 demostraciones simuladas repartidas en 10 tareas de ensamblaje y colocacion de cubos, con tres camaras de 224×224 a 30 Hz y sin aleatorizacion de dominio. El resultado es una politica visuomotora capaz de ejecutar instrucciones en lenguaje natural sobre un par de brazos YAM.

El checkpoint publicado corresponde al paso 30.000 de entrenamiento (15,36 millones de muestras vistas) y emplea la arquitectura completa de π₀.₅: un backbone de lenguaje y vision junto con un "action expert" especializado que genera trozos de accion (action chunks) de 50 pasos. Con 4.143 millones de parametros, el modelo se distribuye en formato safetensors y se carga mediante la libreria LeRobot, lo que lo integra directamente en el ecosistema de entrenamiento y evaluacion de Hugging Face para robotica.

Su relevancia es doble: por un lado demuestra un flujo de fine-tuning completo de un modelo fundacional de robotica sobre hardware simulado bimanual; por otro, forma parte de una familia controlada de ocho experimentos (Random-50/100/500/1000/1500, Elo-1500, Score-1500, DemInf-1500) entrenados con la misma receta y el mismo presupuesto de muestras, lo que permite comparar estrategias de seleccion de datos. En evaluacion en simulacion sobre las 10 tareas entrenadas alcanza un 91,5% de exito (183/200 episodios).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ (pi05_base); backbone vision-lenguaje mas action expert con generacion de action chunks |
| Parametros totales | 4.143.404.816 (4,14 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento y checkpoint en bf16) |
| Idiomas soportados | no disponible (prompts de tarea en lenguaje natural; idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | safetensors (directorio `pretrained_model/` del checkpoint, cargable con LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π₀.₅, un VLA que combina un modelo vision-lenguaje con un modulo experto en acciones que predice secuencias de comandos motores. En este fine-tune se actualizan todos los componentes (LLM, vision y action expert) en precision bf16 con gradient checkpointing. La salida son chunks de 50 acciones, con acciones relativas y pinzas absolutas, lo que es habitual en politicas de manipulacion para reducir el error acumulado y estabilizar el control.

El entrenamiento usa 15.000 demostraciones simuladas de 10 tareas (9.115.598 frames a 30 Hz, tres camaras de 224×224, sin domain randomization) del dataset `mliu48/telearms-yam-cube-v5-exp-score-1500`. La seleccion de datos toma 1.500 demostraciones por tarea de la banda de alta proficiency segun demo score, dentro de las demostraciones exitosas con score y ELO de jugador. Se entreno con 8 GPU H100 (1 nodo), batch 64 por GPU (global 512), AdamW (β 0,9/0,95, weight decay 0,01), LR pico 1e-4 con warmup de 1.000 pasos y decaimiento coseno hasta 1e-5 en 30.000 pasos. No se reservaron episodios de validacion, por lo que no hay validation loss; la perdida de entrenamiento reciente es 0,018. Se usaron variantes de prompt por tarea (`meta/task_prompt_variants.json`).

## Capacidades

- Generacion de acciones motoras bimanuales para robots YAM a partir de observaciones visuales (tres camaras 224×224) e instrucciones de tarea en lenguaje natural.
- Ejecucion de 10 tareas simuladas de manipulacion: colocacion de cubos, alineacion de caras de letras, formacion de lineas y muros de cubos, empuje secuencial hacia un objetivo y colocacion semantica relativa (rojo delante/izquierda de azul).
- Prediccion de action chunks de 50 pasos con acciones relativas y pinzas absolutas.
- Seguimiento de instrucciones mediante variantes de prompt por tarea.
- Operacion en simulacion con escenas fijas por semilla para evaluacion reproducible.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito; el modelo esta especializado en control visuomotor.

## Casos de uso

- Evaluacion comparativa de estrategias de seleccion de datos: al formar parte de una familia de ocho runs con el mismo presupuesto (15,36M muestras), permite medir el impacto de seleccionar demostraciones por score, ELO, aleatorio o por diversidad en el exito final.
- Investigacion en manipulacion bimanual simulada: sirve como politica de referencia para tareas de ensamblaje y colocacion con dos brazos YAM, comparando recetas de fine-tuning sobre π₀.₅.
- Generacion de datos sinteticos de politica: al ejecutarse en simulacion con escenas fijas, puede producir trayectorias etiquetadas para aumentar datasets o entrenar modelos de recompensa.
- Prototipado de pipelines de robotica con LeRobot: el checkpoint se carga directamente en LeRobot 0.6.1, lo que facilita integrarlo en flujos de entrenamiento, evaluacion (`training/evaluate_pi.py suite`) y despliegue simulado.
- Estudio de robustez y generalizacion: al no usar domain randomization, es util para analizar como se comporta una politica entrenada en escenas limpias ante variaciones controladas de iluminacion, textura o posicion.
- Benchmark interno de tareas de cubos: las 10 tareas con semillas fijas (900000001+) permiten comparar modelos de forma reproducible con 20 episodios por tarea.
- Base para fine-tuning posterior en hardware real: al partir de π₀.₅ y estar entrenado en tareas de cubos, puede servir de inicializacion para adaptaciones con datos reales de brazos YAM.

## Benchmarks y rendimiento

Evaluacion en simulacion con `training/evaluate_pi.py suite` sobre las 10 tareas entrenadas, 20 episodios por tarea con semillas fijas (900000001+), hasta 5.400 pasos, chunks de 25 acciones, exito si la tarea se completa en cualquier momento.

| Tarea | Exito |
|---|---|
| Cube Patch Placement | 20/20 |
| Front Edge Cube Row | 15/20 |
| Front To Back Cube Line | 17/20 |
| L Cube Arrangement | 17/20 |
| Letter Face Alignment | 20/20 |
| Red Cube In Front Of Blue Cube | 20/20 |
| Red Left Of Blue Placement | 20/20 |
| Semantic Cube On Red Patch A Up | 16/20 |
| Sequential Push Block to Target | 19/20 |
| Three Cube Wall Row | 19/20 |
| **Total** | **183/200 = 91,5%** (intervalo de Wilson 95%: 87-95%) |

Perdida de entrenamiento reciente: 0,018. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es una politica de robotica y no un LLM de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,14 mil millones de parametros, en bf16 los pesos ocupan aproximadamente 8,3 GB; en fp32 unos 16,6 GB. A ello hay que sumar el estado de inferencia (activaciones, buffers de vision y del action expert), por lo que se recomienda al menos 16-24 GB de VRAM en bf16.
- GPU recomendadas: H100 o A100 para entrenamiento y evaluacion a gran escala (el autor uso 8×H100); para inferencia, una RTX 4090 (24 GB) o una A6000 (48 GB) son suficientes en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) en bf16; en GPUs de 12-16 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: LeRobot 0.6.1 (con el parche del repositorio, `tools/install_lerobot_patch.py`) es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican directamente a una politica VLA.
- Latencia y throughput: no disponibles. El entrenamiento uso batch 64 por GPU con 8×H100, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_exp_score_1500 | 4,14 mil M | no disponible | VLA bimanual YAM simulado, 10 tareas | no disponible | Hugging Face (LeRobot) |
| lerobot/pi05_base | no disponible en la informacion | no disponible | VLA fundacional π₀.₅ | no disponible | Hugging Face (LeRobot) |
| Otros runs v5 (Random-50/100/500/1000/1500, Elo-1500, DemInf-1500) | misma receta | no disponible | Misma arquitectura y presupuesto, distinta seleccion de datos | no disponible | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada; la comparacion mas directa es con el modelo base π₀.₅ y con los otros siete runs de la misma familia experimental.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion y sin domain randomization: el rendimiento en hardware real o ante cambios de iluminacion, textura o camara no esta garantizado.
- Especializado en 10 tareas concretas de cubos con robots YAM bimanuales; no es un modelo de proposito general ni un LLM conversacional.
- No se reservaron episodios de validacion, por lo que no hay validation loss ni estimacion de generalizacion fuera de las escenas evaluadas.
- El exito se mide como "tarea completada en cualquier momento" hasta 5.400 pasos, criterio laxo que puede sobreestimar la calidad de la politica frente a metricas mas estrictas.
- Riesgo de sobreajuste a las variantes de prompt por tarea (`meta/task_prompt_variants.json`); instrucciones fuera de ese conjunto pueden degradar el comportamiento.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion de los pesos.
- Idiomas soportados no disponibles; los prompts de tarea estan en el dataset y su idioma no se especifica.
- No se documentan sesgos, riesgos de alucinacion en el sentido de LLM, ni cuantizaciones probadas; al ser una politica motora, el riesgo principal es de seguridad fisica si se despliega en robots reales sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_score_1500
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-score-1500
- Modelo base π₀.₅: https://huggingface.co/lerobot/pi05_base
- Codigo de entrenamiento y evaluacion: repositorio `helen9975/RoboEval-telearms`, rama `PI05_training` en el commit `9dc9e9f`
- Libreria LeRobot 0.6.1 (commit `e40b58a8`): https://github.com/huggingface/lerobot
