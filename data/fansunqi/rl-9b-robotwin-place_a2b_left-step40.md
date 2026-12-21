# fansunqi/RL-9B-RoboTwin-place_a2b_left-step40

## Resumen

RL-9B-RoboTwin-place_a2b_left-step40 es un checkpoint de aprendizaje por refuerzo (GRPO online) derivado de Fast-RUA-9B-SFT, un modelo de 9.409.813.744 parametros basado en Qwen3.5-9B orientado a robotica y agentes de uso de robot (robot-use-agent). Lo publica el usuario fansunqi en Hugging Face con licencia Apache 2.0 y pipeline image-text-to-text, lo que indica que consume imagenes y texto para producir decisiones de accion en entornos embodied.

El checkpoint corresponde al paso 40 de GRPO sobre la tarea `place_a2b_left` del benchmark RoboTwin 2.0: manipulacion de un brazo con un limite de 400 pasos por episodio. El autor reporta un 91 % de exito en el protocolo oficial de 100 semillas de RoboTwin 2.0 (test100 filtrado por expertos, instrucciones no vistas, modo non-thinking), frente al 47 % del modelo base SFT Fast-RUA-9B-SFT. Es relevante porque demuestra una mejora sustancial de una politica robotica mediante RL con recompensa binaria terminal, sin cambiar la arquitectura del modelo.

Se trata de un checkpoint de investigacion de una sola tarea, no de un modelo generalista: su utilidad esta acotada al pipeline de Fast-RUA y a la tarea concreta de manipulacion para la que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-9B, image-text-to-text); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como ventana nominal; el entrenamiento usa MAX_PROMPT=20480 y MAX_RESPONSE=8192 como presupuesto de episodio completo |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 19,8 GB |
| Modelo base | Haodong082399/Fast-RUA-9B-SFT |
| Checkpoint | GRPO step 40 |

## Arquitectura y entrenamiento

El modelo parte de Fast-RUA-9B-SFT, descrito en la model card como Qwen3.5-9B con SFT y co-entrenamiento VQA en proporcion 50:50. Sobre esa base se aplica GRPO online (con filtro de grupo DAPO y centrado de puntuaciones) implementado en el motor Fast-RUA verl + Ray. La recompensa es binaria y terminal: exito o fracaso de la tarea segun el comprobador de exito de RoboTwin, sin recompensas intermedias.

El actor se entrena con parametros completos usando FSDP8 y Ulysses-SP4 sobre 8 GPU A100 de 40 GB; el rollout se genera con replicas vLLM TP1 junto con escenas SAPIEN de RoboTwin y percepcion 3D SAM3. El entrenamiento y la evaluacion se ejecutan en modo non-thinking (`enable_thinking=false`), con decisiones de accion concisas en tiempo real. El presupuesto por episodio es MAX_PROMPT=20480 y MAX_RESPONSE=8192 tokens, y la tarea tiene un limite de 400 pasos.

## Capacidades

- Decision de accion robotica multimodal: recibe imagenes y texto y emite acciones para manipulacion de un brazo.
- Agente de uso de robot (robot-use-agent) dentro del harness `rua_harness` de Fast-RUA.
- Razonamiento de episodio multi-paso: planificacion y ejecucion de hasta 400 pasos por episodio con presupuesto de hasta 8192 tokens de respuesta.
- Modo non-thinking para respuestas concisas y latencia baja en bucle de control.
- Soporte de instrucciones en lenguaje natural no vistas durante el entrenamiento (segun el protocolo de evaluacion test100).
- Capacidad VQA heredada del co-entrenamiento 50:50 del modelo base SFT.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Manipulacion robotica de un brazo en simulacion: ejecutar la tarea `place_a2b_left` de RoboTwin 2.0 con el pipeline SAPIEN + SAM3 + vLLM, donde el checkpoint alcanza el 91 % de exito en el protocolo oficial de 100 semillas.
- Investigacion en RL para robotica: servir como referencia reproducible de GRPO online con recompensa binaria terminal sobre un modelo VLA de 9B, comparando el paso 40 frente al SFT base (47 %).
- Punto de partida para fine-tuning en tareas cercanas: reutilizar los pesos como inicializacion para otras tareas de manipulacion de RoboTwin, aprovechando que la licencia Apache 2.0 permite modificacion y redistribucion.
- Evaluacion de pipelines de percepcion 3D: medir el impacto de SAM3 y de las representaciones 3D en el exito de la politica dentro de `rua_harness`.
- Estudio de presupuestos de contexto en agentes embodied: analizar el efecto de MAX_PROMPT=20480 y MAX_RESPONSE=8192 en la calidad de las decisiones a lo largo de episodios de 400 pasos.
- Benchmarking de infraestructura de rollout: usar las replicas vLLM TP1 con escenas SAPIEN para medir throughput y latencia de un bucle cerrado de agente robotico.
- Docencia y divulgacion: ilustrar un caso completo de SFT seguido de RL con verificacion automatica de exito en robotica simulada.

## Benchmarks y rendimiento

| Benchmark | Metrica | RL-9B-RoboTwin-place_a2b_left-step40 | Fast-RUA-9B-SFT (base) |
|---|---|---|---|
| RoboTwin 2.0 `place_a2b_left` | Tasa de exito, protocolo oficial 100 semillas (test100, instrucciones no vistas, non-thinking) | 91 % | 47 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): alrededor de 19 GB solo para pesos, mas cache KV y memoria de activaciones; el repositorio ocupa 19,8 GB.
- Entrenamiento reportado por el autor: 8 GPU A100 de 40 GB con FSDP8 y Ulysses-SP4, mas replicas vLLM TP1 para rollout.
- GPU recomendadas para inferencia: A100 40/80 GB, H100, o GPUs consumer de 24 GB o mas si se aplica cuantizacion (no se publican variantes cuantizadas).
- Cabe en GPU consumer: previsiblemente en RTX 4090 (24 GB) en bf16 con margen ajustado, y en tarjetas de 16 GB solo con cuantizacion no oficial; no hay datos confirmados.
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado en el entrenamiento para rollout con TP1); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modo non-thinking busca decisiones concisas en tiempo real, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `place_a2b_left` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RL-9B-RoboTwin-place_a2b_left-step40 | 9,41 B | Presupuesto de episodio 20480/8192 tokens | 91 % (test100, 100 semillas) | Apache 2.0 | Hugging Face |
| Fast-RUA-9B-SFT | 9 B (Qwen3.5-9B) | No disponible | 47 % (mismo protocolo) | No disponible en la informacion | Hugging Face |
| Otros modelos de robotica comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de una sola tarea: esta especializado en `place_a2b_left` de RoboTwin 2.0 y no se reporta rendimiento en otras tareas ni en entornos reales.
- Entrenado y evaluado en simulacion (SAPIEN); la transferencia a robot fisico no esta validada.
- Modo non-thinking forzado durante el entrenamiento y la evaluacion; el comportamiento con etiquetas think activadas no esta documentado.
- Riesgo de alucinacion en las decisiones de accion: la recompensa es binaria y terminal, sin senal intermedia, lo que puede producir politicas fragiles fuera de la distribucion de entrenamiento.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas.
- Es un checkpoint de investigacion (paso 40 de GRPO) con 31 descargas y 0 likes; no hay garantia de mantenimiento ni de soporte.
- Requiere el pipeline especifico de Fast-RUA (`rua_harness`, SAM3, escenas SAPIEN) para reproducir los resultados; fuera de ese entorno el uso no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fansunqi/RL-9B-RoboTwin-place_a2b_left-step40
- Modelo base: https://huggingface.co/Haodong082399/Fast-RUA-9B-SFT
- Codigo Fast-RUA: https://github.com/roboterax/Fast-RUA
- Paper (arXiv:2612.06021): https://arxiv.org/abs/2612.06021
