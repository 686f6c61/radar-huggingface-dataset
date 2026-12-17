# fansunqi/RL-9B-RoboTwin-turn_switch-step85

## Resumen

RL-9B-RoboTwin-turn_switch-step85 es un checkpoint de aprendizaje por refuerzo (GRPO online) derivado del modelo Fast-RUA-9B-SFT, un modelo multimodal de tipo image-text-to-text basado en Qwen3.5-9B (9.409.813.744 parametros) orientado a agentes roboticos encarnados. Lo publica el usuario fansunqi en Hugging Face y se ha entrenado especificamente sobre la tarea `turn_switch` del benchmark RoboTwin 2.0, que consiste en manipulacion de un solo brazo con un limite de 400 pasos por episodio.

El modelo resuelve el problema de la planificacion de acciones en robotica de manipulacion: dado un prompt multimodal (observaciones visuales y de percepcion 3D), genera decisiones de accion en tiempo real en modo no-thinking. Su relevancia radica en que el RL sobre el modelo SFT eleva la tasa de exito de la tarea del 23% al 60% en el protocolo oficial de 100 semillas de RoboTwin 2.0, lo que demuestra que el ajuste fino con recompensa binaria de exito mejora de forma sustancial la ejecucion de tareas roboticas concretas.

Se trata de un checkpoint de investigacion de un solo experimento, no de un modelo generalista: su utilidad esta acotada a la tarea `turn_switch` y al pipeline de evaluacion Fast-RUA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-9B |
| Parametros totales | 9.409.813.744 (~9,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; presupuesto de episodio: MAX_PROMPT=20480, MAX_RESPONSE=8192 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Fast-RUA-9B-SFT, un Qwen3.5-9B multimodal entrenado con SFT y co-entrenamiento VQA en proporcion 50:50. Sobre esa base se aplica GRPO online (con filtro de grupo DAPO y centrado de scores) dentro del motor Fast-RUA verl + Ray. La recompensa es binaria: exito o fracaso de la tarea segun el comprobador de exito de RoboTwin, aplicada solo al final del episodio (terminal only).

El entrenamiento se ejecuta en modo no-thinking (`enable_thinking=false`), con el actor en FSDP8 / Ulysses-SP4 sobre 8 GPU A100-40GB y rollout mediante replicas vLLM TP1 junto con escenas SAPIEN de RoboTwin y percepcion 3D SAM3. El checkpoint corresponde al paso 85 de GRPO. El presupuesto de episodio es de 20480 tokens de prompt y 8192 de respuesta para la completacion completa del episodio.

## Capacidades

- Generacion de decisiones de accion para manipulacion robotica de un solo brazo en la tarea `turn_switch`.
- Entrada multimodal image-text-to-text: procesa observaciones visuales y texto de instruccion.
- Modo no-thinking para decisiones de accion concisas en tiempo real.
- Integracion con pipeline de percepcion 3D (SAM3) y evaluacion mediante `rua_harness`.
- Soporte de tool calling / function calling a traves del formato de prompt y herramientas de Fast-RUA (no se detalla en la model card).
- Capacidades multilingues: no disponible.
- Razonamiento multi-paso dentro del episodio (hasta 400 pasos) mediante la completacion de episodio.

## Casos de uso

- Manipulacion robotica en simulacion: el modelo genera las acciones del brazo para completar la tarea `turn_switch` en RoboTwin 2.0, con una tasa de exito del 60% en el protocolo oficial de 100 semillas.
- Investigacion en RL para robotica: sirve como referencia reproducible de un checkpoint GRPO paso 85 sobre una tarea concreta, util para comparar algoritmos de refuerzo (GRPO, DAPO) y presupuestos de entrenamiento.
- Evaluacion de agentes encarnados: se integra en el pipeline `rua_harness` de Fast-RUA para medir exito de tarea con instrucciones no vistas y sin modo thinking.
- Desarrollo de politicas de control de brazo unico: el modelo puede emplearse como politica base para tareas de manipulacion con horizonte de hasta 400 pasos.
- Generacion de datos de demostracion: las trayectorias de accion generadas en simulacion pueden usarse para analisis de fallos o para inicializar otros entrenamientos.
- Benchmarking de percepcion 3D: combinado con SAM3 y escenas SAPIEN, permite evaluar la calidad de la percepcion 3D en la toma de decisiones.

## Benchmarks y rendimiento

| Metrica | RL-9B-RoboTwin-turn_switch-step85 | Fast-RUA-9B-SFT (base) |
|---|---|---|
| Exito en RoboTwin 2.0 `turn_switch` (protocolo oficial 100 semillas, test100, instrucciones no vistas, no-thinking) | 60% | 23% |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,4 B de parametros, en bf16 se situa en torno a 19 GB de pesos, y el repo ocupa 19,8 GB.
- GPU recomendadas: el entrenamiento se realizo en 8x A100-40GB (FSDP8 / Ulysses-SP4); para inferencia se usaron replicas vLLM TP1.
- Cabe en GPU consumer: no confirmado; por tamano de pesos en bf16 requeriria GPUs de 24 GB o mas, aunque no hay datos de cuantizacion publicados.
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado en rollout), pipeline Fast-RUA verl + Ray; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento `turn_switch` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RL-9B-RoboTwin-turn_switch-step85 | ~9,4 B | no disponible | 60% (RoboTwin 2.0, 100 semillas) | Apache 2.0 | Hugging Face (fansunqi) |
| Fast-RUA-9B-SFT | ~9,4 B | no disponible | 23% (mismo protocolo) | no disponible | Hugging Face (Haodong082399) |
| Otros modelos de robot-use-agent | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de investigacion de un solo experimento (paso 85 de GRPO) sobre una unica tarea (`turn_switch`); no es un modelo generalista.
- La evaluacion se limita al protocolo de 100 semillas de RoboTwin 2.0 en simulacion; no hay evidencia de transferencia a robot real.
- Modo no-thinking forzado en entrenamiento y evaluacion; el comportamiento en modo thinking no esta caracterizado.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion en decisiones de accion: no cuantificado; el modelo depende del pipeline de percepcion 3D (SAM3) y de las escenas SAPIEN.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el pipeline Fast-RUA pueden tener condiciones adicionales no detalladas.
- Presupuesto de episodio acotado (MAX_PROMPT=20480, MAX_RESPONSE=8192) y limite de 400 pasos por tarea.

## Enlaces

- Hugging Face: https://huggingface.co/fansunqi/RL-9B-RoboTwin-turn_switch-step85
- Modelo base: https://huggingface.co/Haodong082399/Fast-RUA-9B-SFT
- Codigo Fast-RUA: https://github.com/roboterax/Fast-RUA
- Paper: https://arxiv.org/abs/2612.06021
