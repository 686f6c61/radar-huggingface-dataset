# joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-farthest-25-full-ft-1k

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de política (policy model) para robótica desarrollado por NVIDIA, diseñado para generar secuencias de acciones motoras a partir de observaciones visuales e instrucciones en lenguaje natural. Esta ficha concreta corresponde a un fine-tuning realizado por el usuario joonyeongs sobre el checkpoint base `nvidia/Cosmos3-Edge-Policy-DROID`, dentro de una campaña de 24 experimentos que comparan distintas estrategias de selección de datos de ajuste supervisado (SFT) para el benchmark RoboLab con el conjunto de datos DROID.

El modelo resultante se ha entrenado con 1.000 pasos de full fine-tuning (lr 2e-5) sobre 25 demostraciones por tarea en 6 tareas, seleccionadas por el criterio "farthest" (las más alejadas respecto a la política base) a partir de rollouts exitosos. El checkpoint tiene 3.859.003.312 parámetros y un tamaño de repositorio de 9,2 GB, lo que lo sitúa en la gama "Edge" de la familia Cosmos3, pensada para despliegue en entornos con recursos limitados.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de política listo para servir en evaluación RoboLab; por otro, forma parte de un estudio sistemático sobre cómo la selección de datos afecta al rendimiento de políticas robóticas, un problema abierto en el aprendizaje por imitación a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3 (modelo de política vision-language-action, familia Cosmos3-Edge); detalles internos no disponibles |
| Parametros totales | 3.859.003.312 (3,86 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License 1.1 |
| Formato de pesos | safetensors |
| Modelo base | nvidia/Cosmos3-Edge-Policy-DROID (revision 0110e64ca982589f1a3d856cbdd7d465dccb79bc) |
| Tipo de ajuste | Full fine-tuning del generador (torre de comprensión congelada, K/V de texto en caché) |
| Pasos de entrenamiento | 1.000 (checkpoint iter_000001000) |
| Hardware de entrenamiento | 2 x A100-80GB, 6,7 h |
| Tamano del repositorio | 9,2 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Cosmos3 de NVIDIA, etiquetada como `cosmos3_omni` y basada en la librería `cosmos` y `diffusers`. La arquitectura concreta no se detalla en la información disponible, pero la model card describe una separación entre una "torre de comprensión" (understanding tower, encargada de procesar el texto y cuya K/V se cachea durante el entrenamiento) y un "generador" que produce las acciones. El fine-tuning aplica actualización completa de pesos solo al lado generador, manteniendo congelada la torre de comprensión, lo que reduce el coste computacional del ajuste.

El entrenamiento se realizó sobre el conjunto `droid_plus_lerobot_640x360_20260412` con resolución de 640x360, usando un pool único de muestreo (sin currículum ni reponderación). Se emplearon 25 demostraciones por tarea en 6 tareas, seleccionadas por el criterio "farthest" respecto a la política base, a partir de rollouts exitosos del modelo previo `cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400`. La configuración fue: batch global 64 (2 GPUs x 32 x accum 1), 1.000 actualizaciones, 50 pasos de warmup lineal y decaimiento lineal hasta 0, con learning rate 2e-5. El entrenamiento completo consumió 6,7 horas en 2 A100-80GB. No se menciona uso de RLHF ni DPO; es SFT puro sobre demostraciones.

## Capacidades

- Generación de políticas de acción robótica: produce chunks de 32 pasos de posiciones articulares (joint positions) a partir de observaciones visuales e instrucciones de tarea.
- Control visomotor guiado por lenguaje: interpreta instrucciones como "Put the lizard away in the bin" o "Stack the blocks in the order from bottom to top: red, blue, green, yellow".
- Integración con RoboLab: se sirve mediante `action_policy_server_robolab` con formato de prompt JSON y guidance interval configurable.
- Ejecución multi-paso: genera trayectorias de 32 acciones por inferencia, adecuadas para control en bucle cerrado.
- Ajuste específico al dominio DROID: entrenado sobre el dataset DROID con imágenes de 640x360.
- No se documentan capacidades de tool calling, agentes de texto, visión general, audio ni multilingüismo; es un modelo especializado en política robótica.

## Casos de uso

- Evaluación de políticas en RoboLab: servir el checkpoint con `action_policy_server_robolab` en el puerto 8000 y consultarlo con el servidor de evaluación RoboLab para medir éxito en bucle cerrado en las 6 tareas de entrenamiento.
- Estudio de selección de datos SFT: este checkpoint es una de las 24 variantes del estudio que compara criterios (closest, diverse, random, farthest) de selección de demostraciones; sirve como referencia para analizar el impacto del criterio "farthest" en el error de acción.
- Manipulación de objetos en entornos domésticos simulados: tareas como apilar bloques por color o depositar objetos en contenedores, usando las instrucciones en lenguaje natural y las observaciones de 640x360.
- Baseline para fine-tuning posterior: al compartir exactamente el layout del checkpoint base (solo cambian los shards del transformer), puede reutilizarse como punto de partida para nuevos ajustes sobre otras tareas o datasets.
- Reproducción de experimentos: el repositorio incluye el código de entrenamiento (rama `robolab-droid-train-edge-privileged-phases`) y el fichero de procedencia `robolab_finetune.json`, lo que permite reproducir el pipeline con 2 A100-80GB en aproximadamente 6,7 horas.
- Investigación en aprendizaje por imitación con pocos datos: con solo 25 demostraciones por tarea, es un caso práctico para estudiar la eficiencia de datos en políticas visomotoras.
- Validación de exportación de checkpoints: el propio autor usa el modelo para comprobar que el checkpoint exportado se carga correctamente en `RobolabPolicyService` y produce chunks de acción coherentes con las demostraciones (MAE medio de 0,1202 rad).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo de política robótica y no de un LLM general. El autor sí proporciona una comprobación de exportación (no una evaluación de éxito de tarea) comparando las acciones predichas de 32 pasos con las demostradas, en radianes:

| Episodio | Frame | Tarea | MAE (rad) |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0,1038 |
| 0 | 69 | Put the lizard away in the bin | 0,0551 |
| 25 | 0 | Put the canned food in the grey bin | 0,0702 |
| 25 | 60 | Put the canned food in the grey bin | 0,0559 |
| 50 | 0 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,2263 |
| 50 | 292 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,0981 |
| 75 | 0 | Put all the red things in the grey bin | 0,2263 |
| 75 | 225 | Put all the red things in the grey bin | 0,1257 |
| | | **Media** | **0,1202** |

El autor indica explícitamente que el éxito en bucle cerrado de RoboLab no se ha evaluado todavía, por lo que no hay tasas de éxito publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3,86 B parámetros en safetensors (probablemente bf16/fp16), el peso ronda los 7,7 GB, por lo que se necesitan al menos ~10-12 GB de VRAM para cargar el modelo sin cuantizar, más el overhead del servidor de política y del procesamiento de imágenes.
- GPU recomendadas: el entrenamiento se realizó en 2 x A100-80GB; para inferencia, una A100, H100 o L40S son opciones seguras. Una RTX 4090 (24 GB) debería poder alojar el modelo sin cuantización, aunque no se confirma en la información disponible.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 o RTX 3090 (24 GB), dado el tamaño de pesos; no confirmado por el autor.
- Opciones de despliegue: servidor específico `cosmos_framework.scripts.action_policy_server_robolab` (puerto 8000, `--format-prompt-as-json True`, `--guidance-interval 960 1001`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que es un modelo de política y no un LLM de texto.
- Latencia y throughput: no disponibles. El entrenamiento completo (1.000 pasos, batch 64) tardó 6,7 h en 2 A100-80GB, pero no se proporcionan métricas de inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables para establecer una comparativa rigurosa con otras políticas robóticas. La comparación más directa es con el checkpoint base y con las otras variantes del mismo estudio de selección de datos:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (farthest, 25 demos, 1k pasos) | 3,86 B | no disponible | OpenMDW 1.1 | Hugging Face |
| nvidia/Cosmos3-Edge-Policy-DROID (base) | 3,86 B (mismo layout) | no disponible | OpenMDW 1.1 | Hugging Face |
| cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400 (modelo previo) | no disponible | no disponible | no disponible | Hugging Face (joonyeongs) |
| Otras 23 variantes del estudio de selección de datos | 3,86 B (mismo layout) | no disponible | OpenMDW 1.1 | Hugging Face (joonyeongs) |

No se conocen modelos de política de tamaño y tarea equivalentes con datos públicos de rendimiento en la información proporcionada; por tanto, la comparativa de rendimiento se marca como no disponible.

## Limitaciones y advertencias

- No se ha evaluado el éxito en bucle cerrado en RoboLab; el único dato numérico es una comprobación de exportación (MAE de acciones), que no mide si las tareas se completan.
- El MAE medio de 0,1202 rad incluye casos con error alto (0,2263 rad en el frame inicial de dos tareas), lo que sugiere desviaciones notables al inicio de episodios.
- El modelo está entrenado sobre solo 6 tareas y 25 demostraciones por tarea; su generalización a otras tareas, objetos o entornos no está documentada.
- Es un modelo de política especializado, no un LLM de propósito general: no debe esperarse razonamiento textual, código ni capacidades multilingües.
- Sesgos conocidos: no documentados, pero al entrenarse sobre DROID (dataset de robótica con sesgos de entorno, iluminación y objetos) hereda las limitaciones de distribución de ese conjunto.
- Riesgo de alucinación: en el contexto de políticas visomotoras, se traduce en acciones incorrectas o inseguras ante observaciones fuera de distribución; no hay evaluación de seguridad publicada.
- Restricciones de licencia: OpenMDW License 1.1; es necesario revisar los términos para uso comercial, ya que la model card la etiqueta como `license: other` con nombre `openmdw1.1-license`.
- Detalle crítico de despliegue: debe servirse con el flip de gripper por defecto; no se debe pasar `--no-flip-gripper`, o el control del efector final será incorrecto.
- El repositorio solo difiere del checkpoint base en los shards del transformer; mezclar shards de otros checkpoints puede producir un modelo inconsistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-farthest-25-full-ft-1k
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de entrenamiento: https://huggingface.co/datasets/joonyeongs/pyrua-sol-collected-demo-finetuned-model-rollout-farthest-25
- Modelo previo usado para generar rollouts: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400
- Dataset de frames para la comprobación de exportación: https://huggingface.co/datasets/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Código de entrenamiento (rama `robolab-droid-train-edge-privileged-phases`): https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
