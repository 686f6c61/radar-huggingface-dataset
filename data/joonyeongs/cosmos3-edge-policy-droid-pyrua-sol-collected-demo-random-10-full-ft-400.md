# joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-random-10-full-ft-400

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de política (policy model) para control robótico desarrollado originalmente por NVIDIA dentro de la familia Cosmos 3. Esta ficha concreta es un fine-tuning completo del checkpoint base `nvidia/Cosmos3-Edge-Policy-DROID`, realizado por el usuario joonyeongs sobre el conjunto de datos `pyrua-sol-collected-demo-random-10`, un subconjunto de 10 demostraciones por tarea en 6 tareas del dataset DROID.

El modelo resuelve el problema de generar trayectorias de acciones motoras (chunks de posiciones articulares de 32 pasos) a partir de observaciones visuales y una instrucción de tarea en lenguaje natural, en el contexto del benchmark RoboLab. La relevancia de esta publicación es metodológica: forma parte de un experimento controlado de 24 ejecuciones que compara criterios de selección de datos para fine-tuning supervisado (SFT), en este caso el criterio "random" frente a alternativas como "closest", "diverse" o "farthest" respecto a la política base.

Arquitectura de tipo transformer multimodal (etiqueta `cosmos3_omni`), con 3.859.003.312 parámetros totales, entrenado con fine-tuning completo del generador y la torre de comprensión congelada. El repositorio ocupa 9,2 GB y mantiene exactamente el layout del checkpoint base; solo difieren los shards de pesos del transformer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Cosmos 3 (etiqueta `cosmos3_omni`) |
| Parámetros totales | 3.859.003.312 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repo en safetensors sin variantes GGUF declaradas) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License 1.1 (`openmdw1.1-license`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/Cosmos3-Edge-Policy-DROID` (revision `0110e64ca982589f1a3d856cbdd7d465dccb79bc`) y aplica fine-tuning completo del generador: se actualizan todos los pesos del lado generador mientras la torre de comprensión permanece congelada, usando K/V de texto cacheadas. El entrenamiento emplea el recetario RoboLab DROID con tasa de aprendizaje 2e-05, 20 pasos de warmup lineal y decaimiento lineal hasta 0, durante 400 actualizaciones (checkpoint `iter_000000400`).

Los datos provienen de `joonyeongs/pyrua-sol-collected-demo-random-10` (revision `d7722af`): 10 demostraciones por tarea en 6 tareas, seleccionadas aleatoriamente del conjunto PyRUA-Lean (demos generadas con GPT-6.2 Sol y Codex). Se muestrean ventanas de trayectoria completa de forma uniforme, sin currículum ni reponderación. El entrenamiento se ejecutó en 2 GPUs A100-80GB durante 2,9 horas con batch global de 64 (2 × 32 × acumulación 1). El código de entrenamiento está en la rama `robolab-droid-train-edge-privileged-phases` del repositorio `joonyeongs/cosmos-framework` (commit `95bad15`).

## Capacidades

- Generación de chunks de acciones: predice secuencias de 32 pasos de posiciones articulares a partir de observaciones visuales y una instrucción de tarea.
- Control robótico guiado por lenguaje: interpreta instrucciones como "Put the lizard away in the bin" o "Stack the blocks in the order from bottom to top: red, blue, green, yellow".
- Procesamiento multimodal: combina entrada visual (frames de cámara) con texto de la instrucción.
- Integración con servidor de evaluación RoboLab mediante `action_policy_server_robolab` y `RobolabPolicyService`.
- Soporte de prompt en formato JSON (`--format-prompt-as-json True`) y guiado por intervalos (`--guidance-interval 960 1001`).
- Requiere el flip de gripper por defecto en el servido (no pasar `--no-flip-gripper`).

## Casos de uso

- Evaluación comparativa de selección de datos: este checkpoint es una de las 24 ejecuciones del estudio que compara criterios de curación (closest, diverse, random, farthest); sirve para medir el impacto del criterio "random" en el rendimiento downstream.
- Investigación en imitación robótica: permite reproducir el pipeline de fine-tuning completo sobre DROID con un presupuesto de cómputo modesto (2 A100 durante menos de 3 horas).
- Punto de partida para fine-tuning en dominios específicos: al conservar el layout del checkpoint base, puede adaptarse a nuevos conjuntos de demostraciones manteniendo la infraestructura de servido RoboLab.
- Validación de exportación de checkpoints: el modelo incluye comprobaciones de MAE sobre chunks de 32 pasos, útil para verificar que un checkpoint exportado produce acciones coherentes con las demostraciones.
- Benchmarking de políticas robóticas: sirve como referencia base en experimentos que midan éxito en tareas de manipulación (poner objetos en contenedores, apilar bloques).
- Estudio de la congelación de la torre de comprensión: al mantener K/V de texto cacheadas, es un caso práctico para analizar el equilibrio entre coste de entrenamiento y calidad de la política resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de éxito en tareas (closed-loop success) en la información disponible. La model card incluye únicamente una comprobación de exportación que mide el error absoluto medio (MAE) entre las acciones predichas y las demostradas, en radianes, sobre frames de `joonyeongs/cosmos3-edge-pyrua-sol-fixed-150`:

| Episodio | Frame | Tarea | MAE |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0,1002 |
| 0 | 69 | Put the lizard away in the bin | 0,0686 |
| 25 | 0 | Put the canned food in the grey bin | 0,0563 |
| 25 | 60 | Put the canned food in the grey bin | 0,0489 |
| 50 | 0 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,1621 |
| 50 | 292 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,0405 |
| 75 | 0 | Put all the red things in the grey bin | 0,2272 |
| 75 | 225 | Put all the red things in the grey bin | 0,1814 |
| | | **Media** | **0,1106** |

El autor advierte explícitamente que esta tabla no es una medida de éxito en tareas, sino solo una comprobación de que el checkpoint exportado carga y produce acciones razonables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.859 millones de parámetros en safetensors, una carga en fp16 requeriría aproximadamente 7,7 GB solo para pesos, más overhead de activaciones y del servidor RoboLab.
- GPU recomendadas: el entrenamiento se realizó en 2× A100-80GB; para inferencia se desconoce el mínimo oficial.
- ¿Cabe en GPU de consumo? No confirmado; por tamaño de pesos (≈7,7 GB en fp16) podría caber en GPUs con 16 GB o más, pero no hay validación publicada.
- Opciones de despliegue: servidor específico `cosmos_framework.scripts.action_policy_server_robolab` (puerto 8000 por defecto) y `RobolabPolicyService`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de política y no un LLM de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (random-10, 400 steps) | 3.859 M | no disponible | MAE export 0,1106 (no es éxito en tarea) | OpenMDW 1.1 | Hugging Face |
| nvidia/Cosmos3-Edge-Policy-DROID (base) | no disponible en la información | no disponible | no disponible | OpenMDW 1.1 | Hugging Face |
| Otras 23 ejecuciones del estudio (closest, diverse, farthest) | misma base | no disponible | no disponible en esta ficha | OpenMDW 1.1 | Hugging Face (por confirmar) |

No se dispone de datos de benchmarks comparables de otros modelos de política robótica en la información proporcionada.

## Limitaciones y advertencias

- El éxito en tareas RoboLab en bucle cerrado no ha sido evaluado; el único dato numérico es un MAE de exportación, que no equivale a rendimiento real.
- Entrenado con solo 10 demostraciones por tarea en 6 tareas, lo que limita la generalización a distribuciones de tareas distintas.
- El criterio de selección de datos es "random", lo que puede producir un rendimiento inferior a otros criterios del estudio (closest, diverse, farthest) en tareas concretas.
- Requiere servir con el flip de gripper por defecto; pasar `--no-flip-gripper` produce comportamiento incorrecto.
- Licencia OpenMDW 1.1: es necesario revisar sus términos para uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Idiomas soportados no declarados; las instrucciones de tarea están en inglés en los ejemplos.
- Riesgo de alucinación de acciones no documentado, pero inherente a modelos generativos de trayectorias.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- El checkpoint solo difiere del base en los shards del transformer; cualquier modificación de layout debe respetar esa estructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-random-10-full-ft-400
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de entrenamiento: https://huggingface.co/datasets/joonyeongs/pyrua-sol-collected-demo-random-10
- Dataset de comprobación de exportación: https://huggingface.co/datasets/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Código de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
