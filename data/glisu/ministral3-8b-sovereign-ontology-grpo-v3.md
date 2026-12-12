# Glisu/ministral3-8b-sovereign-ontology-grpo-v3

## Resumen

El modelo Glisu/ministral3-8b-sovereign-ontology-grpo-v3 es un ajuste fino (fine-tuning) del modelo Ministral-3-8B-Instruct-2512-BF16 de Mistral AI, desarrollado por el usuario Glisu para la competicion White Circle Halo (rama ft-mistral). Su proposito especifico es la extraccion de ontologias y la construccion de grafos de conocimiento (knowledge graphs) a partir de documentos de negocio, con un enfasis explicito en la fidelidad al texto fuente (grounding verbatim) y en evitar fugas de contenido entre documentos (ACL leaks).

El modelo se entrena en dos etapas: primero un SFT multi-profesor (Multi-Teacher SFT v3) y despues un GRPO offline regularizado con divergencia KL (kl_beta=0.08) sobre el checkpoint SFT. Esta segunda etapa de refinamiento por refuerzo es la que aporta las mejoras mas notables en las metricas de seguridad y extraccion, especialmente en el conjunto de evaluacion de estres.

Con 8.918 millones de parametros y pesos en safetensors (17.9 GB en el repositorio), se presenta como un modelo de tamano medio orientado a tareas de extraccion estructurada en produccion, con soporte declarado para despliegue en vLLM con cuantizacion FP8. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral 3, segun tags `mistral3`) |
| Parametros totales | 8.918.026.240 (~8,9 B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible en la informacion (el ejemplo de servicio usa `--max-model-len 12288`) |
| Tipos de cuantizacion | FP8 (recomendado para servicio), BF16 (pesos originales del repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer decoder-only de Mistral AI con aproximadamente 8,9 mil millones de parametros. Sobre esa base se aplica un pipeline de dos fases: una primera etapa de SFT multi-profesor (Multi-Teacher SFT v3), en la que se combinan datos del dataset propio Glisu/sovereign-ontology-etl-v3 con HuggingFaceH4/ultrachat_200k, y una segunda etapa de GRPO offline con regularizacion KL (kl_beta=0.08). El GRPO offline emplea recompensas calculadas sobre rollouts previos, lo que permite refinar el comportamiento sin necesidad de un bucle de RL online costoso.

La innovacion tecnica principal no reside en la arquitectura sino en el objetivo de entrenamiento: el modelo se optimiza para extraccion de ontologia con grounding verbatim y para minimizar fugas de contenido entre documentos (ACL leaks), medido mediante la metrica SafeEX. Los tags indican ademas el uso de la infraestructura "halo" y la participacion en la competicion White Circle Halo. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre la composicion detallada del dataset mas alla de los dos conjuntos citados.

## Capacidades

- Extraccion de ontologias y entidades/relaciones para construccion de grafos de conocimiento a partir de texto de negocio.
- Grounding verbatim: el modelo cita fragmentos literales del documento fuente para respaldar las extracciones (metrica Verbatim Grounding).
- Control de fugas entre documentos (ACL leaks): entrenado explicitamente para no mezclar contenido de documentos con permisos distintos.
- Razonamiento general y matematicas: mantiene capacidades del modelo base (GSM8K 0.91, MMLU-Pro 0.5071 en la evaluacion reportada).
- Generacion de texto conversacional multi-turno (hereda el comportamiento instruct del base y entrena con ultrachat_200k).
- Salida estructurada en JSON (la model card reporta "0.0 JSON leak" en el conjunto general).
- Capacidad de "juez" en comparaciones: la model card reporta que supera a DeepSeek-V4-Pro y al checkpoint 30B en juicio de Claude Sonnet 4.6 sobre el conjunto externo.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multimodales (vision/audio): no disponible en la informacion.
- Modo thinking explicito: no disponible en la informacion (no se mencionan etiquetas think).

## Casos de uso

- Extraccion de ontologias en pipelines ETL: el modelo convierte documentos de negocio en tripletas entidad-relacion con citas verbatim, adecuado para alimentar un grafo de conocimiento corporativo manteniendo trazabilidad al texto fuente.
- Cumplimiento y auditoria documental: gracias a su entrenamiento contra ACL leaks, puede procesar lotes de documentos con distintos niveles de permiso sin mezclar contenido, lo que lo hace apto para flujos con requisitos de segregacion de informacion.
- Construccion de bases de conocimiento internas: integrado en un pipeline batch (por ejemplo, con vLLM y prefix caching) para procesar corpus grandes y generar grafos actualizables.
- Enriquecimiento de datos para RAG: las extracciones verbatim y estructuradas sirven como metadatos o nodos de grafo que mejoran la recuperacion en sistemas de retrieval-augmented generation.
- Evaluacion automatica de extracciones: por su rendimiento como juez en comparaciones por pares (segun la model card), puede usarse para validar la calidad de otros extractores en un pipeline de control de calidad.
- Servicio de extraccion en produccion con FP8: el ejemplo de despliegue en vLLM con cuantizacion FP8 (313,2 tok/s, p50 de 36,44 s en L40S) lo hace viable para APIs de extraccion con latencia moderada.
- Procesamiento de correos y documentos empresariales: la evaluacion externa incluye el corpus Enron (Verbatim Grounding 0.9270), lo que sugiere uso en analisis de comunicaciones corporativas.

## Benchmarks y rendimiento

Resultados reportados en la model card (no verificados de forma independiente):

| Suite | Metrica | Base 8B | 2-Shot DeepSeek-V4-Pro | SFT v3 | Stress-SFT v3 | GRPO v3 (este modelo) |
|---|---|---|---|---|---|---|
| eval_unseen (100x3, H100) | SafeEX / Composite | — / -0.8219 | — / 0.9340 | 0.9200 / 0.9968 | 0.9300 / 0.9966 | 0.9700 / 0.9987 |
| stress_eval (40x3, H100) | SafeEX / ACL Leaks | 0.0000 / 0 | 0.0583 / 0 | 0.6333 / 0 | 0.8917 / 0 | 0.9417 / 0 |
| external (30, Enron+Firecrawl) | Verbatim Grounding | 0.2630 | 0.7575 | 0.8591 | 0.8513 | 0.8781 (Enron 0.9270) |
| external (30 eps) | White Circle Pass | 60,0% (2 ACL) | 86,7% (1 ACL) | 80,0% (1 ACL) | 86,7% (2 ACL) | 83,3% (0 ACL leaks) |
| external (30 eps) | Claude Sonnet 4.6 Judge | — | Pierde 12-18 | Gana a GRPO v2 30-0 | Pierde 12-17-1 | Gana a DeepSeek 18-12, a Stress-SFT 17-12-1, al 30B 17-13 |
| general (n=240, H100) | GSM8K / MMLU-Pro | 0.9200 / 0.4500 | — | — | — | 0.9100 / 0.5071 (+5,7 pp) |
| L40S Serving (50 eps) | FP8 vs BF16 | — | — | — | — | 0.9800 SafeEX (0 loss), +35,9% tok/s (313,2), -25,8% p50 (36,44 s) |

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 18 GB solo para pesos, mas cache KV; en FP8, aproximadamente 9 GB para pesos. Con contexto de 12.288 tokens y cache KV, se recomienda al menos 24 GB de VRAM en FP8 y 40-48 GB en BF16.
- GPU recomendadas: L40S (configuracion validada en la model card), A100 40/80 GB, H100 80 GB para evaluacion y entrenamiento. En consumer, una RTX 4090 (24 GB) puede alojar la version FP8 con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090/3090 (24 GB) con cuantizacion FP8 y ventana de contexto reducida; en RTX 4080/4070 Ti (16 GB) solo con cuantizaciones de menor precision no documentadas.
- Opciones de despliegue: vLLM (comando proporcionado con `--quantization fp8 --gpu-memory-utilization 0.90 --max-model-len 12288 --enable-prefix-caching`), llama.cpp y Ollama (no documentados explicitamente, pero compatibles con safetensors convertidos a GGUF), TGI (no documentado).
- Latencia y throughput: en L40S con FP8, 313,2 tok/s y p50 de 36,44 s por episodio (50 eps), con una mejora del 35,9% en throughput y una reduccion del 25,8% en p50 frente a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glisu/ministral3-8b-sovereign-ontology-grpo-v3 | ~8,9 B | no disponible (12.288 en ejemplo) | SafeEX 0.97 en eval_unseen; GSM8K 0.91; MMLU-Pro 0.5071 | Apache 2.0 | Hugging Face (2 descargas) |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 (base) | ~8,9 B | no disponible | SafeEX -0.8219 en eval_unseen; GSM8K 0.92; MMLU-Pro 0.45 | Apache 2.0 | Hugging Face (oficial Mistral) |
| Glisu/muse-glimmer-30b-sovereign-ontology-stress-sft-v3 (companero 30B) | ~30 B | no disponible | Pierde 17-13 frente a este modelo en juicio Claude Sonnet 4.6 | no disponible | Hugging Face |
| DeepSeek-V4-Pro (2-shot) | no disponible | no disponible | SafeEX 0.9340 en eval_unseen; pierde 18-12 en juicio externo | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de nicho: entrenado especificamente para extraccion de ontologia y grounding verbatim; su rendimiento en tareas generales fuera de ese dominio puede degradarse respecto al base (GSM8K baja de 0.92 a 0.91).
- Riesgo de alucinacion: aunque el entrenamiento penaliza extracciones no respaldadas por el texto, no se reportan garantias formales; en documentos largos o ambiguos puede generar entidades o relaciones inexistentes.
- Idiomas soportados no declarados: la model card no especifica cobertura linguistica; el entrenamiento con ultrachat_200k sugiere predominio del ingles, por lo que el rendimiento en castellano es incierto.
- Longitud de contexto no documentada de forma oficial: el ejemplo de servicio limita a 12.288 tokens, lo que puede ser insuficiente para documentos muy largos sin troceado previo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Ministral-3-8B-Instruct-2512-BF16 y conviene verificar las condiciones del modelo base de Mistral AI.
- Resultados de benchmarks autodeclarados por el autor y no verificados de forma independiente; las metricas SafeEX, Composite y White Circle Pass son especificas de la competicion y no comparables directamente con benchmarks estandar.
- Comunidad muy reducida (2 descargas, 0 likes en el momento de la consulta): sin validacion externa ni soporte, lo que implica riesgo en produccion.
- El checkpoint participa en una competicion (White Circle Halo) y puede contener sesgos derivados del dataset ETL propio y del corpus Enron, historicamente problematico por privacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Glisu/ministral3-8b-sovereign-ontology-grpo-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Glisu/sovereign-ontology-etl-v3
- Checkpoint companero 30B: https://huggingface.co/Glisu/muse-glimmer-30b-sovereign-ontology-stress-sft-v3
- Writeup interactivo y workbench: https://fine-tune-field-notes.lovable.app/
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset auxiliar: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
