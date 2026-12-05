# hoang-khora/so101-qwen2.5-1.5b-grpo

## Resumen

SO-101 tool-calling policy es un ajuste fino de Qwen/Qwen2.5-1.5B-Instruct realizado por el usuario hoang-khora mediante aprendizaje por refuerzo (GRPO, implementado con verl 0.8) para controlar un brazo robotico SO-101 en simulacion MuJoCo a traves de llamadas a herramientas. El modelo recibe el estado del robot como texto y emite llamadas en formato Hermes tool_call para mover el efector final, abrir y cerrar la pinza, en lugar de generar lenguaje conversacional libre.

Se trata de un checkpoint temprano (paso 20 de entrenamiento, con 64 episodios y 8 rollouts por paso, learning rate 2e-6 y unos 35 minutos en una H100) y el autor indica que el entrenamiento continua. Su relevancia es acotada: demuestra un flujo completo de RL multi-turno sobre un LLM pequeno aplicado a robotica manipulativa, pero no es un modelo de proposito general ni compite en tareas de texto.

Arquitectura transformer decoder-only heredada de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parametros reales (safetensors), licencia Apache 2.0 y un tamano de repositorio de 3,1 GB. No se declaran idiomas soportados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con GRPO multi-turno sobre tool calls |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion posterior en formato GGUF/AWQ no verificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parametros, y se ajusta con GRPO (Group Relative Policy Optimization) multi-turno usando verl 0.8. El entrenamiento se realizo sobre 20 pasos con 64 episodios y 8 rollouts por paso, learning rate 2e-6, durante aproximadamente 35 minutos en una GPU H100. La recompensa proviene de la simulacion: cada llamada a herramienta se ejecuta en MuJoCo (IK descendente y trayectoria articular suave) y el episodio termina cuando el modelo responde sin tool call o tras 20 acciones.

Las herramientas disponibles son move_to(x, y, z) (posicion de la punta de la pinza en cm, marco de la base, +x adelante, +y izquierda, +z arriba, mesa en z=0, pinza siempre hacia abajo), open_gripper() y close_gripper(). El modelo espera el system prompt y los esquemas de herramientas definidos en src/so101_rl/prompts.py del repositorio de codigo. No se documentan datos de entrenamiento adicionales, composicion del dataset ni fases de RLHF/DPO distintas del propio GRPO.

## Capacidades

- Generacion de tool calls en formato Hermes tool_call para controlar un brazo robotico simulado.
- Razonamiento multi-turno: encadena hasta 20 acciones por episodio, leyendo el estado devuelto por el simulador en cada turno.
- Manipulacion basica: alcance (reach), agarre y elevacion (lift) y colocacion sobre un disco (place).
- Control de pinza mediante open_gripper y close_gripper.
- Interpretacion de estado del robot en formato texto (posiciones articulares y del efector).
- Capacidades conversacionales heredadas del modelo base, no evaluadas ni garantizadas tras el ajuste.
- Vision, audio, codigo general y matematicas: no entrenadas especificamente en este ajuste; no disponible su rendimiento.

## Casos de uso

- Investigacion en RL aplicado a robotica: servir como punto de partida reproducible para experimentar con GRPO multi-turno y verl sobre un LLM pequeno, usando el script scripts/evaluate.py con 30 episodios y 4 videos.
- Control de brazo SO-101 en simulacion MuJoCo: ejecutar tareas de reach, lift y place en entornos simulados antes de transferir politicas a hardware.
- Generacion de trazas motoras: con --motor-trace se obtienen, por llamada, los objetivos articulares y el flujo de setpoints de posicion a 50 Hz para los 6 motores SO-101 (nombres de articulacion LeRobot), util para depuracion y calibracion.
- Evaluacion de formatos de tool calling: validar el formato Hermes y los esquemas de herramientas en pipelines de agentes roboticos.
- Benchmarking de politicas de manipulacion: comparar tasas de exito antes y despues del RL (0% frente a 100% en reach) en tareas controladas.
- Docencia y prototipado: demostrar el ciclo completo estado textual, tool call, ejecucion simulada y recompensa en un modelo de 1,5B ejecutable en una sola GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor en 30 episodios retenidos por tarea, decodificacion greedy:

| Tarea | Objetivo | Exito | Antes del RL |
|---|---|---|---|
| reach | pinza a 5 cm sobre el cubo | 100% | 0% |
| lift | agarrar el cubo y elevarlo a z >= 5 cm | 63% | 0% |
| place | colocar el cubo en un disco objetivo y soltar | 7% | 0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB de pesos mas overhead de activaciones y KV cache; en la practica unos 4-6 GB segun longitud de contexto.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB; tambien en GPUs profesionales A100 y H100.
- El entrenamiento reportado se realizo en una sola H100 durante unos 35 minutos para 20 pasos.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y cuantizacion a GGUF para llama.cpp u Ollama no verificada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-101 tool-calling policy (este) | 1,54B | no disponible | Tool calling robotico via GRPO | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun model card del base) | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 32.768 tokens | Codigo | Apache 2.0 | Hugging Face |

La comparacion con modelos de robotica especificos (por ejemplo, politicas VLA) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en simulacion; no validado en hardware real.
- Estado de entrada exclusivamente textual: no hay vision, por lo que depende de la precision del estado reportado por el simulador.
- Movimiento restringido a agarres descendentes (top-down) dentro de un radio aproximado de 16-26 cm desde la base.
- Checkpoint temprano (paso 20); el autor indica que el entrenamiento continua y las tasas de exito de lift (63%) y place (7%) son bajas.
- Requiere el system prompt y los esquemas de herramientas exactos de src/so101_rl/prompts.py; fuera de ese contrato el comportamiento no esta garantizado.
- Antes de usar en hardware real deben revisarse las advertencias de calibracion de docs/motor_trace_format.md.
- Riesgo de alucinacion de tool calls o de coordenadas fuera del espacio de trabajo; no se documentan sesgos especificos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones del base y no se ha evaluado en tareas de produccion ajenas a la robotica simulada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hoang-khora/so101-qwen2.5-1.5b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Codigo de entrenamiento y evaluacion: https://github.com/mhngu23/RL_training_SO101
- verl (framework de RL): https://github.com/volcengine/verl
