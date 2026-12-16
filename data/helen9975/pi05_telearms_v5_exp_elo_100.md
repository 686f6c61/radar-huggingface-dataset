# helen9975/pi05_telearms_v5_exp_elo_100

## Resumen

`pi05_telearms_v5_exp_elo_100` es un checkpoint de ajuste fino completo del modelo de robotica π₀.₅ (`lerobot/pi05_base`), desarrollado por el usuario helen9975 y publicado en Hugging Face. Se trata de una politica visio-lenguaje-accion (VLA) entrenada para control bimanual de brazos YAM en simulacion, concretamente sobre el conjunto de datos `mliu48/telearms-yam-cube-v5-exp-elo-100`, que contiene 1.000 demostraciones simuladas de 10 tareas (693.520 fotogramas a 30 Hz, tres camaras de 224×224).

El modelo forma parte de una campana de escalado de datos (v5) en la que se comparan distintas estrategias de seleccion de demostraciones (Random, ELO y Score) con 50, 100, 500, 1.000 y 1.500 demostraciones por tarea, todas con la misma receta y el mismo presupuesto de 15,36 millones de muestras. Este checkpoint corresponde a la seleccion por ELO con 100 demostraciones por tarea y al paso final de entrenamiento (30.000 pasos).

Su relevancia radica en que documenta de forma reproducible como influye la seleccion de datos de calidad (demostraciones de jugadores con ELO alto) en el aprendizaje de politicas roboticas, y en que el checkpoint esta publicado con todos los hiperparametros y el codigo de entrenamiento asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA π₀.₅ (modelo base `lerobot/pi05_base`), con LLM + vision + action expert |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y publicado en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint `pretrained_model/` de LeRobot) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de π₀.₅, una politica visio-lenguaje-accion que combina un modelo de lenguaje, un codificador de vision y un modulo experto en acciones. El entrenamiento se realizo en precision bf16 con gradient checkpointing sobre 8 GPU H100 (un nodo), con un tamano de lote de 64 por GPU (512 global) durante 30.000 pasos, lo que suma 15,36 millones de muestras vistas. Se uso el optimizador AdamW (β = 0,9 y 0,95, weight decay 0,01), con una tasa de aprendizaje maxima de 1e-4 (2,5e-5 × sqrt(512/32)), 1.000 pasos de calentamiento y decaimiento coseno hasta 1e-5 a lo largo de los 30.000 pasos.

Los datos de entrenamiento son 1.000 demostraciones simuladas bimanuales YAM de 10 tareas, con 693.520 fotogramas a 30 Hz y tres camaras de 224×224, sin aleatorizacion de dominio. La seleccion de demostraciones es de 100 por tarea: las primeras 100 en orden UUID (aleatorio) del conjunto ELO-1500, que a su vez muestrea 1.500 demostraciones por tarea del tercio superior segun el ELO del jugador en el momento de la grabacion, dentro de las demostraciones exitosas con puntuacion y ELO registrados. Se emplean variantes de prompt por tarea (`meta/task_prompt_variants.json`), fragmentos de accion de 50 pasos y acciones relativas con pinzas absolutas. No se reservaron episodios de validacion, por lo que no existe perdida de validacion. La perdida de entrenamiento reciente fue de 0,006.

## Capacidades

- Generacion de acciones motoras bimanuales para brazos YAM en simulacion a partir de observaciones visuales y texto de tarea.
- Control visio-lenguaje-accion condicionado por prompt de tarea, con variantes de prompt por tarea.
- Planificacion de fragmentos de accion de 50 pasos con acciones relativas y pinzas absolutas.
- Procesamiento de tres camaras simultaneas a resolucion 224×224.
- Ejecucion de 10 tareas distintas de manipulacion bimanual en simulacion.
- Soporte de tool calling, agentes, razonamiento multi-paso general y capacidades multilingues: no disponible (modelo especializado en robotica, no un asistente conversacional).

## Casos de uso

- Investigacion en escalado de datos roboticos: el checkpoint sirve como punto de comparacion frente a las variantes Random y Score del mismo presupuesto de entrenamiento para estudiar el efecto de la seleccion por ELO en el rendimiento de la politica.
- Aprendizaje por imitacion en simulacion: se puede cargar con LeRobot para ejecutar las 10 tareas de manipulacion bimanual sobre el entorno de telearms y evaluar la politica resultante.
- Generacion de politicas base para ajuste posterior: al ser un ajuste fino completo de π₀.₅, puede emplearse como inicializacion para nuevos conjuntos de demostraciones o tareas relacionadas.
- Reproduccion de experimentos: el codigo (`helen9975/RoboEval-telearms`, rama `PI05_training`) y los hiperparametros documentados permiten reproducir el entrenamiento con 8 H100.
- Estudio de politicas bimanuales con multiples camaras: el modelo procesa tres vistas de 224×224, util para analizar como influye la configuracion visual en tareas de manipulacion.
- Benchmark interno de seleccion de datos: al existir conjuntos anidados ELO-50 a ELO-1500, permite trazar curvas de rendimiento frente al numero de demostraciones por tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el checkpoint aun no ha sido evaluado en simulacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.143 millones de parametros en bf16 el peso ocupa aproximadamente 8,3 GB, por lo que se requiere al menos ese margen mas activaciones y buffers de vision.
- GPU de entrenamiento empleadas: 8 × H100 en un nodo, con lote de 64 por GPU.
- GPU recomendadas para inferencia: no disponible; por tamano de pesos, GPU con 16 GB o mas de VRAM (por ejemplo A100, H100, RTX 4090) son candidatas razonables, aunque no se documenta.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del repo (9,4 GB) sugiere que cabe en GPUs de consumo de gama alta con suficiente VRAM, pero no hay datos de prueba.
- Opciones de despliegue: libreria LeRobot (version 0.6.1 con parche del repositorio); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `helen9975/pi05_telearms_v5_exp_elo_100` | 4.143.404.816 | no disponible | sin evaluar en simulacion | no disponible | Hugging Face, 0 descargas |
| `lerobot/pi05_base` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras variantes v5 (Random, Score; 50/100/500/1000/1500 demos) | mismo presupuesto de entrenamiento | no disponible | no disponible | no disponible | segun el autor, misma receta |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint no ha sido evaluado en simulacion, por lo que no existe evidencia publicada de su rendimiento real.
- No se reservaron episodios de validacion, de modo que no hay perdida de validacion que permita detectar sobreajuste.
- Entrenado sin aleatorizacion de dominio, lo que limita la robustez ante variaciones visuales o fisicas no vistas.
- Entrenado solo en simulacion y sobre 10 tareas concretas de manipulacion bimanual YAM; no se documenta transferencia a robot real.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas no disponibles; el modelo no es un asistente de texto general.
- El conjunto de datos tiene 1.000 demostraciones (100 por tarea), un regimen pequeno que puede limitar la generalizacion.
- La seleccion por ELO depende de metadatos de jugador y puntuacion de demostracion, lo que introduce dependencia del proceso de curacion del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_elo_100
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-elo-100
- Dataset ELO-1500: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-elo-1500
- Modelo base: `lerobot/pi05_base` (referenciado en la model card)
- Codigo de entrenamiento: `helen9975/RoboEval-telearms`, rama `PI05_training`, commit `9dc9e9f` (referenciado en la model card)
- LeRobot 0.6.1, commit `e40b58a8` (referenciado en la model card)
