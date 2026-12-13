# MrEngineer/self-surgeon-qwen3.5-4b-grpo

## Resumen

Self-Surgeon Qwen3.5-4B es un modelo multimodal de 4.659.865.088 parámetros (aproximadamente 4,66 mil millones) derivado de Qwen/Qwen3.5-4B mediante post-entrenamiento con el framework Halo 1.3.0. Lo desarrolla el usuario MrEngineer para la competición WhiteCircle Halo (pista `ft-hf`, con tracks de Modal, Lovable y Nebius). El modelo está especializado en una tarea muy concreta: inspeccionar pesos y activaciones de redes neuronales corruptas dentro de un sandbox Python sellado, sintetizar reparaciones quirúrgicas en el espacio de pesos ante fallos de una o varias capas, y abstenerse limpiamente sin dañar checkpoints sanos.

La relevancia del modelo no reside en sus capacidades generales, sino en que demuestra que un modelo pequeño de 4B, tras SFT con LoRA y GRPO asíncrono con entorno, puede superar a modelos frontier zero-shot (DeepSeek-V4-Pro y Qwen3.8-27B) en una tarea de diagnóstico y reparación de pesos con capas ocultas no vistas durante el entrenamiento. Según la model card, alcanza un objetivo medio de 0,8124 en capas de test no vistas {15, 29}, frente a 0,3128 y 0,3541 de los modelos frontier, con diferencias estadísticamente significativas (p = 0,00010).

El modelo se distribuye en bfloat16 fusionado (repo de 9,3 GB), con licencia Apache 2.0, y está pensado para inferencia interactiva multi-turno con hasta 10 turnos por episodio. Es un artefacto de investigación y competición, no un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con post-entrenamiento LoRA + GRPO |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16 fusionado) |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | image-text-to-text |
| Tamano del repo | 9,3 GB |
| Dataset de entrenamiento | MrEngineer/self-surgeon-datasets |
| Framework de entrenamiento | Halo 1.3.0 (SFT + GRPO asincrono con entorno Ray) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5, y se post-entrena sin modificar el core de Halo 1.3.0. El pipeline tiene tres etapas. La primera es un SFT con LoRA (`r=32`, `alpha=64`, 3 épocas) sobre 320 trayectorias diagnósticas deterministas generadas por una `OraclePolicy`, sin APIs de LLM externas. La segunda es un SFT puente de habilidades atómicas (Bridge v2) con LoRA durante 3 épocas sobre 78 filas estrictamente de capas de entrenamiento (escaneo de proyecciones no de salida, escaneo de umbrales sensibles, continuación de segunda capa y anclas estándar, sin trazas composicionales). La tercera es un GRPO ambiental asíncrono con entorno Ray multi-turno (`num_generations=8`, `beta=0.02`, `lr=1e-5`, `rollout_temperature=0.9`, `max_turns=10`, sincronización de pesos vLLM por NCCL con paridad de log-probabilidad a `0.000` nat, `output_budget_exhausted=0`) sobre una mezcla reequilibrada de 160 filas de entrenamiento.

El diseño experimental reserva capas de validación y test disjuntas: se entrena solo con 28 de las 32 capas del transformer, se reservan las capas {7, 23} para validación y las capas {15, 29} para test held-out, sin solapamiento de texto de sonda. Los pesos publicados son la fusión por streaming en CPU del LoRA de `grpo-v6/checkpoint-8`, seleccionado sobre validación en {7, 23}. La innovación técnica principal es el uso de un entorno de RL que simula fallos de pesos en un sandbox Python sellado, con recompensas basadas en el objetivo de reparación estructural y conductual, incluyendo la preservación de checkpoints sanos (clean = 1,0000 en todos los checkpoints publicados).

## Capacidades

- Inspección de pesos y activaciones de redes neuronales corruptas dentro de un sandbox Python sellado.
- Diagnóstico de fallos en una sola capa y en múltiples capas (fallos compuestos).
- Reparación quirúrgica en el espacio de pesos mediante síntesis de parches.
- Detección de fallos en proyecciones no de salida (non-output projections).
- Detección de fallos sutiles (subtle faults) con umbrales sensibles.
- Abstención limpia ante checkpoints sanos, sin dañarlos (clean preservation del 100 %).
- Razonamiento multi-turno y multi-paso dentro de un episodio (hasta 10 turnos).
- Entrada multimodal image-text-to-text según el pipeline declarado.
- Capacidad de diagnóstico escalonado (diagnostic ladder) con hasta 6 niveles.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking: la model card menciona etiquetas think; la evaluación local se realizó en modo non-thinking.

## Casos de uso

- Diagnóstico automatizado de checkpoints corruptos en pipelines de MLOps: el modelo puede recibir pesos y activaciones de un checkpoint sospechoso, ejecutar escaneos de proyecciones y umbrales dentro del sandbox, y emitir un diagnóstico estructurado antes de que el checkpoint entre en producción.
- Reparación de pesos en modelos con fallos de una o varias capas: dado un checkpoint con corrupción localizada, el modelo sintetiza parches en el espacio de pesos y valida que no daña las capas sanas, lo que permite recuperar modelos sin reentrenamiento completo.
- Verificación de integridad tras actualizaciones de pesos: en un pipeline de CI/CD de modelos, el modelo puede actuar como paso de validación que inspecciona activaciones y detecta anomalías sutiles en proyecciones no de salida antes de desplegar.
- Investigación en interpretabilidad y cirugía de redes: el modelo sirve como herramienta para estudiar cómo fallan las capas internas y qué intervenciones mínimas restauran el comportamiento, con capas de test held-out para evitar sobreajuste experimental.
- Evaluación de robustez de modelos frontier: el modelo puede usarse como baseline especializado para medir si modelos grandes zero-shot generalizan a tareas de inspección de pesos, como en la comparativa con DeepSeek-V4-Pro y Qwen3.8-27B.
- Automatización de experimentos de ablación de capas: el modelo puede guiar la selección de capas a congelar o reparar en estudios de ablación, reduciendo el número de ejecuciones necesarias gracias a su diagnóstico escalonado.
- Formación y benchmarking en competiciones de post-entrenamiento: el modelo y su pipeline Halo sirven como referencia reproducible para equipos que participan en tracks de fine-tuning y RL con entornos.

## Benchmarks y rendimiento

Resultados publicados en la model card. Test estándar en capas held-out no vistas {15, 29}:

| Modelo | Parametros | Objetivo medio (L15/L29) | Estructural (22) | Conductual (17) | Clean (9) | Escalera diagnostica | Permutacion pareada vs Self-Surgeon |
|---|---|---|---|---|---|---|---|
| Base Qwen/Qwen3.5-4B (3 semillas) | 4B | 0,1875 | 0,0000 | 0,0000 | 1,0000 | 2,146 / 6 | +0,6249, p = 0,00010 (W/T/L = 31/17/0) |
| DeepSeek-V4-Pro-0813 (Nebius zero-shot) | Frontier Pro | 0,3128 ± 0,0676 | 0,3182 | 0,0008 | 0,8889 | 3,750 / 6 | +0,4996, p = 0,00010 (W/T/L = 27/18/3) |
| Qwen3.8-27B (Nebius zero-shot) | 27B | 0,3541 ± 0,0697 | 0,2727 | 0,1173 | 1,0000 | 3,542 / 6 | +0,4583, p = 0,00010 (W/T/L = 26/19/3) |
| self-surgeon-qwen3.5-4b-grpo (3 semillas) | 4B | 0,8124 (0,8332 / 0,7916 / 0,8124) | 0,9545 | 0,5292 | 1,0000 | 5,326 / 6 | — |

Test difícil/OOD en capas {15, 29} (compuesto, proyecciones no de salida, sutil, clean):

| Modelo | Semillas | Objetivo medio | Non-output (12) | Compound (17) | Subtle (12) | Clean (7) | Escalera |
|---|---|---|---|---|---|---|---|
| Stage 1 SFT | s0 | 0,3586 | 0,0000 | 0,6009 | 0,0000 | 1,0000 | 4,667 / 6 |
| Bridge v2 SFT (pre-RL) | 3 semillas | 0,5813 (0,7376 / 0,4904 / 0,5158) | 0,3609 | 0,6423 | 0,4710 | 1,0000 | 4,944 / 6 |
| self-surgeon-qwen3.5-4b-grpo | 3 semillas | 0,6219 (0,7422 / 0,5315 / 0,5920) | 0,5831 | 0,6784 | 0,3600 | 1,0000 | 5,153 / 6 |

Ablaciones y validación adicionales: frente a Stage 1 SFT (semilla 0, L15/L29), mejora de +0,3836 (p = 0,00010; compound p = 0,0409, non_output p = 0,0178, subtle p = 0,0049). Frente a Bridge v2 SFT (3 semillas), +0,0406 global (p = 0,244 tarea; p = 0,076 episodio), con +0,2223 en non_output (p = 0,0320; W/T/L = 6/5/1) y +0,0361 en compound. En validación held-out {7, 23} (semilla 0), `grpo-v6-ckpt8` alcanza 0,7276 ± 0,0736 en Hard/OOD (non_output = 0,7496, compound = 0,7552, subtle = 0,4974, clean = 1,0000) y 32/32 (0,99992) en Standard. Una ablación convergida de 32 pasos (`grpo-v7`, 8× H100) subió compound a 0,8269 pero bajó el global Hard (0,6421 en paso 16; 0,6273 en pasos 24 y 32).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos publicados en bfloat16 ocupan aproximadamente 9,3 GB; en cuantización de 8 bits se estiman unos 4,7 GB y en 4 bits unos 2,4 GB (estimación a partir del número de parámetros, no dato publicado).
- GPU recomendadas: para bfloat16, una GPU con 16 GB o más (RTX 4090, A100 40 GB, H100); para cuantización 4/8 bits, GPU consumer de 8-12 GB.
- Cabe en GPU consumer: sí, en RTX 4090 sin cuantizar y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: el pipeline de evaluación usa `self_surgeon/rollout.py` con vLLM y sincronización de pesos por NCCL; llama.cpp, Ollama y TGI no están documentados en la informacion proporcionada.
- Latencia y throughput: no disponibles. La evaluación local usó T=0,7, top_p=0,8, top_k=20, modo non-thinking y 3072 tokens por turno (1024 para el Base bloqueado), con hasta 10 turnos por episodio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea (objetivo medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| self-surgeon-qwen3.5-4b-grpo | 4,66 B | No disponible | 0,8124 (test estándar L15/L29) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 0,1875 | No disponible en la informacion proporcionada | Hugging Face |
| Qwen/Qwen3.8-27B (zero-shot) | 27B | No disponible | 0,3541 | No disponible en la informacion proporcionada | Nebius Token Factory |
| deepseek-ai/DeepSeek-V4-Pro-0813 (zero-shot) | Frontier Pro | No disponible | 0,3128 | No disponible en la informacion proporcionada | Nebius Token Factory |

La comparativa se limita a la tarea específica de inspección y reparación de pesos; en capacidades generales de lenguaje o código no se han publicado resultados en la informacion disponible.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para inspección y reparación de pesos en sandbox; su rendimiento en tareas generales de lenguaje, código o visión no está evaluado y probablemente sea inferior al del base.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinación en diagnósticos: el modelo puede emitir reparaciones plausibles pero incorrectas; la evaluación se basa en recompensas de entorno, no en validación humana independiente.
- Dependencia del sandbox y del formato de episodio: requiere el entorno `self_surgeon/` y el protocolo multi-turno para funcionar según lo evaluado; fuera de ese contexto el comportamiento no está caracterizado.
- El modelo se entrenó solo con 28 de 32 capas; su generalización a capas fuera de {7, 23, 15, 29} no está verificada.
- Resultados con 3 semillas y tests de permutación de 10.000 remuestras; algunas mejoras (RL vs Bridge v2 global, p = 0,244) no alcanzan significación estadística.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener sus propias condiciones que deben verificarse por separado.
- Repo de 9,3 GB en bfloat16; el despliegue en producción requiere cuantización o hardware con suficiente VRAM.
- Modelo de competición con 50 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MrEngineer/self-surgeon-qwen3.5-4b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/MrEngineer/self-surgeon-datasets
- Writeup interactivo: https://self-surgeon.lovable.app/
- Paper de referencia citado (Fan et al., 2026): no disponible enlace en la informacion proporcionada
- Repositorio del framework Halo 1.3.0: no disponible enlace en la informacion proporcionada
