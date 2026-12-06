# joonyeongs/cosmos3-edge-policy-droid-base-aligned-code-close-10-fixed-full-ft-400

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de política (policy model) para robótica desarrollado originalmente por NVIDIA, pensado para generar secuencias de acciones motoras a partir de observaciones visuales y descripciones de tareas. Esta ficha concreta corresponde a un ajuste fino completo (full fine-tuning) del checkpoint base `nvidia/Cosmos3-Edge-Policy-DROID`, realizado por el usuario joonyeongs dentro de un experimento de comparación de selección de datos de SFT (supervised fine-tuning) sobre el conjunto de datos DROID.

El modelo se entrenó con la receta RoboLab DROID durante 400 pasos de actualización sobre un conjunto reducido de demostraciones (10 por tarea, 6 tareas), seleccionadas mediante un criterio de proximidad a la política base. El resultado es un checkpoint que conserva exactamente la estructura del modelo base, con 3.859.003.312 parámetros y un repositorio de 9,2 GB en formato safetensors.

Su relevancia es acotada y experimental: se trata de un artefacto de investigación para evaluar cómo afecta la curación de datos al rendimiento de políticas robóticas, no de un modelo listo para producción. La evaluación en bucle cerrado (closed-loop) no se ha realizado todavía, por lo que su utilidad práctica está pendiente de validación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cosmos3 (modelo de política robótica basado en transformer generador con torre de comprensión congelada; detalles internos no disponibles) |
| Parámetros totales | 3.859.003.312 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License 1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors |
| Modelo base | nvidia/Cosmos3-Edge-Policy-DROID (revisión 0110e64ca982589f1a3d856cbdd7d465dccb79bc) |
| Pasos de entrenamiento | 400 (checkpoint iter_000000400) |
| Tamaño del repositorio | 9,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Cosmos3 del checkpoint base de NVIDIA, que combina un generador de acciones con una torre de comprensión (understanding tower). En este ajuste fino se entrenaron todos los pesos del lado del generador, mientras que la torre de comprensión permaneció congelada y se usaron pares clave-valor de texto en caché. El entrenamiento empleó la receta RoboLab DROID con un learning rate de 2e-5, calentamiento lineal de 20 pasos y decaimiento lineal hasta cero, sobre un batch global de 64 (2 GPUs × 32 × acumulación de gradiente 1).

Los datos de entrenamiento provienen del conjunto `droid_plus_lerobot_640x360_20260412`, con 10 demostraciones por tarea para 6 tareas. La selección de datos siguió un criterio de proximidad a la política base (denominado "close"), escogiendo trayectorias cuyo desvío respecto a la política base fuese mínimo. El muestreo de ventanas de trayectoria completa fue uniforme, sin currículum ni reponderación. El entrenamiento se completó en 2 GPUs A100-80GB en 2,8 horas. El código de entrenamiento está disponible en el repositorio `joonyeongs/cosmos-framework`, rama `robolab-droid-train-edge-privileged-phases` (commit `95bad15`).

## Capacidades

- Generación de secuencias de acciones robóticas: produce chunks de 32 pasos de posiciones articulares (joint positions) a partir de observaciones visuales y descripciones de tarea.
- Control de brazo robótico con pinza (gripper): el modelo está diseñado para servir con el "gripper flip" por defecto, sin pasar la opción `--no-flip-gripper`.
- Ejecución de tareas de manipulación específicas del conjunto DROID: recoger y colocar objetos en contenedores, apilar bloques en un orden determinado, etc.
- Integración con el servidor de evaluación RoboLab mediante `action_policy_server_robolab`.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de selección de datos en SFT robótico: este checkpoint forma parte de un experimento comparativo sobre criterios de curación de datos (diversidad frente a proximidad a la política base). Se usaría como punto de comparación frente a otros checkpoints del mismo estudio para medir el impacto del criterio de selección en el error de predicción de acciones.
- Investigación en políticas de imitación para manipulación: sirve para estudiar cómo se comporta un modelo de política ajustado con pocas demostraciones (10 por tarea) en tareas de pick-and-place y apilado.
- Servido en infraestructura RoboLab: se desplegaría con `python -m cosmos_framework.scripts.action_policy_server_robolab --checkpoint-path <snapshot> --port 8000 --format-prompt-as-json True --guidance-interval 960 1001` para alimentar un bucle de evaluación cerrado.
- Reproducción de experimentos de ajuste fino: al conservar el layout exacto del checkpoint base y publicar el código de entrenamiento, permite reproducir el pipeline completo con 2 A100-80GB.
- Análisis de error de predicción de acciones: el autor reporta un MAE medio de 0,1424 rad en chunks de 32 pasos sobre el conjunto `cosmos3-edge-pyrua-sol-fixed-150`, útil como referencia para comparar variantes de entrenamiento.
- Base para futuros ajustes finos: al ser un full fine-tune del checkpoint de NVIDIA, puede servir como punto de partida para experimentos posteriores con otras recetas o conjuntos de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor incluye una comprobación de exportación que no constituye una evaluación de política, comparando acciones predichas frente a acciones demostradas:

| Episodio | Frame | Tarea | MAE (rad) |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0,1390 |
| 0 | 69 | Put the lizard away in the bin | 0,0965 |
| 25 | 0 | Put the canned food in the grey bin | 0,0425 |
| 25 | 60 | Put the canned food in the grey bin | 0,0699 |
| 50 | 0 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,2467 |
| 50 | 292 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,1136 |
| 75 | 0 | Put all the red things in the grey bin | 0,2690 |
| 75 | 225 | Put all the red things in the grey bin | 0,1622 |
| | | **Media** | **0,1424** |

El éxito en bucle cerrado de RoboLab no ha sido evaluado todavía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.859 millones de parámetros en precisión completa (fp32) se requerirían aproximadamente 15,4 GB solo para pesos, más memoria para activaciones y cachés.
- GPU recomendadas: el entrenamiento se realizó con 2× A100-80GB; para inferencia se recomienda al menos una GPU con capacidad suficiente para el checkpoint completo.
- Cabe en GPU de consumo: no confirmado; dependería de la cuantización, que no está documentada.
- Opciones de despliegue: servidor específico `cosmos_framework.scripts.action_policy_server_robolab` con los parámetros indicados en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (cosmos3-edge-policy-droid-base-aligned-code-close-10-fixed-full-ft-400) | 3.859.003.312 | no disponible | OpenMDW 1.1 | Hugging Face (0 descargas) |
| nvidia/Cosmos3-Edge-Policy-DROID (base) | no disponible | no disponible | OpenMDW 1.1 | Hugging Face |
| Otras variantes del experimento de selección de datos de joonyeongs | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigación: no ha sido evaluado en bucle cerrado (closed-loop success no evaluado), por lo que no hay evidencia de éxito en tareas reales.
- El MAE reportado (0,1424 rad de media) mide únicamente la proximidad a las acciones demostradas, no la calidad de la política ni la tasa de éxito.
- Entrenado con solo 10 demostraciones por tarea y 6 tareas, lo que limita severamente su generalización a otras tareas u objetos.
- Requiere servir con el "gripper flip" por defecto; pasar `--no-flip-gripper` puede degradar el comportamiento.
- Licencia OpenMDW 1.1: es necesario revisar sus términos para uso comercial, ya que se trata de una licencia "other" con condiciones específicas.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas, aunque al ser un modelo de política robótica estos conceptos aplican de forma distinta a los modelos de lenguaje.
- Sin descargas ni validación por la comunidad (0 descargas, 0 likes en el momento de la consulta).
- La información sobre cuantización, contexto e idiomas no está disponible, lo que dificulta planificar su despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-base-aligned-code-close-10-fixed-full-ft-400
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Código de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Conjunto de datos de referencia: https://huggingface.co/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Conjunto de datos de entrenamiento: https://huggingface.co/joonyeongs/cosmos3-edge-base-aligned-code-close-10-fixed
