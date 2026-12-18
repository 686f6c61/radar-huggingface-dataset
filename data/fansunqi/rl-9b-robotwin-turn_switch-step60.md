# fansunqi/RL-9B-RoboTwin-turn_switch-step60

## Resumen
RL-9B-RoboTwin-turn_switch-step60 es un checkpoint de investigación de fansunqi que aplica aprendizaje por refuerzo online con GRPO sobre el modelo base Fast-RUA-9B-SFT, un modelo multimodal de 9.409.813.744 parámetros basado en Qwen3.5-9B. El entrenamiento se ha realizado sobre la tarea `turn_switch` del benchmark de robótica RoboTwin 2.0, una tarea de manipulación con un solo brazo y un límite de 400 pasos por episodio. El modelo está orientado a robótica encarnada y agentes de uso de robot (robot-use-agent), con pipeline image-text-to-text.

La relevancia de este checkpoint radica en que demuestra una mejora medible mediante RL: pasa de un 23 % de tasa de éxito del modelo SFT base a un 32 % en el protocolo oficial de 100 semillas de RoboTwin 2.0, con instrucciones no vistas y en modo no-thinking. Se trata de un artefacto de investigación de una sola tarea, no de un modelo generalista, y su utilidad principal es servir como referencia reproducible de un pipeline de GRPO aplicado a control robótico multimodal.

El modelo se distribuye en formato safetensors con licencia Apache 2.0, ocupa 19,8 GB en el repositorio de Hugging Face y se carga mediante la librería transformers. Los idiomas soportados no están declarados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-9B), pipeline image-text-to-text |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (presupuesto de episodio: MAX_PROMPT=20480, MAX_RESPONSE=8192) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Fast-RUA-9B-SFT, un modelo Qwen3.5-9B ajustado con SFT y co-entrenamiento VQA en proporción 50:50. Sobre esa base se ha aplicado un entrenamiento de refuerzo online con GRPO (con filtro de grupo DAPO y centrado de scores) ejecutado en el motor Fast-RUA verl + Ray. La recompensa es binaria y terminal: el chequeo de éxito de la tarea RoboTwin. El modo de entrenamiento es no-thinking (`enable_thinking=false`), coherente con el protocolo de evaluación, para producir decisiones de acción concisas en tiempo real.

El actor se entrenó con parámetros completos mediante FSDP8 y Ulysses-SP4 sobre 8 GPU A100 de 40 GB. El rollout se realizó con réplicas de vLLM TP1, escenas SAPIEN de RoboTwin y percepción 3D con SAM3. El presupuesto por episodio es MAX_PROMPT=20480 y MAX_RESPONSE=8192 tokens, y el checkpoint corresponde al paso 60 de GRPO. La tarea objetivo es `turn_switch`, de manipulación con un solo brazo y límite de 400 pasos.

## Capacidades
- Percepción visual y comprensión de imagen junto con texto (image-text-to-text) para interpretar escenas robóticas.
- Generación de decisiones de acción de bajo nivel para manipulación robótica de un solo brazo.
- Razonamiento multimodal orientado a agentes de uso de robot (robot-use-agent) en el harness `rua_harness`.
- Ejecución en modo no-thinking, optimizada para latencia y decisiones concisas.
- Integración con pipelines de evaluación 3D de RoboTwin 2.0 y percepción 3D con SAM3.
- Soporte de tool calling y agentes multi-paso: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Investigación en RL para robótica: usar el checkpoint como referencia reproducible de GRPO sobre una tarea RoboTwin concreta (`turn_switch`) para comparar curvas de éxito frente al modelo SFT base.
- Evaluación de manipulación de un solo brazo: desplegar el modelo en el protocolo oficial de 100 semillas de RoboTwin 2.0 para medir tasa de éxito con instrucciones no vistas.
- Desarrollo de agentes de uso de robot: integrar el modelo en el harness `rua_harness` para generar acciones a partir de observaciones visuales y texto de instrucción.
- Baseline para ablaciones de RL: comparar el paso 60 de GRPO (32 % de éxito) con el SFT base (23 %) para cuantificar el efecto del refuerzo en tareas de control.
- Generación de datos de entrenamiento: emplear el modelo como política de rollout para recolectar trayectorias exitosas en escenas SAPIEN y ampliar datasets de imitación.
- Prototipado de percepción 3D + acción: combinar la salida del modelo con SAM3 para construir pipelines de percepción y planificación en entornos simulados.
- Estudio de modos de razonamiento: analizar el impacto del modo no-thinking en tareas de control en tiempo real frente a variantes con razonamiento extendido.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| RoboTwin 2.0 `turn_switch`, protocolo oficial 100 semillas (`test100`, instrucciones no vistas, no-thinking) | RL-9B-RoboTwin-turn_switch-step60 | 32 % de éxito |
| RoboTwin 2.0 `turn_switch`, mismo protocolo | Fast-RUA-9B-SFT (base) | 23 % de éxito |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 9.409.813.744 parámetros en safetensors (19,8 GB en el repositorio), la inferencia en bf16 requiere aproximadamente 19-20 GB de VRAM más overhead de activaciones y del pipeline multimodal.
- GPU recomendadas: el entrenamiento se realizó con 8×A100-40GB (FSDP8 + Ulysses-SP4) y rollout con vLLM TP1; para inferencia se recomienda A100-40GB, H100 o GPUs con al menos 24 GB.
- Cabe en GPU consumer: previsiblemente sí en RTX 4090 (24 GB) en bf16 con margen ajustado; en GPUs de 16 GB requeriría cuantización, cuyos formatos no están documentados.
- Opciones de despliegue: transformers (librería declarada), vLLM (usado en el rollout de entrenamiento), endpoints compatibles según el tag `endpoints_compatible`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en `turn_switch` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RL-9B-RoboTwin-turn_switch-step60 | 9.409.813.744 | no disponible | 32 % (GRPO step 60) | Apache 2.0 | Hugging Face |
| Fast-RUA-9B-SFT (base) | no disponible (Qwen3.5-9B) | no disponible | 23 % | no disponible | Hugging Face |
| Qwen3.5-9B (arquitectura subyacente) | ~9B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la misma tarea `turn_switch` de RoboTwin 2.0 en la información proporcionada.

## Limitaciones y advertencias
- Checkpoint de investigación de una sola tarea (`turn_switch`): no es un modelo generalista y su rendimiento fuera de esa tarea no está validado.
- Tasa de éxito del 32 %: insuficiente para despliegues de producción en robótica real; debe tratarse como resultado experimental.
- Entrenado en simulación (RoboTwin 2.0, escenas SAPIEN): existe brecha sim-to-real no evaluada.
- Modo no-thinking fijado en entrenamiento y evaluación; el comportamiento con razonamiento extendido no está documentado.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación en decisiones de acción no cuantificado; la recompensa binaria terminal no penaliza trayectorias parcialmente erróneas.
- Idiomas soportados no declarados; el uso multilingüe no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales no detalladas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- Presupuesto de episodio limitado (MAX_PROMPT=20480, MAX_RESPONSE=8192, 400 pasos): tareas más largas quedan fuera de alcance.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/fansunqi/RL-9B-RoboTwin-turn_switch-step60
- Modelo base Fast-RUA-9B-SFT: https://huggingface.co/Haodong082399/Fast-RUA-9B-SFT
- Código Fast-RUA: https://github.com/roboterax/Fast-RUA
- Paper Fast-RUA: https://arxiv.org/abs/2612.06021
