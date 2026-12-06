# helen9975/pi05_telearms_v5_exp_random_100

## Resumen

pi05_telearms_v5_exp_random_100 es un ajuste fino completo del modelo fundacional de robotica π₀.₅ (`lerobot/pi05_base`) realizado por el usuario helen9975 sobre el conjunto de datos `mliu48/telearms-yam-cube-v5-exp-random-100`. Se trata de una politica visomotora bimanual entrenada para controlar un brazo robotico YAM en tareas de manipulacion de cubos simuladas, no de un modelo de lenguaje de proposito general. El checkpoint publicado corresponde al paso 30.000 de entrenamiento y contiene 4.143.404.816 parametros en formato safetensors.

El modelo resuelve el problema de mapear observaciones visuales (tres camaras de 224×224 a 30 Hz) y una instruccion de tarea a una secuencia de acciones de 50 pasos con pinzas absolutas y acciones relativas. Forma parte de una familia de ocho experimentos v5 (Random-50/100/500/1000/1500, Elo-1500, Score-1500, DemInf-1500) entrenados con la misma receta y el mismo presupuesto de 15,36 millones de muestras, lo que permite comparar estrategias de seleccion de datos de demostracion.

Su relevancia es metodologica: aisla el efecto de la seleccion aleatoria de 100 demostraciones por tarea frente a selecciones basadas en ELO, score o influencia de datos, sobre un total de 1.000 demostraciones simuladas y 962.999 fotogramas. El resultado reportado es de 168/200 episodios exitosos (84,0%) en simulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π₀.₅ (policy visomotora transformer con experto de accion, fine-tune completo de `lerobot/pi05_base`) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de observacion multi-camara; chunks de accion de 50 pasos en entrenamiento, 25 en evaluacion) |
| Tipos de cuantizacion | no disponible (entrenado y publicado en bf16) |
| Idiomas soportados | no disponibles (instrucciones de tarea en el dataset; idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model/` del checkpoint) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (LLM + vision + experto de accion) de π₀.₅, la politica visomotora de LeRobot, sobre el dataset `mliu48/telearms-yam-cube-v5-exp-random-100` (revision `8960f720`). El dataset contiene 1.000 demostraciones bimanuales simuladas de 10 tareas, 962.999 fotogramas a 30 Hz y tres camaras de 224×224, sin domain randomization. La seleccion de datos tomo 100 demostraciones por tarea muestreadas al azar entre todas las demostraciones exitosas con demo score y ELO de jugador valorado; los conjuntos Random son anidados (Random-50 ⊂ Random-100 ⊂ ... ⊂ Random-1500).

El entrenamiento se ejecuto con 8 × H100 en un nodo, batch de 64 por GPU (global 512), 30.000 pasos equivalentes a 15,36 millones de muestras, AdamW (β = 0,9/0,95, weight decay 0,01), LR pico de 1e-4 (2,5e-5 × sqrt(512/32)), 1.000 pasos de warmup y decaimiento coseno hasta 1e-5. Se uso bf16 con gradient checkpointing, variantes de prompt por tarea (`meta/task_prompt_variants.json`), chunks de accion de 50 pasos, acciones relativas con pinzas absolutas y no se reservaron episodios de validacion, por lo que no existe validation loss. La perdida de entrenamiento reciente reportada es 0,008. El codigo corresponde a `helen9975/RoboEval-telearms` rama `PI05_training` @ `9dc9e9f` con cambios locales (guardas NaN, correccion de logging PyAV para acelerar la carga de datos, minimo configurable de episodios por tarea) y LeRobot 0.6.1 @ `e40b58a8` con el parche del repositorio.

## Capacidades

- Generacion de secuencias de accion para control bimanual de un robot YAM en simulacion.
- Percepcion visomotora a partir de tres camaras de 224×224 (no es un modelo de vision general).
- Ejecucion de 10 tareas de manipulacion de cubos: colocacion de parches, filas y lineas de cubos, arreglos en L, alineacion de caras con letras, relaciones espaciales rojo/azul, apilado semantico sobre parche, empuje secuencial a objetivo y construccion de muro de tres cubos.
- Condicionamiento por instruccion de tarea mediante variantes de prompt definidas en el dataset.
- Acciones relativas con pinzas absolutas en chunks de 50 pasos (25 en evaluacion).
- No dispone de tool calling, function calling, razonamiento multi-paso simbolico, capacidades multilingues ni modo thinking; es una politica de robotica, no un asistente conversacional.

## Casos de uso

- Evaluacion comparativa de seleccion de datos: sirve como brazo "Random-100" de la familia v5 para medir si la seleccion aleatoria de demostraciones iguala o supera a selecciones basadas en ELO, score o influencia, con el mismo presupuesto de 15,36 millones de muestras.
- Investigacion en aprendizaje por imitacion bimanual: permite reproducir el pipeline de fine-tune completo de π₀.₅ sobre 962.999 fotogramas y analizar la perdida de entrenamiento (0,008) frente al exito en simulacion.
- Desarrollo de politicas para manipulacion de cubos: el checkpoint puede desplegarse en el simulador de telearms para generar trayectorias en las 10 tareas entrenadas y estudiar los modos de fallo por tarea (por ejemplo, 10/20 en Front Edge Cube Row frente a 20/20 en Cube Patch Placement).
- Base para experimentos de ablation: al compartir receta y presupuesto con los otros siete runs v5, se puede usar como inicializacion o referencia para estudiar el efecto de aumentar el numero de demostraciones (Random-500, -1000, -1500).
- Analisis de robustez sin domain randomization: util para cuantificar la brecha entre simulacion y realidad antes de invertir en tecnicas de aleatorizacion de dominio.
- Docencia y prototipado en robotica: integrable con LeRobot 0.6.1 para cargar el checkpoint y ejecutar `training/evaluate_pi.py suite` con semillas fijas (900000001+), facilitando la replicacion de resultados.

## Benchmarks y rendimiento

Evaluacion en simulacion con `training/evaluate_pi.py suite`, 20 episodios por tarea con semillas fijas compartidas por los ocho modelos v5, hasta 5.400 pasos, chunks de accion de 25 pasos y exito si la tarea se completa en cualquier momento.

| Tarea | Exitos |
|---|---|
| Cube Patch Placement | 20/20 |
| Front Edge Cube Row | 10/20 |
| Front To Back Cube Line | 19/20 |
| L Cube Arrangement | 13/20 |
| Letter Face Alignment | 17/20 |
| Red Cube In Front Of Blue Cube | 20/20 |
| Red Left Of Blue Placement | 20/20 |
| Semantic Cube On Red Patch A Up | 12/20 |
| Sequential Push Block to Target | 18/20 |
| Three Cube Wall Row | 19/20 |
| Total | 168/200 = 84,0% (IC 95% Wilson 78-88%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.143 millones de parametros en bf16 el peso ronda los 8,3 GB, por lo que se requiere margen adicional para activaciones y las tres camaras de 224×224.
- GPU recomendadas: el entrenamiento se realizo con 8 × H100 (un nodo); para inferencia se recomienda H100 o A100 por coherencia con el entorno de entrenamiento.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 24 GB o mas (RTX 4090, RTX 3090) en bf16, aunque no se ha publicado una medicion oficial.
- Opciones de despliegue: LeRobot 0.6.1 con el parche del repositorio (`tools/install_lerobot_patch.py`) y el script `training/evaluate_pi.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito en simulacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_exp_random_100 | 4.143 M | no disponible | 84,0% (168/200) | no disponible | Hugging Face, 71 descargas |
| pi05_telearms_v5_exp_random_50 | no disponible | no disponible | no disponible en la informacion | no disponible | mismo autor, familia v5 |
| pi05_telearms_v5_exp_random_500 | no disponible | no disponible | no disponible en la informacion | no disponible | mismo autor, familia v5 |
| pi05_telearms_v5_exp_elo_1500 | no disponible | no disponible | no disponible en la informacion | no disponible | mismo autor, familia v5 |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

La comparacion cuantitativa con los otros siete runs v5 no esta publicada en la informacion disponible; solo se confirma que comparten receta y presupuesto de 15,36 millones de muestras, lo que hace la comparacion directa metodologicamente valida.

## Limitaciones y advertencias

- Modelo de robotica, no de lenguaje: no debe evaluarse con benchmarks de NLP ni usarse para generacion de texto, codigo o matematicas.
- Entrenado exclusivamente en simulacion y sin domain randomization, por lo que la transferencia a un robot fisico no esta validada y probablemente sea limitada.
- Sin episodios de validacion reservados: no existe validation loss y el riesgo de sobreajuste a las tareas y escenas de entrenamiento no se ha cuantificado.
- Rendimiento desigual por tarea: Front Edge Cube Row (10/20) y Semantic Cube On Red Patch A Up (12/20) muestran una fiabilidad claramente inferior al resto.
- El intervalo de confianza del 84,0% (78-88%) se basa en 200 episodios con semillas fijas; la varianza fuera de esas escenas no esta caracterizada.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion de los pesos.
- Idiomas no disponibles: las instrucciones de tarea estan definidas en el dataset y no se documenta soporte multilingue.
- Sesgos conocidos: no documentados en la informacion disponible; al estar restringido a un simulador y a 10 tareas, cualquier sesgo estaria ligado a la distribucion de escenas y objetos del dataset.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de acciones incoherentes o fallidas fuera de la distribucion de entrenamiento.
- El checkpoint corresponde al paso 30.000 con perdida 0,008; no se ha publicado una curva de evaluacion por paso que permita descartar sobreajuste tardio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_random_100
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-random-100
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Repositorio de codigo: `helen9975/RoboEval-telearms`, rama `PI05_training` @ `9dc9e9f` (sin URL publica en la informacion disponible)
- LeRobot 0.6.1 @ `e40b58a8` con parche del repositorio (`tools/install_lerobot_patch.py`)
- Paper, blog o demo: no disponibles en la informacion proporcionada
