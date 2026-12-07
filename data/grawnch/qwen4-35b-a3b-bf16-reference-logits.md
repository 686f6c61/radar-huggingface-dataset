# Grawnch/Qwen4-35B-A3B-BF16-Reference-Logits

## Resumen

Este repositorio no contiene un modelo generativo, sino una caché de logits de referencia en precisión pura BF16 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch bajo licencia Apache 2.0. Su función es servir como patrón de comparación reproducible para evaluar el impacto de la cuantización sobre las distribuciones de probabilidad del modelo original, sin necesidad de cargar los más de 110 GB que ocuparía el modelo completo en BF16. El paquete incluye las distribuciones top-1024 (que cubren el 99,47 % de la masa de probabilidad media) más la masa agrupada de la cola, junto con las secuencias de tokens de entrada y las métricas de referencia por dominio.

La suite de evaluación ciega consta de 32 secuencias y 49.120 posiciones puntuadas, distribuidas en cuatro dominios: wikitext-2 test (8 × 2048), C4 validación en inglés (8 × 2048), matemáticas retenidas de GSM8K y MATH-500 (8 × 1024) y código retenido de HumanEval y MBPP (8 × 1024). Se realizó una auditoría de fuga de 12-gramas con cero solapamientos entre los cuatro dominios, lo que garantiza que las métricas no estén contaminadas por el entrenamiento del modelo base.

El interés práctico reside en que permite calcular divergencia KL exacta, acuerdo top-1 y top-5, y delta de perplejidad de cualquier variante cuantizada de Qwen4-35B-A3B contra el profesor BF16, con un consumo de almacenamiento inferior a 400 MiB. Está pensado para pipelines de evaluación de cuantización (Weave, ExLlamaV3, GGUF dinámico de Unsloth, GSQ-RCO, Strata, NVFP4 de RadixArk), no para inferencia directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Caché de distribuciones de referencia (no es un modelo ejecutable); el modelo base Qwen4-35B-A3B es un transformer MoE |
| Parametros totales | 56,82 mil millones (modelo base, incluyendo tabla de embeddings N-grama de 20,5 mil millones en BF16) |
| Parametros activos | no disponible (el modelo base es MoE, pero la model card no detalla los activos) |
| Longitud de contexto | no disponible (las secuencias de la suite son de 1024 y 2048 tokens) |
| Tipos de cuantizacion | no aplica al repositorio (contiene tensores F32 e I32); diseñado para evaluar cuantizaciones del modelo base |
| Idiomas soportados | no disponible (la suite incluye dominios en inglés: wikitext-2, C4, GSM8K, MATH-500, HumanEval, MBPP) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16_teacher_cache.safetensors, blind_suite.safetensors) más JSON de metadatos y tokenizer |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: almacena las salidas del profesor Qwen/Qwen4-35B-A3B en BF16 puro. El fichero principal, bf16_teacher_cache.safetensors (~392 MiB), contiene para cada una de las 49.120 posiciones puntuadas los índices top-1024 (tea_top1024_idx_i32, forma [49120, 1024]), las probabilidades top-1024 en F32 (tea_top1024_prob_f32), la masa de la cola agrupada (tea_tail_mass_f32), la entropía agrupada (tea_h_lump_f32), la entropía total (tea_entropy_f32), la NLL del objetivo (tea_tgt_nll_f32), el id top-1 (tea_top1_id_i32) y los cinco ids top-5 (tea_top5_ids_i32, forma [49120, 5]).

La innovación técnica es la estrategia de compresión top-1024 más cola agrupada: almacenar los logits completos [49120, 248320] en FP32 ocuparía unos 48,8 GB (24,4 GB en BF16), mientras que retener el top-1024 cubre el 99,47 % de la masa media y agrupar el 0,53 % restante con su masa y entropía permite calcular la divergencia KL de forma prácticamente exacta con menos de 400 MiB. El fichero blind_suite.safetensors contiene los ids de token int32 de las 32 secuencias (49.152 tokens, 49.120 objetivos de siguiente token), y blind_suite.json documenta las fuentes, los desplazamientos exactos de segmento (scored_start..scored_end) y la auditoría de fuga de 12-gramas con cero solapamientos. Se incluyen además tokenizer.json y tokenizer_config.json oficiales del modelo base.

## Capacidades

- Evaluación de cuantización reproducible: cálculo de divergencia KL exacta (top-1024 más cola agrupada) entre las distribuciones del profesor BF16 y las de cualquier variante cuantizada.
- Métricas de acuerdo top-1 y top-5 contra el argmax del profesor BF16 por posición.
- Cálculo de NLL y perplejidad del estudiante por dominio y combinada (micro y macro).
- Cobertura de cuatro dominios diferenciados: texto general (wikitext-2), texto web en inglés (C4), matemáticas (GSM8K, MATH-500) y código (HumanEval, MBPP).
- Auditoría de contaminación incorporada mediante verificación de solapamiento de 12-gramas.
- Compatibilidad con frameworks de cuantización citados en la model card: Weave, ExLlamaV3, Unsloth Dynamic GGUF, ISTA-DASLab GSQ-RCO, Strata y RadixArk NVFP4.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales: es un artefacto de evaluación, no un modelo desplegable.

## Casos de uso

- Evaluación de cuantizaciones GGUF: comparar variantes Q4_K_M, Q5_K_M o Q8_0 de Qwen4-35B-A3B contra el profesor BF16 usando la KL top-1024 más cola, sin descargar el modelo completo de 110 GB.
- Validación de cuantización NVFP4 o FP8: medir la pérdida de fidelidad distribucional de formatos de baja precisión en los cuatro dominios de la suite y decidir si el delta de perplejidad es aceptable para producción.
- Regresión en pipelines de compresión: integrar el cálculo de KL, top-1 y top-5 en CI para detectar degradaciones introducidas por nuevas versiones de herramientas de cuantización (ExLlamaV3, Weave, etc.).
- Investigación en métodos de cuantización: disponer de un profesor de referencia fijo y auditado que permita comparaciones apples-to-apples entre técnicas (GSQ-RCO, Strata, cuantización dinámica de Unsloth).
- Análisis por dominio: identificar si una cuantización degrada de forma desproporcionada el rendimiento en matemáticas o código frente a texto general, gracias a la separación en cuatro dominios con métricas independientes.
- Reproducibilidad de resultados publicados: verificar las cifras de KL y delta de perplejidad reportadas por terceros usando exactamente la misma caché y las mismas secuencias de entrada.
- Desarrollo de herramientas de evaluación: servir de base para implementar calculadoras de KL con cola agrupada en nuevos frameworks, usando el código de ejemplo de la model card como referencia.

## Benchmarks y rendimiento

La model card proporciona las líneas base verificadas del profesor BF16 por dominio (no son benchmarks del modelo frente a tareas, sino métricas de referencia de la suite):

| Dominio | Secuencias | Posiciones puntuadas | NLL BF16 | PPL BF16 | Entropía media | Masa top-1024 media |
|---|---|---|---|---|---|---|
| wt2_test | 8 × 2048 | 16.376 | 1,900536 | 6,6895 | 1,4343 | 99,53 % |
| c4_val | 8 × 2048 | 16.376 | 2,437284 | 11,4419 | 1,9887 | 99,05 % |
| math_heldout | 8 × 1024 | 8.184 | 0,744639 | 2,1057 | 0,5149 | 99,88 % |
| code_heldout | 8 × 1024 | 8.184 | 0,686294 | 1,9863 | 0,4675 | 99,81 % |
| Combinado (micro) | 32 | 49.120 | 1,684587 | 5,3902 | — | 99,47 % |
| Macro por dominio | 32 | 49.120 | 1,442188 | 4,2299 | — | — |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K como evaluación del modelo) en la información disponible.

## Requisitos de hardware

- Almacenamiento: menos de 400 MiB para la caché completa (392 MiB el fichero de profesor, más las secuencias y metadatos); el repositorio ocupa 0,4 GB.
- VRAM para evaluar: depende del modelo cuantizado que se evalúe, no de esta caché. Para calcular la KL se necesitan los logits FP32 del estudiante en forma [S-1, 248320]; con secuencias de 1024 a 2048 tokens esto supone varios GB de memoria solo para logits, por lo que se recomienda evaluar por segmentos.
- GPU recomendadas: cualquier GPU con suficiente VRAM para el modelo cuantizado evaluado; para el cálculo de métricas basta con una GPU consumer con varios GB libres si se procesa por tramos.
- Cabe en GPU consumer: la caché de referencia sí; el modelo base cuantizado depende de la variante (un Q4 de 56,82B totales ronda los 30-35 GB, fuera del alcance de GPUs consumer de 24 GB sin offload).
- Opciones de despliegue: la caché se consume con safetensors más PyTorch (ejemplo en la model card); el modelo base se sirve con vLLM, llama.cpp, Ollama, TGI o ExLlamaV3 según el formato.
- Latencia y throughput: no disponibles; el coste dominante es el forward del modelo cuantizado, no la lectura de la caché.

## Comparativa con modelos similares

| Repositorio | Contenido | Modelo base | Tamano | Licencia | Uso |
|---|---|---|---|---|---|
| Grawnch/Qwen4-35B-A3B-BF16-Reference-Logits | Caché de logits BF16 top-1024 más cola, 4 dominios, 49.120 posiciones | Qwen4-35B-A3B | 0,4 GB | Apache 2.0 | Evaluación de cuantización |
| Modelo base Qwen/Qwen4-35B-A3B | Pesos completos BF16 | — | más de 110 GB | no disponible en la información | Inferencia y fine-tuning |
| Otras cachés de logits de referencia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otras cachés de referencia comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para inferencia, chat, código ni ninguna tarea de generación; solo contiene distribuciones y tokens.
- La cobertura de la cola es aproximada: el 0,53 % de masa no almacenada se agrupa, lo que introduce un error despreciable pero no nulo en la KL.
- La suite está limitada a cuatro dominios y a 49.120 posiciones; no cubre multilingüismo, diálogo, tool calling ni contextos largos, por lo que las conclusiones sobre cuantización no se extrapolan automáticamente a esos escenarios.
- Las secuencias son de 1024 y 2048 tokens; no evalúa el comportamiento en ventanas de contexto largas.
- El cálculo de la KL requiere logits FP32 del estudiante con el vocabulario completo de 248.320 tokens; frameworks que no expongan logits completos no pueden usar la caché directamente.
- Los resultados dependen de la versión exacta del tokenizer y del modelo base Qwen4-35B-A3B; cambios en el modelo invalidan la comparación.
- Licencia Apache 2.0 permite uso comercial de la caché, pero el uso del modelo base se rige por su propia licencia, no detallada en esta información.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de las métricas publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-BF16-Reference-Logits
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset wikitext-2: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset C4: https://huggingface.co/datasets/allenai/c4
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
