# joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-random-10-full-ft-400

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de política (policy model) para control robótico desarrollado originalmente por NVIDIA, sobre el que el usuario joonyeongs ha publicado un ajuste fino completo. Concretamente, este repositorio contiene el resultado de un entrenamiento supervisado (SFT) de 400 pasos sobre el checkpoint base `nvidia/Cosmos3-Edge-Policy-DROID`, empleando el dataset DROID en formato LeRobot y la receta RoboLab. El modelo toma observaciones visuales y consignas en lenguaje natural y genera secuencias de acciones articulares para un brazo robótico.

El modelo pertenece a la familia Cosmos3 (arquitectura `cosmos3_omni`, servida mediante la librería `cosmos`, compatible con el ecosistema diffusers) y cuenta con 3.859.003.312 parámetros totales según los pesos safetensors. El repositorio ocupa 9,2 GB. Este ajuste concreto forma parte de un experimento más amplio de 24 ejecuciones destinado a comparar criterios de selección de datos de SFT (cercanía, diversidad, aleatoriedad y distancia respecto a la política base).

La relevancia de esta ficha es doble: por un lado, documenta un modelo de política entrenado con un presupuesto modesto (2 GPUs A100-80GB durante 2,8 horas) y, por otro, sirve como ejemplo reproducible de flujo de ajuste fino para robótica con Cosmos3. No obstante, conviene subrayar que el autor no ha evaluado el éxito en tareas cerradas (closed-loop) en RoboLab; solo se ha realizado una comprobación de exportación comparando las acciones predichas con las demostradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | cosmos3_omni (familia Cosmos3, policy model; pesos compatibles con diffusers) |
| Parámetros totales | 3.859.003.312 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License 1.1 (heredada del modelo base) |
| Formato de pesos | safetensors |
| Modelo base | nvidia/Cosmos3-Edge-Policy-DROID (revisión 0110e64ca982589f1a3d856cbdd7d465dccb79bc) |
| Librería | cosmos |
| Tamaño del repositorio | 9,2 GB |
| Pasos de entrenamiento | 400 (checkpoint iter_000000400) |
| Batch global | 64 (2 GPUs × 32 × acumulación 1) |
| Tasa de aprendizaje | 2e-05, warmup lineal de 20 pasos, decaimiento lineal a 0 |
| Hardware de entrenamiento | 2× A100-80GB (2,8 h) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `cosmos3_omni` de la familia Cosmos3 de NVIDIA, un policy model multimodal que consume observaciones visuales y consignas textuales para producir chunks de acciones articulares (en este caso, 32 pasos de posiciones articulares). El repositorio mantiene exactamente la estructura del checkpoint base: únicamente difieren las shards de pesos del transformer; el resto de componentes (torre de comprensión, etc.) se conservan tal cual.

El ajuste fino es completo en el lado del generador ("Generator full fine-tuning"): se entrenan todos los pesos del generador, mientras que la torre de comprensión permanece congelada (con caché de K/V textuales). Se usó el dataset `droid_plus_lerobot_640x360_20260412`, con 10 demostraciones por tarea y 6 tareas, muestreadas de forma uniforme sobre todas las ventanas de trayectoria completa (sin currículo ni reponderación). El conjunto de datos se eligió aleatoriamente entre los rollouts exitosos de un ajuste anterior, siguiendo un criterio de diversidad/distribución. El entrenamiento se realizó con el código de `joonyeongs/cosmos-framework` (rama `robolab-droid-train-edge-privileged-phases`, commit de entrenamiento `95bad15`). No se menciona en la información disponible el uso de RLHF, DPO ni datos multimodales adicionales.

## Capacidades

- Generación de acciones robóticas: produce chunks de 32 pasos de posiciones articulares a partir de observaciones visuales y consignas en lenguaje natural.
- Control de brazo robótico en tareas de manipulación (recoger, apilar, clasificar objetos) dentro del entorno RoboLab/DROID.
- Condicionamiento por instrucciones en lenguaje natural (por ejemplo, "Put the lizard away in the bin").
- Integración con el servidor de evaluación RoboLab (`action_policy_server_robolab`), que expone el modelo como servicio de política en el puerto indicado.
- Soporte de "format-prompt-as-json" y de intervalos de guidance configurables (960, 1001 en la receta de servicio).
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Manipulación robótica en laboratorio: el modelo puede servir como política de control para un brazo robótico en tareas de recogida y clasificación de objetos, usando las observaciones de cámara y la consigna textual como entrada.
- Evaluación de recetas de ajuste fino: al formar parte de un conjunto de 24 ejecuciones comparables, permite reproducir y contrastar criterios de selección de datos de SFT (cercanía, diversidad, aleatoriedad, distancia) con un coste de entrenamiento bajo (2,8 h en 2 A100).
- Prototipado rápido de políticas DROID: con solo 400 pasos y batch global 64, sirve como punto de partida para experimentos de ajuste sobre el dataset DROID antes de invertir en entrenamientos mayores.
- Servicio de política en RoboLab: mediante `action_policy_server_robolab` se puede desplegar como servidor y consultar con frames reales para comparar acciones predichas frente a demostraciones (como en la comprobación de exportación del autor).
- Investigación en selección de datos: el repositorio documenta la procedencia y los hashes (`robolab_finetune.json`), lo que facilita la trazabilidad en estudios de curación de datos.
- Base para ajustes posteriores: al conservar la estructura exacta del checkpoint base, puede reutilizarse como inicialización para nuevos fine-tunes sobre otras tareas o datasets.
- Validación de pipelines de exportación: la comprobación de exportación con `RobolabPolicyService` sirve para verificar que el checkpoint se carga y produce acciones coherentes antes de lanzar evaluaciones cerradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor incluye únicamente una comprobación de exportación (no una evaluación de éxito de tarea) que compara los chunks de 32 pasos predichos con las acciones demostradas, en radianes (MAE):

| Episodio | Frame | Tarea | MAE |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0,1486 |
| 0 | 69 | Put the lizard away in the bin | 0,0576 |
| 25 | 0 | Put the canned food in the grey bin | 0,0617 |
| 25 | 60 | Put the canned food in the grey bin | 0,0447 |
| 50 | 0 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,1769 |
| 50 | 292 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,0672 |
| 75 | 0 | Put all the red things in the grey bin | 0,2353 |
| 75 | 225 | Put all the red things in the grey bin | 0,1183 |
| | | **Media** | **0,1138** |

El éxito en tareas cerradas (closed-loop success) en RoboLab no ha sido evaluado todavía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el entrenamiento usó 2× A100-80GB con batch global 64; el repositorio pesa 9,2 GB en safetensors, lo que da una cota inferior del espacio en disco necesario.
- GPU recomendadas: no disponible. El autor solo documenta el hardware de entrenamiento (A100-80GB).
- ¿Cabe en GPU de consumo? No disponible; no se han publicado requisitos de VRAM ni configuraciones de cuantización.
- Opciones de despliegue: servidor de política RoboLab mediante `python -m cosmos_framework.scripts.action_policy_server_robolab --checkpoint-path <snapshot> --port 8000 --format-prompt-as-json True --guidance-interval 960 1001`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-random-10-full-ft-400) | 3.859.003.312 | no disponible | MAE media de exportación 0,1138 rad; sin evaluación cerrada | OpenMDW 1.1 | Hugging Face, 0 descargas |
| nvidia/Cosmos3-Edge-Policy-DROID (base) | no disponible en la información | no disponible | no disponible | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400 (ajuste previo del mismo autor) | no disponible en la información | no disponible | no disponible | OpenMDW 1.1 | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- No se ha evaluado el éxito en tareas cerradas (closed-loop) en RoboLab; la única métrica publicada es un MAE de exportación, que no mide éxito de tarea.
- El entrenamiento se realizó con un presupuesto reducido (400 pasos, 2,8 h en 2 A100) y 10 demostraciones por tarea en 6 tareas; la generalización a otras tareas u objetos no está documentada.
- El conjunto de datos de ajuste se eligió aleatoriamente entre rollouts exitosos de un ajuste anterior; puede introducir sesgos de selección no cuantificados.
- Es imprescindible servir el modelo con el "gripper flip" por defecto: no se debe pasar `--no-flip-gripper`.
- La torre de comprensión permanece congelada; el modelo hereda las limitaciones del checkpoint base en esa parte.
- Licencia OpenMDW 1.1: es necesario revisar sus términos para uso comercial antes de desplegar el modelo en producción.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos específicos de alucinación; al tratarse de un policy model, el riesgo principal es la generación de acciones incorrectas o inseguras en entornos físicos.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso comunitario ni validación externa.
- Los requisitos de VRAM, cuantización y latencia no están disponibles, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-random-10-full-ft-400
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de ajuste: https://huggingface.co/datasets/joonyeongs/pyrua-sol-collected-demo-finetuned-model-rollout-random-10
- Ajuste previo (origen de los rollouts): https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400
- Dataset de comprobación de exportación: https://huggingface.co/datasets/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Código de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
