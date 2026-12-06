# joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-farthest-10-full-ft-400

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de política (policy model) para robótica desarrollado por NVIDIA, orientado a la generación de acciones motoras a partir de observaciones visuales y de instrucciones en lenguaje natural. Este repositorio concreto es un fine-tuning completo del generador del checkpoint base `nvidia/Cosmos3-Edge-Policy-DROID`, realizado por el usuario joonyeongs dentro de un estudio comparativo de selección de datos de ajuste supervisado (SFT) para el benchmark RoboLab sobre el conjunto DROID.

El modelo parte de la familia Cosmos3, que combina una torre de comprensión multimodal (congelada durante este ajuste) con un generador de acciones. El fine-tuning se ejecutó sobre un subconjunto de 60 demostraciones (10 por tarea, 6 tareas) seleccionadas por criterio de "distancia al policy base", con 400 actualizaciones y un batch global de 64 sobre 2 GPUs A100-80GB.

Es relevante porque documenta de forma reproducible una receta de ajuste de políticas robóticas de extremo a extremo y porque forma parte de una comparativa abierta de 24 ejecuciones sobre criterios de curación de datos. El checkpoint tiene 3.859.003.312 parámetros y un tamaño de repositorio de 9,2 GB. La evaluación de éxito en bucle cerrado en RoboLab aún no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3 (torre de comprensión multimodal + generador de acciones); tipo exacto de bloque no disponible |
| Parametros totales | 3.859.003.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License 1.1 (heredada del modelo base) |
| Formato de pesos | safetensors (shards del transformer; misma estructura que el checkpoint base) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo del generador de `nvidia/Cosmos3-Edge-Policy-DROID` (revisión `0110e64ca982589f1a3d856cbdd7d465dccb79bc`). Durante el ajuste se entrenaron todos los pesos del lado del generador, mientras que la torre de comprensión permaneció congelada y se reutilizaron sus claves/valores de texto en caché. El repositorio conserva exactamente la estructura del checkpoint base; solo difieren los shards de pesos del transformer.

Los datos de entrenamiento provienen del conjunto `joonyeongs/pyrua-sol-collected-demo-farthest-10` (revisión `36bcce4`): 10 demostraciones por tarea en 6 tareas, seleccionadas como el conjunto "más lejano" (farthest) respecto a la política base entre las demos generadas por PyRUA-Lean (GPT-6.2 Sol, Codex). Se muestrearon ventanas de trayectoria completa de forma uniforme, sin currículo ni reponderación. La configuración fue: learning rate 2e-5, 20 pasos de warmup lineal, decaimiento lineal hasta 0, batch global 64 (2 GPUs × 32 × acumulación 1), 400 actualizaciones (checkpoint `iter_000000400`), sobre 2× A100-80GB durante 3,0 horas. El código de entrenamiento está en la rama `robolab-droid-train-edge-privileged-phases` del repositorio `joonyeongs/cosmos-framework` (commit `95bad15`).

## Capacidades

- Generación de acciones robóticas: predice chunks de 32 pasos de posiciones articulares a partir de observaciones visuales e instrucciones de tarea.
- Control de manipulador con pinza: el modelo está entrenado para servir con el "gripper flip" por defecto; no debe pasarse `--no-flip-gripper`.
- Comprensión de instrucciones en lenguaje natural para guiar la política (p. ej., "Put the lizard away in the bin").
- Ejecución de tareas de manipulación multiobjeto: apilar bloques en orden, clasificar objetos por color en contenedores, recoger y depositar objetos.
- Integración con el servidor de evaluación RoboLab (`RobolabPolicyService` / `action_policy_server_robolab`).
- Soporte de tool calling, agentes multi-paso, visión general, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación comparativa de curación de datos: este checkpoint es una de 24 ejecuciones que aíslan el efecto del criterio de selección de demos (farthest vs. closest, diverse, random) sobre el rendimiento de la política; sirve para decidir qué demos anotar o recolectar en nuevos proyectos.
- Investigación en aprendizaje por imitación de bajo presupuesto: con solo 60 demostraciones y 400 pasos se obtiene una política funcional, lo que permite iterar rápido sobre recetas de SFT en robótica.
- Punto de partida para fine-tuning en dominios concretos: al mantener el layout exacto del checkpoint base, se puede reutilizar como inicialización para nuevas tareas de manipulación con DROID.
- Prototipado de políticas de manipulación en simulación RoboLab: el servidor de acciones permite conectar el modelo a un entorno de evaluación y medir MAE de chunks articulares antes de lanzar evaluaciones en bucle cerrado.
- Servicio de inferencia de acciones en un pipeline de robótica: el script `action_policy_server_robolab` expone el modelo por puerto (p. ej., 8000) con formato de prompt JSON, apto para integración con un cliente de control.
- Estudio de la relación entre error de imitación y éxito de tarea: los datos de MAE publicados (media 0,1020 rad) permiten analizar la brecha entre ajuste de acciones y éxito real en bucle cerrado.
- Reproducibilidad de experimentos: las hashes de procedencia (`robolab_finetune.json`) y la rama de código permiten replicar el entrenamiento y auditar la configuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo publica una comprobación de exportación que compara chunks predichos de 32 pasos con las acciones demostradas (MAE en radianes), que **no** mide éxito de tarea:

| Episodio | Frame | Tarea | MAE (rad) |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0,0766 |
| 0 | 69 | Put the lizard away in the bin | 0,0540 |
| 25 | 0 | Put the canned food in the grey bin | 0,1096 |
| 25 | 60 | Put the canned food in the grey bin | 0,0392 |
| 50 | 0 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,0767 |
| 50 | 292 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,0721 |
| 75 | 0 | Put all the red things in the grey bin | 0,2114 |
| 75 | 225 | Put all the red things in the grey bin | 0,1768 |
| | | **Media** | **0,1020** |

El éxito en bucle cerrado en RoboLab no ha sido evaluado todavía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.859 M de parámetros, en precisión completa (fp32) se requieren aproximadamente 15,4 GB solo para pesos, más activaciones y caché de K/V.
- GPU de entrenamiento documentadas: 2× NVIDIA A100-80GB (3,0 h para 400 pasos con batch global 64).
- GPU recomendadas para inferencia: A100-80GB o H100 por coherencia con el entrenamiento; no se documenta soporte en GPUs de consumo.
- ¿Cabe en GPU de consumo? No disponible. Un modelo de ~3,9 B de parámetros podría caber en una RTX 4090 de 24 GB en fp16/bf16 si el framework lo permite, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: servidor propio del framework Cosmos (`python -m cosmos_framework.scripts.action_policy_server_robolab --checkpoint-path <snapshot> --port 8000 --format-prompt-as-json True --guidance-interval 960 1001`). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible (no es un modelo de texto estándar y no se publican pesos GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (cosmos3-edge-policy-droid…farthest-10…400) | 3.859 M | no disponible | Policy model robótico (fine-tune) | OpenMDW 1.1 | Hugging Face |
| nvidia/Cosmos3-Edge-Policy-DROID (base) | no disponible | no disponible | Policy model robótico | OpenMDW 1.1 | Hugging Face |
| Otras 23 ejecuciones del estudio de selección de datos de joonyeongs | no disponible | no disponible | Policy model robótico (fine-tunes) | OpenMDW 1.1 | Hugging Face (según el autor) |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- No se ha evaluado el éxito de tarea en bucle cerrado en RoboLab; el único dato publicado es MAE de imitación, que no equivale a rendimiento real.
- El MAE varía notablemente entre tareas (de 0,0392 a 0,2114 rad), lo que sugiere un ajuste desigual según la tarea.
- El conjunto de entrenamiento es muy reducido (60 demos, 10 por tarea, 6 tareas); la generalización a objetos, escenas o instrucciones fuera de esa distribución es incierta.
- Entrenado sobre el conjunto DROID con un subconjunto "farthest"; el sesgo de selección puede afectar al comportamiento en distribuciones distintas.
- La torre de comprensión está congelada: el modelo no aprende nuevas representaciones visuales o de lenguaje en este ajuste.
- Es obligatorio servir con el "gripper flip" por defecto; pasar `--no-flip-gripper` produce un comportamiento incorrecto de la pinza.
- Licencia OpenMDW 1.1 (heredada del modelo base): deben revisarse sus términos antes de uso comercial, ya que no es una licencia permisiva estándar tipo Apache o MIT.
- Idiomas soportados no documentados; las instrucciones de tarea están en inglés en los ejemplos.
- Sin datos de sesgos, alucinación o robustez fuera de distribución; no hay información sobre cuantizaciones ni despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-farthest-10-full-ft-400
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de entrenamiento: https://huggingface.co/datasets/joonyeongs/pyrua-sol-collected-demo-farthest-10
- Dataset de comprobación de exportación: https://huggingface.co/datasets/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Código de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
