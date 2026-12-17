# fansunqi/RL-9B-RoboTwin-beat_block_hammer-step60

## Resumen

RL-9B-RoboTwin-beat_block_hammer-step60 es un checkpoint de aprendizaje por refuerzo (GRPO en línea) desarrollado por el usuario fansunqi sobre el modelo base Fast-RUA-9B-SFT, un Qwen3.5-9B ajustado con SFT y co-entrenamiento VQA 50:50. El modelo está especializado en la tarea de manipulación robótica de un solo brazo `beat_block_hammer` del entorno RoboTwin 2.0, con un límite de 400 pasos por episodio.

Se trata de un modelo de tipo image-text-to-text orientado a agentes robóticos (robot-use-agent) que combina percepción visual 3D y generación de acciones en tiempo real. Su relevancia radica en que el ajuste con GRPO eleva la tasa de éxito del 22 % del modelo SFT base al 62 % en el protocolo oficial de 100 semillas de RoboTwin 2.0 con instrucciones no vistas, lo que demuestra la eficacia del RL en línea para tareas de manipulación robótica.

Con 9.409.813.744 parámetros y pesos en formato safetensors, el modelo se distribuye bajo licencia Apache 2.0 y está pensado como checkpoint de investigación para experimentos de RL en tareas únicas de RoboTwin sobre la infraestructura Fast-RUA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-9B, image-text-to-text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Fast-RUA-9B-SFT, un Qwen3.5-9B de 9.4 mil millones de parámetros con arquitectura transformer multimodal (image-text-to-text) entrenado con SFT y co-entrenamiento VQA en proporción 50:50. Sobre esta base se aplica un ajuste con GRPO en línea (con filtro de grupo DAPO y centrado de puntuaciones) sobre el motor Fast-RUA verl + Ray.

El entrenamiento utiliza una recompensa binaria de éxito de tarea (verificación de éxito de RoboTwin) aplicada únicamente al final del episodio. El modo de operación es no-thinking (`enable_thinking=false`), con decisiones de acción concisas en tiempo real que coinciden con el protocolo de evaluación. El actor se entrena con parámetros completos mediante FSDP8 / Ulysses-SP4 sobre 8×A100-40GB, con rollout a través de réplicas vLLM TP1, escenas SAPIEN de RoboTwin y percepción 3D SAM3. El presupuesto por episodio es `MAX_PROMPT=20480` y `MAX_RESPONSE=8192` como presupuesto de finalización del episodio completo.

## Capacidades

- Generación de acciones robóticas en tiempo real para manipulación de un solo brazo en el entorno RoboTwin 2.0.
- Percepción visual 3D integrada mediante el pipeline de percepción SAM3 y escenas SAPIEN.
- Comprensión de instrucciones en lenguaje natural no vistas durante el entrenamiento (evaluación con instrucciones no vistas).
- Operación en modo no-thinking para decisiones de acción concisas y de baja latencia.
- Soporte de tool calling y formato de prompt/ herramienta mediante el harness `rua_harness` de Fast-RUA.
- Capacidades de razonamiento multi-paso dentro de un episodio de hasta 400 pasos.
- Capacidades multilingües: no disponible.

## Casos de uso

- Manipulación robótica de precisión en simulación: el modelo genera secuencias de acciones para golpear un bloque con un martillo en el entorno RoboTwin 2.0, aprovechando su entrenamiento específico con GRPO que eleva la tasa de éxito al 62 % frente al 22 % del SFT base.
- Investigación en aprendizaje por refuerzo para robótica: sirve como checkpoint de referencia para reproducir y comparar experimentos de GRPO en línea sobre tareas de manipulación con el motor Fast-RUA verl + Ray.
- Evaluación de agentes robóticos con percepción 3D: se integra en el pipeline `rua_harness` con escenas SAPIEN y percepción SAM3 para evaluar políticas de manipulación con instrucciones no vistas.
- Desarrollo de políticas de control en tiempo real: el modo no-thinking y el presupuesto de respuesta de 8192 tokens permiten decisiones de acción concisas dentro de episodios de hasta 400 pasos.
- Benchmarking de modelos robóticos: el protocolo oficial de 100 semillas de RoboTwin 2.0 permite comparar este checkpoint con el SFT base y con otras políticas de manipulación.
- Transferencia a tareas de manipulación similares: la arquitectura multimodal Qwen3.5-9B y el formato de herramienta de Fast-RUA facilitan adaptar el checkpoint a otras tareas de RoboTwin 2.0 mediante nuevo ajuste con RL.
- Generación de datos sintéticos de trayectorias: el modelo puede generar rollouts de acciones en simulación para alimentar pipelines de entrenamiento por imitación o refuerzo.

## Benchmarks y rendimiento

| Benchmark | RL-9B-RoboTwin-beat_block_hammer-step60 | Fast-RUA-9B-SFT (base) |
|---|---|---|
| RoboTwin 2.0 `beat_block_hammer`, protocolo oficial 100 semillas (test100, instrucciones no vistas, no-thinking) | 62 % de éxito | 22 % de éxito |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9.409.813.744 parámetros en safetensors (repo de 19,8 GB), la inferencia en precisión completa requiere aproximadamente 19 GB de VRAM, y en cuantización de 8 bits o 4 bits se reduciría a la mitad o a un cuarto, aunque no se han publicado cifras oficiales.
- GPU recomendadas: el entrenamiento se realizó con 8×A100-40GB (FSDP8 / Ulysses-SP4); para inferencia se recomienda al menos una A100-40GB o equivalente.
- Cabe en GPU de consumo: no disponible; no se han publicado pruebas en GPU consumer como RTX 4090.
- Opciones de despliegue: réplicas vLLM TP1 (usadas en el rollout del entrenamiento), transformers (librería declarada en el Hub) y el motor Fast-RUA verl + Ray.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RL-9B-RoboTwin-beat_block_hammer-step60 | 9.409.813.744 | no disponible | 62 % éxito en RoboTwin 2.0 `beat_block_hammer` (100 semillas) | apache-2.0 | Hugging Face (fansunqi) |
| Fast-RUA-9B-SFT | aproximadamente 9.4 mil millones (base Qwen3.5-9B) | no disponible | 22 % éxito en la misma tarea | no disponible | Hugging Face (Haodong082399) |
| Otros modelos de robot-use-agent | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación especializado en una única tarea (`beat_block_hammer` de RoboTwin 2.0); no está pensado para uso general ni para otras tareas sin nuevo ajuste.
- El rendimiento del 62 % implica que aproximadamente un 38 % de los episodios fallan en el protocolo de evaluación; no es una política fiable para producción sin validación adicional.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible de forma específica, aunque al ser un modelo multimodal de generación de acciones existe riesgo de decisiones incorrectas ante escenas o instrucciones fuera de distribución.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; la evaluación se realizó con instrucciones no vistas pero dentro del dominio de RoboTwin.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el pipeline Fast-RUA pueden tener condiciones adicionales no detalladas.
- Caveat para producción: el modelo opera en modo no-thinking y depende del pipeline `rua_harness`, escenas SAPIEN y percepción SAM3; su despliegue fuera de ese entorno requiere adaptación.
- Los datos de benchmarks se limitan a la tasa de éxito en la tarea de RoboTwin 2.0; no hay evaluaciones de capacidades generales de lenguaje o visión.

## Enlaces

- Hugging Face: https://huggingface.co/fansunqi/RL-9B-RoboTwin-beat_block_hammer-step60
- Modelo base Fast-RUA-9B-SFT: https://huggingface.co/Haodong082399/Fast-RUA-9B-SFT
- Código Fast-RUA: https://github.com/roboterax/Fast-RUA
- Paper Fast-RUA: https://arxiv.org/abs/2612.06021
