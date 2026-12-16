# helen9975/pi05_telearms_v5_exp_score_50

## Resumen

`pi05_telearms_v5_exp_score_50` es un checkpoint de ajuste fino completo del modelo fundacional de robotica π₀.₅ (`lerobot/pi05_base`), publicado por el usuario `helen9975` en Hugging Face. Se trata de una politica visuomotora para manipulacion bimanual entrenada sobre el conjunto `mliu48/telearms-yam-cube-v5-exp-score-50`, compuesto por 500 demostraciones simuladas de 10 tareas con robots YAM bimanuales, 309.306 fotogramas a 30 Hz y tres camaras de 224×224 por paso.

El modelo resuelve el problema de generar acciones motoras de 50 pasos (chunks de accion) a partir de observaciones visuales y de una instruccion de tarea, con acciones relativas y pinzas absolutas. Su relevancia radica en que forma parte de una familia de experimentos de escalado de datos (selecciones Random, Elo y Score con 50, 100, 500, 1000 y 1500 demostraciones por tarea) entrenados con la misma receta y el mismo presupuesto de 15,36 millones de muestras, lo que permite comparar el efecto de la seleccion de datos.

El checkpoint corresponde al paso 30.000 de entrenamiento y, segun la model card, todavia no ha sido evaluado en simulacion. El repositorio ocupa 9,4 GB y los pesos suman 4.143.404.816 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π₀.₅ (modelo fundacional de robotica de LeRobot: LLM + codificador visual + experto de acciones) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del checkpoint base `lerobot/pi05_base`, que combina un modelo de lenguaje, un codificador de vision y un experto de acciones. El ajuste fino actualiza los tres componentes (LLM, vision y experto de acciones) en precision bf16 con gradient checkpointing. La salida son chunks de 50 acciones con acciones relativas y pinzas absolutas, y se usan variantes de prompt por tarea definidas en `meta/task_prompt_variants.json`.

El entrenamiento se realizo sobre 500 demostraciones simuladas bimanuales YAM de 10 tareas (309.306 fotogramas a 30 Hz, tres camaras de 224×224, sin aleatorizacion de dominio). La seleccion Score-50 toma las primeras 50 demostraciones de cada tarea del conjunto Score-1500 en orden UUID, que es aleatorio; Score-1500 muestrea 1.500 demostraciones por tarea de la banda de alta proficiencia, con puntuacion de demostracion y ELO de jugador. Se ejecuto en 8 × H100 (un nodo), batch 64 por GPU (global 512), 30.000 pasos equivalentes a 15,36 millones de muestras, con AdamW (β = 0,9 y 0,95, weight decay 0,01), LR pico de 1e-4, 1.000 pasos de warmup y decaimiento coseno hasta 1e-5. La perdida de entrenamiento reciente fue de 0,003. No se reservaron episodios para validacion, por lo que no existe perdida de validacion. El codigo procede de `helen9975/RoboEval-telearms`, rama `PI05_training` en el commit `9dc9e9f`, con LeRobot 0.6.1 en el commit `e40b58a8` y el parche del repositorio.

## Capacidades

- Generacion de acciones motoras para manipulacion robotica bimanual (chunks de 50 acciones).
- Control visuomotor a partir de tres camaras de 224×224 y una instruccion de tarea en texto.
- Ejecucion de 10 tareas simuladas del conjunto TeleArms-YAM (manipulacion de cubos).
- Acciones relativas con pinzas absolutas, adecuadas para control de bajo nivel.
- No dispone de capacidades de generacion de texto, razonamiento conversacional, codigo ni matematicas: es una politica de robotica, no un modelo de lenguaje de proposito general.
- No se documenta soporte de tool calling, agentes ni capacidades multilingues.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Evaluacion de escalado de datos en robotica: el checkpoint sirve para comparar la seleccion Score-50 frente a las selecciones Random y Elo con el mismo presupuesto de entrenamiento, midiendo la tasa de exito en las 10 tareas simuladas.
- Politica de control para robots YAM bimanuales en simulacion: se usa como controlador visuomotor que recibe imagenes de tres camaras y un prompt de tarea y emite chunks de 50 acciones a 30 Hz.
- Linea base para ajuste fino posterior: al ser un fine-tune completo de `pi05_base` sobre datos simulados, puede reutilizarse como punto de partida para adaptar la politica a nuevas tareas o a datos reales.
- Estudio de seleccion de demostraciones por proficiencia: permite analizar si filtrar por puntuacion de demostracion y ELO mejora la politica frente a muestreo aleatorio con solo 50 demos por tarea.
- Integracion en pipelines de LeRobot: el formato safetensors y la libreria `lerobot` permiten cargar el checkpoint directamente en scripts de evaluacion y despliegue de politicas.
- Analisis de sensibilidad a la cantidad de datos: al formar parte de una familia con 50, 100, 500, 1000 y 1500 demostraciones por tarea, se usa para trazar curvas de rendimiento frente al numero de demos.
- Referencia para reproducibilidad: el repositorio incluye codigo, commits y receta de entrenamiento, lo que facilita replicar el experimento en otros conjuntos de robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el checkpoint aun no ha sido evaluado en simulacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 4.143.404.816 parametros en bf16, el peso del modelo ronda los 8,3 GB, por lo que se necesita al menos esa cantidad de VRAM mas el margen para activaciones y las tres camaras de 224×224.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 8 × H100 (un nodo), pero no se documentan requisitos de inferencia.
- Cabe en GPU de consumo: no confirmado. Por tamano de pesos en bf16 (aproximadamente 8,3 GB) cabria en GPUs con 12-16 GB o mas, pero no hay datos de prueba publicados.
- Opciones de despliegue: libreria `lerobot` (formato safetensors). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `helen9975/pi05_telearms_v5_exp_score_50` | 4.143.404.816 | no disponible | sin evaluar en simulacion | no disponible | Hugging Face, 0 descargas |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) |
| Otros checkpoints de la familia v5 (Random, Elo, Score-100/500/1000/1500) | no disponible | no disponible | no disponible | no disponible | Hugging Face (mencionados en la model card) |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint no ha sido evaluado en simulacion, por lo que no existe evidencia publicada de su tasa de exito.
- No se reservaron episodios de validacion; no hay perdida de validacion ni metrica de generalizacion.
- Entrenado exclusivamente con datos simulados y sin aleatorizacion de dominio, lo que limita su transferencia a entornos reales.
- Solo cubre 10 tareas concretas de manipulacion de cubos con robots YAM bimanuales; no es un modelo de proposito general.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no estan disponibles; el modelo no es un modelo de lenguaje conversacional.
- Riesgo de sobreajuste a las 500 demostraciones seleccionadas (50 por tarea) y a las variantes de prompt definidas en `meta/task_prompt_variants.json`.
- No se documentan sesgos, pero al tratarse de datos simulados de un unico tipo de robot y tarea, el sesgo de dominio es alto.
- Los archivos del repositorio son el subdirectorio `pretrained_model/` del checkpoint, no un paquete completo de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_score_50
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-score-50
- Dataset Score-1500: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-score-1500
- Checkpoint base: https://huggingface.co/lerobot/pi05_base
- Codigo de entrenamiento: `helen9975/RoboEval-telearms`, rama `PI05_training`, commit `9dc9e9f` (no se proporciona URL directa)
- Libreria LeRobot: version 0.6.1, commit `e40b58a8` (no se proporciona URL directa)
