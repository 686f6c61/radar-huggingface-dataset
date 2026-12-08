# hoang-khora/so101-qwen2.5-1.5b-grpo

## Resumen

SO-101 tool-calling policy es un ajuste fino de Qwen/Qwen2.5-1.5B-Instruct desarrollado por el usuario hoang-khora, entrenado con aprendizaje por refuerzo (GRPO, implementado sobre verl 0.8) para controlar un brazo robotico SO-101 en simulacion MuJoCo mediante llamadas a herramientas en formato Hermes. El modelo no genera texto libre sobre robotica: actua como una politica que recibe el estado del robot como texto y emite llamadas a `move_to(x, y, z)`, `open_gripper()` y `close_gripper()`, que el simulador traduce a cinematica inversa y trayectorias articulares suaves. El episodio termina cuando el modelo responde sin llamada a herramienta o tras 20 acciones.

El checkpoint publicado corresponde al paso 60 de GRPO (64 episodios por paso, 8 rollouts por episodio, lr 2e-6, KL 0.001, aproximadamente 1,5 horas en una H100) y el entrenamiento sigue en curso. Sobre 128 episodios de validacion retenidos con decodificacion greedy, alcanza 100% de exito en la tarea reach, 59% en lift y 53% en place, partiendo de 0% en las tres tareas antes del RL.

Su relevancia es metodologica: demuestra que un modelo de lenguaje pequeno (1.543.714.304 parametros) puede adquirir habilidades de control manipulativo de forma emergente mediante RL con recompensas de tarea, sin vision y con el estado del robot serializado como texto. Es un artefacto de investigacion, no un modelo de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con GRPO sobre verl 0.8 |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.543.714.304 parametros, y se ajusta con GRPO multi-turno sobre verl 0.8. La peculiaridad del diseno es que el entorno no es un simulador de lenguaje: el modelo recibe en cada turno el estado del robot serializado como texto y debe emitir llamadas a herramientas en formato Hermes (`<tool_call>`), que el simulador ejecuta mediante IK descendente y una trayectoria articular suave antes de devolver el nuevo estado. La recompensa proviene del exito de la tarea fisica en MuJoCo, no de preferencias humanas, por lo que no hay RLHF ni DPO en el pipeline.

La configuracion de entrenamiento reportada es de 64 episodios por paso con 8 rollouts cada uno, learning rate 2e-6 y coeficiente KL de 0.001, con un coste de aproximadamente 1,5 horas en una H100 para 60 pasos. El modelo depende de un system prompt y de esquemas de herramientas concretos definidos en `src/so101_rl/prompts.py` del repositorio de codigo; fuera de ese contrato de prompts el comportamiento no esta garantizado. No se documentan innovaciones de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de llamadas a herramientas en formato Hermes para tres acciones: `move_to(x, y, z)` (posicion de la punta del gripper en cm, marco de la base del robot, +x adelante, +y izquierda, +z arriba, mesa en z=0, gripper siempre apuntando hacia abajo), `open_gripper()` y `close_gripper()`.
- Razonamiento multi-paso dentro de un episodio: hasta 20 acciones encadenadas antes de terminar la tarea o responder sin herramienta.
- Percepcion del estado del robot exclusivamente en texto; no hay vision ni entrada multimodal.
- Control de manipulacion: alcanzar posiciones, agarrar objetos y colocarlos sobre un disco objetivo con liberacion.
- Trazabilidad motora: la evaluacion con `--motor-trace` escribe por cada llamada a herramienta los objetivos articulares y el flujo de setpoints de posicion a 50 Hz para los 6 motores SO-101 con nombres de articulacion LeRobot.
- Capacidades multilingues: no disponibles (no se documentan).
- Modo thinking, audio o vision: no disponibles.

## Casos de uso

- Investigacion en RL para robotica: servir como linea base reproducible para comparar algoritmos de RL (GRPO frente a PPO u otros) sobre una tarea de manipulacion con recompensa fisica, usando el checkpoint del paso 60 como referencia.
- Generacion de datos de demostracion sintetica: ejecutar el modelo en MuJoCo para producir trayectorias etiquetadas (exito/fracaso) que alimenten el entrenamiento de politicas visuales o de imitacion.
- Validacion de pipelines de evaluacion: el script `scripts/evaluate.py` con `--episodes` y `--videos` permite montar pruebas de regresion automatizadas de una politica de control antes de desplegarla.
- Estudio de tool calling como interfaz de control: analizar como un LLM de 1.500 millones de parametros estructura llamadas secuenciales a funciones con argumentos numericos continuos, util para disenar APIs de agentes roboticos.
- Simulacion a hardware con cautela: el flujo de setpoints a 50 Hz y los nombres de articulacion LeRobot permiten trasladar las trayectorias a un SO-101 real, siempre que se respeten las advertencias de calibracion de `docs/motor_trace_format.md`.
- Docencia y prototipado rapido: por su tamano, cabe en una GPU consumer y permite iterar sobre entornos MuJoCo y esquemas de herramientas sin infraestructura grande.
- Pruebas de robustez de prompts de sistema: evaluar como cambia la tasa de exito al modificar el system prompt o los esquemas de herramientas definidos en el repositorio.

## Benchmarks y rendimiento

Resultados sobre 128 episodios de validacion retenidos con decodificacion greedy, comparados con el modelo base antes del RL:

| Tarea | Objetivo | Exito (paso 60) | Antes de RL |
|---|---|---|---|
| reach | gripper a 5 cm sobre el cubo | 100% (46/46) | 0% |
| lift | agarrar el cubo y elevarlo a z >= 5 cm | 59% (23/39) | 0% |
| place | depositar el cubo en el disco objetivo y soltarlo | 53% (23/43) | 0% |

Evolucion del exito en validacion durante el entrenamiento:

| Paso | reach | lift | place |
|---|---|---|---|
| 0 | 0% | 0% | 0% |
| 10 | 100% | 54% | 5% |
| 20 | 100% | 59% | 2% |
| 30 | 100% | 59% | 47% |
| 60 | 100% | 59% | 53% |

No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en fp16 para los 1.543.714.304 parametros, mas overhead de contexto y del simulador MuJoCo; en cuantizacion de 8 bits o 4 bits el peso baja a rangos de 1,5-0,8 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; el entrenamiento reportado se hizo en una H100.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, siempre que se reserve memoria para el simulador y el bucle de evaluacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags; para el bucle robotico completo es necesario ademas el repositorio `RL_training_SO101` con MuJoCo. No se documentan recetas para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles; el coste dominante en este caso es la simulacion fisica y la ejecucion de trayectorias, no la generacion de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101-qwen2.5-1.5b-grpo | 1.543.714.304 | no disponible | Politica de tool calling para SO-101 via GRPO | apache-2.0 | Hugging Face, 545 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1.543.714.304 | no disponible en la informacion | LLM generalista con tool calling | apache-2.0 | Hugging Face, ampliamente usado |
| Otros ajustes de robotica sobre LLM pequenos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa solo es posible con el modelo base: el ajuste GRPO mejora el exito en las tres tareas de 0% a 100%, 59% y 53% respectivamente, a costa de especializarse en un contrato de prompts y un simulador concretos. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en simulacion MuJoCo; no hay validacion en hardware real y el propio autor advierte sobre las salvedades de calibracion antes de ejecutar en un SO-101 fisico.
- Sin vision: el estado llega solo como texto, lo que limita la generalizacion a escenarios con percepcion visual.
- Movimiento restringido a agarres descendentes en un radio aproximado de 16-26 cm desde la base del robot.
- Dependencia estricta del system prompt y de los esquemas de herramientas de `src/so101_rl/prompts.py`; fuera de ese contrato el comportamiento es impredecible.
- Checkpoint intermedio (paso 60) con entrenamiento en curso: las tasas de exito en lift y place (59% y 53%) no son adecuadas para uso autonomo sin supervision.
- Riesgo de alucinacion de llamadas a herramienta con coordenadas fuera del espacio de trabajo o secuencias invalidas; el simulador las rechaza o las ejecuta sin exito, pero en hardware real podrian producir movimientos peligrosos.
- Sesgos conocidos: no documentados por el autor.
- Licencia apache-2.0: permite uso comercial, pero al derivar de Qwen2.5-1.5B-Instruct conviene revisar las condiciones del modelo base y las dependencias de verl y MuJoCo.
- Idiomas soportados no documentados; el modelo esta pensado para un unico formato de prompt en ingles tecnico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hoang-khora/so101-qwen2.5-1.5b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Codigo de entrenamiento y evaluacion: https://github.com/mhngu23/RL_training_SO101
- verl (framework de RL): https://github.com/volcengine/verl
