# Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_few-shot_warm-start_5shot

## Resumen

DexVerse_single_XL-VLA_smolvla_few-shot_warm-start_5shot es una política de visión-lenguaje-acción (VLA) para manipulación robótica diestra, desarrollada por Dexverse-CSI dentro del proyecto DexVerse. El modelo parte de una política preentrenada (DexVerse_single_XL-VLA_smolvla_held-out, 20 000 pasos sobre 54 celdas de tarea y mano) y se ajusta con 2000 pasos adicionales sobre tan solo 5 demostraciones de cada celda reservada, evaluando la capacidad de adaptación few-shot a configuraciones de mano y tarea no vistas durante el entrenamiento principal.

La arquitectura subyacente es SmolVLA, un modelo de parámetros totales 450 067 785 (≈450 M) con pesos en formato safetensors y un tamaño de repositorio de 0,9 GB. El interés actual radica en su protocolo experimental: mide de forma controlada cuánto mejora el rendimiento en 6 celdas reservadas (de 0/50 a 8/50 en FunctionalHammerStrike:shadow, de 6/50 a 34/50 en PickCube:inspire) y cuantifica el coste del ajuste few-shot sobre las 54 celdas de entrenamiento (de 67,3 % a 8,9 %), lo que lo convierte en una referencia útil para estudiar compromisos entre adaptación y olvido catastrófico en robótica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (política visión-lenguaje-acción) |
| Parámetros totales | 450 067 785 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo es una política VLA basada en SmolVLA, orientada a manipulación diestra con un único brazo ("DexVerse single arm") y con un espacio de manos congelado definido por DexVerse_XL-VLA_space_single_right_held-out. El checkpoint se distribuye en el formato `pretrained_model` de LeRobot e incluye `settings.json` (con los índices de demostraciones) y `CONVENTION.md`.

El entrenamiento se realizó en dos fases: primero, la política held-out se entrenó durante 20 000 pasos sobre 54 celdas (combinaciones de tarea y mano); después, este checkpoint se usó como warm-start y se ajustó durante 2000 pasos adicionales únicamente con las 5 demostraciones de cada una de las 6 celdas reservadas. La evaluación se hizo con 50 episodios por celda y layouts de inicio nuevos. No se dispone de información sobre composición del dataset, número de tokens, uso de RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de acciones robóticas para manipulación diestra de un solo brazo a partir de observaciones visuales y de lenguaje (política VLA).
- Adaptación few-shot a nuevas combinaciones de tarea y mano mediante warm-start con 5 demostraciones.
- Generalización a layouts de inicio no vistos (evaluación con 50 episodios por celda y layouts nuevos).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no disponible (no se documenta modo de razonamiento, visión más allá de la propia política VLA ni audio).

## Casos de uso

- Adaptación rápida a una mano robótica nueva: el modelo permite ajustar una política preentrenada con solo 5 demostraciones por tarea y mano, reduciendo el coste de recopilar datos para hardware diestro recién integrado (por ejemplo, de 6/50 a 34/50 en PickCube:inspire).
- Manipulación diestra con objetos y tareas específicas: tareas como FunctionalPourCan o GraspPot se benefician del ajuste few-shot (de 7/50 a 19/50 y de 4/50 a 18/50 respectivamente), lo que lo hace adecuado para prototipos de laboratorio con pocas demos.
- Investigación sobre olvido catastrófico: el par de métricas (celdas reservadas frente a celdas de entrenamiento) permite estudiar empíricamente el compromiso entre adaptación y retención en políticas VLA.
- Evaluación comparativa de métodos few-shot en robótica: sirve como línea base reproducible (protocolo de 50 episodios por celda, layouts nuevos) frente a otras estrategias de adaptación.
- Integración en pipelines LeRobot: al distribuirse como checkpoint `pretrained_model` con `settings.json` y `CONVENTION.md`, se puede cargar directamente en flujos de entrenamiento e inferencia de LeRobot.
- Benchmarks de cross-embodiment: el espacio de manos congelado y las 6 celdas reservadas permiten medir transferencia entre morfologías de mano (shadow, allegro, leap, sharpa, wuji, inspire).

## Benchmarks y rendimiento

Resultados publicados en la model card (50 episodios por celda, layouts de inicio nuevos):

| Celda reservada | 0-shot | 5-shot |
|---|---|---|
| FunctionalHammerStrike:shadow | 0/50 | 8/50 |
| FunctionalPourCan:allegro | 7/50 | 19/50 |
| GraspPot:leap | 4/50 | 18/50 |
| LiftLid:sharpa | 31/50 | 43/50 |
| OpenMicrowave:wuji | 48/50 | 46/50 |
| PickCube:inspire | 6/50 | 34/50 |
| **Total 6 celdas reservadas** | 96/300 (32,0 %) | **168/300 (56,0 %)** |
| 54 celdas de entrenamiento | 1816/2700 (67,3 %) | 240/2700 (8,9 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa, un modelo de ≈450 M de parámetros en precisión completa ocupa del orden de 1,8 GB en pesos, pero no se documenta el consumo real de la política VLA.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: checkpoint en formato LeRobot `pretrained_model`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_single_XL-VLA_smolvla_few-shot_warm-start_5shot | 450 067 785 | no disponible | 56,0 % en 6 celdas reservadas (5-shot); 8,9 % en 54 celdas de entrenamiento | no disponible | Hugging Face (Dexverse-CSI) |
| DexVerse_single_XL-VLA_smolvla_held-out | no disponible | no disponible | 32,0 % en 6 celdas reservadas (0-shot); 67,3 % en 54 celdas de entrenamiento | no disponible | Hugging Face (Dexverse-CSI) |
| Otros modelos SmolVLA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Olvido catastrófico severo: el ajuste few-shot reduce el rendimiento en las 54 celdas de entrenamiento del 67,3 % al 8,9 %, por lo que este checkpoint no debe usarse como política generalista.
- Rendimiento absoluto limitado: en el conjunto de 6 celdas reservadas solo alcanza 168/300 (56,0 %) y en varias celdas queda por debajo del 40 % (FunctionalHammerStrike:shadow 8/50, FunctionalPourCan:allegro 19/50).
- En OpenMicrowave:wuji el ajuste few-shot empeora ligeramente el resultado (de 48/50 a 46/50), lo que indica que la adaptación no es uniformemente beneficiosa.
- Licencia no disponible: no puede confirmarse el uso comercial ni las restricciones de redistribución.
- Idiomas no disponibles: no se documenta comportamiento multilingüe.
- Diseñado para un único brazo y un espacio de manos congelado específico; no se documenta su comportamiento fuera de ese espacio.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de contexto; al ser una política robótica, el riesgo principal es el fallo físico de la tarea.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_few-shot_warm-start_5shot
- Política 0-shot (held-out): https://huggingface.co/Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_held-out
- Espacio de manos congelado: https://huggingface.co/Dexverse-CSI/DexVerse_XL-VLA_space_single_right_held-out
- Resultados de la búsqueda web: ninguno relevante (la única entrada devuelta, un artículo de LinkedIn sobre referidos, no guarda relación con el modelo).
