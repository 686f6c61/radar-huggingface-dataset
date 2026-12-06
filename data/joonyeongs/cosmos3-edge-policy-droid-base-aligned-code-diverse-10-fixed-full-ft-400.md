# joonyeongs/cosmos3-edge-policy-droid-base-aligned-code-diverse-10-fixed-full-ft-400

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de política (policy model) para control robótico desarrollado originalmente por NVIDIA dentro de la familia Cosmos3. Esta ficha concreta corresponde a un ajuste fino (fine-tuning) completo del generador realizado por el usuario joonyeongs sobre el checkpoint base `nvidia/Cosmos3-Edge-Policy-DROID`, como parte de un experimento de comparación de criterios de selección de datos de SFT (supervised fine-tuning). El modelo resuelve el problema de generar trayectorias de acciones (chunks de posiciones articulares) a partir de observaciones visuales y descripciones de tarea en el entorno RoboLab con el dataset DROID.

El ajuste se realizó sobre un subconjunto de 10 demostraciones por tarea en 6 tareas (60 trayectorias en total), seleccionadas con un criterio de diversidad relativa a la política base. Se entrenaron únicamente los pesos del generador (torre de comprensión congelada, K/V de texto cacheadas) durante 400 pasos con un batch global de 64 y una tasa de aprendizaje de 2e-5, empleando 2 GPUs A100-80GB durante 3 horas. El checkpoint resultante tiene 3.859 millones de parámetros en formato safetensors y un tamaño de repositorio de 9,2 GB.

La relevancia de esta publicación es fundamentalmente metodológica: forma parte de un estudio sobre cómo afecta la selección de datos (diversidad frente a proximidad a la política base) al rendimiento de políticas robóticas ajustadas. No se ha evaluado todavía el éxito en bucle cerrado en RoboLab, por lo que los datos disponibles son únicamente de error de reconstrucción de acciones, no de éxito de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3 (familia cosmos3_omni, librería `cosmos`); generador de política con torre de comprensión congelada |
| Parametros totales | 3.859.003.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | OpenMDW License 1.1 (heredada del modelo base) |
| Formato de pesos | safetensors (mismo layout que el checkpoint base; solo difieren los shards del transformer) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Cosmos3 en su variante Edge-Policy, orientada a la generación de acciones robóticas. El ajuste fino es de tipo "generator full fine-tuning": se entrenan todos los pesos del lado generador mientras la torre de comprensión permanece congelada con las claves y valores (K/V) de texto cacheadas. El checkpoint conserva exactamente el layout del modelo base `nvidia/Cosmos3-Edge-Policy-DROID` (revisión `0110e64ca982589f1a3d856cbdd7d465dccb79bc`); únicamente cambian los shards de pesos del transformer.

Los datos de entrenamiento provienen del dataset `joonyeongs/cosmos3-edge-base-aligned-code-diverse-10-fixed` (revisión `d7966dc`), con raíz `droid_plus_lerobot_640x360_20260412`. Se usaron 10 demostraciones por tarea en 6 tareas, seleccionadas mediante una política de código predefinida por tarea cuyas trayectorias se ajustan para mantenerse cercanas a la política base (criterio "close / diverse"). El muestreo fue uniforme sobre ventanas de trayectoria completa, sin currículum ni reponderación. Hiperparámetros: 400 actualizaciones (checkpoint `iter_000000400`), batch global 64 (2 GPUs × 32 × acumulación 1), tasa de aprendizaje 2e-5 con warmup lineal de 20 pasos y decaimiento lineal hasta 0. El código de entrenamiento está en la rama `robolab-droid-train-edge-privileged-phases` del repositorio `joonyeongs/cosmos-framework` (commit `95bad15`).

## Capacidades

- Generación de chunks de acciones robóticas: predice chunks de 32 pasos de posiciones articulares a partir de observaciones visuales y prompts de tarea.
- Control de políticas en el entorno RoboLab con el dataset DROID.
- Procesamiento multimodal: combina entrada visual (frames de cámara) con instrucciones de tarea en formato JSON (`--format-prompt-as-json True`).
- Servicio de inferencia mediante `action_policy_server_robolab` con intervalo de guiado configurable (`--guidance-interval 960 1001`).
- Integración con `RobolabPolicyService` (servidor de evaluación RoboLab) para consulta de políticas.
- Requiere el "gripper flip" por defecto (no debe pasarse `--no-flip-gripper`).

## Casos de uso

- Evaluación de políticas robóticas en RoboLab: el modelo se sirve con `action_policy_server_robolab` y se consulta sobre frames del entorno para obtener chunks de 32 pasos de posiciones articulares, permitiendo comparar la política ajustada con la base en tareas de manipulación.
- Estudio de selección de datos de SFT: este checkpoint forma parte del grupo W&B `data-curation-criterion-diversity-or-distribution-gap`, por lo que sirve para analizar cómo el criterio de diversidad frente a proximidad a la política base afecta al error de reconstrucción de acciones.
- Manipulación de objetos con instrucciones en lenguaje natural: tareas como "Put the lizard away in the bin" o "Stack the blocks in the order from bottom to top: red, blue, green, yellow" se resuelven generando trayectorias articulares condicionadas al frame y al prompt.
- Clasificación y recogida de objetos por color: la tarea "Put all the red things in the grey bin" demuestra capacidad de condicionamiento semántico sobre la escena visual.
- Reproducción de experimentos de ajuste fino: al conservar el layout exacto del checkpoint base, el modelo puede cargarse con las mismas herramientas que el original para replicar el entrenamiento de 400 pasos en 2 A100-80GB.
- Servicio de política en producción robótica: el servidor `action_policy_server_robolab` expone el modelo por puerto (por defecto 8000) para integrarse en bucles de control de robots manipuladores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de éxito de tarea en la información disponible; la model card indica explícitamente que el éxito en bucle cerrado en RoboLab "no ha sido evaluado todavía". El único dato numérico es una comprobación de exportación (no una evaluación de política) que compara chunks predichos de 32 pasos con acciones demostradas mediante error absoluto medio (MAE, en radianes):

| Episodio | Frame | Tarea | MAE (rad) |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0.1457 |
| 0 | 69 | Put the lizard away in the bin | 0.1013 |
| 25 | 0 | Put the canned food in the grey bin | 0.0341 |
| 25 | 60 | Put the canned food in the grey bin | 0.0585 |
| 50 | 0 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0.2320 |
| 50 | 292 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0.1199 |
| 75 | 0 | Put all the red things in the grey bin | 0.2445 |
| 75 | 225 | Put all the red things in the grey bin | 0.1569 |
| | | **Media** | **0.1366** |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.859 millones de parámetros en safetensors (9,2 GB de repositorio), la inferencia en precisión completa requiere del orden de 8-16 GB de VRAM, aunque no se confirma en la model card.
- GPU de entrenamiento documentadas: 2× A100-80GB (3,0 h para 400 pasos con batch global 64).
- GPU recomendadas para inferencia: no disponible; por tamaño, una A100 o H100 sería holgada, y probablemente una RTX 4090 (24 GB) podría alojar el modelo, pero no se confirma.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño de pesos (9,2 GB) sugiere que sí en GPUs con 16-24 GB, pero no hay dato oficial.
- Opciones de despliegue: servidor propio del framework Cosmos (`python -m cosmos_framework.scripts.action_policy_server_robolab`) y `RobolabPolicyService` para evaluación. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (joonyeongs/cosmos3-edge-policy-droid-...-400) | 3.859 M | no disponible | OpenMDW 1.1 | Hugging Face (0 descargas, 0 likes) | Fine-tune de 400 pasos sobre Cosmos3-Edge-Policy-DROID |
| nvidia/Cosmos3-Edge-Policy-DROID | no disponible (mismo layout) | no disponible | OpenMDW 1.1 | Hugging Face (modelo base oficial) | Checkpoint base de NVIDIA; este modelo lo ajusta |
| Cosmos3-Edge-Policy-DROID (otros fine-tunes de joonyeongs) | no disponible | no disponible | OpenMDW 1.1 | Hugging Face | Variantes del mismo experimento de selección de datos |

No se dispone de información sobre otros modelos de política robótica comparables (por ejemplo, de otras familias) en la documentación proporcionada.

## Limitaciones y advertencias

- No se ha evaluado el éxito en bucle cerrado en RoboLab; los únicos números disponibles son MAE de reconstrucción de acciones, que no miden éxito de tarea.
- El ajuste se realizó con solo 60 trayectorias (10 por tarea en 6 tareas), lo que limita la generalización a tareas y escenas fuera de ese conjunto.
- El modelo está especializado en el entorno RoboLab con el dataset DROID; no es un modelo de propósito general.
- La torre de comprensión está congelada, por lo que la capacidad de interpretación semántica queda fijada por el modelo base.
- Requiere servir con el "gripper flip" por defecto; pasar `--no-flip-gripper` produciría un comportamiento incorrecto.
- Licencia OpenMDW 1.1: es necesario revisar sus términos para uso comercial, ya que es una licencia "other" heredada del modelo base.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; el modelo opera sobre prompts de tarea en inglés en los ejemplos.
- Repositorio con 0 descargas y 0 likes; se trata de un checkpoint de investigación, no de un modelo validado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-base-aligned-code-diverse-10-fixed-full-ft-400
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de ajuste: https://huggingface.co/joonyeongs/cosmos3-edge-base-aligned-code-diverse-10-fixed
- Dataset de comprobación de exportación: https://huggingface.co/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Código de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
