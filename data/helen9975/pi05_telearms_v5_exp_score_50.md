# helen9975/pi05_telearms_v5_exp_score_50

## Resumen

`pi05_telearms_v5_exp_score_50` es un checkpoint de robótica derivado de π₀.₅ (`lerobot/pi05_base`), desarrollado por el usuario helen9975 y publicado en Hugging Face dentro de la librería LeRobot. Se trata de un ajuste fino completo (LLM, codificador visual y experto de acciones) orientado a manipulación bimanual en simulación con robots YAM, entrenado sobre el dataset `mliu48/telearms-yam-cube-v5-exp-score-50`, que contiene 500 demostraciones simuladas de 10 tareas (309.306 fotogramas a 30 Hz con tres cámaras de 224×224).

El modelo pertenece a una familia experimental de escalado de datos (selecciones Random, Elo y Score con 50, 100, 500, 1000 y 1500 demostraciones por tarea) entrenada con la misma receta y el mismo presupuesto de 15,36 millones de muestras, lo que permite comparar el efecto de la selección de datos. Su relevancia radica en que documenta de forma muy detallada el protocolo de entrenamiento y evaluación, con una tasa de éxito del 61,5 % (123/200) en las 10 tareas entrenadas, lo que lo convierte en una referencia útil para investigar políticas robóticas de imitación.

Con 4.143.404.816 parámetros y un tamaño de repositorio de 9,4 GB, el checkpoint se distribuye en formato safetensors y está pensado para ejecutarse con el stack de LeRobot, no como un modelo de lenguaje de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π₀.₅ (política robótica de imitación: LLM + codificador visual + experto de acciones) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `lerobot/pi05_base`, que combina un modelo de lenguaje, un codificador visual y un experto de acciones para producir comandos de control robótico a partir de observaciones visuales y una instrucción de tarea. El entrenamiento se realizó en bf16 con gradient checkpointing sobre 8 × H100 (un nodo), con batch de 64 por GPU (512 global) y 30.000 pasos, equivalentes a 15,36 millones de muestras. Se usó AdamW (β = 0,9 y 0,95, weight decay 0,01), LR máximo de 1e-4 (2,5e-5 × sqrt(512/32)), 1.000 pasos de warmup y decaimiento coseno hasta 1e-5. La pérdida de entrenamiento reciente fue de 0,003.

Los datos provienen de 500 demostraciones simuladas bimanuales YAM de 10 tareas, 309.306 fotogramas a 30 Hz y tres cámaras de 224×224, sin domain randomization. La selección Score-50 toma las primeras 50 demostraciones por tarea en orden UUID (aleatorio) del conjunto Score-1500, que a su vez muestrea al azar entre demostraciones con puntuación alta de proficiencia y ELO de jugador valorado. Se emplean variantes de prompt por tarea (`meta/task_prompt_variants.json`), fragmentos de acción de 50 pasos y acciones relativas con pinzas absolutas. No se reservaron episodios de validación, por lo que no existe pérdida de validación. El código base es `helen9975/RoboEval-telearms` (rama `PI05_training` @ `9dc9e9f`) con LeRobot 0.6.1 @ `e40b58a8` y parches locales (protecciones frente a NaN, corrección de logging PyAV y mínimo de episodios por tarea configurable).

## Capacidades

- Generación de comandos de control robótico bimanual a partir de observaciones de tres cámaras de 224×224 y una instrucción de tarea.
- Ejecución de 10 tareas de manipulación simulada: colocación de cubos, alineación de caras con letras, disposición en línea, empuje secuencial y construcción de muros de cubos.
- Política de imitación condicionada por prompt con variantes por tarea.
- Predicción de fragmentos de acción de 50 pasos con acciones relativas y pinzas absolutas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo; el modelo no es un asistente conversacional.

## Casos de uso

- Investigación en escalado de datos para imitación robótica: este checkpoint forma parte de una serie con selecciones Random, Elo y Score a 50/100/500/1000/1500 demostraciones por tarea y el mismo presupuesto de 15,36 millones de muestras, lo que permite aislar el efecto de la selección de datos comparando directamente las tasas de éxito.
- Evaluación reproducible de políticas bimanuales en simulación: el autor publica el script `training/evaluate_pi.py suite` con semillas fijas (900000001+) y escenas idénticas para todos los modelos v5, lo que facilita replicar el 61,5 % (123/200) y comparar variantes.
- Línea base para ajuste fino en tareas de manipulación con cubos: al estar entrenado sobre 10 tareas concretas con 500 demostraciones, sirve como punto de partida para transferir a configuraciones YAM similares o para estudiar el efecto del número de demostraciones.
- Estudio de la relación entre proficiencia del demostrador y rendimiento: la selección Score usa demostraciones con demo score alto y ELO de jugador valorado, por lo que el checkpoint permite analizar si filtrar por calidad compensa la reducción de datos.
- Prototipado de pipelines LeRobot: el checkpoint se carga directamente con la librería LeRobot 0.6.1 y su parche, lo que permite integrarlo en flujos de entrenamiento y evaluación existentes sin conversión de formato.
- Análisis de fallos por tarea: la tabla de éxito por tarea (de 20/20 en Cube Patch Placement a 3/20 en L Cube Arrangement) permite identificar tareas donde la política falla y diseñar experimentos dirigidos con más demostraciones o variantes de prompt.

## Benchmarks y rendimiento

Evaluación en simulación sobre las 10 tareas entrenadas, 20 episodios por tarea con semillas fijas (900000001+), hasta 5.400 pasos y fragmentos de acción de 25 pasos; éxito si la tarea se completa en cualquier momento. Resultado global: 123/200 = 61,5 % (intervalo de Wilson al 95 %: 55-68 %).

| Tarea | Éxito |
|---|---|
| Cube Patch Placement | 20/20 |
| Front Edge Cube Row | 7/20 |
| Front To Back Cube Line | 14/20 |
| L Cube Arrangement | 3/20 |
| Letter Face Alignment | 7/20 |
| Red Cube In Front Of Blue Cube | 19/20 |
| Red Left Of Blue Placement | 19/20 |
| Semantic Cube On Red Patch A Up | 4/20 |
| Sequential Push Block to Target | 16/20 |
| Three Cube Wall Row | 14/20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo no es un LLM de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 4.143.404.816 parámetros en bf16, el peso bruto ronda los 8,3 GB, por lo que se necesita al menos esa cantidad más el estado de activaciones y búferes de las tres cámaras.
- GPU recomendadas: el entrenamiento se realizó en 8 × H100 (un nodo) con batch de 64 por GPU; para inferencia no se especifican GPU concretas.
- ¿Cabe en GPU de consumo? No disponible; por tamaño de pesos sería plausible en tarjetas con 16 GB o más, pero no hay confirmación del autor.
- Opciones de despliegue: LeRobot 0.6.1 con el parche del repositorio (`tools/install_lerobot_patch.py`) y el script `training/evaluate_pi.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pi05_telearms_v5_exp_score_50` | 4.143.404.816 | no disponible | 61,5 % (123/200) en 10 tareas | no disponible | Hugging Face, LeRobot |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible (modelo base) | no disponible | Hugging Face, LeRobot |
| Otras variantes v5 (Random, Elo, Score a 50/100/500/1000/1500) | misma receta | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

El autor indica que todas las variantes v5 se entrenaron con la misma receta y el mismo presupuesto de 15,36 millones de muestras para permitir comparaciones, pero no se incluyen sus resultados en la información disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Entrenado únicamente en simulación, sin domain randomization: el rendimiento en robots físicos o en escenas distintas no está validado.
- Sin episodios de validación: no hay pérdida de validación ni métrica de generalización fuera de las 10 tareas entrenadas.
- Evaluación con solo 20 episodios por tarea e intervalo de confianza amplio (55-68 %): las tasas por tarea (de 3/20 a 20/20) tienen alta incertidumbre.
- Gran disparidad entre tareas: L Cube Arrangement (3/20) y Semantic Cube On Red Patch A Up (4/20) muestran fallos sistemáticos que sugieren limitaciones de la política en tareas de mayor complejidad espacial.
- No es un modelo de lenguaje: no soporta conversación, tool calling ni capacidades multilingües; los idiomas figuran como no disponibles.
- Dependencia de una versión concreta de LeRobot (0.6.1 @ `e40b58a8`) y de parches locales, lo que puede complicar la reproducibilidad.
- Riesgo de sobreajuste a las escenas y semillas de evaluación fijas del conjunto v5.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_score_50
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-score-50
- Dataset Score-1500: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-score-1500
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Repositorio de código: `helen9975/RoboEval-telearms` (rama `PI05_training` @ `9dc9e9f`; no se proporciona URL directa)
- Librería LeRobot: https://github.com/huggingface/lerobot (versión 0.6.1 @ `e40b58a8`)
