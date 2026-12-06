# joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-farthest-10-full-ft-400

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de política (policy model) para robótica desarrollado originalmente por NVIDIA, y esta ficha concreta es un ajuste fino (fine-tuning) completo del generador realizado por el usuario joonyeongs sobre el checkpoint base `nvidia/Cosmos3-Edge-Policy-DROID`. El modelo resuelve el problema de generar trayectorias de acciones motoras (chunks de posiciones articulares de 32 pasos) a partir de observaciones visuales, en el contexto del benchmark RoboLab y el dataset DROID de manipulación robótica.

El ajuste se enmarca en un experimento controlado de selección de datos de entrenamiento (SFT): este run es uno de 24 comparaciones que varían el criterio de curación del dataset. En concreto, emplea el conjunto "farthest", es decir, las 10 demostraciones por tarea más alejadas (en espacio de comportamiento) respecto a la política base, sobre 6 tareas, con un total de 400 pasos de entrenamiento.

Arquitectura y tamaño: el checkpoint contiene 3.859.003.312 parámetros (≈3,86 mil millones) en formato safetensors, con un peso de repositorio de 9,2 GB. La librería declarada es `cosmos` y el modelo se sirve mediante el servidor de políticas de RoboLab. La licencia es OpenMDW 1.1, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3 (modelo de política visión-lenguaje-acción; torre de generación + torre de comprensión) |
| Parametros totales | 3.859.003.312 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License 1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (shards del transformer; mismo layout que el checkpoint base) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/Cosmos3-Edge-Policy-DROID` (revisión `0110e64ca982589f1a3d856cbdd7d465dccb79bc`), un policy model de la familia Cosmos3 orientado a control robótico. La arquitectura combina una torre de generación (que produce los chunks de acciones) y una torre de comprensión (understanding tower). En este fine-tuning se congeló la torre de comprensión, usando K/V de texto en caché, y se ajustaron todos los pesos del lado del generador (full fine-tuning del generador).

El entrenamiento se realizó sobre el dataset `droid_plus_lerobot_640x360_20260412`, con resolución de imagen 640x360. Se usó un único pool de muestreo (sin currículum ni reponderación), ventanas de trayectoria completa muestreadas uniformemente, 10 demostraciones por tarea en 6 tareas (conjunto "farthest" elegido entre rollouts exitosos de un run previo). Hiperparámetros: learning rate 2e-5, 20 pasos de warmup lineal, decaimiento lineal a 0, batch global 64 (2 GPUs × 32 × acumulación 1), 400 actualizaciones (checkpoint `iter_000000400`). El entrenamiento consumió 2× A100-80GB durante 2,8 horas. El código de entrenamiento está en la rama `robolab-droid-train-edge-privileged-phases` del repositorio `joonyeongs/cosmos-framework` (commit `95bad15`).

## Capacidades

- Generación de acciones robóticas: predice chunks de 32 pasos de posiciones articulares (joint positions) a partir de observaciones visuales.
- Control de manipulación en entornos RoboLab/DROID (tareas de pick-and-place, apilado, clasificación por color).
- Comprensión visión-lenguaje heredada de la torre de comprensión del modelo base (congelada en este ajuste).
- Servido como servidor de políticas mediante `action_policy_server_robolab` con formato de prompt JSON y `guidance-interval 960 1001`.
- Soporte de pinza (gripper) con flip por defecto; requiere no pasar `--no-flip-gripper`.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible (no es un modelo de propósito general).

## Casos de uso

- Evaluación de selección de datos de SFT en robótica: este checkpoint forma parte de un experimento de 24 runs que compara criterios de curación (closest, diverse, random, farthest); se usaría como punto de comparación para medir el impacto del criterio "farthest" en el éxito de tareas.
- Servido en RoboLab para evaluación cerrada: mediante `python -m cosmos_framework.scripts.action_policy_server_robolab --checkpoint-path <snapshot> --port 8000 --format-prompt-as-json True --guidance-interval 960 1001`, permite desplegar la política contra el entorno de evaluación RoboLab.
- Manipulación pick-and-place: tareas como "Put the lizard away in the bin" o "Put the canned food in the grey bin", donde el modelo genera trayectorias de 32 pasos condicionadas por la imagen de observación.
- Apilado ordenado de bloques: la tarea "Stack the blocks in the order from bottom to top: red, blue, green, yellow" evalúa la capacidad de secuenciar acciones con restricciones de orden.
- Clasificación por atributos (color): "Put all the red things in the grey bin" requiere identificar objetos por atributo visual y planificar múltiples recogidas.
- Verificación de exportación de checkpoints: cargar el modelo con `RobolabPolicyService` y comparar los chunks predichos con las acciones demostradas (MAE en radianes) para validar la integridad del export antes de un despliegue.
- Investigación en generalización de políticas: al ser un fine-tuning sobre un subconjunto pequeño (60 demostraciones), sirve para estudiar cómo la selección de datos afecta a la cobertura de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de éxito de tarea en la información disponible. La model card incluye únicamente una comprobación de exportación (no es una evaluación de política) que compara los chunks de 32 pasos predichos con las acciones demostradas, en radianes:

| Episodio | Frame | Tarea | MAE |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0.1288 |
| 0 | 69 | Put the lizard away in the bin | 0.0707 |
| 25 | 0 | Put the canned food in the grey bin | 0.0388 |
| 25 | 60 | Put the canned food in the grey bin | 0.0511 |
| 50 | 0 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0.2314 |
| 50 | 292 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0.1015 |
| 75 | 0 | Put all the red things in the grey bin | 0.1996 |
| 75 | 225 | Put all the red things in the grey bin | 0.1080 |
| | | **Media** | **0.1163** |

El autor indica explícitamente que el éxito en bucle cerrado de RoboLab no se ha evaluado todavía.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,86 mil millones de parámetros en safetensors (fp16/bf16), se requieren aproximadamente 8 GB solo para los pesos, más memoria para activaciones y caché; en la práctica se recomienda al menos 16-24 GB de VRAM para servir con margen.
- GPU recomendadas: A100-80GB (usadas en entrenamiento, 2 unidades) para servir con holgura; H100 para mayor throughput; RTX 4090 (24 GB) podría ser suficiente para inferencia en precisión reducida, aunque no está confirmado en la documentación.
- Cabe en GPU de consumo: probablemente en RTX 4090 / RTX 3090 (24 GB) en bf16, no confirmado para modelos inferiores.
- Opciones de despliegue: servidor oficial `cosmos_framework.scripts.action_policy_server_robolab` (formato de prompt JSON, `guidance-interval 960 1001`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles. El entrenamiento de 400 pasos con batch global 64 en 2× A100-80GB tomó 2,8 horas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-farthest-10-full-ft-400 (este) | 3,86 B | no disponible | Policy model (fine-tune) | OpenMDW 1.1 | Hugging Face (0 descargas) |
| nvidia/Cosmos3-Edge-Policy-DROID (base) | no disponible | no disponible | Policy model | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400 | no disponible | no disponible | Policy model (fine-tune) | no disponible | Hugging Face (joonyeongs) |

No se dispone de datos de rendimiento comparativo (éxito de tarea) entre estos checkpoints en la información proporcionada; el autor describe este run como uno de 24 comparaciones de selección de datos, pero no publica la tabla de resultados en esta model card.

## Limitaciones y advertencias

- El éxito en bucle cerrado de RoboLab no se ha evaluado; la única métrica publicada es MAE de exportación, que no mide éxito de tarea.
- El fine-tuning se hizo sobre solo 60 demostraciones (10 por tarea × 6 tareas), lo que limita la cobertura y puede provocar sobreajuste a las tareas y entornos concretos del dataset.
- Requiere servir con el flip de pinza por defecto; usar `--no-flip-gripper` produciría acciones incorrectas.
- La torre de comprensión está congelada en este ajuste, por lo que las capacidades visión-lenguaje no se han adaptado al nuevo dominio.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual (no es un modelo generativo de texto), pero la política puede generar trayectorias no válidas fuera de la distribución de entrenamiento.
- Restricciones de licencia: OpenMDW 1.1; revisar los términos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-05); es un artefacto de investigación, no un modelo validado en producción.
- Idiomas soportados: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-farthest-10-full-ft-400
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de fine-tuning: https://huggingface.co/datasets/joonyeongs/pyrua-sol-collected-demo-finetuned-model-rollout-farthest-10
- Run previo de referencia: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400
- Dataset de frames de verificación: https://huggingface.co/datasets/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Código de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia: https://openmdw.ai/license/1-1/
