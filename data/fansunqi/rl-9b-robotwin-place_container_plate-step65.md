# fansunqi/RL-9B-RoboTwin-place_container_plate-step65

## Resumen

RL-9B-RoboTwin-place_container_plate-step65 es un checkpoint de aprendizaje por refuerzo (GRPO en linea) derivado de Fast-RUA-9B-SFT, un modelo multimodal de tipo image-text-to-text basado en Qwen3.5-9B orientado a agentes roboticos ("robot-use agent"). Lo publica el usuario fansunqi en Hugging Face y esta especializado en una unica tarea de manipulacion de un solo brazo de RoboTwin 2.0: `place_container_plate`, con un limite de 400 pasos por episodio.

El checkpoint corresponde al paso 65 de GRPO y declara un 80 % de exito en el protocolo oficial de 100 semillas de RoboTwin 2.0 (`test100` filtrado por expertos, instrucciones no vistas, modo sin razonamiento), frente al 22 % del modelo base SFT. Su relevancia radica en que documenta una mejora sustancial de una politica robotica multimodal mediante RL con recompensa binaria de exito, y en que se distribuye con licencia Apache 2.0 y pesos safetensors compatibles con transformers.

El modelo tiene 9.409.813.744 parametros (unos 9,4 mil millones) y un tamano de repositorio de 19,8 GB. Es un checkpoint de investigacion de un solo task, no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text basado en Qwen3.5-9B (detalles internos no disponibles) |
| Parametros totales | 9.409.813.744 (9,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como ventana de atencion; presupuestos de entrenamiento: MAX_PROMPT=20480, MAX_RESPONSE=8192 tokens por episodio |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Biblioteca | transformers |
| Modelo base | Haodong082399/Fast-RUA-9B-SFT |
| Region | us |

## Arquitectura y entrenamiento

El modelo parte de Fast-RUA-9B-SFT, descrito en la model card como Qwen3.5-9B con SFT y co-entrenamiento 50:50 de VQA. Sobre esa base se aplica GRPO en linea con filtro de grupo DAPO y centrado de puntuaciones, ejecutado sobre el motor Fast-RUA verl + Ray. La recompensa es binaria y terminal: exito o fracaso de la tarea segun el comprobador de exito de RoboTwin.

El actor se entrena con parametros completos usando FSDP8 y Ulysses-SP4 sobre 8 GPU A100 de 40 GB; el rollout se realiza con replicas vLLM TP1, escenas SAPIEN de RoboTwin y percepcion 3D SAM3. El entrenamiento y la evaluacion se hacen en modo sin razonamiento (`enable_thinking=false`), con decisiones de accion concisas en tiempo real. El presupuesto por episodio es de 20.480 tokens de prompt y 8.192 de respuesta. El checkpoint publicado corresponde al paso 65 de GRPO.

## Capacidades

- Generacion multimodal image-text-to-text: interpreta observaciones visuales y texto de instruccion para emitir decisiones de accion.
- Agente robotico ("robot-use agent") para manipulacion de un solo brazo en entornos simulados RoboTwin 2.0.
- Ejecucion de la tarea especifica `place_container_plate` con hasta 400 pasos por episodio.
- Modo sin razonamiento (`enable_thinking=false`) para respuestas de accion breves y de baja latencia.
- Integracion con el pipeline de evaluacion `rua_harness` (percepcion 3D y formato de herramientas/prompt de Fast-RUA).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Vision, audio u otras capacidades especiales: solo vision como entrada; audio no disponible.

## Casos de uso

- Evaluacion de investigacion en RL para robotica: reproducir el protocolo de 100 semillas de RoboTwin 2.0 y comparar el checkpoint de paso 65 contra el modelo base SFT (80 % frente a 22 % de exito).
- Referencia de linea base para nuevos experimentos GRPO: usar este checkpoint como punto de partida o comparacion al entrenar variantes de Fast-RUA en la misma tarea.
- Estudio de curvas de aprendizaje en RL: analizar el efecto del paso de GRPO sobre el exito de la tarea comparando checkpoints intermedios.
- Validacion de pipelines de simulacion: comprobar la integracion entre vLLM, escenas SAPIEN de RoboTwin y percepcion 3D SAM3 con un modelo ya entrenado.
- Prototipado de agentes roboticos de un solo brazo en simulacion: probar el formato de prompt y herramientas de `rua_harness` antes de escalar a otras tareas.
- Analisis de recompensa binaria terminal: estudiar como el filtro de grupo DAPO y el centrado de puntuaciones afectan a tareas de manipulacion con horizonte largo (400 pasos).

## Benchmarks y rendimiento

| Protocolo | Modelo | Exito |
|---|---|---|
| RoboTwin 2.0 `test100` (100 semillas, instrucciones no vistas, sin razonamiento) | RL-9B-RoboTwin-place_container_plate-step65 | 80 % |
| RoboTwin 2.0 `test100` (mismo protocolo) | Fast-RUA-9B-SFT (base) | 22 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 9,4 B de parametros en safetensors (repo de 19,8 GB, coherente con pesos en bf16/fp16), la inferencia en precision completa requiere del orden de 19-20 GB de VRAM solo para pesos, mas memoria para el contexto y la vision.
- GPU recomendadas: el entrenamiento se realizo en 8x A100-40GB; para inferencia se usaron replicas vLLM TP1, lo que sugiere que una sola GPU de clase A100 puede servir el modelo.
- Cabe en GPU de consumo: no disponible de forma explicita; no se documentan cuantizaciones (GGUF, AWQ, GPTQ) en el repositorio.
- Opciones de despliegue: vLLM (usado en el rollout del entrenamiento), transformers (biblioteca declarada), endpoints compatibles (`endpoints_compatible` en los tags). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RL-9B-RoboTwin-place_container_plate-step65 | 9,4 B | no disponible (presupuesto de 20.480/8.192 tokens por episodio) | 80 % en RoboTwin 2.0 `test100` | Apache 2.0 | Hugging Face (fansunqi) |
| Fast-RUA-9B-SFT | no disponible (base Qwen3.5-9B) | no disponible | 22 % en RoboTwin 2.0 `test100` | no disponible | Hugging Face (Haodong082399) |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigacion de una unica tarea (`place_container_plate`); no es un modelo generalista y su rendimiento fuera de esa tarea no esta documentado.
- El modelo esta entrenado y evaluado en simulacion (RoboTwin 2.0 / SAPIEN); no hay evidencia de transferencia a robots reales.
- El modo de operacion es sin razonamiento (`enable_thinking=false`); no se documenta comportamiento con etiquetas think activadas.
- La recompensa es binaria y terminal, por lo que el modelo puede estar sobreajustado al comprobador de exito de RoboTwin y no generalizar a variantes de la tarea.
- Sesgos conocidos: no disponibles. Riesgo de alucinacion en texto: no evaluado en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (Fast-RUA-9B-SFT) tiene licencia no disponible en esta ficha, por lo que conviene verificarla antes de uso comercial.
- Requiere el pipeline `rua_harness` y el formato de prompt/herramientas de Fast-RUA para funcionar como en la evaluacion; no se documenta un uso generico con transformers sin ese entorno.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/fansunqi/RL-9B-RoboTwin-place_container_plate-step65
- Modelo base: https://huggingface.co/Haodong082399/Fast-RUA-9B-SFT
- Codigo Fast-RUA: https://github.com/roboterax/Fast-RUA
- Paper: https://arxiv.org/abs/2612.06021
