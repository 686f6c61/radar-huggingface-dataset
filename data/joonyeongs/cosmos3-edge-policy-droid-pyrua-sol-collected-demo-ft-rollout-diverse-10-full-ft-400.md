# joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-diverse-10-full-ft-400

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de política (policy model) para control robótico desarrollado originalmente por NVIDIA dentro de la familia Cosmos3. Esta ficha concreta corresponde a un fine-tuning completo del checkpoint base `nvidia/Cosmos3-Edge-Policy-DROID`, realizado por el usuario joonyeongs como parte de un experimento sistemático sobre selección de datos de entrenamiento supervisado (SFT). El modelo toma observaciones visuales y texto de instrucción y genera secuencias de acciones articulares de 32 pasos para un robot manipulador.

El fine-tuning se entrenó sobre un subconjunto de 10 demostraciones por tarea en 6 tareas del conjunto DROID, seleccionadas por criterio de diversidad a partir de rollouts exitosos de una política previa. Forma parte de un barrido de 24 ejecuciones que comparan distintas estrategias de curación de datos. El modelo tiene 3.859.003.312 parámetros (aproximadamente 3,86 mil millones) y un tamaño de repositorio de 9,2 GB, lo que refleja pesos en precisión completa.

Su relevancia es doble: por un lado, demuestra que es posible adaptar un modelo de política generalista a tareas concretas con muy pocas demostraciones (10 por tarea) mediante fine-tuning completo; por otro, sirve como referencia metodológica para estudiar cómo afecta la selección de datos al rendimiento de políticas robóticas. La evaluación publicada se limita a un chequeo de exportación con error absoluto medio de 0,1244 rad; no hay todavía resultados de éxito en bucle cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3 (modelo de política visual-lenguaje-acción, familia Cosmos3 Omni; detalles internos de capas no disponibles) |
| Parametros totales | 3.859.003.312 (aprox. 3,86 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License 1.1 |
| Formato de pesos | safetensors (repositorio de 9,2 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Cosmos3 de NVIDIA y se etiqueta como `cosmos3_omni`, lo que sugiere una arquitectura multimodal que combina una torre de comprensión (entendimiento de imagen y texto) con un generador de acciones. En este fine-tuning concreto se congeló la torre de comprensión y se entrenaron todos los pesos del lado generador (generator full fine-tuning), usando K/V de texto cacheadas para evitar recomputar la parte de comprensión. El repositorio mantiene exactamente el layout del checkpoint base; solo difieren los shards de pesos del transformer.

El entrenamiento se realizó sobre el dataset DROID en resolución 640x360, con 10 demostraciones por tarea en 6 tareas, seleccionadas por diversidad (cercanas, diversas, aleatorias y lejanas respecto a la política base). Se usó un pool único de muestreo, sin currículum ni reponderación, con ventanas de trayectoria completa muestreadas uniformemente. La configuración fue: 400 updates, batch global 64 (2 GPUs × 32 × acumulación 1), learning rate 2e-5 con warmup lineal de 20 pasos y decaimiento lineal hasta 0, sobre 2× A100-80GB durante 2,9 horas. El checkpoint final es `iter_000000400`. No se menciona RLHF ni DPO; es SFT puro.

## Capacidades

- Generación de acciones robóticas: produce chunks de 32 pasos de posiciones articulares (joint positions) a partir de observaciones visuales e instrucción en lenguaje natural.
- Comprensión visual-lenguaje: hereda la torre de entendimiento del modelo base Cosmos3-Edge-Policy-DROID para interpretar escenas e instrucciones.
- Ejecución de tareas de manipulación: apilado de bloques, clasificación de objetos en contenedores y tareas de recogida y depósito, según las tareas del dataset de entrenamiento.
- Servido como política remota: se integra con el servidor de evaluación RoboLab (`action_policy_server_robolab`) mediante un protocolo de petición/respuesta por puerto.
- Soporte de prompt en formato JSON (`--format-prompt-as-json True`) para el servidor de evaluación.
- Control de agarre (gripper): requiere el flip de agarre por defecto; no debe usarse `--no-flip-gripper`.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modo thinking.

## Casos de uso

- Investigación en selección de datos para SFT robótico: este checkpoint es una de las 24 ejecuciones del barrido, por lo que sirve para comparar directamente cómo la curación por diversidad afecta al error de imitación frente a otras estrategias.
- Evaluación comparativa de políticas en RoboLab: se puede desplegar con el servidor de evaluación para medir éxito en bucle cerrado en las 6 tareas de entrenamiento y contrastar con el modelo base.
- Prototipado de manipulación con pocas demostraciones: con solo 10 demos por tarea, es un punto de partida realista para equipos que no pueden recopilar miles de trayectorias.
- Reproducción de experimentos: la model card documenta hashes, revisión del modelo base, rama de código y configuración exacta, lo que permite replicar el entrenamiento en 2× A100-80GB en menos de 3 horas.
- Base para fine-tuning posterior en tareas nuevas: al conservar el layout del checkpoint base, se puede seguir entrenando con la misma receta sobre otros conjuntos de demostraciones.
- Análisis de error de imitación sin evaluación cerrada: el chequeo de exportación con MAE por episodio y frame permite diagnosticar desviaciones de la política frente a las acciones demostradas antes de lanzar evaluaciones costosas.
- Integración en pipelines de investigación con el framework Cosmos: la rama `robolab-droid-train-edge-privileged-phases` del repositorio de código facilita incorporar el modelo a flujos de entrenamiento y servicio existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento es un chequeo de exportación que no mide éxito de tarea, sino el error absoluto medio (MAE, en radianes) entre los chunks de 32 pasos predichos y las acciones demostradas:

| Episodio | Frame | Tarea | MAE (rad) |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0,1138 |
| 0 | 69 | Put the lizard away in the bin | 0,0651 |
| 25 | 0 | Put the canned food in the grey bin | 0,0634 |
| 25 | 60 | Put the canned food in the grey bin | 0,0571 |
| 50 | 0 | Stack the blocks (rojo, azul, verde, amarillo) | 0,2060 |
| 50 | 292 | Stack the blocks (rojo, azul, verde, amarillo) | 0,1101 |
| 75 | 0 | Put all the red things in the grey bin | 0,2430 |
| 75 | 225 | Put all the red things in the grey bin | 0,1363 |
| | | **Media** | **0,1244** |

El éxito en bucle cerrado en RoboLab no ha sido evaluado todavía.

## Requisitos de hardware

- Entrenamiento: 2× A100-80GB, 2,9 horas para 400 updates con batch global 64.
- VRAM estimada para inferencia: no disponible de forma explícita. Con 3,86 mil millones de parámetros en bf16/fp16, los pesos ocupan aproximadamente 7,7 GB; el repo de 9,2 GB es coherente con ello. Añadiendo overhead de activaciones y del servidor, se puede estimar un rango orientativo de 10-16 GB en precisión completa, aunque no está confirmado por el autor.
- GPU recomendadas: A100-80GB o H100 para servir en producción con margen; una RTX 4090 (24 GB) debería poder alojar los pesos en bf16, aunque no hay confirmación oficial.
- Cabe en GPU de consumo: probablemente sí en RTX 4090/3090 por tamaño de pesos, pero no verificado; no hay versiones GGUF ni cuantizadas publicadas.
- Opciones de despliegue: el método documentado es `python -m cosmos_framework.scripts.action_policy_server_robolab` con `--checkpoint-path`, `--port 8000`, `--format-prompt-as-json True` y `--guidance-interval 960 1001`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (joonyeongs, 400 steps) | 3,86 mil millones | no disponible | MAE de exportación 0,1244 rad; sin éxito cerrado | OpenMDW 1.1 | Hugging Face, 0 descargas |
| nvidia/Cosmos3-Edge-Policy-DROID (base) | no disponible en esta ficha | no disponible | no disponible | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| Otras ejecuciones del barrido de 24 (joonyeongs) | 3,86 mil millones (mismo layout) | no disponible | MAE variable según criterio de selección | OpenMDW 1.1 | Hugging Face |

No se dispone de datos de benchmarks comparables con otras familias de políticas robóticas (por ejemplo, RT-1, RT-2, OpenVLA) en la información proporcionada, por lo que la comparativa cuantitativa con ellas queda como no disponible.

## Limitaciones y advertencias

- No hay evaluación de éxito en bucle cerrado en RoboLab; el único dato es un chequeo de exportación que mide imitación, no consecución de tareas.
- El modelo está entrenado sobre solo 6 tareas y 10 demostraciones por tarea; la generalización a tareas, objetos o entornos no vistos no está caracterizada.
- El MAE de exportación varía notablemente entre tareas (de 0,0571 a 0,2430 rad), lo que sugiere mayor dificultad en tareas de apilado y clasificación múltiple.
- El repositorio tiene 0 descargas y 0 likes; es un artefacto de investigación, no un modelo validado para producción.
- Licencia OpenMDW 1.1: es necesario revisar sus términos para uso comercial; la model card la describe como la licencia del modelo base y no aclara restricciones adicionales.
- Requiere servir con el flip de agarre por defecto; omitirlo (`--no-flip-gripper`) produce un comportamiento incorrecto del efector final.
- No se documentan sesgos, idiomas soportados ni política de alucinación; al ser un modelo de acción, el riesgo principal es la desviación física y la acumulación de error en ejecución, no la generación de texto.
- El checkpoint depende de la rama de código `robolab-droid-train-edge-privileged-phases` del repositorio `joonyeongs/cosmos-framework`; cambios en el framework pueden romper la compatibilidad.
- La fecha de creación indicada (2026-12-05) y la revisión del modelo base deben verificarse antes de usar el checkpoint en un pipeline reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-diverse-10-full-ft-400
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de entrenamiento: https://huggingface.co/datasets/joonyeongs/pyrua-sol-collected-demo-finetuned-model-rollout-diverse-10
- Dataset de frames para el chequeo de exportación: https://huggingface.co/datasets/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Política previa usada para generar los rollouts: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400
- Código de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
