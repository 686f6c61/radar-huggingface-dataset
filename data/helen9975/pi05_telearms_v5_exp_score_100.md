# helen9975/pi05_telearms_v5_exp_score_100

## Resumen

`pi05_telearms_v5_exp_score_100` es un checkpoint de ajuste fino completo del modelo de robotica pi0.5 (`lerobot/pi05_base`), desarrollado por el usuario helen9975 dentro de la familia de experimentos RoboEval-telearms. El modelo se ha entrenado sobre el conjunto de datos `mliu48/telearms-yam-cube-v5-exp-score-100`, compuesto por 1.000 demostraciones simuladas de manipulacion bimanual con robots YAM repartidas en 10 tareas, lo que suma 610.411 fotogramas a 30 Hz con tres camaras de 224x224 por episodio.

Se trata de un modelo de politica visuomotora (vision-language-action) que, dada una instruccion de tarea y observaciones visuales, predice secuencias de acciones de 50 pasos para controlar dos brazos roboticos. Su relevancia radica en que forma parte de una serie controlada de experimentos de escalado de datos (selecciones Random, Elo y Score con 50, 100, 500, 1.000 y 1.500 demostraciones por tarea, todas con el mismo presupuesto de 15,36 millones de muestras), lo que permite comparar el efecto de la seleccion de datos sobre el rendimiento de una politica pi0.5.

El checkpoint corresponde al paso 30.000 del entrenamiento y cuenta con 4.143.404.816 parametros en pesos completos (aproximadamente 4,14 mil millones), almacenados en formato safetensors con un tamano de repositorio de 9,4 GB. La licencia y los idiomas soportados no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (pi0.5, `lerobot/pi05_base`), ajuste fino completo de LLM + vision + action expert |
| Parametros totales | 4.143.404.816 (4,14 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 9,4 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `lerobot/pi05_base`, una politica vision-language-action que combina un modelo de lenguaje, un codificador visual y un modulo experto de acciones. El ajuste fino entrena simultaneamente los tres componentes (LLM, vision y action expert) en precision bf16 con gradient checkpointing. Las acciones se representan como fragmentos de 50 pasos con acciones relativas y pinzas en valores absolutos. El entrenamiento se realizo con AdamW (beta = 0,9 y 0,95, weight decay 0,01), LR pico de 1e-4 (2,5e-5 x sqrt(512/32)), 1.000 pasos de warmup y decaimiento coseno hasta 1e-5 en 30.000 pasos.

Los datos de entrenamiento provienen del dataset `mliu48/telearms-yam-cube-v5-exp-score-100` (revision `67990bf7`): 1.000 demostraciones simuladas bimanuales YAM de 10 tareas, 610.411 fotogramas a 30 Hz, tres camaras de 224x224 y sin domain randomization. La seleccion Score-100 toma las primeras 100 demostraciones de cada tarea del conjunto Score-1500 en orden UUID (aleatorio). El entrenamiento uso 8 GPU H100 en un nodo, batch 64 por GPU (global 512), durante 30.000 pasos equivalentes a 15,36 millones de muestras. No se reservaron episodios de validacion, por lo que no existe perdida de validacion. La perdida de entrenamiento reciente reportada es 0,004.

## Capacidades

- Generacion de acciones roboticas bimanuales a partir de instrucciones de tarea y observaciones visuales de tres camaras.
- Control de manipulacion de cubos en simulacion con robots YAM (tarea `telearms-yam-cube`).
- Prediccion de fragmentos de accion de 50 pasos con acciones relativas y pinzas absolutas.
- Procesamiento de observaciones visuales de 224x224 en tres vistas simultaneas.
- Soporte de variantes de prompt por tarea (`meta/task_prompt_variants.json`).
- Capacidades de tool calling, agentes multi-paso, razonamiento general, codigo o matematicas: no disponibles en la informacion proporcionada (el modelo esta especializado en control roboticо).
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion comparativa de seleccion de datos: el checkpoint se usa como referencia dentro de la serie v5 (selecciones Random, Elo y Score con 50/100/500/1.000/1.500 demostraciones) para medir como afecta la seleccion de demostraciones de alta proficiencia al rendimiento de la politica bajo un presupuesto fijo de 15,36 millones de muestras.
- Investigacion en aprendizaje por imitacion bimanual: sirve como punto de partida para reproducir el ajuste fino de pi0.5 sobre tareas de manipulacion con dos brazos YAM y estudiar la transferencia entre tareas del dataset telearms.
- Desarrollo de politicas de manipulacion de cubos en simulacion: el modelo puede desplegarse en el entorno simulado telearms para ejecutar las 10 tareas de manipulacion de cubos con las instrucciones correspondientes.
- Linea base para tecnicas de seleccion de datos: al estar entrenado con las 100 demostraciones de mayor puntuacion por tarea, permite comparar contra selecciones aleatorias o basadas en ELO en experimentos de curacion de datasets roboticos.
- Estudio de estabilidad de entrenamiento: el checkpoint incorpora correcciones locales (guardas NaN, correccion de logging con PyAV) que lo hacen util como referencia reproducible para recetas de ajuste fino a gran escala en LeRobot 0.6.1.
- Evaluacion de politicas visuomotoras con multiples camaras: sirve para analizar el uso de tres vistas de 224x224 en tareas bimanuales donde la oclusion es relevante.
- Integracion en pipelines de investigacion con LeRobot: al estar en formato safetensors y libreria lerobot, puede cargarse directamente en scripts de evaluacion y despliegue del ecosistema LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo aun no ha sido evaluado en simulacion ("Evaluation: not yet evaluated in simulation"). El unico dato de rendimiento reportado es la perdida de entrenamiento reciente de 0,004.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,14 mil millones de parametros en bf16, el peso ronda los 8,3 GB, por lo que se estima un consumo de VRAM en torno a 10-16 GB segun el tamano de lote y las observaciones visuales (estimacion propia, no reportada por el autor).
- GPU de entrenamiento utilizadas: 8 x H100 en un nodo, batch 64 por GPU (global 512), bf16 con gradient checkpointing.
- GPU recomendadas para inferencia: no disponible; por tamano, cabria en GPU consumer de gama alta (RTX 4090 de 24 GB) en bf16, aunque no hay confirmacion del autor.
- Opciones de despliegue: libreria LeRobot (0.6.1 con parche del repositorio), formato safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una politica VLA).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_exp_score_100 | 4,14 mil millones | no disponible | sin evaluar en simulacion | no disponible | Hugging Face (lerobot) |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face (lerobot) |
| Otros checkpoints de la serie v5 (Random/Elo/Score 50-1500) | 4,14 mil millones (misma receta) | no disponible | no disponible | no disponible | Hugging Face (misma autora) |

La comparativa se limita a la familia pi0.5 y a los demas checkpoints de la serie de escalado de datos v5, que comparten receta y presupuesto de 15,36 millones de muestras. No se dispone de datos de benchmarks para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- El modelo no ha sido evaluado en simulacion, por lo que no existe evidencia publicada de su rendimiento real en las tareas de manipulacion.
- No se reservaron episodios de validacion durante el entrenamiento, lo que impide medir sobreajuste o generalizacion a traves de perdida de validacion.
- El dataset de entrenamiento no usa domain randomization, por lo que la transferencia a condiciones visuales o fisicas distintas de las de simulacion es incierta.
- El modelo esta especializado en un unico entorno simulado (telearms-yam-cube) y en 10 tareas concretas; no es un modelo de proposito general.
- La licencia no esta declarada, por lo que no puede asumirse su uso comercial sin consultar al autor.
- Los idiomas soportados no estan declarados.
- El checkpoint corresponde a un experimento de investigacion (paso 30.000 de una serie de escalado de datos) y no a un modelo listo para produccion.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada; al tratarse de una politica de control, el riesgo principal es la ejecucion de acciones incorrectas en el entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_score_100
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-score-100
- Dataset Score-1500: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-score-1500
- Modelo base: `lerobot/pi05_base` (https://huggingface.co/lerobot/pi05_base)
- Repositorio de codigo: `helen9975/RoboEval-telearms`, rama `PI05_training` @ `9dc9e9f`
- Libreria LeRobot 0.6.1 @ `e40b58a8`
