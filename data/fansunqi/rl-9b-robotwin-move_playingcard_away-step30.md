# fansunqi/RL-9B-RoboTwin-move_playingcard_away-step30

## Resumen
RL-9B-RoboTwin-move_playingcard_away-step30 es un checkpoint de aprendizaje por refuerzo (GRPO online) derivado del modelo Fast-RUA-9B-SFT, a su vez basado en Qwen3.5-9B. Lo publica el usuario fansunqi en Hugging Face y esta especializado en una unica tarea de manipulacion robotica de un brazo: `move_playingcard_away`, dentro del benchmark RoboTwin 2.0. El modelo es multimodal (image-text-to-text) y actua como agente de uso de robot (robot-use-agent) que decide acciones a partir de observaciones visuales en 3D.

Su relevancia radica en la mejora obtenida mediante RL: el checkpoint alcanza un 92 % de exito en el protocolo oficial de 100 semillas de RoboTwin 2.0 (instrucciones no vistas, modo sin razonamiento), frente al 26 % del modelo SFT base Fast-RUA-9B-SFT. Es, por tanto, una evidencia empirica de que el ajuste con GRPO sobre recompensa binaria de exito de tarea puede multiplicar por mas de tres el rendimiento de un agente robotico multimodal de 9.400 millones de parametros.

El modelo tiene 9.409.813.744 parametros, un tamano de repositorio de 19,8 GB, licencia Apache 2.0 y se distribuye en formato safetensors para la libreria transformers. Se trata de un checkpoint de investigacion de un experimento de RL de tarea unica, no de un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-9B, image-text-to-text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (presupuesto de episodio: MAX_PROMPT=20480, MAX_RESPONSE=8192 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-9B y hereda el pipeline image-text-to-text de Fast-RUA-9B-SFT, que combina ajuste supervisado (SFT) con co-entrenamiento VQA en proporcion 50:50. Sobre esa base se aplica RL online con el algoritmo GRPO, usando filtro de grupo DAPO y centrado de puntuaciones, implementado en el motor Fast-RUA (verl + Ray). La recompensa es binaria: exito o fracaso de la tarea RoboTwin, evaluada solo en el terminal del episodio.

El entrenamiento se ejecuta en modo sin razonamiento (`enable_thinking=false`), con decisiones de accion concisas en tiempo real, coherente con el protocolo de evaluacion. El actor se entrena con parametros completos usando FSDP8 y Ulysses-SP4 sobre 8 GPU A100-40GB; el rollout se realiza con replicas vLLM TP1, escenas SAPIEN de RoboTwin y percepcion 3D SAM3. El presupuesto de episodio es MAX_PROMPT=20480 y MAX_RESPONSE=8192 tokens para la completion completa del episodio. La tarea objetivo es `move_playingcard_away` (manipulacion de un brazo, limite de 400 pasos) y el checkpoint corresponde al paso 30 de GRPO.

## Capacidades
- Generacion multimodal image-text-to-text: procesa observaciones visuales y texto para emitir decisiones de accion.
- Agente de uso de robot (robot-use-agent): planificacion y ejecucion de acciones de manipulacion de un brazo en entornos simulados RoboTwin 2.0.
- Razonamiento multi-paso a nivel de episodio, con presupuesto de hasta 20.480 tokens de prompt y 8.192 de respuesta por episodio.
- Modo sin razonamiento (`enable_thinking=false`) optimizado para decisiones de accion concisas en tiempo real.
- Percepcion 3D integrada en el pipeline de evaluacion mediante SAM3 (fuera del modelo, en el harness).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales de vision, audio o thinking mode: vision si (image-text-to-text); audio no disponible; thinking mode desactivado en este checkpoint.

## Casos de uso
- Manipulacion robotica simulada de tarea unica: ejecutar la tarea `move_playingcard_away` (retirar una carta de la mesa) en el simulador RoboTwin 2.0 con un brazo, usando el checkpoint como politica de accion visual. Es adecuado porque fue entrenado especificamente con GRPO sobre esa recompensa y alcanza 92 % de exito en el protocolo oficial.
- Investigacion en RL para robotica: servir como referencia reproducible de un checkpoint GRPO paso 30 sobre Fast-RUA, para comparar curvas de aprendizaje, hiperparametros (DAPO, centrado de puntuaciones) y presupuestos de episodio.
- Evaluacion de pipelines de percepcion 3D: integrar el modelo en el harness `rua_harness` con SAM3 y escenas SAPIEN para medir sensibilidad a la percepcion y al formato de prompt/herramientas.
- Generacion de datos de demostracion: usar el checkpoint para generar trayectorias de exito en simulacion que alimenten un SFT posterior o un dataset de imitacion para otras tareas de manipulacion.
- Baseline para tecnicas de RL: comparar GRPO con otras tecnicas (DPO, RLHF, filtros de grupo alternativos) manteniendo fija la base SFT y el protocolo de 100 semillas.
- Prototipado de agentes embodied: validar el formato de prompt y herramientas de Fast-RUA en un caso concreto antes de escalar a tareas mas complejas o a entrenamiento multi-tarea.
- Analisis de transferencia sim-a-real: estudiar hasta que punto una politica entrenada solo en RoboTwin 2.0 generaliza a configuraciones fisicas o variaciones de instruccion, dado que se evalua con instrucciones no vistas.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son los del protocolo oficial RoboTwin 2.0 de 100 semillas (test100 con cribado experto, instrucciones no vistas, modo sin razonamiento):

| Modelo | Tarea | Exito (RoboTwin 2.0, 100 semillas) |
|---|---|---|
| RL-9B-RoboTwin-move_playingcard_away-step30 | move_playingcard_away | 92 % |
| Fast-RUA-9B-SFT (base SFT) | move_playingcard_away | 26 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Con 9.409.813.744 parametros, en BF16/FP16 se requieren aproximadamente 18,8 GB solo de pesos, mas KV cache y overhead; en cuantizacion de 8 bits rondaria 9,4 GB y en 4 bits unos 4,7 GB (estimaciones derivadas del tamano, no publicadas por el autor).
- GPU recomendadas segun el entrenamiento reportado: 8x A100-40GB para el actor con FSDP8 / Ulysses-SP4; para rollout se usan replicas vLLM TP1, lo que sugiere que una sola GPU de 40 GB o superior es suficiente para inferencia en BF16.
- Cabe en GPU consumer: no confirmado. En BF16 no cabe en RTX 4090 (24 GB) con margen amplio; en cuantizacion 8 bits o 4 bits podria caber, pero no hay datos publicados de cuantizacion para este checkpoint.
- Opciones de despliegue: vLLM (usado en el rollout del entrenamiento, TP1); transformers (libreria declarada); llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en move_playingcard_away | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RL-9B-RoboTwin-move_playingcard_away-step30 | 9,41 B | no disponible (presupuesto de episodio 20480/8192) | 92 % (RoboTwin 2.0, 100 semillas) | Apache 2.0 | Hugging Face (fansunqi) |
| Fast-RUA-9B-SFT | 9 B (base Qwen3.5-9B) | no disponible | 26 % (mismo protocolo) | no disponible en la informacion | Hugging Face (Haodong082399) |
| Qwen3.5-9B (base) | 9 B | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion |

La comparativa se limita a la familia Fast-RUA/Qwen3.5-9B porque no se han proporcionado datos de otros modelos roboticos comparables en la informacion disponible.

## Limitaciones y advertencias
- Es un checkpoint de investigacion de tarea unica (`move_playingcard_away`): no debe esperarse generalizacion a otras tareas de manipulacion sin reentrenamiento.
- Entrenado y evaluado en simulacion (RoboTwin 2.0, SAPIEN); no hay evidencia de transferencia sim-a-real en la informacion disponible.
- Modo sin razonamiento (`enable_thinking=false`): el modelo no emite cadenas de pensamiento; si se activa thinking mode, el comportamiento no esta validado en el protocolo de evaluacion.
- El resultado del 92 % corresponde al paso 30 de GRPO en el protocolo test100 con cribado experto; no hay datos de varianza entre semillas ni de otros checkpoints.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un agente de accion en simulacion, el riesgo se manifiesta como acciones invalidas o fallos de tarea mas que como texto factualmente incorrecto.
- Idiomas soportados: no disponibles; el pipeline esta orientado a instrucciones en ingles del benchmark.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la informacion disponible.
- Requiere el harness `rua_harness`, SAM3 y escenas RoboTwin para reproducir la evaluacion; no es un modelo autonomo fuera de ese pipeline.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/fansunqi/RL-9B-RoboTwin-move_playingcard_away-step30
- Modelo base SFT: https://huggingface.co/Haodong082399/Fast-RUA-9B-SFT
- Codigo Fast-RUA: https://github.com/roboterax/Fast-RUA
- Paper (arXiv:2612.06021): https://arxiv.org/abs/2612.06021
