# Faless/xvla-piper-apples-sim

## Resumen

X-VLA apple harvesting (AgileX PiPER, joint space) es un modelo de politica robotica basado en la arquitectura X-VLA (Vision-Language-Action), afinado por el autor Faless a partir de `lerobot/xvla-base` para la tarea de recoleccion de manzanas con un brazo AgileX PiPER de 6 articulaciones y pinza paralela. El modelo resuelve el problema de control visuomotor de un brazo robotico en espacio de articulaciones a partir de dos vistas de camara (frontal y de muneca) y del estado del robot.

El afinado se realizo sobre los 600 episodios de teleoperacion en simulacion del dataset `AIRLab-POLIMI/piper-apples-sim-teleop` (batch 8, schedule coseno con lr pico 1e-4, 640k pasos). El checkpoint empleado en el estudio asociado es `checkpoints/384000` (epoca 3), mientras que los pesos en la raiz del repositorio corresponden al paso final de 640k.

Es relevante porque demuestra la aplicacion de un modelo fundacional de robotica (VLA) a una tarea agricola concreta en simulacion, con evaluacion cuantitativa de exito en escenas vistas y no vistas, y publica tanto el codigo de simulacion como el de robot. El modelo tiene 879.738.545 parametros y un tamano de repositorio de 3,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | X-VLA (Vision-Language-Action), politica robotica de la libreria LeRobot |
| Parametros totales | 879.738.545 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | No disponible (modelo de robotica, no de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |
| Modelo base | lerobot/xvla-base |
| Dataset de afinado | AIRLab-POLIMI/piper-apples-sim-teleop (600 episodios) |
| Entrada de estado | 8 dimensiones (6 articulaciones, posicion de pinza, esfuerzo de pinza) |
| Salida de accion | 7 dimensiones (6 articulaciones y pinza), en chunks de 43 |
| Camaras | `observation.images.image` (frontal) y `observation.images.image2` (muneca) |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo se basa en X-VLA, una politica Vision-Language-Action de tipo transformer que mapea observaciones visuales y estado del robot a acciones en espacio de articulaciones. La entrada combina dos vistas de camara: la frontal (`front`, renombrada a `observation.images.image`) como vista principal y la de muneca (`ego`, renombrada a `observation.images.image2`), junto con un vector de estado de 8 dimensiones. La salida es un chunk de 43 acciones de 7 dimensiones, lo que permite prediccion de horizonte corto para control continuo.

El entrenamiento parte de `lerobot/xvla-base` y se afina sobre 600 episodios de teleoperacion en simulacion del dataset `AIRLab-POLIMI/piper-apples-sim-teleop`, con batch 8, schedule coseno y lr pico 1e-4 durante 640k pasos. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El renombrado de camaras se gestiona mediante `rename_map` en `train_config.json`.

## Capacidades

- Control visuomotor de un brazo AgileX PiPER de 6 articulaciones con pinza paralela en espacio de articulaciones.
- Recoleccion de manzanas de un seto una a una y deposito en una cesta.
- Fusion de dos vistas de camara (frontal y de muneca) con el estado del robot (articulaciones, pinza y esfuerzo).
- Prediccion de acciones en chunks de 43 pasos para control de horizonte corto.
- Generalizacion parcial a configuraciones no vistas en entrenamiento (fila en espaldera y fila densa), con rendimiento decreciente.
- No dispone de capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues, al tratarse de una politica robotica.

## Casos de uso

- Recoleccion agricola simulada: el modelo controla el brazo PiPER para recoger manzanas de un seto y depositarlas en una cesta, adecuado para validar politicas de recoleccion antes de trasladarlas a hardware real.
- Investigacion en aprendizaje por imitacion: sirve como punto de partida afinado desde `lerobot/xvla-base` para estudiar generalizacion a escenas no vistas (espaldera, fila densa) y comparar con otras politicas VLA.
- Evaluacion de robustez en simulacion: los resultados en escenas vistas y retenidas permiten medir la degradacion de la politica ante cambios de distribucion.
- Desarrollo de pipelines LeRobot: integrable mediante `XVLAPolicy.from_pretrained` en flujos de evaluacion y entrenamiento de la libreria LeRobot 0.6.2 o superior.
- Prototipado de tareas de manipulacion con pinza paralela: el formato de estado (8-dim) y accion (7-dim) en chunks de 43 sirve de plantilla para adaptar el modelo a otras tareas de agarre y deposito.
- Docencia y experimentacion en robotica: el codigo de simulacion y robot publicado en el repositorio `LearningToHarvest` permite reproducir el entrenamiento y la evaluacion con fines academicos.

## Benchmarks y rendimiento

Resultados de `checkpoints/384000` reportados por el autor en el estudio asociado:

| Escenario | Resultado |
|---|---|
| Laboratorio simulado, conjunto principal (609 manzanas) | 558/609 entregadas |
| Laboratorio simulado, conjunto retenido (609 manzanas) | 534/609 entregadas |
| Fila en espaldera simulada (no vista en entrenamiento) | 143/354 |
| Fila densa simulada | 53/294 manzanas objetivo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 879,7 millones de parametros, en fp32 los pesos ocupan aproximadamente 3,5 GB, y en fp16/bf16 alrededor de 1,8 GB, mas el overhead de las dos camaras y del entorno de simulacion.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo es compatible con GPU de consumo de gama media-alta (por ejemplo, RTX 4090) en fp16, aunque la simulacion puede requerir recursos adicionales.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de pesos, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: libreria LeRobot (version 0.6.2 o superior) mediante `XVLAPolicy.from_pretrained`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faless/xvla-piper-apples-sim | 879,7 M | No disponible | 558/609 en test principal; 534/609 en retenido; 143/354 en espaldera; 53/294 en fila densa | apache-2.0 | Hugging Face (35 descargas) |
| lerobot/xvla-base | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Otras politicas VLA (no disponibles en la informacion) | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica alternativa directamente comparable en la informacion disponible es `lerobot/xvla-base`, del que este modelo es un afinado especifico para la tarea de recoleccion con PiPER. No se dispone de datos de otros modelos VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (recoleccion de manzanas con PiPER en simulacion) y no generaliza a otras tareas sin reentrenamiento.
- El rendimiento cae de forma marcada en escenas no vistas: 143/354 en fila en espaldera y 53/294 en fila densa, frente a 558/609 en el conjunto principal.
- El checkpoint recomendado por el autor para el estudio es `checkpoints/384000`; los pesos en la raiz del repositorio corresponden al paso 640k, lo que puede introducir diferencias de comportamiento.
- Requiere LeRobot 0.6.2 o superior para cargar la politica X-VLA.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma, al no ser un modelo de lenguaje.
- La licencia apache-2.0 permite uso comercial, pero el modelo se ha entrenado y evaluado unicamente en simulacion; su transferencia a robot real no esta validada en la informacion disponible.
- El numero de descargas (35) y likes (0) indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Faless/xvla-piper-apples-sim
- Dataset de afinado: https://huggingface.co/datasets/AIRLab-POLIMI/piper-apples-sim-teleop
- Modelo base: https://huggingface.co/lerobot/xvla-base
- Codigo de simulacion y robot: https://github.com/AIRLab-POLIMI/LearningToHarvest
