# joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-closest-25-full-ft-1k

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de política (policy model) para control robótico desarrollado por NVIDIA, y esta ficha concreta es un fine-tuning completo del mismo realizado por el usuario joonyeongs. El modelo parte de nvidia/Cosmos3-Edge-Policy-DROID y se ha especializado en un conjunto reducido de tareas de manipulación del dataset DROID, seleccionando las 25 demostraciones más cercanas de rollouts exitosos para cada una de seis tareas. El resultado es un checkpoint de aproximadamente 3.860 millones de parámetros que predice secuencias de 32 pasos de posiciones articulares a partir de observaciones visuales.

Este checkpoint forma parte de un experimento más amplio de 24 ejecuciones destinadas a comparar criterios de selección de datos para fine-tuning supervisado (SFT) en robótica. La relevancia es doble: por un lado, demuestra la viabilidad de adaptar modelos de política de gran tamaño a tareas concretas con hardware asequible (2 GPU A100-80GB durante 6,7 horas); por otro, publica los artefactos completos de entrenamiento (código, configuración, checkpoints) para que otros investigadores puedan reproducir o extender el trabajo.

El modelo se distribuye bajo licencia OpenMDW 1.1, la misma del modelo base, y utiliza la librería cosmos junto con diffusers. Está pensado para su despliegue mediante el servidor de evaluación RoboLab, que expone el modelo como servicio de inferencia de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de política basado en Cosmos3 (transformer con torre de comprensión congelada y generador completo ajustado) |
| Parametros totales | 3.859.003.312 (3,86 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License 1.1 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,2 GB |
| Modelo base | nvidia/Cosmos3-Edge-Policy-DROID (revision 0110e64ca982589f1a3d856cbdd7d465dccb79bc) |
| Pasos de entrenamiento | 1.000 (checkpoint iter_000001000) |
| Hardware de entrenamiento | 2× A100-80GB (6,7 h) |
| Libreria | cosmos |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Cosmos3-Edge-Policy-DROID: un transformer con dos componentes diferenciados, una torre de comprensión (que procesa las observaciones visuales y el texto de la instrucción) y un generador (que produce las acciones). En este fine-tuning se aplicó un ajuste completo del lado del generador (todos los pesos del generador), mientras que la torre de comprensión permaneció congelada y se cachearon las claves y valores (K/V) de texto. Esto reduce el coste computacional y de memoria del entrenamiento, y es coherente con la idea de que la comprensión visual y lingüística ya está bien resuelta en el modelo base.

El entrenamiento se realizó sobre el conjunto joonyeongs/pyrua-sol-collected-demo-finetuned-model-rollout-closest-25 (revision 3f48c58), que contiene 25 demostraciones por tarea para 6 tareas, seleccionadas por criterio de cercanía a los rollouts exitosos del modelo base. Se usó muestreo uniforme de ventanas de trayectoria completa, sin currículum ni reponderación. La configuración fue: learning rate 2e-5 con calentamiento lineal de 50 pasos y decaimiento lineal hasta cero, batch global de 64 (2 GPU × 32 × acumulación 1) y 1.000 actualizaciones. El código de entrenamiento está disponible en la rama robolab-droid-train-edge-privileged-phases del repositorio joonyeongs/cosmos-framework (commit 95bad15).

Una innovación destacable del pipeline es el uso de decodificación de acciones en chunks de 32 pasos de posiciones articulares, lo que permite un control más suave y coherente que la predicción paso a paso. Además, el servidor de evaluación RoboLab requiere un "gripper flip" por defecto (no debe pasarse la opción --no-flip-gripper), un detalle de implementación relevante para reproducir los resultados.

## Capacidades

- Predicción de acciones robóticas: genera chunks de 32 pasos de posiciones articulares (joint positions) a partir de observaciones visuales y una instrucción de tarea en lenguaje natural.
- Control de manipulación: entrenado específicamente en tareas de DROID como "guardar el lagarto en la papelera", "apilar bloques en orden de color" o "poner todos los objetos rojos en la papelera gris".
- Procesamiento multimodal: combina entrada visual (frames de cámara) con texto de instrucción para producir acciones.
- Servicio de inferencia: se despliega mediante cosmos_framework.scripts.action_policy_server_robolab, que expone el modelo como servidor HTTP en un puerto configurable.
- Soporte de evaluación cerrada: diseñado para integrarse en el bucle de evaluación RoboLab, aunque la evaluación de éxito en bucle cerrado aún no se ha realizado.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo general ni modos de razonamiento extendido, al tratarse de un modelo de política especializado y no de un LLM de propósito general.

## Casos de uso

- Evaluación de selección de datos para SFT: este checkpoint es una de las 24 ejecuciones que comparan criterios de selección (cercano, diverso, aleatorio, lejano). Se usaría para medir cómo afecta la selección de demostraciones al error de predicción de acciones y, en última instancia, al éxito de la tarea. Es adecuado porque el autor publica el error MAE por episodio y frame, lo que permite comparaciones controladas.
- Investigación en manipulación robótica con DROID: el modelo puede servir como punto de partida para experimentos de control de robots manipuladores en entornos de laboratorio, gracias a que el checkpoint conserva el layout exacto del modelo base y solo difieren los shards del transformer.
- Reproducción de experimentos: al incluir el código de entrenamiento (rama específica de cosmos-framework), la configuración de hiperparámetros y los hashes de procedencia, un investigador puede reproducir el fine-tuning en 2 GPU A100-80GB en aproximadamente 6,7 horas.
- Desarrollo de servidores de política: el script action_policy_server_robolab permite levantar un servicio de inferencia en el puerto 8000 con formato JSON de prompt y un intervalo de guiado (960-1001), útil para integrar el modelo en pipelines de evaluación automatizada.
- Estudio de transferencia de políticas: al partir de un modelo base entrenado en DROID y ajustarlo con solo 25 demostraciones por tarea, se puede estudiar la capacidad de adaptación de políticas generalistas a dominios reducidos y el impacto del número de pasos (1.000) en el error de predicción.
- Análisis de error por frame: los datos de MAE por episodio y frame (por ejemplo, 0,0400 rad en el frame 69 del episodio 0 frente a 0,2240 rad en el frame 0 del episodio 50) permiten analizar en qué momentos de la trayectoria el modelo es más preciso, lo que es útil para diagnosticar fallos en tareas de apilamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de éxito en tarea (closed-loop success) en la información disponible. El autor proporciona únicamente una comprobación de exportación (export check) que compara las acciones predichas con las demostradas mediante error absoluto medio (MAE, en radianes). No es una medida de éxito de tarea.

| Episodio | Frame | Tarea | MAE (rad) |
|---|---|---|---|
| 0 | 0 | Guardar el lagarto en la papelera | 0,0969 |
| 0 | 69 | Guardar el lagarto en la papelera | 0,0400 |
| 25 | 0 | Poner la comida enlatada en la papelera gris | 0,0623 |
| 25 | 60 | Poner la comida enlatada en la papelera gris | 0,0490 |
| 50 | 0 | Apilar bloques en orden: rojo, azul, verde, amarillo | 0,2240 |
| 50 | 292 | Apilar bloques en orden: rojo, azul, verde, amarillo | 0,0706 |
| 75 | 0 | Poner todos los objetos rojos en la papelera gris | 0,2057 |
| 75 | 225 | Poner todos los objetos rojos en la papelera gris | 0,1203 |
| | | **Media** | **0,1086** |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 3,86 B parámetros en safetensors (9,2 GB de repositorio), una inferencia en FP16 requeriría aproximadamente 8 GB de pesos, más memoria para activaciones y caché de observaciones; en FP32 serían unos 15,4 GB solo de pesos.
- GPU recomendadas: el entrenamiento se realizó en 2× A100-80GB. Para inferencia, una A100-40GB o H100-80GB son opciones seguras; una RTX 4090 (24 GB) podría ser suficiente en FP16 si el resto del pipeline (procesamiento visual, servidor) cabe en memoria, aunque no está confirmado.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 o RTX 3090 (24 GB) en FP16, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: el autor proporciona el servidor RoboLab (python -m cosmos_framework.scripts.action_policy_server_robolab) con parámetros de checkpoint, puerto, formato JSON y guiado. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI, que además no son adecuadas para un modelo de política con salidas de acciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (joonyeongs/cosmos3-edge-policy-droid-...-1k) | 3,86 B | no disponible | MAE medio 0,1086 rad (export check) | OpenMDW 1.1 | Hugging Face, 0 descargas |
| nvidia/Cosmos3-Edge-Policy-DROID (base) | no disponible | no disponible | no disponible | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400 (modelo de partida de los rollouts) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de política robótica (p. ej. RT-2, OpenVLA) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con alternativas no es posible con los datos proporcionados; el autor no publica métricas de éxito ni comparaciones directas con otros modelos de política.

## Limitaciones y advertencias

- No se ha evaluado el éxito en bucle cerrado (closed-loop success) en RoboLab; el único dato de rendimiento es un error de predicción de acciones (MAE), que no mide si la tarea se completa.
- El modelo está especializado en seis tareas concretas de DROID y un conjunto reducido de 25 demostraciones por tarea; su generalización a otras tareas, objetos o entornos no está demostrada.
- El checkpoint solo difiere del modelo base en los shards del transformer; requiere el layout exacto del repositorio base para funcionar, lo que puede complicar su integración en pipelines que no usen la librería cosmos.
- Es obligatorio servir con el "gripper flip" por defecto; pasar --no-flip-gripper produce un comportamiento incorrecto.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación en el sentido de los LLM; al ser un modelo de política, el riesgo principal es la predicción de acciones erróneas que puedan causar daños físicos en un robot real.
- La licencia OpenMDW 1.1 puede imponer restricciones para uso comercial; es necesario revisar los términos en el enlace oficial antes de desplegarlo en producción.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; úsese con cautela en entornos de producción.
- No se documentan cuantizaciones disponibles, lo que limita el despliegue en hardware de menor capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-ft-rollout-closest-25-full-ft-1k
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de entrenamiento: https://huggingface.co/joonyeongs/pyrua-sol-collected-demo-finetuned-model-rollout-closest-25
- Modelo de partida de los rollouts: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400
- Dataset de frames de evaluación: https://huggingface.co/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Código de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
