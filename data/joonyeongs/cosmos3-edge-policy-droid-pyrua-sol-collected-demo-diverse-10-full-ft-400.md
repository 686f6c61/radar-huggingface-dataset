# joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-diverse-10-full-ft-400

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de política (policy model) para control robótico desarrollado originalmente por NVIDIA, concebido para generar secuencias de acciones motoras a partir de observaciones visuales y descripciones de tarea. Esta ficha concreta corresponde a un fine-tuning completo del checkpoint base publicado por el usuario joonyeongs, orientado a la suite de evaluación RoboLab y entrenado sobre un subconjunto de demostraciones DROID seleccionadas por criterios de diversidad.

El modelo parte de la arquitectura Cosmos3 Omni (cosmos3_omni), un transformer multimodal de aproximadamente 3.860 millones de parámetros que procesa imágenes de cámara y texto de instrucción para predecir chunks de posiciones articulares de 32 pasos. El entrenamiento de este checkpoint concreto consistió en un ajuste fino completo de los pesos del generador durante 400 pasos sobre 6 tareas con 10 demostraciones por tarea, usando 2 GPUs A100-80GB durante 3 horas.

Su relevancia es metodológica: forma parte de un conjunto de 24 ejecuciones que comparan distintas estrategias de selección de datos para supervisión fina (SFT), lo que lo convierte en una pieza útil para investigadores que estudian cómo la curaduría de datos afecta al rendimiento de políticas robóticas. No obstante, es un artefacto de investigación sin evaluación de éxito en bucle cerrado publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3 Omni (transformer multimodal generador de acciones) |
| Parametros totales | 3.859.003.312 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License 1.1 |
| Formato de pesos | safetensors |
| Modelo base | nvidia/Cosmos3-Edge-Policy-DROID (revision 0110e64ca982589f1a3d856cbdd7d465dccb79bc) |
| Tamano del repositorio | 9,2 GB |
| Salida de accion | chunks de 32 pasos de posiciones articulares |
| Libreria | cosmos |

## Arquitectura y entrenamiento

El modelo se basa en Cosmos3-Edge-Policy-DROID, un policy model de la familia Cosmos3 que combina una torre de comprension (entendimiento de imagen y texto) con un generador encargado de producir las acciones. En este fine-tuning se congelo la torre de comprension (con cache de claves y valores de texto) y se ajustaron todos los pesos del lado generador, lo que se denomina "generator full fine-tuning". El repositorio mantiene exactamente la estructura del checkpoint base; solo difieren las particiones de pesos del transformer.

El entrenamiento se realizo sobre el dataset joonyeongs/pyrua-sol-collected-demo-diverse-10 (revision 0356b28), compuesto por 10 demostraciones por tarea en 6 tareas, seleccionadas del conjunto PyRUA-Lean (GPT-6.2 Sol, Codex) segun criterios de cercania, diversidad, aleatoriedad y lejania respecto a la politica base. Se muestrearon ventanas de trayectoria completa de forma uniforme, sin curriculum ni reponderacion. La configuracion fue de 2 GPUs, batch global 64 (2 x 32 x acumulacion 1), 400 actualizaciones con 20 pasos de calentamiento lineal y decaimiento lineal hasta cero, tasa de aprendizaje 2e-05. El codigo de entrenamiento esta en la rama `robolab-droid-train-edge-privileged-phases` del repositorio joonyeongs/cosmos-framework (commit 95bad15). La provenance y los hashes estan en `robolab_finetune.json`.

## Capacidades

- Generacion de acciones roboticas: predice chunks de 32 pasos de posiciones articulares a partir de observaciones visuales y descripcion de tarea.
- Control visomotor para manipulacion: entrenado sobre tareas DROID como apilar bloques, colocar objetos en contenedores o clasificar objetos por color.
- Integracion con servidor de evaluacion RoboLab: se sirve mediante `action_policy_server_robolab` con formato de prompt JSON y `guidance-interval 960 1001`.
- Soporte de multiples tareas: el checkpoint cubre 6 tareas del conjunto de demostraciones seleccionado.
- Cierre de agarre por defecto: requiere el "gripper flip" por defecto; no debe pasarse `--no-flip-gripper`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue; es un modelo especializado en politica robotica, no un modelo conversacional.

## Casos de uso

- Investigacion sobre seleccion de datos SFT: este checkpoint es una de 24 ejecuciones que comparan criterios de curaduria (cercania, diversidad, aleatoriedad, lejania) para politicas roboticas; sirve para analizar como la diversidad del dataset afecta al error de accion.
- Evaluacion comparativa de fine-tunings: al compartir layout con el checkpoint base, permite sustituir pesos de forma directa en un pipeline RoboLab existente para comparar configuraciones de entrenamiento.
- Reproduccion de experimentos de manipulacion: con el codigo de la rama `robolab-droid-train-edge-privileged-phases` y el dataset PyRUA, se puede reproducir el entrenamiento en 2 A100-80GB en unas 3 horas.
- Pruebas de integracion de servidores de politica: util para validar el despliegue del servidor `action_policy_server_robolab` y el protocolo de chunks de 32 pasos en entornos de laboratorio.
- Estudio de transferencia desde DROID: permite medir cuanto retiene una politica base DROID tras un ajuste fino breve (400 pasos) sobre tareas especificas.
- Benchmarking de infraestructura de entrenamiento: por su coste acotado (2 GPUs, 3 horas), es un caso practico para validar pipelines de fine-tuning completo de modelos de ~3.9B parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de exito en tarea en la informacion disponible. La model card incluye unicamente una comprobacion de exportacion (no una evaluacion de politica) que compara los chunks predichos de 32 pasos con las acciones demostradas, midiendo el error absoluto medio (MAE) en radianes:

| Episodio | Frame | Tarea | MAE (rad) |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0,0780 |
| 0 | 69 | Put the lizard away in the bin | 0,0557 |
| 25 | 0 | Put the canned food in the grey bin | 0,2989 |
| 25 | 60 | Put the canned food in the grey bin | 0,0465 |
| 50 | 0 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,0766 |
| 50 | 292 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,0711 |
| 75 | 0 | Put all the red things in the grey bin | 0,2329 |
| 75 | 225 | Put all the red things in the grey bin | 0,1373 |
| | | **Media** | **0,1246** |

El autor advierte explicitamente que esta tabla no es una medida de exito en tarea y que el exito en bucle cerrado en RoboLab no se ha evaluado todavia.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 9,2 GB en el repositorio; con precision completa (fp32) se necesitarian del orden de 15-16 GB, y en bf16/fp16 aproximadamente 8 GB solo para pesos, mas memoria para activaciones y cache de la torre de comprension.
- GPU recomendadas: el entrenamiento se realizo en 2x A100-80GB; para inferencia, una A100-40GB o H100 ofrece margen amplio.
- GPU de consumo: es plausible en GPUs consumer con 16-24 GB (RTX 4090, RTX 3090) en bf16, aunque no se documenta soporte oficial de cuantizacion ni configuraciones probadas.
- Opciones de despliegue: servidor propio del framework Cosmos (`python -m cosmos_framework.scripts.action_policy_server_robolab`) con `--format-prompt-as-json True` y `--guidance-interval 960 1001`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un policy model y no un LLM de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-diverse-10-full-ft-400 | 3.859.003.312 | no disponible | MAE medio 0,1246 rad (comprobacion de exportacion, no exito en tarea) | OpenMDW 1.1 | Hugging Face, 0 descargas |
| nvidia/Cosmos3-Edge-Policy-DROID (base) | no disponible | no disponible | no disponible | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| Otros checkpoints de la serie de 24 ejecuciones de joonyeongs | no disponible | no disponible | no disponible | OpenMDW 1.1 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada; la comparacion se limita a la relacion de derivacion y a la licencia compartida.

## Limitaciones y advertencias

- No se ha evaluado el exito en bucle cerrado en RoboLab; la unica metrica publicada es un MAE de imitacion, no una tasa de exito.
- El modelo esta entrenado sobre solo 6 tareas y 10 demostraciones por tarea; la generalizacion a otras tareas o entornos no esta validada.
- Riesgo de sobreajuste al conjunto de demostraciones reducido por el numero de pasos, pero no cuantificado.
- Requiere servir con el "gripper flip" por defecto; pasar `--no-flip-gripper` produce un comportamiento incorrecto.
- La torre de comprension esta congelada; el modelo no aprende nuevas representaciones visuales o de lenguaje en este fine-tuning.
- No se documentan idiomas soportados ni capacidades multilingues; las instrucciones de tarea son en ingles en los ejemplos.
- Licencia OpenMDW 1.1: es necesario revisar sus terminos para uso comercial, ya que no es una licencia permisiva estandar tipo Apache o MIT.
- Repositorio con 0 descargas y 0 likes: es un artefacto de investigacion reciente, sin validacion comunitaria.
- No se documentan sesgos especificos, pero al derivar de un dataset de demostraciones DROID puede heredar sesgos de las condiciones de recogida de datos (entorno, iluminacion, objetos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-diverse-10-full-ft-400
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de entrenamiento: https://huggingface.co/datasets/joonyeongs/pyrua-sol-collected-demo-diverse-10
- Dataset de comprobacion de exportacion: https://huggingface.co/datasets/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Codigo de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
