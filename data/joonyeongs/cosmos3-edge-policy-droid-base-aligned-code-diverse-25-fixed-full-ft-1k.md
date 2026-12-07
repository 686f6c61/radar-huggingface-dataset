# joonyeongs/cosmos3-edge-policy-droid-base-aligned-code-diverse-25-fixed-full-ft-1k

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de politica (policy model) para control robótico de manipulación, desarrollado por NVIDIA sobre su familia Cosmos3. Este repositorio concreto es un fine-tuning completo del checkpoint base `nvidia/Cosmos3-Edge-Policy-DROID` realizado por el usuario joonyeongs dentro de un experimento comparativo de selección de datos para SFT (supervised fine-tuning) en el entorno RoboLab. El modelo toma observaciones visuales y consignas de tarea y predice secuencias de acciones de 32 pasos en forma de posiciones articulares (joint-position chunks), lo que lo sitúa en la categoría de modelos de política visomotora de tipo vision-language-action (VLA) especializados.

El fine-tuning parte del dataset DROID en formato LeRobot (resolución 640x360) y emplea una receta concreta del autor: 25 demostraciones por tarea sobre 6 tareas, seleccionadas mediante una política de código por tarea que mantiene las trayectorias cercanas a la política base (criterio de diversidad relativa al gap con la política base). Se entrenaron 1.000 pasos con batch global 64 en 2 GPUs A100-80GB durante 8,2 horas, con learning rate 2e-5, 50 pasos de warmup y decaimiento lineal.

El modelo tiene 3.859.003.312 parámetros y un tamaño de repositorio de 9,2 GB en formato safetensors, con la misma estructura que el checkpoint base (solo difieren los shards de pesos del transformer). Es relevante ahora porque forma parte de una comparativa abierta sobre cómo la selección de datos afecta al rendimiento de políticas robóticas, y porque reutiliza la licencia OpenMDW 1.1 del modelo base. No se ha evaluado todavía en éxito de tarea en bucle cerrado (closed-loop).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3 (transformer generador con torre de comprensión congelada; pesos K/V de texto en caché) |
| Parametros totales | 3.859.003.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License 1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (repo de 9,2 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo del generador de `nvidia/Cosmos3-Edge-Policy-DROID` (revisión `0110e64ca982589f1a3d856cbdd7d465dccb79bc`). En concreto, se ajustan todos los pesos del lado generador, mientras que la torre de comprensión permanece congelada y se sirve mediante caché de K/V de texto. El repositorio mantiene exactamente el layout del checkpoint base; solo cambian los shards de pesos del transformer.

El entrenamiento emplea el dataset DROID en formato LeRobot a 640x360 (`droid_plus_lerobot_640x360_20260412`), con 25 demostraciones por tarea sobre 6 tareas, elegidas mediante una política de código predefinida por tarea que selecciona trayectorias cercanas a la política base (criterio "close/diverse" relativo al gap con la política base). Se muestrean ventanas de trayectoria completa de forma uniforme, sin curriculum ni reponderación. La configuración es: 1.000 updates (checkpoint `iter_000001000`), batch global 64 (2 GPUs × 32 × acumulación 1), learning rate 2e-5 con 50 pasos de warmup lineal y decaimiento lineal a 0, en 2× A100-80GB durante 8,2 horas. El código de entrenamiento está en la rama `robolab-droid-train-edge-privileged-phases` del repositorio `joonyeongs/cosmos-framework` (commit de entrenamiento `95bad15`). La procedencia y los hashes están en `robolab_finetune.json`.

## Capacidades

- Predicción de acciones robóticas: genera chunks de 32 pasos de posiciones articulares (joint-position) a partir de observaciones visuales y consigna de tarea.
- Control visomotor para manipulación: entrenado sobre demostraciones de DROID en tareas de pick-and-place, apilado y clasificación de objetos.
- Integración con el servidor de evaluación RoboLab (`RobolabPolicyService` y `action_policy_server_robolab`).
- Soporte de prompt en formato JSON (`--format-prompt-as-json True`) y guiado por intervalo (`--guidance-interval 960 1001`).
- Servido con el flip de pinza por defecto (no debe pasarse `--no-flip-gripper`).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Modo thinking, visión o audio adicional: no disponible.

## Casos de uso

- Investigación en selección de datos para SFT robótico: este checkpoint es una pieza de una comparativa sobre cómo distintos criterios de curación de datos (diversidad frente a cercanía a la política base) afectan al rendimiento; se usaría como punto de comparación frente a otros checkpoints del mismo experimento.
- Reproducción de experimentos de fine-tuning: permite replicar la receta RoboLab DROID (25 demos × 6 tareas, 1k pasos, lr 2e-5) y verificar los resultados con el código de entrenamiento publicado.
- Evaluación de políticas en RoboLab: se sirve con `action_policy_server_robolab` para medir éxito en bucle cerrado en tareas de manipulación como "Put the lizard away in the bin" o "Stack the blocks in the order from bottom to top".
- Baseline para manipulación con DROID: útil como referencia inicial al entrenar políticas sobre el dataset DROID en formato LeRobot a 640x360.
- Análisis de error de predicción de acciones: el chequeo de exportación permite medir el MAE entre chunks predichos y acciones demostradas para diagnosticar desalineaciones.
- Desarrollo de pipelines de evaluación VLA: sirve para probar la infraestructura de servidor de políticas (puerto 8000, prompt JSON, guiado) antes de desplegar modelos mayores.
- Estudio del efecto del gap con la política base: al seleccionar trayectorias cercanas a la política base, permite analizar si esa cercanía reduce el error de imitación en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta un chequeo de exportación (no es una evaluación de política) con el error absoluto medio (MAE, en radianes) entre chunks predichos de 32 pasos y acciones demostradas:

| Episodio | Frame | Tarea | MAE |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0,1286 |
| 0 | 69 | Put the lizard away in the bin | 0,1050 |
| 25 | 0 | Put the canned food in the grey bin | 0,0358 |
| 25 | 60 | Put the canned food in the grey bin | 0,0474 |
| 50 | 0 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,2356 |
| 50 | 292 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,1222 |
| 75 | 0 | Put all the red things in the grey bin | 0,2403 |
| 75 | 225 | Put all the red things in the grey bin | 0,1643 |
| | | **Media** | **0,1349** |

El éxito en bucle cerrado en RoboLab no se ha evaluado todavía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.859 millones de parámetros en safetensors (9,2 GB), la inferencia en precisión completa requeriría del orden de 8-16 GB de VRAM solo para pesos, más memoria para activaciones y caché K/V.
- GPU de entrenamiento documentadas: 2× A100-80GB (8,2 horas para 1.000 pasos con batch global 64).
- GPU recomendadas para inferencia: no disponible; por tamaño, una GPU de 24 GB o superior (RTX 4090, A100, H100) sería suficiente para cargar los pesos, aunque no se confirma en la información.
- ¿Cabe en GPU de consumo? Probablemente sí en GPUs de 24 GB o más, pero no está confirmado en la información disponible.
- Opciones de despliegue: servidor de políticas RoboLab (`action_policy_server_robolab`) y `RobolabPolicyService`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (joonyeongs/cosmos3-edge-policy-droid-...-full-ft-1k) | 3.859 M | no disponible | MAE medio 0,1349 (chequeo de exportación) | OpenMDW 1.1 | Hugging Face |
| nvidia/Cosmos3-Edge-Policy-DROID (base) | no disponible | no disponible | no disponible | OpenMDW 1.1 | Hugging Face |
| Otros checkpoints de la comparativa SFT de datos de joonyeongs | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No se ha evaluado el éxito en bucle cerrado en RoboLab; el MAE de exportación no mide éxito de tarea.
- El modelo está especializado en 6 tareas concretas de DROID; su generalización a otras tareas o entornos no está documentada.
- El MAE varía notablemente entre tareas (de 0,0358 a 0,2403 rad), lo que sugiere un rendimiento desigual según la tarea.
- Debe servirse con el flip de pinza por defecto; pasar `--no-flip-gripper` puede producir acciones incorrectas.
- Licencia OpenMDW 1.1: es necesario revisar sus términos para uso comercial; no es una licencia permisiva estándar tipo Apache 2.0.
- Idiomas soportados no disponibles; el modelo es de control robótico, no de generación de texto multilingüe.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- Repositorio con 0 descargas y 0 likes; es un checkpoint de investigación, no un modelo validado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-base-aligned-code-diverse-25-fixed-full-ft-1k
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de entrenamiento: https://huggingface.co/joonyeongs/cosmos3-edge-base-aligned-code-diverse-25-fixed
- Dataset de chequeo de exportación: https://huggingface.co/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Código de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
