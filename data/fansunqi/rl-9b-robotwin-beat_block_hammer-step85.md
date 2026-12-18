# fansunqi/RL-9B-RoboTwin-beat_block_hammer-step85

## Resumen

RL-9B-RoboTwin-beat_block_hammer-step85 es un checkpoint de investigación publicado por el usuario fansunqi que aplica aprendizaje por refuerzo online con GRPO sobre el modelo base Fast-RUA-9B-SFT (derivado de Qwen3.5-9B). El modelo está especializado en la tarea de manipulación robótica `beat_block_hammer` del entorno de simulación RoboTwin 2.0, donde un brazo robótico debe golpear un bloque con un martillo. Se trata de un modelo de tipo image-text-to-text orientado a agentes robóticos (robot-use-agent) que procesa observaciones visuales y produce decisiones de acción en tiempo real.

El checkpoint corresponde al paso 85 de entrenamiento GRPO y reporta un 69 % de éxito en el protocolo oficial de 100 semillas de RoboTwin 2.0, frente al 22 % del modelo SFT base, lo que supone una mejora de 47 puntos porcentuales. Con 9.409.813.744 parámetros y un tamaño de repositorio de 19,8 GB, es relevante como ejemplo de cómo el RL con recompensa binaria de éxito de tarea puede mejorar de forma sustancial las capacidades de manipulación de un modelo multimodal preentrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5-9B (image-text-to-text) |
| Parametros totales | 9.409.813.744 (~9,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (presupuesto de episodio: MAX_PROMPT=20480, MAX_RESPONSE=8192) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Fast-RUA-9B-SFT, un modelo multimodal basado en Qwen3.5-9B entrenado con SFT y co-entrenamiento VQA en proporción 50:50. Sobre esa base se aplica aprendizaje por refuerzo online con GRPO (Group Relative Policy Optimization), usando el filtro de grupo DAPO y centrado de puntuaciones, implementado sobre el motor Fast-RUA verl + Ray. La recompensa es binaria y terminal: únicamente se otorga al final del episodio según la comprobación de éxito de la tarea en RoboTwin.

El entrenamiento se realiza con actualización de todos los parámetros (full-parameter FSDP8 / Ulysses-SP4) en 8 GPU A100-40GB, con rollout mediante réplicas vLLM TP1, escenas SAPIEN de RoboTwin y percepción 3D con SAM3. El modelo opera en modo no-thinking (`enable_thinking=false`) para generar decisiones de acción concisas en tiempo real, coherente con el protocolo de evaluación. El presupuesto de episodio es MAX_PROMPT=20480 y MAX_RESPONSE=8192 tokens para la completitud de todo el episodio.

## Capacidades

- Generación de decisiones de acción robótica a partir de observaciones visuales (image-text-to-text).
- Percepción visual 3D integrada en el pipeline de evaluación (SAM3 3D perception).
- Ejecución de tareas de manipulación de un solo brazo en el simulador RoboTwin 2.0.
- Operación en modo no-thinking para respuestas concisas y de baja latencia.
- Soporte de formato de herramientas y prompt del pipeline `rua_harness` (según la documentación de Fast-RUA).
- Capacidad multimodal de entrada imagen + texto.
- No se reportan capacidades de tool calling genérico, agentes multi-paso fuera del entorno robótico, ni soporte multilingüe verificado.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: el checkpoint sirve como referencia reproducible del efecto de GRPO sobre un modelo SFT en una tarea de manipulación concreta, permitiendo comparar curvas de éxito entre pasos de entrenamiento.
- Evaluación de pipelines de percepción 3D: al integrarse con SAM3 y escenas SAPIEN, el modelo permite validar la cadena completa de percepción-acción en simulación antes de transferir a hardware real.
- Benchmarking de agentes robóticos: el protocolo oficial de 100 semillas de RoboTwin 2.0 con instrucciones no vistas permite medir generalización de forma estandarizada frente a otros checkpoints.
- Desarrollo de sistemas de control de brazo único: la tarea `beat_block_hammer` con límite de 400 pasos es un caso de prueba acotado para validar planificación de movimiento y control de contacto.
- Generación de datos sintéticos de manipulación: el modelo puede usarse para producir trayectorias y decisiones de acción en el simulador que alimenten entrenamientos posteriores o aumentación de datasets.
- Estudio de modos de razonamiento en robótica: la comparación entre modo thinking y no-thinking (este checkpoint usa no-thinking) permite analizar el compromiso entre latencia y precisión en decisiones en tiempo real.
- Base para experimentos de RL multi-tarea: al derivar de Fast-RUA-9B-SFT, el checkpoint puede servir como punto de partida para entrenar otras tareas de RoboTwin 2.0 con el mismo motor verl + Ray.

## Benchmarks y rendimiento

| Modelo | Protocolo | Tasa de éxito |
|---|---|---|
| RL-9B-RoboTwin-beat_block_hammer-step85 | RoboTwin 2.0 test100, 100 semillas, instrucciones no vistas, no-thinking | 69 % |
| Fast-RUA-9B-SFT (base) | RoboTwin 2.0 test100, 100 semillas, instrucciones no vistas, no-thinking | 22 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,4 mil millones de parámetros, en FP16/BF16 se requerirían aproximadamente 19 GB de pesos, más overhead de activaciones y KV cache. El tamaño del repositorio (19,8 GB) es coherente con pesos en precisión de 16 bits.
- GPU recomendadas para entrenamiento: 8×A100-40GB (configuración reportada con FSDP8 / Ulysses-SP4).
- GPU para inferencia: no se especifica; por tamaño, cabría en GPUs consumer de gama alta con 24 GB o más (por ejemplo RTX 4090) en precisión reducida, aunque no hay datos confirmados.
- Opciones de despliegue: vLLM (usado en el rollout del entrenamiento con TP1), transformers (librería declarada). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RL-9B-RoboTwin-beat_block_hammer-step85 | 9,4 B | no disponible | 69 % en beat_block_hammer (RoboTwin 2.0) | Apache 2.0 | Hugging Face |
| Fast-RUA-9B-SFT | ~9 B (base Qwen3.5-9B) | no disponible | 22 % en beat_block_hammer | no disponible en la información | Hugging Face |
| Qwen3.5-9B (base arquitectónica) | ~9 B | no disponible | no aplica (no especializado en robótica) | no disponible en la información | no disponible en la información |

No se dispone de datos sobre otros checkpoints de RL para RoboTwin 2.0 ni de modelos robóticos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación de una única tarea (`beat_block_hammer`); no se reporta generalización a otras tareas de manipulación.
- El rendimiento del 69 % implica que aproximadamente un tercio de los episodios fallan en el protocolo de evaluación; no es apto para despliegue en producción sin validación adicional.
- Entrenado y evaluado únicamente en simulación (RoboTwin 2.0 / SAPIEN); no hay evidencia de transferencia a robots reales.
- Modo no-thinking únicamente; no se reporta comportamiento en modo con razonamiento explícito.
- No se especifican idiomas soportados ni capacidades multilingües.
- No se detallan sesgos conocidos ni tasas de alucinación; al ser un modelo de acción robótica, el riesgo principal es la ejecución de acciones incorrectas más que la generación de texto engañoso.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la información disponible.
- El checkpoint corresponde al paso 85 de un entrenamiento en curso; no se indica si es el mejor checkpoint de la curva de entrenamiento.
- Depende de un pipeline específico (`rua_harness`, SAM3, escenas SAPIEN) para su uso previsto; fuera de ese entorno su utilidad no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/fansunqi/RL-9B-RoboTwin-beat_block_hammer-step85
- Modelo base: https://huggingface.co/Haodong082399/Fast-RUA-9B-SFT
- Código Fast-RUA: https://github.com/roboterax/Fast-RUA
- Paper: https://arxiv.org/abs/2612.06021
