# fansunqi/RL-9B-RoboTwin-beat_block_hammer-step75

## Resumen

RL-9B-RoboTwin-beat_block_hammer-step75 es un checkpoint de aprendizaje por refuerzo (GRPO online) derivado del modelo Fast-RUA-9B-SFT, desarrollado por el usuario fansunqi. Se trata de un modelo multimodal de tipo imagen-texto-a-texto orientado a robótica y agentes de uso de robots ("robot-use-agent"), afinado específicamente para la tarea `beat_block_hammer` del entorno de simulación RoboTwin 2.0, que consiste en manipulación robótica de un solo brazo con un límite de 400 pasos.

El modelo parte de Qwen3.5-9B (9.409.813.744 parámetros según los metadatos del Hub) y aplica un entrenamiento de refuerzo con GRPO sobre el modelo SFT base. El resultado declarado por el autor es una tasa de éxito del 72 % en el protocolo oficial de 100 semillas de RoboTwin 2.0, frente al 22 % del modelo SFT base, lo que supone una mejora sustancial en la tarea concreta.

Su relevancia radica en que demuestra la aplicación de RL con recompensa binaria de éxito terminal a un modelo de visión-lenguaje-acción de 9B parámetros, con un pipeline reproducible (verl + Ray + vLLM + escenas SAPIEN + percepción 3D SAM3). Es un checkpoint de investigación de una sola tarea, no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-9B, pipeline image-text-to-text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (presupuesto de episodio: MAX_PROMPT=20480, MAX_RESPONSE=8192) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 19.8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B en su variante multimodal image-text-to-text, afinada previamente mediante SFT con co-entrenamiento VQA en proporción 50:50 (Fast-RUA-9B-SFT). Sobre esa base se aplica un entrenamiento de refuerzo online con GRPO, usando el filtro de grupo DAPO y centrado de puntuaciones, ejecutado sobre el motor Fast-RUA verl + Ray.

La recompensa es binaria y terminal: éxito o fracaso de la tarea según el comprobador de éxito de RoboTwin. El actor se entrena con parámetros completos mediante FSDP8 / Ulysses-SP4 sobre 8×A100-40GB, con rollout mediante réplicas vLLM TP1, escenas SAPIEN de RoboTwin y percepción 3D SAM3. El entrenamiento se realiza en modo no-thinking (`enable_thinking=false`) para producir decisiones de acción concisas en tiempo real, coherente con el protocolo de evaluación. El presupuesto de episodio es MAX_PROMPT=20480 y MAX_RESPONSE=8192 tokens para la completion completa del episodio.

## Capacidades

- Generación multimodal imagen-texto-a-texto: interpreta observaciones visuales y produce decisiones de acción en formato de texto estructurado.
- Control robótico de manipulación de un solo brazo en el entorno RoboTwin 2.0.
- Ejecución de la tarea específica `beat_block_hammer` con instrucciones no vistas durante el entrenamiento.
- Modo no-thinking para decisiones de acción concisas y de baja latencia.
- Integración con el pipeline `rua_harness` de Fast-RUA para percepción 3D y formato de herramientas/prompts.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.
- Razonamiento multi-paso y agentes: orientado a agentes de uso de robots, con presupuesto de episodio de hasta 400 pasos.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: el checkpoint sirve como referencia reproducible de GRPO online sobre un VLA de 9B, útil para comparar algoritmos de RL y recompensas terminales en tareas de manipulación.
- Evaluación de agentes de uso de robots en simulación: se puede desplegar en RoboTwin 2.0 con el protocolo de 100 semillas para medir tasa de éxito en `beat_block_hammer` y comparar contra el modelo SFT base (72 % frente a 22 %).
- Generación de datos de demostración: las trayectorias exitosas del checkpoint pueden usarse para destilar políticas o ampliar datasets de SFT en tareas de martilleo de bloques.
- Base para RL multi-tarea: al partir de Fast-RUA-9B-SFT, el checkpoint puede servir de inicialización para nuevos experimentos GRPO en otras tareas de RoboTwin.
- Validación de pipelines de percepción 3D: integrado con SAM3 y escenas SAPIEN, permite probar la cadena completa de percepción-acción en entornos simulados.
- Estudio de la brecha SFT frente a RL: cuantifica la ganancia de RL (50 puntos porcentuales en esta tarea) y ayuda a diseñar currículos de entrenamiento para manipulación robótica.
- Prototipado de agentes encarnados con presupuesto de contexto largo: el límite de 20480 tokens de prompt y 8192 de respuesta permite episodios de hasta 400 pasos con historial visual y textual.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| RoboTwin 2.0 `beat_block_hammer`, protocolo oficial 100 semillas (test100, instrucciones no vistas, no-thinking) | RL-9B-RoboTwin-beat_block_hammer-step75 | 72 % de éxito |
| RoboTwin 2.0 `beat_block_hammer`, mismo protocolo | Fast-RUA-9B-SFT (base SFT) | 22 % de éxito |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 9.409.813.744 parámetros, en precisión completa (fp16/bf16) se requerirían aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y KV cache; el repo ocupa 19.8 GB en safetensors.
- GPU recomendadas: el entrenamiento se realizó con 8×A100-40GB (FSDP8 / Ulysses-SP4). Para inferencia se usaron réplicas vLLM TP1, lo que sugiere que una sola A100-40GB es suficiente para el rollout.
- Cabe en GPU de consumo: no confirmado en la información disponible; en bf16 no cabría en una RTX 4090 de 24 GB sin cuantización, y no se documentan cuantizaciones.
- Opciones de despliegue: vLLM (usado en el rollout del entrenamiento), transformers (librería declarada en el Hub), pipeline image-text-to-text. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El modo no-thinking busca decisiones de acción concisas en tiempo real, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RL-9B-RoboTwin-beat_block_hammer-step75 | 9.409.813.744 | no disponible (prompt 20480 / respuesta 8192) | 72 % en RoboTwin `beat_block_hammer` | apache-2.0 | Hugging Face (fansunqi) |
| Fast-RUA-9B-SFT | ~9B (Qwen3.5-9B) | no disponible | 22 % en la misma tarea | no disponible en la información | Hugging Face (Haodong082399) |
| Otros VLA de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación de una sola tarea (`beat_block_hammer`); no es un modelo generalista y su rendimiento fuera de esa tarea no está caracterizado.
- El entrenamiento y la evaluación se realizan en simulación (RoboTwin 2.0, escenas SAPIEN); no hay evidencia de transferencia a robots reales.
- El modo no-thinking está fijado (`enable_thinking=false`); no se documenta comportamiento en modo thinking.
- Riesgo de alucinación en decisiones de acción no evaluado; la recompensa es binaria y terminal, sin señales intermedias.
- Idiomas soportados no disponibles; la evaluación usa instrucciones no vistas, pero no se detalla cobertura lingüística.
- Licencia apache-2.0 permite uso comercial según la licencia, pero el modelo base y los datos de entrenamiento de Fast-RUA-9B-SFT no están detallados en la información disponible; conviene verificar la licencia del modelo base antes de uso comercial.
- Checkpoint intermedio (step 75) de un experimento de RL; no se indica si es el mejor checkpoint ni si hay versiones posteriores.
- Sin datos de cuantización ni de despliegue en GPU de consumo; el despliegue en producción requeriría validar VRAM y latencia.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/fansunqi/RL-9B-RoboTwin-beat_block_hammer-step75
- Modelo base SFT: https://huggingface.co/Haodong082399/Fast-RUA-9B-SFT
- Código Fast-RUA: https://github.com/roboterax/Fast-RUA
- Paper: https://arxiv.org/abs/2612.06021
