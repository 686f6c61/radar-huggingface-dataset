# inclusionAI/SingVL_S1_27B

## Resumen

Sing VL S1 27B es un modelo de decisión multimodal desarrollado por inclusionAI, construido sobre la base de Qwen3.5-27B. A diferencia de los modelos generativos convencionales, su función principal es responder preguntas con nombre sobre texto o JSON y hasta cuatro imágenes, devolviendo probabilidades calibradas para cada opción candidata en lugar de texto libre. El modelo soporta tres tipos de decisión: Choice (selección entre opciones con probabilidad por candidato), Noul (probabilidad de que una proposición sí/no sea verdadera) y Score (valoración en 2-10 niveles ordenados con probabilidad por nivel y nivel esperado).

Con 27.781 millones de parámetros en formato BF16 y una arquitectura híbrida que combina atención bidireccional completa con Gated DeltaNet (GDN) causal, el modelo está diseñado para tareas de enrutamiento, clasificación, verificación y evaluación estructurada. Su relevancia actual radica en que ofrece una alternativa determinista y auditable a los modelos generativos para pipelines de decisión en producción, con métricas publicadas en el Decision Index 0.3 (75.76 en texto y 84.3352 en visión) y licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: atención bidireccional completa + Gated DeltaNet (GDN) causal, basada en Qwen3.5-27B |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 111,1 GB) |

## Arquitectura y entrenamiento

Sing VL S1 27B se construye sobre Qwen3.5-27B y emplea una arquitectura híbrida que combina atención bidireccional completa con Gated DeltaNet (GDN) causal. Cada pregunta se codifica como un prompt completo y el modelo puntúa las etiquetas candidatas en la última posición de entrada. Esta combinación de atención bidireccional (para capturar contexto completo de la pregunta y las imágenes) con GDN causal (para eficiencia en secuencias largas) es una innovación técnica destacable frente a transformers estándar.

El modelo está especializado en tareas de decisión estructurada más que en generación libre. Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. El modelo soporta hasta cuatro imágenes por consulta y procesa entradas de texto o JSON, con un predictor nativo que agrupa preguntas independientes dentro de cada petición.

## Capacidades

- Decisión estructurada con tres tipos: Choice (selección con probabilidad por candidato), Noul (probabilidad de proposición sí/no) y Score (valoración en 2-10 niveles con nivel esperado).
- Procesamiento multimodal: texto, JSON y hasta cuatro imágenes por consulta.
- Puntuación calibrada de etiquetas candidatas en la última posición de entrada.
- Soporte de preguntas con nombre múltiples dentro de una misma petición (el predictor nativo agrupa preguntas independientes).
- Capacidades de enrutamiento y selección de herramientas (BFCL: 97,70 de precisión exacta por caso).
- Verificación de afirmaciones y detección de alucinaciones (RAGTruth: F1 de 85,02 en clase alucinada; HoVer: 90,90 de precisión).
- Evaluación de calidad y moderación (Hateful Memes: 85,49 de precisión).
- Razonamiento y conocimiento en benchmarks estándar (MMLU: 90,34; ARC-Challenge: 97,61; HellaSwag: 98,59).
- No se menciona soporte explícito de tool calling generativo, agentes multi-paso ni modo thinking en la información disponible.

## Casos de uso

- Enrutamiento de consultas en sistemas de atención al cliente: el modelo puede clasificar una consulta entrante entre un conjunto de intenciones o departamentos usando el tipo Choice, devolviendo probabilidades calibradas que permiten establecer umbrales de confianza y derivar a un humano cuando la certeza es baja.
- Verificación de afirmaciones en pipelines de RAG: con el tipo Noul, el modelo evalúa si una respuesta generada está respaldada por el contexto recuperado, con un F1 de 85,02 en detección de alucinaciones (RAGTruth), integrándose como filtro previo a la entrega al usuario.
- Moderación de contenido multimodal: el modelo puntúa imágenes y texto contra criterios de toxicidad o contenido inapropiado (85,49 de precisión en Hateful Memes), permitiendo decisiones automatizadas con probabilidad por nivel de severidad mediante el tipo Score.
- Selección de herramientas en agentes: con BFCL (97,70 de precisión exacta por caso) y API-Bank (86,42), el modelo puede elegir qué función o API invocar dado un contexto, funcionando como router determinista en arquitecturas de agentes.
- Evaluación de calidad de documentos y contratos: el tipo Score permite valorar documentos legales o contractuales en escalas ordenadas (ContractNLI: 87,09 de macro-F1; NLI4CT: 88,44), útil para triaje y priorización en revisión documental.
- Clasificación de tickets y correos: con BANKING77 (94,09 de macro-F1) y CLINC150+OOS (97,71), el modelo clasifica consultas de dominio específico con alta precisión, incluyendo detección de consultas fuera de dominio.
- Extracción de información de documentos e infografías: con InfographicVQA (99,59) y KIE CORD+FUNSD (96,55), el modelo responde preguntas estructuradas sobre imágenes documentales, adecuado para digitalización y extracción de campos.
- Análisis de sentimiento y sarcasmo en reseñas: con Amazon ESCI (64,26 de macro-F1), ACOS (67,28 de F1 por reseña) e iSarcasmEval (71,49), el modelo puede clasificar reseñas y detectar ironía en flujos de análisis de opinión.

## Benchmarks y rendimiento

El modelo publica resultados en el Public Decision Index 0.3, con dos paneles:

| Panel | Public index | Peticiones exitosas |
|---|---:|---:|
| Text | 75,76 | 140.178 / 140.178 |
| Vision | 84,3352 | 12.210 / 12.210 |

### Visión (11 benchmarks)

| Benchmark | Precision | Skill |
|---|---:|---:|
| CV-Bench | 90,48 | 84,30 |
| BLINK | 88,66 | 82,44 |
| RealWorldQA | 87,27 | 79,19 |
| CharXiv | 88,16 | 84,21 |
| InfographicVQA | 99,59 | 99,45 |
| Mind2Web | 95,79 | 94,38 |
| Winoground | 95,50 | 91,00 |
| KIE (CORD+FUNSD) | 96,55 | 94,32 |
| Moderation (Hateful Memes) | 85,49 | 70,98 |
| R-Bench-M | 63,61 | 56,32 |
| MMMU-Pro vision | 61,04 | 55,32 |

### Texto (43 benchmarks, selección representativa)

| Benchmark | Metrica original | Raw | Skill |
|---|---|---:|---:|
| BFCL | case exact accuracy | 97,70 | 96,89 |
| API-Bank | accuracy | 86,42 | 86,16 |
| BANKING77 | macro-F1 | 94,09 | 94,01 |
| CLINC150+OOS | macro-F1 | 97,71 | 97,70 |
| ContractNLI | macro-F1 | 87,09 | 81,33 |
| MMLU † | accuracy | 90,34 | 87,12 |
| GPQA Diamond | accuracy | 67,35 | 56,46 |
| ARC-Challenge † | accuracy | 97,61 | 96,81 |
| HellaSwag | accuracy | 98,59 | 98,12 |
| WinoGrande | accuracy | 97,16 | 94,32 |
| MuSR | accuracy | 93,35 | 89,43 |
| GSM8K | accuracy | 83,21 | 80,09 |
| MMLU-Pro | accuracy | 81,30 | 78,97 |
| BBH fixed-option tasks | accuracy | 96,53 | 94,97 |
| RAGTruth | F1 on hallucinated class | 85,02 | 68,94 |
| HoVer | accuracy | 90,90 | 81,80 |
| HLE | accuracy | 17,17 | 0,91 |
| CRUXEval | accuracy | 91,75 | 86,92 |
| CLadder | accuracy | 97,70 | 95,40 |
| SimpleBench † | accuracy | 60,00 | 52,00 |

† El Decision Index reporta estos benchmarks por separado y los excluye del Text Index.

No se proporcionan comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el ejemplo de la model card carga el checkpoint completo en BF16 en un solo dispositivo, requiriendo un acelerador con al menos 80 GB de memoria para los ejemplos cortos, con memoria adicional para prompts más largos.
- GPU recomendadas: aceleradores con 80 GB o más (A100 80GB, H100 80GB). El checkpoint completo en BF16 ocupa aproximadamente 55,6 GB (27,78 mil millones de parámetros × 2 bytes), más overhead de activaciones y KV cache.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16 sin cuantización; no se documentan opciones de cuantización en la información disponible.
- Opciones de despliegue: el modelo se distribuye con un paquete de inferencia propio (`inference/` con `requirements.txt` y clase `SingVLS1`), compatible con PyTorch 2.9.0/2.10.0 y Transformers 5.2.0/5.13.1. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card remite a la guía de reproducción (`inference/DECISION_INDEX.md`) para ajustes de latencia.
- El panel Vision se ejecutó en ocho workers PPU-ZW810E con flash-linear-attention 0.5.2, un request por dispositivo y un límite de 1.638.400 píxeles por imagen.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la información proporcionada. Sing VL S1 27B es un modelo de decisión estructurada, categoría poco poblada frente a los modelos generativos multimodales convencionales, por lo que no se identifican alternativas directamente comparables con las métricas disponibles.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Sing VL S1 27B | 27,78 mil millones | No disponible | Decisión estructurada multimodal | Apache 2.0 |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está diseñado para decisión estructurada (Choice, Noul, Score), no para generación de texto libre; no debe esperarse comportamiento de chatbot generativo.
- Riesgo de alucinación en tareas de verificación: aunque RAGTruth reporta un F1 de 85,02 en detección de alucinaciones, el modelo no es infalible y requiere umbrales de confianza en producción.
- Rendimiento bajo en tareas de razonamiento de alta dificultad: HLE (17,17), SimpleBench (60,00) y ChessBench (30,52) indican limitaciones en razonamiento complejo fuera de distribución.
- MMMU-Pro vision (61,04) y R-Bench-M (63,61) muestran margen de mejora en razonamiento visual avanzado.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe más allá del inglés.
- Longitud de contexto no disponible; los ejemplos requieren memoria adicional para prompts largos, lo que sugiere límites prácticos no documentados.
- Requiere hardware de al menos 80 GB de VRAM en BF16; no se documentan cuantizaciones que permitan despliegue en GPUs de consumo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se construye sobre Qwen3.5-27B, cuyas condiciones de licencia deben verificarse por separado.
- El tamaño del repositorio (111,1 GB) es considerablemente mayor que el checkpoint BF16 (≈55,6 GB), lo que indica artefactos adicionales no detallados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Resultados Text del Decision Index: https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/text
- Scores Text (JSON): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/blob/ced7ce0232967486f5fb47061e25158c186dc188/runs/text/scores.json
- Resultados Vision del Decision Index: https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/vision
- Scores Vision (JSON): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/blob/ced7ce0232967486f5fb47061e25158c186dc188/runs/vision/vision-scores.json
