# aywengo/kafka-sre-gemma4-31b-bf16

## Resumen

kafka-sre-gemma4-31b-bf16 es un ajuste fino (fine-tuning) del modelo multimodal google/gemma-4-31B-it, desarrollado por el usuario aywengo dentro del proyecto kafka-sre-llm. El modelo está especializado en responder preguntas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro de un runtime de recuperación (RAG) propio del proyecto. Se distribuye como build de referencia en BF16, con los pesos de texto ajustados y los pesos de visión intactos respecto al modelo base.

El checkpoint publicado, denominado dpo_e2, se obtuvo aplicando SFT (supervised fine-tuning) seguido de DPO (direct preference optimization) durante 2 épocas sobre Gemma 4 31B-it, y posteriormente fusionando el resultado en BF16. Con 31.273.088.876 parámetros totales, 13 shards safetensors y 62,5 GB de datos tensoriales, el modelo se presenta explícitamente como preview experimental (v5.0.0-preview.1) y no apto para uso desatendido.

La relevancia de esta ficha reside en su transparencia: el autor publica todos los resultados de evaluación, incluidos los criterios que no se superaron (la barra de preferencia Q4 falló en BF16 y 4 bits, los builds de 2 bits se retuvieron por salida degenerada y la etapa de tool calling con GRPO no se publicó). Es, por tanto, un caso de estudio de un ajuste fino vertical de dominio con evaluación rigurosa, más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma4ForConditionalGeneration), con torre de visión y torre de texto |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (este repo); PTQ-8 MLX 8 bits grupo 64 affine; DWQ-4 MLX 4 bits grupo 64 affine; PTQ-4 (no publicado); PTQ-2, DWQ-2, QAT-2 (retenidos) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (13 shards, 1.188 tensores, 62.546.177.752 bytes), layout Transformers |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it (revision 842da3794eaa0b77d5f08bae87a17459d91ff475), un transformer multimodal con torre de visión y torre de texto. Sobre él se aplicó SFT seguido de DPO durante 2 épocas, dando lugar al checkpoint dpo_e2, que se fusionó en BF16. El build de este repositorio contiene 832 tensores de texto (idénticos bit a bit al checkpoint fusionado, verificados por sha256 bajo nombres de Transformers) y 356 tensores de visión heredados sin cambios del modelo base.

El entrenamiento se realizó sobre el formato de prompt medido del runtime de recuperación (configuración RE): el mensaje de usuario incorpora extractos de documentación, tarjetas de consulta (lookup cards) y entradas de hechos (fact entries), y el modelo responde a partir de ellos (freeze 1.0, P-03; 4.1, P-37). Solo se entrenó y evaluó texto; la entrada de imagen no se probó. Una etapa posterior de tool calling mediante GRPO (checkpoint grpo_k1) no superó sus barras (P-17) ni su comprobación de no regresión (P-18) y no se publicó. El modelo se exportó con export_hf_bf16.py y se verificó la paridad del export (W145 (2)).

## Capacidades

- Generación de texto especializada en dominio: responde preguntas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro del runtime de recuperación del proyecto.
- Respuesta fundamentada en contexto recuperado: el prompt incluye documentación, lookup cards y fact entries, y el modelo responde a partir de ellos.
- Razonamiento operativo asistido: sugiere recomendaciones operativas que el usuario debe verificar contra la fuente y el estado del clúster; el runtime nunca ejecuta comandos.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque la entrada de imagen no fue entrenada ni evaluada en este ajuste.
- Tool calling: la etapa GRPO de tool calling no superó sus barras y no se incluyó en el release; no disponible como capacidad validada.
- Capacidades multilingües: limitadas a inglés (language: en).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistencia a operadores de Kafka en producción: el modelo responde consultas sobre configuración de topics, particiones, replication factor y retención a partir de extractos de documentación inyectados en el prompt, lo que reduce el tiempo de búsqueda manual en runbooks.
- Troubleshooting de Strimzi y operadores de Kubernetes: dado un contexto de documentación sobre CRDs, operadores y reconciliación, el modelo genera hipótesis de diagnóstico que el SRE verifica contra el estado real del clúster.
- Soporte a pipelines de Argo CD: ayuda a interpretar errores de sincronización, health checks y rollbacks a partir de fragmentos de documentación y tarjetas de hechos recuperadas por el runtime.
- Base para un asistente RAG interno de documentación técnica: al estar entrenado sobre el formato de prompt del runtime (configuración RE), encaja directamente en arquitecturas de recuperación aumentada con citación de fuentes.
- Evaluación de calidad de pipelines RAG: sirve como referencia BF16 para comparar builds cuantizados (MLX 8 bits, DWQ-4) y medir la degradación introducida por la cuantización en tareas de dominio.
- Investigación sobre ajuste fino vertical con DPO: el release documenta SFT + DPO, barras de evaluación falladas y decisiones de publicación, lo que lo convierte en material útil para estudiar metodología de evaluación de modelos especializados.
- Generación de explicaciones operativas para formación: el modelo puede redactar explicaciones paso a paso sobre conceptos de Kafka y Kubernetes a partir de la documentación recuperada, útil en onboarding de equipos SRE.

## Benchmarks y rendimiento

El autor publica resultados de sus propias barras de evaluación interna, no benchmarks estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks convencionales en la información disponible. Los datos internos reportados son los siguientes:

| Evaluacion | Resultado | Estado |
|---|---|---|
| Barra de preferencia Q4 (n 250 casos emparejados) | Fallida en BF16 y en 4 bits (PTQ-4) | No superada |
| Barra P-24 mecanica (−5 puntos) en builds cuantizados (n 100 items emparejados) | Fallida a 8, 4 y 2 bits; DWQ-4 sin barra P-24 y con extremo inferior por debajo del limite | No superada |
| Regla de 4 bits (P-27) | DWQ-4: 11 respuestas defectuosas frente a 8 de 50 en BF16 (limite +3); extremo superior del intervalo frente a BF16 = 0,00 | En el limite |
| Builds de 2 bits (PTQ-2, DWQ-2, QAT-2) | Salida degenerada | Retenidos |
| Tool calling GRPO (P-17, P-18) | Ambas barras falladas y comprobacion de no regresion fallada | Checkpoint no publicado |
| Comparacion PTQ-4 frente al release anterior (n 100 casos emparejados) | 24 puntos menos de respuestas con afirmacion material sin soporte (intervalo 90 %: 15 a 33 puntos) | Reportado sin barra |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo ocupa 62,6 GB en safetensors; se requiere al menos esa cantidad de memoria, por lo que no cabe en GPUs de consumo.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU. No cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en BF16.
- Builds cuantizados: el build MLX 8 bits reduce el pico de memoria a aproximadamente el 57 % del BF16 (unos 35-36 GB), lo que permite su ejecución en GPUs de 48 GB o en Apple Silicon con memoria unificada suficiente. El build DWQ-4 de 4 bits es el más pequeño publicado.
- Despliegue: los builds MLX están pensados para mlx_lm en Apple Silicon; el build BF16 usa el layout de Hugging Face Transformers (Gemma4ForConditionalGeneration). No se mencionan integraciones con vLLM, TGI, llama.cpp ni Ollama, y no se publican builds GGUF en este release.
- Latencia y throughput: no disponibles en la información proporcionada. El autor menciona que los builds de 4 bits (DWQ-4 y PTQ-4) son los únicos con mediana por debajo de 60 segundos, sin especificar la métrica exacta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kafka-sre-gemma4-31b-bf16 | 31,3 B | no disponible | Kafka, Strimzi, Kubernetes, Argo CD (RAG) | apache-2.0 | Hugging Face (preview experimental) |
| google/gemma-4-31B-it (base) | 31,3 B (estimado por el ajuste) | no disponible | Proposito general multimodal | Gemma (consultar terminos del modelo base) | Hugging Face |
| kafka-sre-gemma4-31b-mlx-8bit | 31,3 B | no disponible | Misma especializacion, cuantizado 8 bits | apache-2.0 | Hugging Face (publicado con fallo P-24 declarado) |
| kafka-sre-gemma4-31b-mlx-4bit (DWQ-4) | 31,3 B | no disponible | Misma especializacion, cuantizado 4 bits | apache-2.0 | Hugging Face (en el limite de la regla de 4 bits) |

No se dispone de datos de benchmarks estándar que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Estado preview experimental (v5.0.0-preview.1): el propio autor indica que no es apto para uso desatendido; las recomendaciones operativas deben verificarse contra la fuente y el estado del clúster antes de actuar.
- El modelo sugiere, nunca ejecuta comandos: toda acción recae en el operador humano.
- La barra de preferencia Q4 no se superó ni en BF16 ni en 4 bits (n 250 casos emparejados).
- Los builds cuantizados con barra P-24 fallaron el límite mecánico de −5 puntos a 8, 4 y 2 bits (n 100 items emparejados).
- El build de 4 bits DWQ-4 está en el límite de la regla de 4 bits: 11 respuestas defectuosas frente a 8 de 50 en BF16, con el extremo superior de su intervalo frente a BF16 en 0,00.
- Los builds de 2 bits se retuvieron por salida degenerada; no están disponibles.
- La etapa de tool calling (GRPO) no superó sus barras ni la comprobación de no regresión; no se incluye en el release.
- Solo se entrenó y evaluó texto; la entrada de imagen no se probó, aunque el pipeline declarado sea image-text-to-text.
- Idioma limitado a inglés; no hay soporte multilingüe validado.
- Riesgo de alucinación: el modelo puede generar afirmaciones materiales sin soporte en las fuentes recuperadas; el autor reporta 24 puntos menos de este tipo de respuestas frente al release anterior en el build PTQ-4, pero no en el build publicado DWQ-4.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia apache-2.0 para este ajuste, pero el modelo base Gemma tiene sus propios términos que deben respetarse para uso comercial.
- Longitud de contexto no especificada en la información disponible; conviene verificarla antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face (BF16): https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16
- Build MLX 8 bits: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-8bit
- Build MLX 4 bits DWQ-4: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Commit de subida del BF16: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16/tree/517b0a410a8e1ca705adb3297617cebddd4bcd1d
- Commit del build MLX 8 bits: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-8bit/tree/8c4d44d8c3bd61686b00f81db1eacbe93732b481
- Commit del build MLX 4 bits: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-4bit/tree/1faea8c9ef93e193a0704bb13c7438e6c9af8458
