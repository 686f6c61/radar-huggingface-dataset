# m-prabhu/aisecbrain-qwen3.5-4b-cybersecurity-v1

## Resumen

AI Sec Brain v1 es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen/Qwen3.5-4B para responder preguntas de ciberseguridad defensiva con respuestas ancladas en fuentes. Lo publica el usuario m-prabhu en Hugging Face y el entrenamiento se realizó con la plataforma Adaption AutoScientist sobre un conjunto de 41.880 filas de pares prompt/completion procedentes del dataset AI Sec Brain Cybersecurity Dataset v1.

El adaptador está especializado en marcos y taxonomías de seguridad: MITRE ATLAS, ATT&CK, D3FEND/SPARTA, CAR, CAPEC, CWE, registros CVE seleccionados, Engage y diversos proyectos del CTID (TIE, Attack Flow, Top ATT&CK, Mappings Explorer, Sightings, DIWA, SMAP, Cloud Analytics, Summiting the Pyramid, Defending OT, Insider Threat KB y Fight Fraud Framework). No es un agente de código ni de uso de herramientas, sino un asistente de preguntas y respuestas orientado a la formación de analistas y a la exploración de flujos de trabajo defensivos.

Su relevancia radica en que aplica un ajuste ligero (r=32, alpha=64) sobre un modelo de 4B con arquitectura Qwen3.5, lo que permite desplegar un especialista de dominio con requisitos de hardware moderados y licencia Apache-2.0. La información disponible no detalla la longitud de contexto del modelo base ni datos de benchmarks independientes del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B; arquitectura del base: Qwen3_5ForConditionalGeneration (capas de lenguaje bajo model.language_model) |
| Parametros totales | No disponible (adaptador LoRA sobre un base de 4B; r=32, lora_alpha=64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en formato PEFT; el base admite las cuantizaciones habituales de su ecosistema, no especificadas en la ficha) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (adaptador y model card); el modelo base Qwen/Qwen3.5-4B es Apache-2.0 segun su model card |
| Formato de pesos | Adaptador PEFT LoRA (libreria peft); el base en safetensors segun el ecosistema de Transformers |

## Arquitectura y entrenamiento

El adaptador es un LoRA con r=32, lora_alpha=64 y lora_dropout=0.05 aplicado sobre los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj del modelo base Qwen/Qwen3.5-4B (equivalente público de togethercomputer/Qwen3.5-4B). El entrenamiento fue un SFT de instrucciones con pares prompt/completion, sin columna de traza de razonamiento. Los hiperparámetros finales fueron n_epochs=2, learning_rate=0.0001, batch_size=max, lr_scheduler_type=cosine, min_lr_ratio=0.1, scheduler_num_cycles=0.5, warmup_ratio=0.05, max_grad_norm=1, weight_decay=0.01 y train_on_inputs=False.

El proceso se ejecutó con Adaption AutoScientist (run b45d0984-ef77-4131-8ac2-37e5bfd95d68), que finalizó con estado succeeded, best_win_rate=0.7781 y 2 de 3 iteraciones (objetivo 0.70). El autor advierte que ese win rate es una métrica interna comparativa frente al modelo base sobre evaluaciones derivadas de los propios datos de entrenamiento, no un benchmark independiente en held-out, y que los resultados de 2B y 4B provienen de ejecuciones separadas no comparables directamente.

El conjunto de entrenamiento es el AI Sec Brain Cybersecurity Dataset v1 (41.880 filas únicas de prompt/completion ancladas en fuentes), disponible también en Kaggle y en Adaption como aisecbrain-v1-technology-cybersecurity (ID d093210f-5c1a-402b-a676-ad42a87ecda0). Las instantáneas de las fuentes son MITRE ATLAS 2026.11, ATT&CK 20.1, D3FEND 1.6.0, CAPEC 3.9, CWE 5.0, CVE a fecha 2026-12-16 y las correspondientes del CTID.

## Capacidades

- Responder preguntas de ciberseguridad defensiva ancladas en marcos y taxonomías: explicación de técnicas, sub-técnicas, mitigaciones, detecciones, debilidades y vulnerabilidades.
- Cobertura de MITRE ATT&CK, ATLAS, D3FEND/SPARTA, CAR, CAPEC, CWE, registros CVE seleccionados, Engage y proyectos CTID (TIE, Attack Flow, Top ATT&CK, Mappings Explorer, Sightings, DIWA, SMAP, Cloud Analytics, Summiting the Pyramid, Defending OT, Insider Threat KB y Fight Fraud Framework).
- Soporte de conversaciones de preguntas y respuestas con plantilla de chat (apply_chat_template) y generación determinista (do_sample=False en el ejemplo de la model card).
- Capacidad de explicar conceptos de seguridad y apoyar la formación de analistas y la exploración de flujos de trabajo.
- No es un agente de código ni de uso de herramientas (tool calling / function calling) según la propia model card.
- No se declaran capacidades de visión, audio, modo de razonamiento explícito ni multilingüismo más allá del inglés.

## Casos de uso

- Formación de analistas SOC: el modelo responde consultas sobre técnicas ATT&CK y sus sub-técnicas (por ejemplo, T1059) con explicaciones estructuradas, útil como apoyo en programas de onboarding y estudio de marcos.
- Consulta de mitigaciones y detecciones: dada una técnica o debilidad (CWE/CAPEC), el modelo puede explicar controles defensivos asociados a D3FEND o ATT&CK, acelerando la revisión de playbooks.
- Mapeo entre marcos: permite explorar correspondencias entre ATT&CK, ATLAS, CWE y CAPEC apoyándose en los proyectos CTID incluidos en el entrenamiento (Mappings Explorer, Attack Flow), aunque las identificaciones deben verificarse.
- Enriquecimiento de documentación interna: redacción de fichas explicativas de técnicas, tácticas y vulnerabilidades para wikis de seguridad, con la ventaja de que el adaptador está ajustado sobre datos anclados en fuentes.
- Apoyo a la evaluación de riesgos: explicación de debilidades CWE y su relación con patrones de ataque CAPEC, útil en revisiones de diseño y análisis de amenazas.
- Educación sobre modelos de amenaza de IA: consultas sobre MITRE ATLAS para equipos que trabajan en seguridad de sistemas de machine learning.
- Exploración de flujos de ataque: generación de borradores de Attack Flow a partir de descripciones textuales de técnicas, como punto de partida para revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks independientes en la información disponible. El único dato de rendimiento es la métrica interna de Adaption AutoScientist: best_win_rate=0.7781 frente al modelo base, obtenida sobre evaluaciones derivadas de los datos de entrenamiento y no sobre un conjunto held-out independiente. El autor indica además que se realizó una prueba de humo local en CPU para el adaptador de 2B, pero no se reporta ningún benchmark independiente para el adaptador de 4B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia del modelo base de 4B en bfloat16, el peso ocuparía del orden de 8 GB, más la caché KV; el adaptador LoRA añade una fracción pequeña (r=32 sobre siete módulos). El autor no publica cifras de VRAM.
- GPU recomendadas: no especificadas en la información disponible. El ejemplo de la model card usa device_map="auto" con dtype=torch.bfloat16, lo que permite repartir el modelo entre GPUs disponibles.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; un modelo base de 4B en bfloat16 es del orden de 8 GB de pesos, por lo que cabría en GPUs de consumo con 12-16 GB o más, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: el ejemplo oficial usa Transformers (AutoModelForImageTextToText + PeftModel) con PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Nota crítica de carga: Qwen3.5-4B usa la arquitectura Qwen3_5ForConditionalGeneration con las capas de lenguaje bajo model.language_model; cargar con AutoModelForCausalLM omite silenciosamente las claves del adaptador LoRA. Para pruebas solo en CPU, el autor indica usar dtype=torch.float32 y omitir device_map="auto" o fijar device_map="cpu".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparación se limita a características estructurales conocidas del propio adaptador y de su base:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| m-prabhu/aisecbrain-qwen3.5-4b-cybersecurity-v1 | Adaptador LoRA sobre Qwen3.5-4B | Base 4B; LoRA r=32 | No disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Qwen/Qwen3.5-4B (modelo base) | Modelo generativo multimodal (Qwen3_5ForConditionalGeneration) | 4B | No disponible | Apache-2.0 | Hugging Face |
| Adaptador aisecbrain de 2B (mencionado por el autor) | Adaptador LoRA sobre base 2B | Base 2B | No disponible | No disponible | Ejecución separada, no comparable directamente según el autor |

No hay benchmarks independientes que permitan comparar el rendimiento de este adaptador frente a alternativas de la misma categoría (asistentes de ciberseguridad ajustados). Cualquier comparación de calidad sería especulativa.

## Limitaciones y advertencias

- El conocimiento está congelado en las instantáneas del dataset: MITRE ATLAS 2026.11, ATT&CK 20.1, D3FEND 1.6.0, CAPEC 3.9, CWE 5.0, CVE a 2026-12-16 y los snapshots del CTID. Las versiones posteriores no están cubiertas.
- Riesgo de alucinación: el ajuste SFT sobre QA anclado en fuentes no elimina la posibilidad de producir identificadores, recuentos o hechos incorrectos fuera de la distribución de entrenamiento. El autor recomienda verificar los identificadores críticos contra fuentes autoritativas en vivo.
- Solo inglés: no hay soporte declarado para otros idiomas.
- El best_win_rate de AutoScientist es una métrica interna del proceso de entrenamiento, no una evaluación independiente en held-out; no se reporta benchmark independiente para el adaptador de 4B.
- Restricciones de uso: no destinado a explotación ofensiva, acciones ofensivas autónomas ni asesoramiento legal o profesional.
- Licencia: el adaptador y la model card son Apache-2.0; el modelo base Qwen/Qwen3.5-4B es Apache-2.0 según su model card y está sujeto a sus propios términos. Los datos de entrenamiento tienen términos upstream mixtos, detallados en ATTRIBUTIONS.md.
- Atribución: nada en el repositorio implica respaldo de MITRE, The Aerospace Corporation, el Center for Threat-Informed Defense ni de ninguna CVE Numbering Authority.
- Caveat de integración en producción: es imprescindible cargar el base con AutoModelForImageTextToText; usar AutoModelForCausalLM omite silenciosamente el adaptador, lo que daría lugar a un despliegue que responde como el modelo base sin el ajuste de dominio.
- El repositorio no declara pipeline de inferencia en Hugging Face y no tiene descargas ni likes en el momento de redactar esta ficha, lo que indica un nivel de validación externa muy bajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m-prabhu/aisecbrain-qwen3.5-4b-cybersecurity-v1
- Dataset en Hugging Face: https://huggingface.co/datasets/m-prabhu/aisecbrain-cybersecurity-v1
- Dataset en Kaggle: https://www.kaggle.com/datasets/mprabhu/aisecbrain-cybersecurity-v1
- Modelo en Kaggle: https://www.kaggle.com/models/mprabhu/aisecbrain-qwen3-5-4b-cybersecurit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
