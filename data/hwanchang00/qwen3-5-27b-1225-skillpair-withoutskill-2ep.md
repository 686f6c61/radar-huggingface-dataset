# hwanchang00/Qwen3.5-27B-1225-SkillPair-WithoutSkill-2ep

## Resumen

Qwen3.5-27B-1225-SkillPair-WithoutSkill-2ep es un ajuste fino (SFT) de texto completo sobre el modelo base Qwen/Qwen3.5-27B, publicado por el usuario de Hugging Face hwanchang00. El modelo se ha entrenado durante 2 épocas sobre trayectorias de Mini-SWE generadas en un entorno "Accepted" y sin skills, es decir, trayectorias de resolución de tareas de ingeniería de software sin la capa de habilidades (skills) que suele acompañar a este tipo de ajustes.

El interés de esta ficha es doble: por un lado, caracteriza una variante de ablation centrada en evaluar cómo responde el modelo cuando se eliminan las skills del conjunto de entrenamiento; por otro lado, sirve como referencia técnica de un backbone de 27.781.427.952 parámetros (unos 27,8 mil millones) con licencia Apache-2.0 y pesos en safetensors, lo que facilita su reutilización en pipelines de agentes de código.

Por su historial, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y se publicó el 26 de diciembre de 2026. No hay información adicional sobre arquitectura interna, datos de entrenamiento más allá de la referencia al fichero de trayectorias, ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5`; se desconoce si es transformer denso o híbrido) |
| Parámetros totales | 27.781.427.952 (~27,8 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de texto completo (full text-decoder SFT) del backbone Qwen/Qwen3.5-27B. La model card no detalla la arquitectura interna del backbone (número de capas, dimensiones, tipo de atención o si incorpora componentes híbridos), por lo que no se puede confirmar si se trata de un transformer denso convencional o de una arquitectura híbrida con atención lineal. La etiqueta `qwen3_5` del Hub sugiere que pertenece a la familia Qwen3.5, pero no aporta detalles estructurales.

El entrenamiento se realizó durante 2 épocas sobre trayectorias de Mini-SWE correspondientes a un entorno "Accepted" y sin skills, según la model card. El fichero de datos referenciado (without_skill.jsonl.zst) es privado y no se ha publicado información sobre número total de tokens, composición del dataset, uso de RLHF, DPO u otras fases de alineamiento posteriores. Tampoco consta información sobre técnicas como decodificación especulativa, atención lineal o cuantización durante el entrenamiento. El tamaño del repositorio es de 55,6 GB, coherente con pesos en precisión completa o semi-completa de un modelo de ~27,8 mil millones de parámetros.

## Capacidades

- Generación de texto en formato auto-regresivo, orientada por el ajuste fino a tareas de ingeniería de software (Mini-SWE).
- Resolución de trayectorias de tareas de programación en un formato de entorno "Accepted", según el dataset de entrenamiento.
- Capacidades de razonamiento y código heredadas del backbone Qwen3.5-27B, aunque no se documentan explícitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente; el entrenamiento sobre trayectorias Mini-SWE apunta a un uso de agente, pero no se detalla.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles. La model card no menciona etiquetas think.

## Casos de uso

- Agentes de resolución de issues en repositorios: el ajuste sobre trayectorias Mini-SWE permite usar el modelo para generar pasos de edición y ejecución en un entorno controlado, con el formato de trayectoria que vio durante el SFT.
- Ablation de skills en agentes de código: este checkpoint sirve como referencia "sin skill" para comparar, contra variantes con skill, cuánto aporta la capa de habilidades en tareas de software engineering.
- Asistente de programación en editor o IDE: el modelo puede generar parches y explicaciones a partir de instrucciones en lenguaje natural, aunque su contexto y formato exacto de entrenamiento no están documentados.
- Generación de código en pipelines internos de CI/CD: siempre que se valide el formato de salida del SFT frente a la convención que use el pipeline, el modelo puede proponer cambios y ramas de resolución.
- Investigación sobre fine-tuning de agentes: el checkpoint resulta útil como punto de partida o control en experimentos de SFT de texto completo sobre trayectorias, dado que la metodología (2 épocas, without skill) está descrita.
- Evaluación de sobreajuste y diversidad: al tratarse de un ajuste de 2 épocas sobre un único fichero de trayectorias, es un caso práctico para estudiar memorización frente a generalización en tareas de agente.
- Docencia y reproducción experimental: investigadores que quieran replicar el pipeline Mini-SWE pueden comparar sus resultados con este checkpoint de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): alrededor de 55,6 GB solo de pesos, más overhead de activaciones y KV cache; no apto para GPUs de consumo en esa precisión.
- Cuantización a 8 bits: aproximadamente 28-30 GB de pesos, todavía por encima de GPUs de consumo típicas de 24 GB.
- Cuantización a 4 bits: aproximadamente 14-16 GB de pesos, lo que podría caber en una RTX 4090 (24 GB) si el backbone es de arquitectura estándar y el contexto es moderado; no obstante, el formato GGUF/AWQ/GPTQ no está publicado en el repo, así que este escenario requiere cuantizar manualmente.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16; multi-GPU con tensor parallelism para latencia baja.
- Opciones de despliegue: vLLM y TGI son compatibles en principio con pesos safetensors de modelos tipo transformer, siempre que la familia Qwen3.5 esté soportada por la versión desplegada. llama.cpp y Ollama requerirían conversión a GGUF. No se incluyen scripts de despliegue ni configuraciones específicas en el repo.
- Latencia y throughput estimados: no disponibles.
- Longitud de contexto soportada: no disponible, factor crítico para dimensionar la KV cache.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-27B-1225-SkillPair-WithoutSkill-2ep | ~27,8 mil millones | no disponible | Apache-2.0 | Público en HF (0 descargas) |
| Qwen/Qwen3.5-27B (base) | ~27,8 mil millones (mismo backbone) | no disponible en esta ficha | Apache-2.0 (según la model card del derivado) | Público en HF |
| Variante con skill del mismo experimento | no disponible | no disponible | no disponible | No referenciada en esta ficha |

La comparación directa más informativa es contra el modelo base Qwen/Qwen3.5-27B: comparten backbone y número de parámetros, y la diferencia es el SFT de 2 épocas sobre trayectorias Mini-SWE sin skills. No se dispone de datos de benchmarks para cuantificar la mejora o degradación respecto al base.

## Limitaciones y advertencias

- Licencia Apache-2.0: permite uso comercial y modificación con atribución; aun así, conviene revisar los términos del modelo base Qwen/Qwen3.5-27B y la política de la organización antes de desplegar.
- El modelo se ha ajustado sobre trayectorias Mini-SWE sin skills; fuera de ese dominio (p. ej. conversación general, otros idiomas), el comportamiento puede degradarse respecto al backbone.
- No se han documentado idiomas soportados, por lo que no se recomienda asumir multilingüismo.
- No se ha publicado información sobre sesgos, alineamiento (RLHF/DPO) ni riesgos de alucinación; en producción conviene aplicar validación y filtros adicionales.
- Al ser un ajuste de 2 épocas sobre un único fichero de trayectorias, hay riesgo de sobreajuste al formato y de memorización de trayectorias concretas del dataset de entrenamiento.
- El fichero de datos es privado, lo que impide auditar la composición del dataset y reproducir el entrenamiento.
- Tamaño del repo de 55,6 GB: requiere espacio en disco significativo y planificación de infraestructura.
- El modelo no tiene descargas ni likes y no hay evidencia pública de validación por terceros.
- No se han publicado instrucciones de entrenamiento (hyperparámetros, secuencia, masking) ni scripts de inferencia; el formato esperado de prompt debe inferirse del backbone o del dataset.

## Enlaces

- Modelo: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-SkillPair-WithoutSkill-2ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de trayectorias (privado, referencia de la model card): https://huggingface.co/datasets/hwanchang00/data_ablation_1225/blob/f7421f5426412c68e1d0bcf2f3f279b1d6e0a7a1/skill_ablation/trajectories/without_skill.jsonl.zst
