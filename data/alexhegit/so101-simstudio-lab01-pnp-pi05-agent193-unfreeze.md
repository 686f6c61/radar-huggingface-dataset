# alexhegit/so101-simstudio-lab01-pnp-pi05-agent193-unfreeze

## Resumen

SO-101 Lab01 Pick-and-Place es un fine-tune del modelo de politica robotica pi05, desarrollado por el usuario alexhegit sobre el checkpoint ant0nh/pi05_pnp_425_25k. El modelo resuelve una tarea concreta de manipulacion robotica: recoger y colocar objetos (pick-and-place) con un brazo SO-101 en el entorno simulado SimStudio, correspondiente al laboratorio Lab01 con configuracion Home20. Se trata de un modelo de vision-lenguaje-accion (VLA) que combina un backbone PaliGemma con un experto de acciones, entrenado con la libreria LeRobot.

La relevancia de esta publicacion es metodologica: documenta un experimento de ajuste fino con descongelacion completa (full unfreeze) de todo el stack PaliGemma, incluyendo torre de vision, proyector, modelo de lenguaje y experto de acciones, con 4.143.404.816 parametros entrenables. El autor compara explicitamente este resultado (34/60 en la metrica de exito) con una ejecucion anterior de solo experto (12/60), lo que convierte al repositorio en una referencia util para investigar el efecto del unfreeze completo en politicas VLA pequenas.

El modelo no es un LLM de proposito general ni un asistente conversacional: es un artefacto de investigacion en robotica con 10 descargas y sin likes en el momento de la consulta, orientado a reproducir experimentos de imitation learning en simulacion. Su licencia Apache 2.0 permite reutilizacion, pero su aplicabilidad fuera del entorno SO-101/SimStudio es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en PaliGemma con experto de acciones (pi05) |
| Parametros totales | 4.143.404.816 (todos entrenables en este fine-tune) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi05, un diseno VLA que acopla un backbone PaliGemma (torre de vision SigLIP mas modelo de lenguaje Gemma) con un experto de acciones dedicado que genera secuencias de acciones motoras. En este fine-tune concreto se descongelan todas las componentes (`train_expert_only=false`, `freeze_vision_encoder=false`), de modo que los 4.143.404.816 parametros son aprendibles, a diferencia del checkpoint previo del mismo autor, que solo entrenaba el experto de acciones.

El entrenamiento se realizo sobre el dataset alexhegit/so101-simstudio-lab01-pnp-agent-yaw-v4-actonly-follow2, compuesto por 193 episodios de demostracion. El estado en disco es de 15 dimensiones, pero el entrenamiento utiliza unicamente las 6 primeras posiciones articulares; las acciones son 6-D en posiciones absolutas de junta (`use_relative_actions=false`). Se emplean dos camaras como entrada: `camera_wrist` mapeada a `observation.images.wrist` y `camera_front` mapeada a `observation.images.front` (la camara superior grabada no se usa como input). El entrenamiento se divide en tres etapas de 5000 pasos, cada una con un optimizador nuevo, learning rate pico de 2.5e-6, warmup de 200 pasos y decaimiento hasta 2.5e-7; los pesos publicados corresponden a la tercera etapa (directorio `005000`). El chunk de acciones (`n_action_steps`) es de 50.

## Capacidades

- Generacion de acciones motoras de 6 dimensiones (posiciones absolutas de junta) para un brazo SO-101 en simulacion.
- Percepcion visual multimodal a partir de dos camaras (muneca y frontal).
- Ejecucion de tareas pick-and-place con aproximacion, agarre, elevacion y deposito.
- Control condicionado por estado articular de 6 dimensiones.
- Generacion de chunks de 50 acciones por inferencia.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento textual.
- No dispone de capacidades multilingues ni de generacion de texto libre.

## Casos de uso

- Investigacion en imitation learning: reproducir el experimento de unfreeze completo frente al ajuste de solo experto para medir el impacto en la tasa de exito (34/60 frente a 12/60).
- Benchmark de politicas VLA en simulacion: usar el checkpoint como linea base en el entorno Lab01-PnP-Home20 con seeds 1000/1001/1002 y comparar variantes de entrenamiento.
- Estudio de asignacion de camaras: analizar el efecto del mapeo `camera_top` a `front` frente al mapeo `camera_wrist`/`camera_front` de este checkpoint.
- Desarrollo de pipelines LeRobot: integrar el modelo mediante `PI05Policy.from_pretrained` en flujos de evaluacion automatizada de politicas roboticas.
- Analisis de curriculum por etapas: evaluar como afectan las tres etapas de 5000 pasos con reinicio de optimizador al rendimiento final.
- Transferencia a tareas de pick-and-place relacionadas: servir de punto de partida para fine-tunes sobre nuevos objetos o posiciones iniciales en el mismo simulador.

## Benchmarks y rendimiento

Resultados publicados por el autor en la tarea Lab01-PnP-Home20 (sin intervencion de experto, seeds 1000/1001/1002, metrica `final_success`):

| Metrica | Valor |
|---|---|
| Exito global | 34/60 (12/20, 11/20, 11/20) |
| Elevacion (lift) | 38/60 |
| Cierre de pinza (close) | 58/60 |
| Deposito (drop) | 3/60 |

Comparativa con el checkpoint previo del mismo autor:

| Modelo | Entrenamiento | Exito |
|---|---|---|
| so101-simstudio-lab01-pnp-pi05-agent193-unfreeze | Full unfreeze, 3 etapas de 5000 pasos | 34/60 |
| so101-simstudio-lab01-pnp-pi05-agent193 | Solo experto, 10K pasos | 12/60 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,3 GB solo para pesos (4.143.404.816 parametros x 2 bytes), mas overhead de activaciones y buffers de vision.
- Cabe en GPUs de consumo con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) en bfloat16; con 8 GB seria necesario cuantizar, opcion no documentada por el autor.
- GPUs profesionales recomendadas: A100, H100 o L40S para evaluacion por lotes y entrenamiento.
- Despliegue mediante la libreria LeRobot (`PI05Policy.from_pretrained`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a politicas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101-simstudio-lab01-pnp-pi05-agent193-unfreeze | 4,14 B | no disponible | Pick-and-place SO-101 | Apache 2.0 | Hugging Face (10 descargas) |
| so101-simstudio-lab01-pnp-pi05-agent193 | no disponible | no disponible | Pick-and-place SO-101 | no disponible | Hugging Face |
| ant0nh/pi05_pnp_425_25k (modelo base) | no disponible | no disponible | Pick-and-place | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con otros modelos VLA de la misma categoria (por ejemplo, variantes de OpenVLA o RT-2) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la tarea Lab01-PnP-Home20 del simulador SimStudio con un brazo SO-101; no generaliza a otras tareas, robots o entornos sin reentrenamiento.
- La tasa de exito global es del 56,7 % (34/60), con un rendimiento muy bajo en la fase de deposito (3/60), lo que lo hace inadecuado para uso en produccion.
- Solo acepta dos camaras concretas (`camera_wrist` y `camera_front`); el mapeo de camaras difiere del checkpoint anterior del mismo autor, lo que puede provocar errores si se intercambian los artefactos.
- El estado en disco es de 15 dimensiones pero solo se usan las 6 primeras posiciones articulares; pasar un estado con otra estructura puede producir comportamiento incorrecto.
- No hay informacion sobre sesgos, alucinacion o comportamiento fuera de distribucion mas alla de los resultados de simulacion reportados.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la naturaleza experimental y el bajo rendimiento desaconsejan cualquier despliegue real.
- El repositorio tiene muy poca traccion (10 descargas, 0 likes) y no ha pasado por validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexhegit/so101-simstudio-lab01-pnp-pi05-agent193-unfreeze
- Modelo base: https://huggingface.co/ant0nh/pi05_pnp_425_25k
- Checkpoint previo del autor: https://huggingface.co/alexhegit/so101-simstudio-lab01-pnp-pi05-agent193
- Dataset de entrenamiento: https://huggingface.co/datasets/alexhegit/so101-simstudio-lab01-pnp-agent-yaw-v4-actonly-follow2
- Documentacion del experimento (home20.md): https://github.com/rocPAI-Forge/so101-simstudio/blob/main/labs/lab01_pnp_agent/home20.md#pi05
