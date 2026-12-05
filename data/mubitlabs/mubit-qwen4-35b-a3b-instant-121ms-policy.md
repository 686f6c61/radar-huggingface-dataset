# MubitLabs/Mubit-Qwen4-35B-A3B-Instant-121ms-Policy

## Resumen

Mubit-Qwen4-35B-A3B-Instant-121ms-Policy es un checkpoint derivado del modelo base Qwen/Qwen4-35B-A3B, publicado por MubitLabs. No se trata de un fine-tuning convencional: el autor describe una edición de pesos ("weight editing") compilada de extremo a extremo en 121,07 ms (13,87 ms de síntesis pura) para una tarea empresarial de esquema de genomica (`genomics_variant_schema`) con etiquetas de salida nunca vistas (`chunk` / `point`) dentro del vocabulario de 248.320 tokens de Qwen4. El proceso se realiza sin pasos de gradiente sobre la tarea objetivo.

El modelo conserva la arquitectura del base (MoE con atención híbrida, según los tags `qwen4_moe` y las referencias a capas Gated DeltaNet en la model card) y un total de 56.823.261.843 parámetros en safetensors, aunque el nombre comercial alude a "35B-A3B" (35B totales, 3B activos) heredado del modelo base. La edición afecta únicamente a 5 matrices `shared_expert.down_proj.weight` de las capas 35 a 39, sin tocar expertos enrutados, routers MoE, capas Gated DeltaNet, filas de n-gramas ni `lm_head`.

La relevancia del checkpoint es metodológica: demuestra una vía de adaptación ultrarrápida a esquemas de clasificación estructurada con retención de capacidades declarada del 100% en 6 de 6 canarios. El checkpoint público contiene un único resultado "horneado" (baked) de demostración; los pesos del compilador subyacente permanecen privados, por lo que no es posible reproducir la compilación sobre nuevas tareas con este artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con capas Gated DeltaNet según model card; atención híbrida |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre indica 3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, BF16; 5/33 modificados) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del base Qwen/Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) que, según la model card, incorpora capas Gated DeltaNet y un vocabulario de 248.320 tokens. La modificación introducida por MubitLabs no es un entrenamiento: se editan directamente en BF16 las matrices `mlp.shared_expert.down_proj.weight` de las capas 35 a 39 (5 matrices "tail shared-expert" siempre activas). No se modifican expertos enrutados, routers MoE, capas Gated DeltaNet, filas de n-gramas de capa 2 ni la cabeza `lm_head`.

El procedimiento se denomina "Instant Compiler" y resuelve la edición en forma cerrada (closed-form) sin SGD sobre la tarea objetivo, partiendo de 6 ejemplos de soporte. El autor reporta una latencia mediana de compilación de 120,50 ms en 8 tareas OOD no vistas, frente a 1.116,69 ms de un solver closed-form por tarea. La verificación de que el checkpoint "horneado" equivale a la edición en vivo se realiza con 12/12 coincidencias greedy, coseno de logits de 0,999913 y KL media de 2,28e-05. No se detallan los datos de entrenamiento originales del base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional y clasificación estructurada de esquemas (routing de etiquetas de un solo token sobre vocabulario de 248K).
- Clasificación zero-shot sobre dominios y etiquetas no vistas: 89,6% top-1 exacto en 8 tareas OOD frente a 0,0% del base.
- Razonamiento multi-paso y tool calling: no confirmado explícitamente en la información disponible; presumiblemente heredado del base, pero sin evaluación en este checkpoint.
- Capacidades multilingües: no disponibles.
- Capacidades de visión / image-text-to-text: el tag `image-text-to-text` aparece en los metadatos de Hugging Face, pero la model card no documenta evaluación multimodal.
- Retención de capacidades ("zero-forgetting"): declarada como 6/6 con KL off-topic de 0,00206 mediana y 0,00431 p95.
- Carga nativa con `trust_remote_code=False` y `transformers >= 5.27`.

## Casos de uso

- Clasificación de variantes genómicas en pipelines bioinformáticos: el checkpoint está específicamente horneado para el esquema `genomics_variant_schema` con etiquetas `chunk` / `point`, por lo que puede usarse como clasificador de registros VCF en un pipeline de anotación donde el etiquetado sea fijo.
- Routing de esquemas empresariales con etiquetas nuevas: sirve como referencia de cómo un modelo base puede adaptarse a taxonomías no vistas sin reentrenamiento, útil para evaluar metodologías de edición de pesos en producción.
- Clasificación de tickets o registros con vocabulario cerrado: al operar sobre decisiones de un solo token, encaja en tareas de etiquetado estructurado de alta cardinalidad (16 etiquetas no vistas en la evaluación).
- Enrutamiento de consultas en sistemas RAG o agentes: la capacidad de mapear una consulta a una etiqueta de esquema concreta permite usarlo como router de intenciones dentro de un orquestador, siempre que la taxonomía coincida con la horneada.
- Investigación en edición de pesos y compilación instantánea: el checkpoint es un artefacto de referencia para reproducir la verificación de equivalencia entre edición en vivo y pesos horneados (12/12 greedy, coseno 0,999913).
- Evaluación de retención de capacidades: útil como caso de estudio de "zero-forgetting" midiendo KL off-topic y canarios (MMLU/GPQA, Coding, IFEval, CUAD, Safety) sobre el base sin editar.
- Despliegue en infraestructura estándar de transformers: al cargarse con `trust_remote_code=False`, se integra en stacks convencionales sin hooks en runtime, lo que simplifica auditoría y reproducibilidad.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (1x NVIDIA H200, BF16):

Tarea showcase `ood_sch_genomics_vcf` (etiquetas no vistas):

| Modelo | Pairwise acc | Top-1 exact (248K) | Tiempo compilacion | KL off-topic (med / p95) | Retencion 6/6 |
|---|---:|---:|---:|---|---:|
| Qwen4-35B-A3B (base) | 75,0% | 0,0% | 0,0 ms | 0,00000 / 0,00000 | 6/6 |
| Mubit Instant (horneado) | 100,0% | 100,0% | 121,07 ms | 0,00206 / 0,00431 | 6/6 |

Benchmark OOD de 8 tareas estrictamente no vistas (n=96 consultas, 16 etiquetas no vistas):

| Metodo | OOD pairwise | OOD top-1 exact | Familia vista (pair / top-1) | Compilacion total (ms) | KL off-topic (med / p95) | Retencion 6/6 |
|---|---:|---:|---:|---:|---|---:|
| Qwen4-35B-A3B (base) | 57,3% | 0,0% | 64,6% / 2,1% | 0,00 | 0,00000 / 0,00000 | 6/6 |
| Sintesis instantanea sin restriccion | 87,5% | 88,5% | 95,8% / 95,8% | 119,47 | 0,19130 / 4,93691 | 5/6 |
| Solver closed-form por tarea | 92,7% | 84,4% | 97,9% / 75,0% | 1.116,69 | 0,00229 / 0,00968 | 6/6 |
| Mubit Instant Compiler | 89,6% | 89,6% | 97,9% / 97,9% | 120,50 | 0,00220 / 0,01225 | 6/6 |

Canarios de capacidad lejana (sin degradación frente al base): MMLU/GPQA 100,0%, Coding 91,7%, IFEval 100,0%, CUAD 90,0%, Safety 100,0%. No se publican resultados de MMLU, HumanEval o GSM8K absolutos del modelo base ni de este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos (56,82B parámetros × 2 bytes), más overhead de activaciones y KV cache. El repo ocupa 113,7 GB.
- GPU recomendadas: NVIDIA H200 (usada en la evaluación del autor), H100 80GB en configuración multi-GPU, A100 80GB multi-GPU. No cabe en una sola GPU de 80 GB en BF16.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 en BF16. Requeriría cuantización a 4 bits (no publicada) para acercarse a ~30 GB, aún por encima de una consumer GPU típica.
- Opciones de despliegue: `transformers >= 5.27` con `trust_remote_code=False` y `device_map="auto"`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles. Solo se reporta latencia de compilación (121,07 ms showcase, 120,50 ms mediana en 8 tareas), no latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OOD top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-Instant-121ms-Policy | 56,82B (MoE) | no disponible | 89,6% (8 tareas) / 100% showcase | Apache 2.0 | Hugging Face, pesos BF16 |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE, 3B activos según nombre) | no disponible | 0,0% top-1 OOD; 57,3% pairwise | Apache 2.0 (presumible) | Hugging Face |
| Solver closed-form por tarea (referencia del autor) | no aplica (procedimiento) | no disponible | 84,4% top-1 OOD | no disponible | no público |

No se dispone de comparación con otros modelos de la misma categoría (edición de pesos / adaptación instantánea) en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint público contiene un único resultado horneado (`ood_sch_genomics_vcf`); los pesos del compilador subyacente son privados, por lo que no se puede recompilar para nuevas tareas con este artefacto.
- La evaluación cubre decisiones de routing estructurado de un solo token y clasificación de esquemas; la generación libre multi-párrafo no ha sido evaluada bajo esta ruta de compilación sub-150 ms.
- Las métricas de benchmarks (100% showcase, 89,6% OOD, retención 6/6) son declaraciones del autor sin verificación independiente; el modelo tiene 0 descargas y 0 likes en el momento de la consulta.
- Riesgo de alucinación y sesgos: no evaluados específicamente en este checkpoint; se heredan las consideraciones del modelo base Qwen4-35B-A3B.
- Idiomas soportados no documentados; el uso fuera de inglés (o del idioma del base) no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del base Qwen/Qwen4-35B-A3B para condiciones adicionales.
- El tag `image-text-to-text` sugiere capacidades multimodales heredadas, pero no hay evaluación documentada en este checkpoint.
- No se documentan cuantizaciones publicadas; el despliegue en hardware limitado requiere cuantización manual no soportada oficialmente.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-Instant-121ms-Policy
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
