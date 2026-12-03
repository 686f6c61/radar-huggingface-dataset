# inkoziev/smolvla_so101_commands_v14c

## Resumen

smolvla_so101_commands_v14c es un ajuste fino (fine-tuning) del modelo base SmolVLA de LeRobot, un modelo de vision-lenguaje-accion (VLA) disenado para controlar brazos roboticos a partir de imagenes y una instruccion en lenguaje natural. Lo desarrolla el usuario inkoziev como parte de su laboratorio de experimentacion so101-lab, y esta especializado en un unico brazo: el SO-101, con una camara estereo como entrada visual.

El modelo resuelve un problema concreto: ejecutar cinco comandos atomicos (aproximarse a un objeto, agarrarlo, levantarlo, bajarlo y soltarlo) con una sola politica que selecciona la accion segun la instruccion de texto recibida. Frente a entrenar una politica por tarea, este enfoque unifica las cinco habilidades en un unico conjunto de pesos de 450 millones de parametros, lo que simplifica el despliegue y permite reutilizar el mismo modelo para varias fases de una secuencia de manipulacion.

Es relevante ahora porque demuestra que un modelo VLA de tamano moderado, entrenado exclusivamente con datos simulados y en hardware de consumo (una RTX 5080), puede alcanzar tasas de exito altas en tareas de agarre, elevacion y liberacion (89-93 %) en simulacion, aunque con un punto debil claro en la aproximacion fina. Publicado bajo licencia Apache 2.0, sirve como referencia reproducible para quienes investigan politicas roboticas de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA, basada en transformer; detalles internos no disponibles) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de entrenamiento estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo parte de lerobot/smolvla_base, un VLA de SmolVLA, y se ajusta con LeRobot 0.6. La entrada consta de dos imagenes estereo rectificadas de 640x360 (`observation.images.camera1` y `camera2`), un vector de estado de 6 valores (cinco angulos articulares y la garra) y un texto de tarea. La salida es un chunk de 50 acciones, cada una con 6 objetivos articulares: cinco angulos en grados y la garra con escala 0 (cerrada) a 100 (abierta). Una tercera camara (`camera3`) se deja vacia mediante `empty_cameras=1`.

El entrenamiento se realizo exclusivamente con datos simulados del dataset inkoziev/so101_commands_v14c: 7.500 episodios (4.000 de aproximacion, 2.000 de agarre, 500 de elevacion, 500 de descenso y 500 de liberacion), aproximadamente el 95 % en el split de entrenamiento. Se uso batch 32, 3 epocas y cerca de 9,5 horas en una unica RTX 5080. No se menciona RLHF, DPO ni busqueda de hiperparametros; se trata de un unico entrenamiento supervisado por imitacion. La evaluacion se hizo ejecutando chunks completos (`n_action_steps = 50`).

## Capacidades

- Control de un brazo robotico SO-101 a partir de imagenes estereo y una instruccion en lenguaje natural.
- Ejecucion de cinco comandos atomicos: aproximarse a un objeto nombrado, agarrarlo, levantarlo, bajarlo y soltarlo.
- Seleccion de tarea mediante texto, con un unico conjunto de pesos que cubre las cinco habilidades.
- Percepcion visual estereo (par rectificado de 640x360) para localizar objetos por forma y color.
- Generacion de chunks de 50 acciones articulares con objetivos en grados y apertura de garra.
- Reconocimiento de objetos descritos por forma y color (tres formas, seis colores) en escenas simuladas.
- No se documenta soporte de tool calling, agentes multi-paso ni capacidades de audio.

## Casos de uso

- Investigacion en politicas VLA: servir como punto de partida reproducible para estudiar el ajuste fino de SmolVLA sobre un brazo concreto, dado que el codigo de simulacion, generacion de datos y evaluacion es publico en so101-lab.
- Prototipado de pick-and-place en simulacion: usar el modelo para aproximarse y agarrar objetos por instruccion de texto antes de trasladar la politica a un entorno real, aprovechando su tasa de exito del 89 % en agarre.
- Generacion de datos sinteticos y evaluacion comparativa: emplear la politica como referencia (baseline) frente a nuevas variantes entrenadas en el mismo simulador, gracias a las metricas cerradas por comando publicadas.
- Educacion y divulgacion en robotica: demostrar en un entorno simulado como un modelo de 450 millones de parametros entrenado en una GPU de consumo ejecuta manipulacion guiada por lenguaje.
- Estudio de robustez ante variaciones de camara: el modelo fue evaluado con camara calibrada y aleatorizada, lo que permite analizar su sensibilidad a cambios de punto de vista.
- Base para secuencias de manipulacion: aunque no se probo la ejecucion encadenada de los cinco comandos, el modelo unificado puede integrarse en un planificador que invoque cada instruccion en orden para tareas de recogida y deposito.

## Benchmarks y rendimiento

Resultados de exito en bucle cerrado en simulacion, sobre escenas nuevas, con camara calibrada y aleatorizada, y semillas de grabacion reservadas. Cada comando parte del estado que dejan los comandos previos del experto.

| Comando | Exito |
|---|---|
| approach (punta a menos de 1 cm en la direccion de apuntado) | 93/259 (36 %) |
| grasp | 130/146 (89 %) |
| lift | 62/67 (93 %) |
| lower | 57/69 (83 %) |
| release | 59/65 (91 %) |

Datos adicionales: el error mediano en la direccion de apuntado para approach es de 1,2-1,4 cm, por lo que la mayoria de fallos son aproximaciones casi correctas. El 94 % de los episodios terminan con el brazo quieto. Replanificar cada 10 acciones en lugar de cada 50 redujo la tasa de exito de todos los comandos. No se proporcionan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en safetensors el peso ronda los 0,9 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU de entrenamiento documentada: una RTX 5080, con 9,5 horas para 3 epocas sobre 7.500 episodios.
- GPU recomendadas: cualquier GPU consumer moderna con suficiente VRAM para el simulador y el modelo; no se especifican modelos A100 o H100.
- Cabe en GPU consumer: si, segun el entrenamiento realizado en RTX 5080.
- Opciones de despliegue: libreria LeRobot (formato nativo); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un modelo VLA de robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_so101_commands_v14c | 450 M | no disponible | VLA para SO-101, cinco comandos atomicos | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | VLA base de SmolVLA | no disponible | Hugging Face |
| Otros VLA de robotica (p. ej. OpenVLA, RT-2) | no disponible en la informacion | no disponible | VLA generalistas | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base lerobot/smolvla_base, del que este es un ajuste fino especializado. No se dispone de datos de parametros, contexto ni rendimiento de alternativas como OpenVLA o RT-2 en la informacion disponible.

## Limitaciones y advertencias

- Solo simulacion: la politica se entreno y evaluo en simulacion y no se ha ejecutado en el brazo real.
- Escenas restringidas: un objeto por escena, sin distractores, con tres formas y seis colores.
- Comandos evaluados por separado: cada comando se probo desde el estado del experto; no se verifico la ejecucion encadenada de los cinco con la politica sola.
- Un unico entrenamiento: sin busqueda de hiperparametros, lo que limita la confianza en la generalizacion.
- Debilidad en aproximacion: solo el 36 % de exito estricto (punta a menos de 1 cm), con errores medianos de 1,2-1,4 cm; los fallos son casi aciertos.
- Sensibilidad al chunk: replanificar cada 10 acciones en lugar de 50 empeora el exito.
- Riesgo de alucinacion visual: al ser un modelo de percepcion y control, puede fallar al localizar objetos no vistos o mal descritos.
- Idiomas: las instrucciones de entrenamiento estan en ingles; no se documenta soporte multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el autor no garantiza el funcionamiento fuera del entorno simulado descrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inkoziev/smolvla_so101_commands_v14c
- Dataset de entrenamiento: https://huggingface.co/datasets/inkoziev/so101_commands_v14c
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Blog del experimento 14: https://koziev.github.io/so101-lab/blog/2026/11/26/experiment-14-five-atomic-commands--approach-grasp-lift-lower-release/
- Repositorio del laboratorio: https://github.com/Koziev/so101-lab
- Codigo del experimento 14: https://github.com/Koziev/so101-lab/experiments/exp14
