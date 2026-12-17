# fansunqi/RL-9B-RoboTwin-place_a2b_left-step40

## Resumen

RL-9B-RoboTwin-place_a2b_left-step40 es un checkpoint de aprendizaje por refuerzo (GRPO online) obtenido a partir del modelo Fast-RUA-9B-SFT, desarrollado por el usuario fansunqi sobre la base de Haodong082399/Fast-RUA-9B-SFT. El modelo parte de Qwen3.5-9B y esta especializado en una unica tarea de manipulacion robotica de un solo brazo: `place_a2b_left` dentro del entorno de simulacion RoboTwin 2.0. Se trata de un modelo multimodal image-text-to-text orientado a agentes roboticos ("robot-use-agent"), que recibe observaciones visuales y texto y emite decisiones de accion en tiempo real.

El checkpoint corresponde al paso 40 de entrenamiento GRPO y no cuenta con evaluacion oficial de 100 semillas; la tasa base de desarrollo reportada es de aproximadamente un 47% (6/10). Su relevancia es fundamentalmente investigadora: documenta el proceso de RL sobre un agente robotico multimodal y sirve como referencia reproducible para experimentos de refuerzo en tareas de manipulacion. Con 9.409.813.744 parametros y un tamano de repositorio de 19.8 GB en formato safetensors, esta pensado para integrarse en el pipeline de evaluacion 3D `rua_harness` del proyecto Fast-RUA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-9B), image-text-to-text |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (presupuesto de episodio MAX_PROMPT=20480, MAX_RESPONSE=8192) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-9B, un transformer multimodal que procesa entradas de imagen y texto y genera texto. Sobre esa base se aplico primero un ajuste supervisado (SFT) con co-entrenamiento VQA en proporcion 50:50 (modelo Fast-RUA-9B-SFT) y despues un ajuste por refuerzo online con GRPO, usando filtro de grupo DAPO y centrado de puntuaciones sobre el motor verl + Ray de Fast-RUA. La recompensa es binaria y terminal: exito o fracaso de la tarea segun el comprobador de exito de RoboTwin.

El entrenamiento se ejecuto con parametros completos en FSDP8 / Ulysses-SP4 sobre 8 GPU A100-40GB. El rollout empleo replicas de vLLM con TP1, escenas SAPIEN de RoboTwin y percepcion 3D con SAM3. El modelo opera en modo no-thinking (`enable_thinking=false`), con decisiones de accion concisas en tiempo real, y un presupuesto de episodio de MAX_PROMPT=20480 y MAX_RESPONSE=8192 tokens para la completacion del episodio completo. La tarea objetivo es `place_a2b_left` (manipulacion de un solo brazo, limite de 400 pasos).

## Capacidades

- Generacion multimodal image-text-to-text: recibe observaciones visuales y texto y produce decisiones de accion.
- Razonamiento orientado a agentes roboticos ("robot-use-agent") en modo no-thinking para latencia baja.
- Planificacion de acciones en tareas de manipulacion de un solo brazo (tarea `place_a2b_left`).
- Integracion con pipelines de evaluacion 3D (`rua_harness`) y percepcion con SAM3.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio o thinking mode: vision si (entrada de imagen); thinking mode desactivado explicitamente; audio no disponible.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para robotica: el checkpoint sirve como referencia intermedia (paso 40) para comparar curvas de aprendizaje GRPO en la tarea `place_a2b_left` frente a la base SFT.
- Evaluacion reproducible en simulacion: se puede cargar en el pipeline `rua_harness` de Fast-RUA para reproducir el protocolo de evaluacion 3D con escenas SAPIEN y percepcion SAM3.
- Generacion de politicas de manipulacion de un solo brazo: el modelo emite decisiones de accion paso a paso con un limite de 400 pasos por episodio, adecuado para tareas de pick-and-place en entornos simulados.
- Desarrollo de agentes roboticos multimodales: sirve como punto de partida para experimentos de co-entrenamiento VQA y refuerzo sobre modelos Qwen3.5-9B.
- Estudio de recompensas binarias terminales: permite analizar el efecto de recompensas binarias y filtros DAPO en la estabilidad del entrenamiento GRPO.
- Base para ajuste fino en tareas relacionadas: al estar bajo licencia Apache 2.0 y en formato safetensors, puede reutilizarse como inicializacion para otras tareas de manipulacion en RoboTwin.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no se ejecuto la evaluacion oficial de 100 semillas de RoboTwin para este checkpoint y que la tasa base de desarrollo es de aproximadamente un 47% (6/10).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9.409.813.744 parametros en safetensors (19.8 GB de repositorio) se requiere al menos el tamano de los pesos en precision completa o reducida.
- GPU recomendadas: el entrenamiento se realizo sobre 8 GPU A100-40GB con FSDP8; para inferencia se usaron replicas de vLLM con TP1.
- Cabe en GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado en rollout), pipeline `rua_harness` de Fast-RUA. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RL-9B-RoboTwin-place_a2b_left-step40 | 9.409.813.744 | No disponible | ~47% tasa base (6/10), sin eval oficial 100 semillas | Apache 2.0 | Hugging Face |
| Fast-RUA-9B-SFT (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Qwen3.5-9B (arquitectura base) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de la misma categoria mas alla del modelo base y la arquitectura subyacente.

## Limitaciones y advertencias

- Especializacion extrema: el checkpoint esta entrenado para una unica tarea (`place_a2b_left`) y no se garantiza su generalizacion a otras tareas de manipulacion.
- Sin evaluacion oficial: no se ejecuto la evaluacion de 100 semillas de RoboTwin; el ~47% reportado es una tasa base de desarrollo (6/10), no un resultado validado.
- Checkpoint intermedio: corresponde al paso 40 de GRPO, por lo que puede no representar el mejor rendimiento de la curva de entrenamiento.
- Modo no-thinking: el modelo esta configurado con `enable_thinking=false`, lo que limita su razonamiento explicito a cambio de latencia baja.
- Idiomas no disponibles: no se especifican los idiomas soportados.
- Riesgo de alucinacion: no se documenta, pero al ser un modelo multimodal generativo puede producir decisiones de accion incorrectas en entornos fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las dependencias (SAM3, RoboTwin, Qwen3.5) pueden tener sus propias restricciones que deben verificarse.
- Uso en produccion: es un checkpoint de investigacion para experimentos de RL en simulacion, no un modelo validado para despliegue en robots reales.

## Enlaces

- Hugging Face: https://huggingface.co/fansunqi/RL-9B-RoboTwin-place_a2b_left-step40
- Modelo base: https://huggingface.co/Haodong082399/Fast-RUA-9B-SFT
- Repositorio de codigo Fast-RUA: https://github.com/roboterax/Fast-RUA
- Paper (arXiv:2612.06021): https://arxiv.org/abs/2612.06021
