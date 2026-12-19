# helen9975/pi05_telearms_v5_exp_elo_50

## Resumen

`pi05_telearms_v5_exp_elo_50` es un checkpoint de robótica basado en π₀.₅ (`lerobot/pi05_base`), un modelo de política visuomotora para manipulación bimanual, ajustado completamente (LLM, visión y experto de acción) sobre el conjunto de datos `mliu48/telearms-yam-cube-v5-exp-elo-50`. Lo publica el usuario `helen9975` como parte de una serie de experimentos de escalado de datos (selecciones Random, Elo y Score con 50, 100, 500, 1000 y 1500 demostraciones por tarea), todos entrenados con la misma receta y el mismo presupuesto de 15,36 millones de muestras para permitir comparaciones controladas.

El modelo ejecuta 10 tareas de manipulación con dos brazos YAM en simulación, usando tres cámaras de 224×224 y acciones relativas con pinzas absolutas en fragmentos de 50 pasos. El checkpoint final corresponde al paso 30.000 y alcanza un 70,5 % de éxito (141/200 episodios, intervalo de Wilson al 95 %: 64-76 %) en la suite de evaluación de las 10 tareas entrenadas. Su relevancia es metodológica: aísla el efecto de la selección de datos (por ELO del jugador en el momento de la grabación) frente a la cantidad de demostraciones, en un entorno bimanual con 338.908 fotogramas a 30 Hz y sin aleatorización de dominio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | π₀.₅ (política visuomotora con LLM, codificador de visión y experto de acción) |
| Parámetros totales | 4.143.404.816 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (entrenado y publicado en bf16) |
| Idiomas soportados | no disponible (modelo de robótica, no de texto conversacional) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model/` del checkpoint) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y se somete a un ajuste fino completo que abarca el LLM, el codificador de visión y el experto de acción, en precisión bf16 con gradient checkpointing. El entrenamiento usa el conjunto `mliu48/telearms-yam-cube-v5-exp-elo-50` (revisión `38eef78d`): 500 demostraciones simuladas bimanuales YAM de 10 tareas, 338.908 fotogramas a 30 Hz, tres cámaras de 224×224 y sin aleatorización de dominio. La selección toma las primeras 50 demostraciones por tarea en orden UUID (aleatorio) del conjunto ELO-1500, que a su vez muestrea 1.500 demostraciones por tarea del tercio superior según el ELO del jugador en el momento de la grabación, restringido a demostraciones exitosas con puntuación y ELO registrados. Los conjuntos ELO son anidados (ELO-50 ⊂ ELO-100 ⊂ … ⊂ ELO-1500).

La receta emplea AdamW (β = 0,9 y 0,95, weight decay 0,01), LR pico de 1e-4 (2,5e-5 × sqrt(512/32)), 1.000 pasos de warmup y decaimiento coseno hasta 1e-5 en 30.000 pasos, con batch global de 512 (64 por GPU en 8 × H100, un nodo). El presupuesto total es de 15,36 millones de muestras, idéntico al del resto de ejecuciones v5 para comparar selecciones. Se usan variantes de prompt por tarea (`meta/task_prompt_variants.json`), fragmentos de acción de 50 pasos y acciones relativas con pinzas absolutas. No se reservan episodios de validación, por lo que no hay pérdida de validación; la pérdida de entrenamiento reciente es 0,005. El código procede de `helen9975/RoboEval-telearms` (rama `PI05_training` @ `9dc9e9f`) con cambios locales (protecciones frente a NaN, corrección de registro PyAV para acelerar la carga de datos y mínimo configurable de episodios por tarea), sobre LeRobot 0.6.1 @ `e40b58a8` con el parche del repositorio (`tools/install_lerobot_patch.py`).

## Capacidades

- Generación de acciones de manipulación bimanual en fragmentos de 50 pasos a partir de observaciones visuales de tres cámaras de 224×224.
- Ejecución de 10 tareas concretas de colocación y empuje de cubos (Cube Patch Placement, Front Edge Cube Row, Front To Back Cube Line, L Cube Arrangement, Letter Face Alignment, Red Cube In Front Of Blue Cube, Red Left Of Blue Placement, Semantic Cube On Red Patch A Up, Sequential Push Block to Target, Three Cube Wall Row).
- Condicionamiento por prompt de tarea, con variantes de prompt por tarea definidas en `meta/task_prompt_variants.json`.
- Control con acciones relativas y pinzas absolutas, adecuado para control continuo a 30 Hz.
- Soporte de evaluación en simulación mediante `training/evaluate_pi.py suite` con semillas fijas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural conversacional.

## Casos de uso

- Evaluación comparativa de selección de datos: el checkpoint sirve como punto de referencia ELO-50 dentro de la serie v5 (Random, Elo y Score a 50/100/500/1000/1500 demostraciones) para medir si priorizar demostraciones de jugadores con mayor ELO mejora el éxito con el mismo presupuesto de 15,36 millones de muestras.
- Investigación en manipulación bimanual simulada: permite reproducir las 10 tareas con semillas fijas (900000001+) y escenas idénticas entre modelos v5, facilitando comparaciones controladas de políticas visuomotoras.
- Análisis de escalado de datos en robótica: al compartir receta, LR, batch y pasos con el resto de ejecuciones v5, se usa para estudiar la curva éxito frente a número de demostraciones por tarea.
- Desarrollo de pipelines de evaluación en LeRobot: el checkpoint se integra con `evaluate_pi.py suite` y LeRobot 0.6.1, por lo que es útil para validar herramientas de evaluación con hasta 5.400 pasos por episodio y fragmentos de 25 pasos en inferencia.
- Estudio de tareas con baja tasa de éxito: las tareas Semantic Cube On Red Patch A Up (6/20) y L Cube Arrangement (7/20) sirven como casos de análisis de fallos y de sensibilidad a la selección de demostraciones.
- Punto de partida para ajuste fino posterior: al ser un ajuste completo de `lerobot/pi05_base`, puede reutilizarse como inicialización para nuevas tareas o para ampliar el conjunto de demostraciones manteniendo la configuración de acciones relativas y pinzas absolutas.

## Benchmarks y rendimiento

Evaluación en simulación sobre las 10 tareas entrenadas, 20 episodios por tarea, semillas fijas 900000001+, hasta 5.400 pasos y fragmentos de acción de 25 pasos. Éxito global: 141/200 = 70,5 % (intervalo de Wilson al 95 %: 64-76 %).

| Tarea | Éxito |
|---|---|
| Cube Patch Placement | 17/20 |
| Front Edge Cube Row | 10/20 |
| Front To Back Cube Line | 15/20 |
| L Cube Arrangement | 7/20 |
| Letter Face Alignment | 17/20 |
| Red Cube In Front Of Blue Cube | 19/20 |
| Red Left Of Blue Placement | 19/20 |
| Semantic Cube On Red Patch A Up | 6/20 |
| Sequential Push Block to Target | 15/20 |
| Three Cube Wall Row | 16/20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje generalista.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.143.404.816 parámetros en bf16, los pesos ocupan aproximadamente 8,3 GB, a lo que hay que sumar las activaciones y el búfer de tres cámaras de 224×224.
- GPU recomendadas: el entrenamiento se realizó en 8 × H100 (un nodo) con batch de 64 por GPU; para inferencia se espera que baste una GPU de gama alta con al menos 16 GB de VRAM, aunque no se documenta una configuración mínima.
- ¿Cabe en GPU de consumo? No confirmado; por tamaño de pesos en bf16 (≈8,3 GB) cabría en tarjetas con 16 GB o más, pero no hay datos publicados de latencia ni de consumo en RTX 4090 u otras.
- Opciones de despliegue: LeRobot 0.6.1 con el parche del repositorio (`tools/install_lerobot_patch.py`) y el script `training/evaluate_pi.py suite`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `helen9975/pi05_telearms_v5_exp_elo_50` | 4.143.404.816 | no disponible | 70,5 % (141/200) en 10 tareas simuladas | no disponible | Hugging Face (37 descargas, 0 likes) |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Resto de ejecuciones v5 (Random, Elo, Score; 50/100/500/1000/1500) | misma receta y presupuesto | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face (mencionadas en la model card) |

## Limitaciones y advertencias

- Evaluación exclusivamente en simulación: los resultados (70,5 %) no garantizan transferencia a robots físicos ni a escenas fuera de la distribución entrenada.
- Sin aleatorización de dominio en los datos de entrenamiento, lo que limita la robustez ante cambios de iluminación, texturas, posiciones de cámara o fondo.
- No se reservan episodios de validación, por lo que no existe una medida de generalización independiente del conjunto de entrenamiento.
- El conjunto de datos es pequeño (500 demostraciones, 50 por tarea) y el modelo está ajustado solo para 10 tareas; no se documenta comportamiento fuera de ellas.
- Tareas con éxito bajo (6/20 y 7/20) indican fragilidad en tareas de alineación semántica y disposición en L.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene verificar antes de cualquier despliegue productivo.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no es de texto conversacional; su riesgo principal es el fallo de política en ejecución.
- El repositorio ocupa 9,4 GB y requiere LeRobot 0.6.1 con un parche específico; versiones distintas pueden no cargar el checkpoint correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_elo_50
- Conjunto de datos: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-elo-50
- Conjunto ELO-1500: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-elo-1500
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Repositorio de código: `helen9975/RoboEval-telearms`, rama `PI05_training` @ `9dc9e9f` (no se proporciona URL directa)
- LeRobot 0.6.1 @ `e40b58a8` (no se proporciona URL directa)
