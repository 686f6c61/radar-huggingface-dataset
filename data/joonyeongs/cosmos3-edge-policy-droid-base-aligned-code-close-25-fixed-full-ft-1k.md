# joonyeongs/cosmos3-edge-policy-droid-base-aligned-code-close-25-fixed-full-ft-1k

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de política (policy model) para control robótico desarrollado por NVIDIA, y esta ficha concreta es un ajuste fino completo del checkpoint base publicado por el usuario joonyeongs en Hugging Face. El modelo parte de nvidia/Cosmos3-Edge-Policy-DROID y se ha entrenado con la receta de fine-tuning DROID de RoboLab sobre un subconjunto de demostraciones seleccionadas por criterio de cercanía a la política base. El resultado es un checkpoint de 3.859 millones de parámetros que genera secuencias de acciones de 32 pasos en forma de posiciones articulares para un robot manipulador.

El modelo resuelve el problema de la generación de acciones motoras a partir de observaciones visuales y de instrucciones en lenguaje natural, dentro de un pipeline de robótica de imitación (imitation learning). Pertenece a la familia Cosmos3 de NVIDIA, orientada a modelos fundacionales para robótica y simulación física, y se sirve mediante el framework cosmos empaquetado en el repositorio del autor.

Es relevante ahora porque forma parte de un experimento comparativo de selección de datos para SFT (supervised fine-tuning) en robótica, y porque demuestra el flujo completo de fine-tuning completo (no LoRA) de un policy model de NVIDIA sobre hardware asequible (2× A100-80GB durante 4,2 horas). La licencia OpenMDW 1.1 y el formato safetensors facilitan su reutilización, aunque la evaluación de éxito en bucle cerrado en RoboLab aún no se ha publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cosmos3 (transformer multimodal con torre de comprensión congelada y generador de acciones); librería `cosmos` / `diffusers` |
| Parámetros totales | 3.859.003.312 (3,86 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | OpenMDW License 1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 9,2 GB |
| Modelo base | nvidia/Cosmos3-Edge-Policy-DROID (revisión 0110e64ca982589f1a3d856cbdd7d465dccb79bc) |
| Pasos de entrenamiento | 1.000 (checkpoint iter_000001000) |
| Batch global | 64 (2 GPUs × 32 × grad-accum 1) |
| Learning rate | 2e-05, warmup lineal de 50 pasos, decaimiento lineal a 0 |
| Hardware de entrenamiento | 2× A100-80GB (4,2 horas) |
| Horizonte de acción | 32 pasos (chunks de posiciones articulares) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Cosmos3, un transformer multimodal con dos componentes diferenciados: una torre de comprensión (understanding tower) que procesa las observaciones visuales y el prompt en lenguaje natural, y un generador que produce las secuencias de acciones. En este fine-tuning se congeló la torre de comprensión (con caché de K/V de texto) y se ajustaron todos los pesos del lado generador, es decir, un fine-tuning completo del generador y no un ajuste de adaptadores.

El entrenamiento se realizó sobre el dataset DROID (droid_plus_lerobot_640x360_20260412), con 25 demostraciones por tarea en 6 tareas (150 trayectorias en total). El subconjunto "close" se eligió de una política de código predefinida por tarea cuyas trayectorias se ajustaron para mantenerse cercanas a la política base (criterio de menor brecha respecto a la política base, frente a un conjunto "diverse"). Se muestrearon ventanas de trayectoria completa de forma uniforme, sin currículo ni reponderación. El entrenamiento usó 1.000 actualizaciones con batch global 64 en 2 A100-80GB durante 4,2 horas.

## Capacidades

- Generación de acciones robóticas: produce chunks de 32 pasos de posiciones articulares (joint positions) a partir de observaciones visuales y de una instrucción de tarea en lenguaje natural.
- Comprensión visuolingüística: la torre de comprensión procesa imágenes de cámara junto con el prompt de la tarea (formateado como JSON en el servidor de evaluación).
- Control de manipulador con pinza (gripper): el modelo está entrenado para servirse con el "gripper flip" por defecto; no debe pasarse `--no-flip-gripper`.
- Ejecución de tareas de manipulación: apilar bloques en orden, colocar objetos en contenedores, clasificar objetos por color, entre otras tareas del conjunto DROID.
- Integración con RoboLab: se sirve mediante `action_policy_server_robolab` y se evalúa con `RobolabPolicyService`.
- No se han documentado capacidades de tool calling, agentes multi-paso, matemáticas, código general ni audio; es un modelo especializado en política robótica.

## Casos de uso

- Manipulación robótica de pick-and-place: el modelo genera secuencias de posiciones articulares para colocar objetos en contenedores (por ejemplo, "Put the canned food in the grey bin"), adecuado porque ha sido entrenado específicamente sobre trayectorias DROID de este tipo de tareas.
- Apilamiento de bloques con orden especificado: tareas como "Stack the blocks in the order from bottom to top: red, blue, green, yellow" se benefician del condicionamiento por lenguaje del modelo, que permite especificar el orden en el prompt.
- Clasificación y agrupación de objetos por atributo: tareas como "Put all the red things in the grey bin" aprovechan la torre de comprensión visual para identificar objetos por color.
- Investigación en selección de datos para imitación: el checkpoint forma parte de un estudio comparativo de criterios de curación de datos (cercanía a la política base frente a diversidad), útil para reproducir y extender experimentos de SFT en robótica.
- Punto de partida para fine-tuning en dominios robóticos propios: al ser un fine-tuning completo sobre el checkpoint de NVIDIA, sirve como inicialización para adaptar la política a nuevas tareas o morfologías con la receta RoboLab.
- Evaluación de infraestructura de serving robótico: permite probar el servidor `action_policy_server_robolab` y el pipeline de exportación/verificación antes de desplegar políticas en un robot real o en simulación.
- Benchmarking de error de reconstrucción de acciones: el protocolo de export check (MAE entre acciones predichas y demostradas) es reutilizable para comparar checkpoints de forma rápida antes de la evaluación en bucle cerrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica un "export check" que no es una evaluación de política, sino una comparación de error absoluto medio (MAE, en radianes) entre los chunks de 32 pasos predichos y las acciones demostradas, sobre frames de joonyeongs/cosmos3-edge-pyrua-sol-fixed-150:

| Episodio | Frame | Tarea | MAE (rad) |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0,1290 |
| 0 | 69 | Put the lizard away in the bin | 0,1001 |
| 25 | 0 | Put the canned food in the grey bin | 0,0337 |
| 25 | 60 | Put the canned food in the grey bin | 0,0546 |
| 50 | 0 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,2100 |
| 50 | 292 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,0974 |
| 75 | 0 | Put all the red things in the grey bin | 0,2582 |
| 75 | 225 | Put all the red things in the grey bin | 0,1244 |
| | | **Media** | **0,1260** |

El éxito en bucle cerrado en RoboLab no se ha evaluado todavía.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9,2 GB en safetensors, por lo que la inferencia en precisión de entrenamiento (bf16/fp16) requiere aproximadamente 8-10 GB de VRAM solo para pesos, más memoria para activaciones y caché de la torre de comprensión. No se dispone de cifras oficiales de consumo total.
- GPU recomendadas: A100-80GB (usadas en el entrenamiento); para inferencia, cualquier GPU con al menos 16-24 GB de VRAM debería ser suficiente para cargar los pesos sin cuantizar, aunque no se ha verificado oficialmente.
- GPU de consumo: con 3,86 mil millones de parámetros, cabe en GPUs de consumo con 16 GB o más (RTX 4080, RTX 4090, RTX 3090) si se dispone de suficiente memoria para activaciones; no confirmado por el autor.
- Opciones de despliegue: servidor oficial `python -m cosmos_framework.scripts.action_policy_server_robolab` con `--checkpoint-path`, `--port 8000`, `--format-prompt-as-json True` y `--guidance-interval 960 1001`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (joonyeongs, DROID close 25×6, 1k pasos) | 3,86 mil M | no disponible | OpenMDW 1.1 | Hugging Face (0 descargas) | Fine-tuning completo sobre Cosmos3-Edge-Policy-DROID; MAE media 0,1260 rad en export check |
| nvidia/Cosmos3-Edge-Policy-DROID (base) | no disponible en la información | no disponible | OpenMDW 1.1 | Hugging Face (NVIDIA) | Checkpoint base sin el fine-tuning RoboLab; referencia de partida |
| Otros checkpoints del mismo autor en la comparación de selección de datos | no disponible | no disponible | OpenMDW 1.1 | Hugging Face | Variantes con criterio "diverse" y otros subconjuntos; no se dispone de sus métricas en la información proporcionada |

No se dispone de datos de benchmarks comparables con otros policy models (por ejemplo, RT-1, RT-2, OpenVLA) en la información proporcionada.

## Limitaciones y advertencias

- El éxito en bucle cerrado en RoboLab no se ha evaluado; el único dato de rendimiento es el MAE de reconstrucción de acciones, que no mide éxito de tarea.
- El modelo está entrenado sobre un conjunto muy reducido: 25 demostraciones por tarea en 6 tareas (150 trayectorias). La generalización a tareas o entornos fuera de DROID es incierta.
- Sesgos conocidos: no documentados; al entrenarse sobre DROID, hereda los sesgos de ese dataset (entornos de laboratorio, objetos y configuraciones concretas).
- Riesgo de alucinación: no aplica en el sentido de texto, pero el modelo puede generar secuencias de acciones incoherentes o inseguras fuera de la distribución de entrenamiento.
- Requisito de serving: debe servirse con el gripper flip por defecto; pasar `--no-flip-gripper` produce un comportamiento incorrecto.
- Idiomas soportados: no disponibles; el condicionamiento por lenguaje se ha entrenado con prompts en inglés del dataset DROID.
- Restricciones de licencia: OpenMDW 1.1; conviene revisar los términos en https://openmdw.ai/license/1-1/ antes de uso comercial, ya que la licencia se hereda del modelo base de NVIDIA.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- El autor indica que el repositorio tiene exactamente el layout del checkpoint base y que solo difieren los shards de pesos del transformer; verificar hashes con `robolab_finetune.json` antes de usar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-base-aligned-code-close-25-fixed-full-ft-1k
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de entrenamiento (referenciado): joonyeongs/cosmos3-edge-base-aligned-code-close-25-fixed (revisión 92a6784)
- Dataset de export check: joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Código de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases (rama `robolab-droid-train-edge-privileged-phases`, commit `95bad15`)
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Provenance y hashes: `robolab_finetune.json` (en el repositorio del modelo)
