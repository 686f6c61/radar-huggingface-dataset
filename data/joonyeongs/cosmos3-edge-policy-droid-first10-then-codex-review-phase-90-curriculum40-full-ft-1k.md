# joonyeongs/cosmos3-edge-policy-droid-first10-then-codex-review-phase-90-curriculum40-full-ft-1k

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de política (policy model) para control robótico derivado de nvidia/Cosmos3-Edge-Policy-DROID. Lo publica el usuario joonyeongs en Hugging Face como resultado de un ajuste fino completo (full fine-tuning) del generador sobre el conjunto de datos DROID, siguiendo la receta RoboLab. El modelo no es un LLM conversacional: es un modelo de acción que, dada una observación visual y una instrucción de tarea, predice secuencias de posiciones articulares (chunks de 32 pasos) para un brazo robótico.

El checkpoint corresponde a la variante de entrenamiento `first10_then_codex_review_phase_90_curriculum40_edge_full_bs64_1k`, que aplica un currículo de datos sobre un único schedule de 1.000 actualizaciones. Durante las primeras 400 actualizaciones (40 %) se entrena solo con los primeros 10 demos por tarea de un dataset de 150 episodios (60 episodios, 17.178 ventanas de trayectoria completa); después, el mismo run continúa 600 actualizaciones más sobre un dataset de 90 episodios (35.360 ventanas). El resultado es un modelo de 3.859.003.312 parámetros (3,86 mil millones) empaquetado en safetensors, con un tamaño de repositorio de 9,2 GB.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de fine-tuning de políticas robóticas con currículo de datos sobre la familia Cosmos3, y como punto de partida para evaluaciones en RoboLab. La model card advierte explícitamente de que el éxito en bucle cerrado (closed-loop success) todavía no se ha evaluado; la única métrica publicada es un error absoluto medio (MAE) de 0,1134 rad en la comparación de chunks predichos frente a acciones demostradas, que no mide éxito de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3 (familia Cosmos de NVIDIA); modelo de política con torre de comprensión congelada y generador ajustado; detalles de capas no disponibles |
| Parametros totales | 3.859.003.312 (3,86 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (las instrucciones de tarea son texto en inglés en los ejemplos de la model card) |
| Licencia | OpenMDW License 1.1 (heredada del modelo base) |
| Formato de pesos | safetensors (mismo layout que el checkpoint base; solo difieren los shards del transformer) |

## Arquitectura y entrenamiento

El modelo parte de nvidia/Cosmos3-Edge-Policy-DROID (revisión `0110e64ca982589f1a3d856cbdd7d465dccb79bc`) y aplica un fine-tuning completo del generador: se entrenan todos los pesos del lado generador, mientras que la torre de comprensión permanece congelada con K/V de texto cacheadas. El entrenamiento usa un único pool de muestreo, 1.000 pasos con batch global 64 (2 GPUs × 32 × acumulación 1), learning rate 2e-5 con warmup lineal de 50 pasos y decaimiento lineal hasta 0. Se ejecutó en 2× A100-80GB durante 6,8 horas, con checkpoints cada 200 pasos y el código de entrenamiento en la rama `robolab-droid-train-edge-privileged-phases` del repositorio joonyeongs/cosmos-framework (commit `95bad15`).

La innovación destacable no está en la arquitectura sino en la estrategia de datos: un currículo en dos fases dentro de un mismo schedule. Las actualizaciones 0-399 usan exclusivamente los primeros 10 demos por tarea de joonyeongs/cosmos3-edge-pyrua-sol-fixed-150 (60 episodios, 17.178 ventanas de trayectoria completa), y las actualizaciones 400-999 continúan sobre joonyeongs/cosmos3-edge-first10ft400-codex-review-phase-pyrua-sol-fixed-90 (90 episodios, 35.360 ventanas muestreadas uniformemente). El estado del modelo, el optimizador y el schedule de LR se conservan entre fases. El modelo es resumible: reenviar el archivo continúa desde el último checkpoint bajo `RESUME_ROOT`, saltando la primera fase si ya está completada. La model card indica que debe servirse con el flip de gripper por defecto (sin `--no-flip-gripper`).

## Capacidades

- Predicción de acciones robóticas: genera chunks de 32 pasos de posiciones articulares (joint positions) a partir de observaciones visuales e instrucciones de tarea en formato JSON.
- Control de brazo robótico con pinza (gripper) en tareas de manipulación: recogida y depósito de objetos, apilado de bloques, clasificación de objetos por color.
- Condicionamiento por instrucción en lenguaje natural: las tareas de ejemplo incluyen instrucciones como "Put the lizard away in the bin" o "Stack the blocks in the order from bottom to top: red, blue, green, yellow".
- Integración con el servidor de evaluación RoboLab mediante `action_policy_server_robolab` y `RobolabPolicyService`.
- Fine-tuning adicional: al conservar el layout del checkpoint base, es reutilizable como punto de partida para nuevos ajustes con la receta DROID.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento (thinking); es un modelo de política, no un asistente general.

## Casos de uso

- Manipulación robótica en laboratorio: servir el modelo con `action_policy_server_robolab` en el puerto 8000 y consultarlo desde el entorno RoboLab para generar chunks de 32 acciones articulares en tareas de pick-and-place; el MAE de 0,1134 rad en la comprobación de exportación sugiere una señal de acción razonable, aunque sin validación de éxito.
- Investigación en currículos de datos: el checkpoint sirve como referencia para estudiar el efecto de entrenar primero con pocos demos por tarea (10 por tarea) y después ampliar a 90 episodios, comparándolo con la variante que mezcla ambos datasets uniformemente durante los 1.000 pasos.
- Reproducibilidad de recetas de fine-tuning: el repositorio incluye `robolab_finetune.json` con procedencia y hashes, lo que permite reproducir el entrenamiento en 2× A100-80GB en aproximadamente 6,8 horas.
- Punto de partida para fine-tuning específico de dominio: al mantener el layout del checkpoint base, un equipo puede continuar el entrenamiento sobre su propio dataset DROID o LeRobot sin reescribir el pipeline.
- Evaluación de servidores de política: útil para probar la integración de `RobolabPolicyService` y el formato de prompt JSON antes de desplegar políticas en robots reales.
- Tareas de apilado y clasificación con instrucciones: los ejemplos de la model card (apilar bloques en orden de color, agrupar objetos rojos en un contenedor) son escenarios directamente probables para validar el condicionamiento por lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de éxito de tarea en la información disponible. La model card incluye únicamente una comprobación de exportación (no una evaluación de política) que compara chunks predichos de 32 pasos con acciones demostradas:

| Episodio | Frame | Tarea | MAE (rad) |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0,0662 |
| 0 | 69 | Put the lizard away in the bin | 0,0926 |
| 25 | 0 | Put the canned food in the grey bin | 0,0521 |
| 25 | 60 | Put the canned food in the grey bin | 0,0595 |
| 50 | 0 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,2265 |
| 50 | 292 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,0550 |
| 75 | 0 | Put all the red things in the grey bin | 0,2200 |
| 75 | 225 | Put all the red things in the grey bin | 0,1356 |
| | | **Media** | **0,1134** |

El propio autor advierte de que esto no es una medida de éxito de tarea. El éxito en bucle cerrado en RoboLab no se ha evaluado.

## Requisitos de hardware

- Entrenamiento: 2× A100-80GB, batch global 64, 6,8 horas para 1.000 pasos.
- VRAM estimada para inferencia: no disponible de forma explícita; con 3,86 mil millones de parámetros en safetensors (9,2 GB de repositorio), la inferencia en FP16 requeriría del orden de 8 GB solo para pesos, más memoria para activaciones y el servidor de política; no se publican cifras medidas.
- GPU recomendadas: no disponibles; por el tamaño, cabría en GPUs de consumo con suficiente VRAM, pero no se confirma en la información proporcionada.
- Opciones de despliegue: servidor específico `python -m cosmos_framework.scripts.action_policy_server_robolab` con `--checkpoint-path`, `--port 8000`, `--format-prompt-as-json True` y `--guidance-interval 960 1001`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no es un LLM de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| joonyeongs/cosmos3-edge-policy-droid-first10-then-codex-review-phase-90-curriculum40-full-ft-1k | 3,86 mil millones | no disponible | MAE 0,1134 rad (comprobación de exportación) | OpenMDW 1.1 | Hugging Face, 22 descargas |
| nvidia/Cosmos3-Edge-Policy-DROID (base) | no disponible | no disponible | no disponible | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-plus-codex-review-phase-90-full-ft-1k | no disponible | no disponible | no disponible | OpenMDW 1.1 | Hugging Face |
| joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400 | no disponible | no disponible | no disponible | OpenMDW 1.1 | Hugging Face |

Las alternativas son variantes del mismo linaje Cosmos3/DROID con distintas estrategias de datos; no se dispone de métricas de éxito comparables entre ellas.

## Limitaciones y advertencias

- El éxito en bucle cerrado en RoboLab no se ha evaluado; la única métrica publicada (MAE 0,1134 rad) mide ajuste a acciones demostradas, no éxito de tarea.
- El MAE es alto en algunos frames concretos (0,2265 rad en el frame 0 del episodio 50 y 0,2200 rad en el frame 0 del episodio 75), lo que sugiere mayor incertidumbre al inicio de ciertas tareas.
- Sesgos conocidos: no documentados; el modelo se entrena sobre DROID y un dataset propio de 150 episodios, por lo que su comportamiento fuera de esa distribución (objetos, brazos, cámaras o entornos distintos) es incierto.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí de predicciones de acción incorrectas o inseguras en entornos no vistos.
- Limitaciones de idioma: los idiomas soportados no están declarados; los ejemplos de instrucción están en inglés.
- Restricciones de licencia: OpenMDW 1.1; conviene revisar sus términos antes de uso comercial, especialmente por la herencia del modelo base de NVIDIA.
- Caveat de producción: debe servirse con el flip de gripper por defecto; pasar `--no-flip-gripper` altera el comportamiento esperado. El modelo es resumible y depende de `RESUME_ROOT` para continuar entrenamientos.
- El repositorio tiene 22 descargas y 0 likes, lo que indica validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-first10-then-codex-review-phase-90-curriculum40-full-ft-1k
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de la primera fase: https://huggingface.co/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Dataset de la segunda fase: https://huggingface.co/joonyeongs/cosmos3-edge-first10ft400-codex-review-phase-pyrua-sol-fixed-90
- Variante con mezcla uniforme: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-plus-codex-review-phase-90-full-ft-1k
- Checkpoint de la primera fase: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400
- Código de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
