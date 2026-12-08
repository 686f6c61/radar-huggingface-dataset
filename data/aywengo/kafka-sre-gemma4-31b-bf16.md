# aywengo/kafka-sre-gemma4-31b-bf16

## Resumen

kafka-sre-gemma4-31b-bf16 es un ajuste fino del modelo multimodal Gemma 4 31B-it de Google, desarrollado por el usuario aywengo para el runtime de recuperación (RAG) del proyecto kafka-sre-llm, en su versión v5.0.0-preview.1. Está especializado en responder preguntas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro de un formato de prompt concreto en el que el mensaje del usuario incorpora extractos de documentación, tarjetas de consulta y entradas de hechos. El modelo responde a partir de ese contexto recuperado, no como un asistente generalista.

El checkpoint publicado (`dpo_e2`) parte de `google/gemma-4-31B-it`, se somete a un ajuste supervisado (SFT) y después a DPO durante 2 épocas, y se fusiona en BF16. Cuenta con 31.273.088.876 parámetros y un repositorio de 62,6 GB distribuido en 13 shards safetensors. Solo se entrenaron y evaluaron los pesos de texto; los tensores de visión son los del modelo base y no se probaron.

Es relevante por su transparencia metodológica: el autor publica todos los resultados, incluidos los criterios que no se superaron. La release es explícitamente experimental y no apta para uso desatendido. El propio modelo card indica que la barra de preferencia (Q4) falló en BF16 y en 4 bits, que las builds cuantizadas con barra P-24 incumplieron el límite mecánico de −5 puntos y que las builds de 2 bits se retuvieron por salida degenerada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, `Gemma4ForConditionalGeneration`); pesos de texto ajustados, visión congelada |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (esta build); PTQ-8 y DWQ-4 en MLX; PTQ-4 medido pero no publicado; 2 bits retenidos |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (13 shards, 1.188 tensores, 62.546.177.752 bytes de datos tensoriales) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Gemma 4 con 31.273.088.876 parámetros. El proceso de entrenamiento parte de `google/gemma-4-31B-it` (revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`), aplica SFT y después DPO durante 2 épocas, y fusiona el resultado en BF16. De los 1.188 tensores, 832 son de texto y coinciden bit a bit por sha256 con el checkpoint BF16 fusionado bajo los nombres de Transformers; los 356 tensores de visión son los del modelo base sin modificar. El modelo se entrenó y midió con el formato de prompt del runtime (configuración RE): el mensaje del usuario transporta extractos de documentación, tarjetas de consulta y entradas de hechos, y el modelo responde a partir de ellos (freeze 1.0, P-03; 4.1, P-37).

Se intentó además una etapa de tool calling mediante GRPO (`grpo_k1`), que no superó sus barras (P-17) ni su comprobación de no regresión (P-18); ese checkpoint no se publica. Las builds cuantizadas se generaron con `mlx_lm convert -q` (PTQ-8 y PTQ-4, 8 y 4 bits, grupo 64, affine) y con destilación de escalas y sesgos desde el checkpoint BF16 mediante `scripts/m8_dwq.py` (DWQ-4). La exportación a layout de Transformers se hizo con `export_hf_bf16.py`, con paridad verificada.

## Capacidades

- Generación de texto y respuesta a preguntas técnicas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD.
- Respuesta fundamentada en contexto recuperado (RAG): el modelo responde a partir de extractos de documentación, tarjetas de consulta y entradas de hechos incluidos en el prompt.
- Razonamiento operativo sobre recomendaciones de SRE, siempre con verificación humana contra la fuente y el estado del clúster.
- Capacidad multimodal de visión heredada del modelo base, aunque no entrenada ni evaluada en esta release.
- Soporte de tool calling: no disponible; la etapa GRPO de tool calling no superó sus barras y no se publicó.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad entrenada; el runtime sugiere pasos pero no ejecuta comandos.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Asistencia a operadores de Kafka en el runtime de recuperación: el modelo recibe extractos de documentación y tarjetas de consulta en el prompt y devuelve respuestas con referencias a las fuentes, lo que permite localizar el origen de cada recomendación.
- Diagnóstico de configuración de Strimzi: dado un fragmento de documentación y una descripción del operador, el modelo propone ajustes de configuración que el operador debe validar contra el estado real del clúster.
- Consultas sobre despliegues con Argo CD: el modelo responde preguntas sobre sincronización, health checks y rollbacks a partir de los extractos de documentación incluidos en el contexto.
- Soporte a guardias de SRE en Kubernetes: ante una alerta, el operador introduce la documentación relevante y el modelo genera una lista de comprobaciones que el humano ejecuta paso a paso.
- Construcción de bases de conocimiento internas: integrado en un pipeline RAG, el modelo redacta respuestas citando las entradas recuperadas, útil para documentación operativa interna.
- Evaluación comparativa de releases: al ser la build de referencia con la mayor calidad medida, sirve para comparar la degradación introducida por las builds cuantizadas (PTQ-8 y DWQ-4) en tareas de recuperación.
- Prototipado de asistentes de documentación técnica en inglés: el modelo puede adaptarse a otros dominios con formato de prompt similar, aunque no se ha evaluado fuera de Kafka, Strimzi, Kubernetes y Argo CD.

## Benchmarks y rendimiento

El modelo card reporta resultados de evaluaciones internas del proyecto, no benchmarks públicos estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son los siguientes:

| Evaluacion | Resultado |
|---|---|
| Barra de preferencia Q4 (BF16 y 4 bits, n=250 casos emparejados) | fallida |
| Barra P-24, límite mecánico −5 puntos (8, 4 y 2 bits, n=100 ítems emparejados) | fallida en todas las builds cuantizadas con barra P-24 |
| Build DWQ-4 frente a BF16 en P-27 | 11 respuestas defectuosas frente a 8 de 50 en BF16 (límite +3); extremo superior del intervalo frente a BF16: 0,00 |
| PTQ-4 frente a la build servida de 4 bits del modelo base (n=100 casos emparejados) | 24 puntos menos de respuestas con afirmación material sin soporte (intervalo del 90 %: 15 a 33 puntos) |
| Barras de tool calling GRPO (P-17 y P-18) | fallidas; checkpoint no publicado |
| Builds de 2 bits (PTQ-2, DWQ-2, QAT-2) | retenidas; salida degenerada |

No se han publicado resultados de benchmarks públicos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 62,5 GB solo de pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB por GPU o sharding multi-GPU.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, o varias GPUs con tensor parallelism.
- Builds cuantizadas: la build MLX de 8 bits ocupa aproximadamente el 57 % de la memoria pico de BF16; la build DWQ-4 de 4 bits es la más pequeña publicada y, junto con PTQ-4, la única con mediana por debajo de 60 segundos.
- GPU de consumo: no disponible para BF16; las builds MLX están pensadas para Apple Silicon, no para GPU de consumo NVIDIA.
- Opciones de despliegue: Transformers (esta build), MLX (`mlx_lm`) para las builds de 8 y 4 bits. No hay builds GGUF, NVFP4 ni FP8 en esta release.
- Latencia y throughput: no disponible; el modelo card solo indica la mediana de 60 segundos como umbral para las builds de 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kafka-sre-gemma4-31b-bf16 | 31,27 B | no disponible | RAG sobre Kafka, Strimzi, Kubernetes y Argo CD | apache-2.0 | Hugging Face (BF16, MLX 8 y 4 bits) |
| google/gemma-4-31B-it | 31,27 B (base) | no disponible | Asistente generalista multimodal | no disponible en la información | Hugging Face |
| Build servida de 4 bits del modelo base (referencia de Q4) | no disponible | no disponible | Asistente generalista cuantizado | no disponible en la información | no disponible |

La comparación con la build de 4 bits del modelo base es la única con datos medidos: en 100 casos emparejados, la build PTQ-4 de este checkpoint dio 24 puntos menos de respuestas con afirmación material sin soporte que la build servida del modelo base (intervalo del 90 %: 15 a 33 puntos). No se dispone de comparaciones con otros modelos especializados en SRE.

## Limitaciones y advertencias

- Release experimental (v5.0.0-preview.1): no apta para uso desatendido; el runtime sugiere pero nunca ejecuta comandos, y cada recomendación debe verificarse contra la fuente y el estado del clúster.
- La barra de preferencia Q4 falló tanto en BF16 como en 4 bits (PTQ-4, n=250 casos emparejados).
- Todas las builds cuantizadas con barra P-24 incumplieron el límite mecánico de −5 puntos en 8, 4 y 2 bits (n=100 ítems emparejados); la build de 8 bits se publica con el fallo declarado.
- La build DWQ-4 de 4 bits está en el límite de la regla de 4 bits: 11 respuestas defectuosas frente a 8 de 50 en BF16 (límite +3), con el extremo superior del intervalo frente a BF16 en 0,00.
- Las builds de 2 bits se retuvieron por salida degenerada.
- La etapa de tool calling (GRPO) no superó sus barras ni su comprobación de no regresión; el checkpoint no se publica.
- Solo se entrenó y evaluó texto; la entrada de imagen no se probó, aunque los tensores de visión estén presentes.
- El modelo solo está entrenado y evaluado en inglés y en el formato de prompt del runtime (configuración RE); su comportamiento fuera de ese formato o dominio no está medido.
- Riesgo de alucinación: el modelo card insiste en verificar cada recomendación operativa contra la fuente; las afirmaciones materiales sin soporte son una métrica explícita de evaluación.
- Licencia apache-2.0, lo que permite uso comercial, pero el estado experimental y los fallos de las barras desaconsejan su uso en producción sin evaluación propia.
- No hay builds GGUF, NVFP4 ni FP8 en esta release; las builds MLX están orientadas a Apple Silicon.

## Enlaces

- Repositorio BF16: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16
- Build MLX de 8 bits: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-8bit
- Build MLX de 4 bits (DWQ-4): https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Commit de subida de la build BF16: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16/tree/517b0a410a8e1ca705adb3297617cebddd4bcd1d
- Commit de subida de la build MLX 8 bits: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-8bit/tree/8c4d44d8c3bd61686b00f81db1eacbe93732b481
- Commit de subida de la build MLX 4 bits: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-4bit/tree/1faea8c9ef93e193a0704bb13c7438e6c9af8458
