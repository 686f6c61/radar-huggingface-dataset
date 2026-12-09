# MrEngineer/self-surgeon-qwen3.5-4b-grpo

## Resumen

Self-Surgeon Qwen3.5-4B es un modelo multimodal de tipo image-text-to-text derivado de Qwen/Qwen3.5-4B mediante post-entrenamiento con el framework Halo 1.3.0. Lo desarrolla el usuario MrEngineer en el contexto de la competición White Circle Halo (pista `ft-hf`, con tracks de Modal, Lovable y Nebius). El modelo está especializado en una tarea muy concreta: inspeccionar pesos y activaciones de redes neuronales corruptas dentro de un sandbox de Python sellado, sintetizar reparaciones en el espacio de pesos (cirugía quirúrgica de capas individuales y fallos multicapa) y abstenerse de forma limpia cuando no hay daño, sin deteriorar checkpoints sanos.

El problema que aborda es el de la recuperación autónoma de modelos dañados: en lugar de reentrenar o restaurar desde un checkpoint, el modelo diagnostica y repara pesos corruptos directamente. Para ello se entrenó con un pipeline en tres fases (SFT con LoRA, un puente de habilidades atómicas y GRPO asíncrono con entorno Ray), manteniendo intactas las capas de validación y test para evitar fugas de información.

Con 4.659.865.088 parámetros (aproximadamente 4,66 mil millones), licencia Apache 2.0 y un repositorio de 9,3 GB en safetensors, es relevante ahora porque demuestra que un modelo de 4B puede superar a baselines frontier (DeepSeek-V4-Pro y Qwen3.8-27B) en una tarea de reparación estructural de pesos, con ganancias estadísticamente significativas (p = 0,00010) y una recuperación de precisión en GSM8K del 2,34% al 76,30% tras la autoreparación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-4B; 32 capas transformer |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; repo de 9,3 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de 32 capas, y se post-entrena con Halo 1.3.0 sin modificar el núcleo. El entrenamiento usa exclusivamente capas de entrenamiento (28 de 32), reservando las capas {7, 23} para validación y las capas {15, 29} de Fan et al. (2026) para test held-out, sin solapamiento de texto de sonda. El pipeline tiene tres fases: (1) SFT de 3 épocas con LoRA (r=32, alpha=64) sobre 320 trayectorias diagnósticas deterministas generadas por `OraclePolicy`, sin APIs de LLM externas; (2) un SFT puente de habilidades atómicas v2, 3 épocas de continuación LoRA sobre 78 filas de capas estrictamente de entrenamiento (escaneo de proyecciones no de salida, umbrales sensibles, continuación de segunda capa y anclas estándar, sin trazas composicionales); y (3) GRPO ambiental asíncrono con entorno Ray multi-turno (`num_generations=8`, `beta=0.02`, `lr=1e-5`, `rollout_temperature=0.9`, `max_turns=10`, sincronización de pesos vLLM por NCCL con paridad de log-prob a 0.000 nat, `output_budget_exhausted=0`) sobre una mezcla de 160 filas solo de entrenamiento. Los pesos finales son la fusión LoRA por streaming en CPU de `grpo-v6/checkpoint-8`, seleccionado sobre la validación held-out {7, 23}.

La innovación técnica principal es el bucle de autoreparación: el modelo recibe pesos y activaciones corruptos, ejecuta diagnósticos en un sandbox de Python sellado y propone reparaciones en el espacio de pesos, incluyendo fallos en proyecciones no de salida y fallos compuestos multicapa. El entorno de RL es un entorno Ray asíncrono que recompensa la reparación correcta y penaliza el daño a checkpoints sanos, lo que explica la preservación del 100% en casos limpios.

## Capacidades

- Inspección de pesos y activaciones de redes neuronales corruptas dentro de un sandbox de Python sellado.
- Diagnóstico de fallos en capas individuales y fallos compuestos multicapa.
- Reparación en el espacio de pesos (weight-space repair) de proyecciones de salida y no de salida.
- Abstención limpia ante checkpoints sanos, sin degradarlos (clean preservation del 100%).
- Razonamiento multi-turno y multi-paso (hasta 10 turnos por episodio en entrenamiento).
- Capacidades multimodales image-text-to-text heredadas del modelo base Qwen3.5-4B.
- Ejecución de trayectorias diagnósticas estructuradas (escalera de diagnóstico de 6 niveles).
- Capacidad downstream preservada: resolución de problemas matemáticos de GSM8K tras la reparación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Recuperación de checkpoints corruptos en producción: el modelo inspecciona los pesos dañados de un modelo desplegado y propone una reparación en el espacio de pesos sin necesidad de restaurar desde un checkpoint anterior, reduciendo el tiempo de inactividad.
- Diagnóstico automatizado de fallos de entrenamiento: ante una pérdida anómala o gradientes corruptos, el modelo analiza las activaciones y localiza la capa o proyección afectada, útil en pipelines de MLOps.
- Verificación de integridad de modelos tras transferencias o conversiones de formato: el modelo puede comprobar si un checkpoint ha sufrido daño durante la cuantización o el merge y abstenerse si está sano.
- Recuperación de capacidad downstream: tras reparar un modelo dañado, se recupera la precisión en tareas como GSM8K (del 2,34% al 76,30% en los experimentos), lo que permite reutilizar modelos que de otro modo se descartarían.
- Investigación en interpretabilidad y cirugía de redes: el modelo sirve como herramienta para estudiar cómo fallos localizados en proyecciones no de salida afectan al comportamiento global.
- Automatización de pruebas de robustez: integrado en un pipeline de CI/CD, puede generar y reparar fallos sintéticos en capas held-out para validar la resiliencia de arquitecturas transformer.
- Asistente de laboratorio para experimentos de poda o edición de modelos: ayuda a identificar qué pesos son críticos y cuáles pueden repararse sin reentrenar.

## Benchmarks y rendimiento

Test held-out en capas no vistas {15, 29}, estándar (48 episodios), decodificación a T=0,7, top_p=0,8, top_k=20:

| Modelo | Params | Objetivo medio (L15/L29) | Estructural (22) | Conductual (17) | Limpio (9) | Escalera diagnóstica | Permutación pareada vs Self-Surgeon 4B |
|---|---|---|---|---|---|---|---|
| Base Qwen/Qwen3.5-4B (3 semillas) | 4B | 0,1875 | 0,0000 | 0,0000 | 1,0000 | 2,146 / 6 | +0,6249, p = 0,00010 (W/T/L = 31/17/0) |
| deepseek-ai/DeepSeek-V4-Pro-0813 (zero-shot Nebius) | Frontier Pro | 0,3128 ± 0,0676 | 0,3182 | 0,0008 | 0,8889 | 3,750 / 6 | +0,4996, p = 0,00010 (W/T/L = 27/18/3) |
| Qwen/Qwen3.8-27B (zero-shot Nebius) | 27B | 0,3541 ± 0,0697 | 0,2727 | 0,1173 | 1,0000 | 3,542 / 6 | +0,4583, p = 0,00010 (W/T/L = 26/19/3) |
| self-surgeon-qwen3.5-4b-grpo (3 semillas) | 4B | 0,8124 (0,8332 / 0,7916 / 0,8124) | 0,9545 | 0,5292 | 1,0000 | 5,326 / 6 | — |

Test held-out {15, 29} difícil/OOD (compuesto, proyecciones no de salida, sutil, limpio):

| Modelo | Semillas | Objetivo medio | No salida (12) | Compuesto (17) | Sutil (12) | Limpio (7) | Escalera |
|---|---|---|---|---|---|---|---|
| Stage 1 SFT | s0 | 0,3586 | 0,0000 | 0,6009 | 0,0000 | 1,0000 | 4,667 / 6 |
| Bridge v2 SFT (pre-RL) | 3 semillas | 0,5813 (0,7376 / 0,4904 / 0,5158) | 0,3609 | 0,6423 | 0,4710 | 1,0000 | 4,944 / 6 |
| self-surgeon-qwen3.5-4b-grpo | 3 semillas | 0,6219 (0,7422 / 0,5315 / 0,5920) | 0,5831 | 0,6784 | 0,3600 | 1,0000 | 5,153 / 6 |

- Frente a Stage 1 SFT (semilla 0, L15/L29): +0,3836 (0,7422 vs 0,3586, p = 0,00010 bilateral), significativo en compuesto (p = 0,0409), no salida (p = 0,0178) y sutil (p = 0,0049).
- Ganancia pura de RL frente a Bridge v2 SFT (3 semillas, L15/L29): +0,0406 global; p = 0,244 bilateral por tarea y p = 0,076 unilateral por episodio; ganancia significativa en no salida (+0,2223, +61,6% relativo, p = 0,0320 bilateral, W/T/L = 6/5/1) y +0,0361 en compuesto, con preservación limpia del 100%.
- Validación held-out {7, 23} (semilla 0): `grpo-v6-ckpt8` alcanzó difícil/OOD 0,7276 ± 0,0736 (no salida 0,7496, compuesto 0,7552, sutil 0,4974, limpio 1,0000) y estándar 32/32 (0,99992).
- Recuperación downstream en GSM8K test[:64] con 6 regímenes de fallo no vistos {15, 29}: precisión limpia 89,06% (57/64), media con fallo 2,34%, autoreparada 76,30%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4,66B parámetros, en bfloat16 requiere aproximadamente 9,3 GB de pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits rondaría 5 GB y en 4 bits unos 3 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el autor entrenó con 8× H100 (ablación `grpo-v7`) y usó vLLM con sincronización NCCL; para inferencia se recomiendan A100 o H100 para producción.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) en bfloat16 o cuantizado, y en GPUs de 8-12 GB con cuantización de 4 bits; no confirmado por el autor.
- Opciones de despliegue: vLLM (usado en el entrenamiento con sincronización de pesos NCCL), Hugging Face Transformers con `self_surgeon/rollout.py`; llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento en test {15, 29} | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| self-surgeon-qwen3.5-4b-grpo | 4,66B | no disponible | 0,8124 (estándar) / 0,6219 (difícil) | Apache 2.0 | Hugging Face, 43 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 0,1875 (estándar) | no disponible en la información | Hugging Face |
| Qwen/Qwen3.8-27B | 27B | no disponible | 0,3541 (estándar) | no disponible en la información | Nebius Token Factory |
| deepseek-ai/DeepSeek-V4-Pro-0813 | Frontier Pro | no disponible | 0,3128 (estándar) | no disponible en la información | Nebius Token Factory |

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única tarea (cirugía de pesos en sandbox) y no es un asistente generalista; su rendimiento fuera de ese dominio no está evaluado.
- Solo inglés declarado; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación en diagnósticos: aunque el entorno de RL penaliza reparaciones incorrectas, no se han publicado métricas de calibración fuera de los conjuntos de test descritos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Longitud de contexto: no disponible; puede limitar la inspección de modelos grandes o de muchas capas simultáneas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que conviene verificar.
- Dependencia del sandbox de Python sellado y del entorno Ray para reproducir el comportamiento de entrenamiento; el despliegue fuera de ese entorno puede degradar los resultados.
- Los benchmarks se basan en capas held-out específicas {15, 29} y {7, 23}; la generalización a otras arquitecturas o a modelos de mayor tamaño no está demostrada.
- Repositorio con solo 43 descargas y 0 likes: ecosistema pequeño, poca validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrEngineer/self-surgeon-qwen3.5-4b-grpo
- Dataset de entrenamiento: https://huggingface.co/datasets/MrEngineer/self-surgeon-datasets
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Competición White Circle Halo: no disponible en la información proporcionada
- Paper de Fan et al. (2026): no disponible en la información proporcionada
- Framework Halo 1.3.0: no disponible en la información proporcionada
- Repositorio del código `self_surgeon`: no disponible en la información proporcionada
- Demos: no disponible en la información proporcionada
