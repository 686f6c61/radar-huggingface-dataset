# joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-closest-10-full-ft-400

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de política (policy model) para control robótico desarrollado por NVIDIA, construido sobre la familia Cosmos3 y orientado a la ejecución de tareas de manipulación en entornos reales. Este repositorio concreto, publicado por el usuario joonyeongs, es un ajuste fino completo del checkpoint base nvidia/Cosmos3-Edge-Policy-DROID mediante la receta RoboLab DROID, entrenado sobre un subconjunto de demostraciones del conjunto pyrua-sol-collected-demo-closest-10.

El modelo resuelve el problema de generar trayectorias de acción de 32 pasos (chunks de posición articular) a partir de observaciones visuales y de la instrucción de la tarea, siguiendo el paradigma de los modelos de política visomotores. Con 3.859.003.312 parámetros, el repositorio ocupa 9,2 GB y mantiene exactamente la estructura del checkpoint base: solo difieren los shards de pesos del transformer, mientras que la torre de comprensión permanece congelada.

Su relevancia es experimental: forma parte de un conjunto de 24 ejecuciones que comparan estrategias de selección de datos de SFT (closest, diverse, random, farthest), por lo que sirve como referencia reproducible para estudiar cómo afecta la curación de demostraciones al rendimiento de una política robótica. No se han publicado resultados de éxito en bucle cerrado (closed-loop) ni benchmarks de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3 (policy model visomotor, transformer generador con torre de comprensión congelada) |
| Parametros totales | 3.859.003.312 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License 1.1 |
| Formato de pesos | safetensors (layout idéntico al checkpoint base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Cosmos3 de NVIDIA para políticas robóticas: un generador transformer que produce chunks de acciones de 32 pasos de posición articular, condicionado por observaciones visuales y por la instrucción de la tarea, junto con una torre de comprensión que permanece congelada durante el ajuste (se cachean las claves y valores de texto). El ajuste fino es completo sobre los pesos del lado generador, con un learning rate de 2e-05, 20 pasos de warmup lineal y decaimiento lineal hasta cero.

El entrenamiento se realizó sobre el conjunto joonyeongs/pyrua-sol-collected-demo-closest-10 (revisión a356847), compuesto por 10 demostraciones por tarea en 6 tareas, seleccionadas como el conjunto «closest» respecto a la política base dentro de las demostraciones de PyRUA-Lean. Se muestrearon todas las ventanas de trayectoria completa de forma uniforme, sin currículo ni reponderación. Se ejecutaron 400 actualizaciones con batch global de 64 (2 GPUs × 32 × acumulación 1) sobre 2× A100-80GB durante 3,0 horas. El código de entrenamiento está en la rama robolab-droid-train-edge-privileged-phases del repositorio joonyeongs/cosmos-framework (commit 95bad15).

## Capacidades

- Generación de trayectorias de acción robótica: produce chunks de 32 pasos de posición articular a partir de observaciones visuales y la instrucción de la tarea.
- Control visomotor para manipulación: entrenado sobre tareas DROID como apilar bloques, depositar objetos en contenedores o colocar alimentos en cubos.
- Condicionamiento por instrucción en lenguaje natural: la tarea se pasa formateada como JSON (parámetro --format-prompt-as-json True).
- Integración con el servidor de evaluación RoboLab: se sirve mediante cosmos_framework.scripts.action_policy_server_robolab.
- Ajuste fino completo sobre el generador: permite reentrenar sobre nuevos conjuntos de demostraciones manteniendo la torre de comprensión congelada.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento extendido; el alcance es exclusivamente el de política robótica.

## Casos de uso

- Evaluación de estrategias de curación de datos: este checkpoint es una de las 24 ejecuciones del estudio que compara selección closest, diverse, random y farthest; sirve para medir el efecto de la selección de demostraciones sobre la política resultante en RoboLab.
- Reproducción de experimentos de SFT robótico: al mantener el layout exacto del checkpoint base y documentar hiperparámetros, hardware y commit de código, permite reproducir el ajuste con 2× A100-80GB en unas 3 horas.
- Punto de partida para ajustes finos en dominios propios: el modelo puede reentrenarse sobre nuevas demostraciones (por ejemplo, tareas de pick-and-place específicas) usando la receta RoboLab DROID con learning rate bajo (2e-05).
- Servicio de política en un pipeline de evaluación RoboLab: desplegable con action_policy_server_robolab en el puerto 8000 para consultar predicciones sobre frames de episodios y comparar con las acciones demostradas mediante MAE.
- Investigación en manipulación con instrucciones en lenguaje: útil para estudiar la transferencia de instrucciones a acciones articulares en tareas como apilar bloques en orden de color o agrupar objetos por color.
- Validación de exportación y compatibilidad: sirve como referencia para comprobar que un checkpoint exportado carga correctamente en RobolabPolicyService antes de lanzar una evaluación en bucle cerrado.
- Base para estudios de robustez ante distribución de datos: al proceder de un conjunto «closest» a la política base, permite contrastar el comportamiento frente a variantes entrenadas con datos más diversos o alejados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (tasa de éxito en bucle cerrado) en la información disponible. El autor incluye únicamente una comprobación de exportación que compara las acciones predichas de 32 pasos con las demostradas mediante error absoluto medio (MAE, en radianes), que no mide éxito de tarea:

| Episodio | Frame | Tarea | MAE (rad) |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0.1040 |
| 0 | 69 | Put the lizard away in the bin | 0.0923 |
| 25 | 0 | Put the canned food in the grey bin | 0.0351 |
| 25 | 60 | Put the canned food in the grey bin | 0.0622 |
| 50 | 0 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0.1488 |
| 50 | 292 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0.0511 |
| 75 | 0 | Put all the red things in the grey bin | 0.2352 |
| 75 | 225 | Put all the red things in the grey bin | 0.1597 |
| | | Media | 0.1110 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 9,2 GB en safetensors; con 3.859 millones de parámetros, la inferencia en precisión completa requiere del orden de 8-16 GB de VRAM, cifra no confirmada en la documentación.
- GPU recomendadas: el entrenamiento documentado usa 2× A100-80GB; para inferencia se recomienda al menos una GPU con 16-24 GB (A100, L40S o RTX 4090), aunque no se especifica el mínimo oficial.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) por el tamaño del checkpoint, pero no está verificado en la información disponible.
- Opciones de despliegue: servidor oficial cosmos_framework.scripts.action_policy_server_robolab (puerto 8000, --format-prompt-as-json True, --guidance-interval 960 1001). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento completo (400 pasos, batch global 64) tardó 3,0 horas en 2× A100-80GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Edge-Policy-DROID (base, NVIDIA) | no disponible | no disponible | no disponible | OpenMDW 1.1 | Hugging Face |
| Este ajuste (joonyeongs, closest-10, 400 pasos) | 3.859.003.312 | no disponible | MAE medio 0.1110 rad (solo export check) | OpenMDW 1.1 | Hugging Face |
| Otras variantes del estudio (diverse, random, farthest) | no disponible | no disponible | no disponible | OpenMDW 1.1 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de tareas ni de modelos comparables de otros autores en la información proporcionada; la comparación con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- No se ha evaluado el éxito en bucle cerrado (closed-loop success) en RoboLab; el único dato numérico es un MAE de exportación que no mide éxito de tarea.
- El modelo se entrenó con solo 10 demostraciones por tarea en 6 tareas, un conjunto muy reducido que limita la generalización a tareas o entornos no vistos.
- El conjunto de datos es el «closest» a la política base, lo que puede reducir la diversidad de las demostraciones y sesgar el comportamiento hacia trayectorias similares a las de la política original.
- Requiere servir con el flip de gripper por defecto: no se debe pasar --no-flip-gripper, lo que introduce una dependencia de configuración específica.
- La torre de comprensión está congelada y las claves y valores de texto se cachean, por lo que el modelo no aprende nuevas representaciones semánticas durante el ajuste.
- Licencia OpenMDW 1.1: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar (MIT o Apache 2.0).
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos; al ser un modelo de acción y no de texto, el riesgo principal es la ejecución de trayectorias incorrectas en el robot.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue subido automáticamente al final del entrenamiento; no hay validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-closest-10-full-ft-400
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de entrenamiento: https://huggingface.co/datasets/joonyeongs/pyrua-sol-collected-demo-closest-10
- Dataset de comprobación de exportación: https://huggingface.co/datasets/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Código de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
