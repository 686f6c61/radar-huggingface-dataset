# mseo3/klear8b-planswap-pcdpo-h256-bclose-v1-s40

## Resumen

Klear8b-planswap-pcdpo-h256-bclose-v1-s40 es un ajuste fino del modelo base klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, publicado por el usuario mseo3 en Hugging Face. Se trata de un checkpoint experimental de 8.190.735.360 parámetros (aproximadamente 8,19 mil millones) entrenado mediante DPO (Direct Preference Optimization) con un esquema particular denominado "plan-contrast DPO" (pcdpo), cuyo objetivo es alinear la generación del cuerpo de la respuesta con el plan que la precede.

El modelo parte de la familia Qwen3, según las etiquetas del repositorio, y hereda por tanto una arquitectura transformer densa con licencia Apache 2.0. El entrenamiento se centra en una tarea muy específica: dado un plan estructurado, el modelo debe producir un cuerpo de respuesta coherente con ese plan, penalizando cuerpos que encajarían mejor con un plan de contraste. Es un artefacto de investigación más que un modelo de propósito general listo para producción.

La relevancia de esta ficha es limitada pero concreta: documenta un paso intermedio (step 40) de una línea de experimentación sobre formato de planes y preferencias, con detalles de entrenamiento poco habituales por su granularidad (pares, beta, learning rate, hardware). Para desarrolladores interesados en DPO aplicado a estructuración de respuestas y en la reproducibilidad de pipelines de alineamiento, el checkpoint ofrece información útil, aunque su adopción directa en producción no está justificada por los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, según tags del repo) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE según los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 exacto según model card) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, conversión FSDP a HF vía verl.model_merger) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que a su vez deriva de la familia Qwen3. La arquitectura es un transformer denso de aproximadamente 8,19 mil millones de parámetros, sin indicios de mezcla de expertos en la información disponible. El entrenamiento se realizó con DPO (Direct Preference Optimization) bajo una variante denominada plan-contrast DPO (pcdpo), en la que cada par de preferencias comparte el mismo cuerpo de respuesta verificado por un juez, pero se presenta bajo dos planes distintos: el plan que realmente sigue (elegido) y un plan de contraste (rechazado). El objetivo es que el modelo aprenda a condicionar el cuerpo al plan correcto.

Los detalles del entrenamiento son inusualmente explícitos: 5.427 pares extraídos de un dataset privado (mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1 en el commit @19ca293d), inicialización y referencia idénticas al checkpoint s800 (@aecf3caa), beta 2.0, learning rate constante de 1e-6, normalización de DPO por media (plan_dpo_norm=mean), tokens de DPO sobre la respuesta (plan_dpo_tokens=response), KL desactivada, 32 pares por paso, 1 época equivalente a 169 pasos. El span de pérdida cubre los primeros 256 tokens del cuerpo tras la cabecera del plan. El entrenamiento se ejecutó con el código mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija) sobre 4 GPU H200 en el clúster brewster (run pcdpo_h256_bclose). Los pesos se fusionaron de FSDP a formato HF en CPU con verl.model_merger, en bf16 exacto, y se publicó un MANIFEST.md5 con los md5 de cada archivo subido en último lugar.

## Capacidades

- Generación de texto condicionada a un plan estructurado: el modelo está entrenado para producir un cuerpo de respuesta coherente con la cabecera de plan que se le proporciona.
- Formato de planes: hereda del modelo base la capacidad de emitir y seguir planes formateados (planfmt), según la nomenclatura del checkpoint.
- Razonamiento multi-paso guiado por plan: el esquema de entrenamiento sugiere soporte para descomponer una tarea en un plan y ejecutarlo en el cuerpo.
- Alineamiento por preferencias: el ajuste DPO busca que el cuerpo se ajuste al plan elegido frente a planes de contraste.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente; el entrenamiento menciona "fixed_response_agent replay" en el pipeline, pero no se documenta una capacidad de agente general.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Investigación en DPO aplicado a estructura: el checkpoint sirve como referencia reproducible de un paso intermedio (step 40) de un pipeline pcdpo, útil para estudiar cómo evoluciona la alineación plan-cuerpo con beta 2.0 y learning rate 1e-6.
- Generación de respuestas estructuradas en asistentes técnicos: dado un plan de pasos, el modelo puede redactar el cuerpo correspondiente, aprovechando el entrenamiento específico en coherencia plan-cuerpo.
- Evaluación de robustez frente a planes de contraste: permite medir si un cuerpo generado se adapta al plan correcto o "se filtra" hacia un plan alternativo, útil en tests de fidelidad de formato.
- Reproducción de pipelines de alineamiento: los detalles de entrenamiento (pares, hiperparámetros, hardware, commits) facilitan replicar el experimento en entornos con 4 GPU H200.
- Análisis de formato de planes en tareas de razonamiento: el modelo puede usarse para comparar la calidad de cuerpos generados bajo distintos formatos de plan, como base para ablaciones.
- Docencia y divulgación sobre DPO: el checkpoint y su model card son un ejemplo didáctico de cómo se documenta un ajuste fino con pares de preferencia y verificación por juez.
- Base para futuros ajustes: al ser un checkpoint intermedio con licencia Apache 2.0, puede servir como punto de partida para nuevas rondas de SFT o DPO sobre tareas de planificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos (coincide con el tamaño del repo), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB para pesos; en 4 bits, alrededor de 4-5 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: H200 (usadas en entrenamiento), H100, A100 80 GB para inferencia en bf16 con contexto largo; RTX 4090 (24 GB) viable en bf16 con contexto limitado o en cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con cuantización o contexto reducido; en GPUs de 16 GB solo con cuantización agresiva.
- Opciones de despliegue: vLLM, TGI y llama.cpp son compatibles con pesos safetensors de familia Qwen3, aunque no se documenta una receta oficial; Ollama requeriría conversión a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-bclose-v1-s40 | 8,19 B | no disponible | Apache 2.0 | Hugging Face (27 descargas) | Checkpoint experimental de DPO sobre planes |
| Qwen3-8B (familia base) | ~8 B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo generalista del que deriva la arquitectura |
| Modelo base klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 | ~8 B | no disponible | Apache 2.0 | Hugging Face | Checkpoint previo de SFT sobre formato de planes |

La comparación con alternativas de la misma categoría (modelos de 8 B para alineamiento de formato) no está disponible con datos de rendimiento; solo se puede comparar por linaje y licencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio (step 40) de un experimento de investigación; no está validado para producción ni se documentan evaluaciones de calidad.
- El dataset de preferencias es privado y no verificable de forma independiente, lo que limita la reproducibilidad completa.
- Riesgo de alucinación: no se han publicado métricas de fidelidad factual; el entrenamiento se centra en coherencia plan-cuerpo, no en veracidad.
- Sesgos conocidos: no disponible; al derivar de Qwen3, puede heredar sesgos del modelo base y del corpus de SFT.
- Limitaciones de contexto e idioma: no documentadas; los idiomas soportados no están especificados.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de model card completa desaconseja su despliegue directo sin evaluación previa.
- El esquema de entrenamiento (plan de contraste, juez verificador) puede inducir comportamientos específicos de formato que no generalicen fuera del dominio de planes.
- La model card está mayoritariamente en inglés y muy orientada a detalles de entrenamiento; no incluye guía de uso ni ejemplos de prompt.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-bclose-v1-s40
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset referenciado (privado): mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1 (commit @19ca293d)
- Código de entrenamiento: mopdRL, commit 8d0c8da5 (script train_plan_format_grpo.sh)
- Paper, blog o demo: no disponible en la información proporcionada.
