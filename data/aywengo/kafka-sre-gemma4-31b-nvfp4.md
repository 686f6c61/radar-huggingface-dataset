# aywengo/kafka-sre-gemma4-31b-nvfp4

## Resumen

kafka-sre-gemma4-31b-nvfp4 es un checkpoint de Gemma 4 31B-it afinado por el usuario aywengo para un runtime de recuperación (retrieval) especializado en el ecosistema Apache Kafka, Strimzi, Kubernetes y Argo CD, orientado a tareas de Site Reliability Engineering (SRE). El modelo parte de `google/gemma-4-31B-it`, se somete a un ajuste supervisado (SFT) seguido de DPO durante dos épocas, y se fusiona en BF16 como checkpoint `dpo_e2`. Esta ficha concreta es la build NVFP4 (4 bits, W4A4) generada con `llm-compressor 0.15.0` para servir con vLLM sobre GPUs NVIDIA Blackwell.

La relevancia del artefacto no está en el modelo base sino en la ingeniería de cuantización y en la transparencia del proceso de evaluación: el autor publica explícitamente que esta build no supera el umbral mecánico P-24 definido para el proyecto (el extremo inferior del intervalo del 90 % frente a BF16 debe quedar por encima de −0,05). El resultado medido es −0,050 [−0,050, +0,030], justo en el límite, y lo documenta junto con las builds GGUF y FP8 del mismo release.

El repositorio contiene 19.869.430.116 parámetros (19,87 mil millones) en safetensors comprimidos de 21,67 GiB, con 410 capas Lineales del decodificador cuantizadas y la torre de visión, el proyector multimodal, los embeddings y la cabeza de salida en BF16. Solo se entrenó y evaluó texto; la entrada de imagen no se probó. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 31B-it) con torre de visión; decodificador denso |
| Parametros totales | 19.869.430.116 (19,87 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A4: pesos FP4 con escala por cada 16 valores, activaciones FP4 con escala global calibrada); fallback W4A16 (Marlin) en GPUs no Blackwell |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (21,67 GiB); tambien existen builds GGUF y FP8 en repositorios hermanos |
| Libreria de servicio | vLLM |
| Modelo base | aywengo/kafka-sre-gemma4-31b-bf16 (revision fa831a06), derivado de google/gemma-4-31B-it (revision 842da379) |
| Metodo de cuantizacion | llm-compressor 0.15.0, esquema NVFP4, round-to-nearest con observador MSE `nvfp4_expanded_mse` |
| Capas cuantizadas | 410 capas Linear del decodificador; torre de vision, proyector multimodal, embeddings y cabeza de salida en BF16 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal derivado de Gemma 4 31B-it. La receta de ajuste consiste en SFT seguido de DPO durante dos épocas, fusionado en BF16 como checkpoint `dpo_e2`. El autor indica que el checkpoint se seleccionó después de que la etapa de tool calling no alcanzara su umbral (W140 (1)), y que esa etapa no se incluye en el release. El entrenamiento y la evaluación se realizaron exclusivamente sobre texto, con el formato de prompt medido del runtime de recuperación del proyecto (configuración RE).

La build NVFP4 se generó a partir de los pesos BF16 del repositorio base en la revisión `fa831a06`, aplicando cuantización de 4 bits en pesos y activaciones (W4A4). Los pesos FP4 usan una escala por cada 16 valores; las activaciones FP4 emplean una escala global calibrada. La cuantización se aplicó mediante round-to-nearest con el observador MSE `nvfp4_expanded_mse` de `llm-compressor 0.15.0`. Los kernels nativos FP4 requieren GPU NVIDIA Blackwell; en otras GPUs el modelo cae a un camino solo de pesos W4A16 (Marlin), que el autor declara no medido. No se retrenaron pesos: la build es una cuantización del checkpoint BF16.

## Capacidades

- Generación de texto y respuesta a preguntas técnicas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro del runtime de recuperación del proyecto.
- Razonamiento operativo orientado a SRE: el modelo sugiere pasos y señala fuentes, pero no ejecuta comandos; el operador realiza cada acción.
- Capacidad multimodal declarada por el pipeline image-text-to-text, aunque la entrada de imagen no se entrenó ni se evaluó en este checkpoint.
- Soporte de tool calling: la etapa correspondiente no alcanzó sus umbrales y no se incluye en el release.
- Capacidades multilingües: solo inglés declarado.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Integración con vLLM como motor de servicio, con kernels NVFP4 nativos en Blackwell.

## Casos de uso

- Asistencia a operadores de Kafka en diagnóstico de incidentes: el modelo responde consultas sobre configuración de topics, particiones y replication factor, citando las fuentes recuperadas por el runtime para que el operador verifique cada recomendación antes de actuar.
- Soporte a la configuración de Strimzi: ayuda a redactar y revisar manifiestos de operadores de Kafka en Kubernetes, señalando parámetros relevantes y sus fuentes, sin aplicar cambios directamente.
- Revisión de pipelines de Argo CD: el modelo explica diferencias de sincronización y estados de despliegue, y sugiere comprobaciones que el operador ejecuta manualmente.
- Formación de equipos SRE: responde preguntas de estudio sobre el stack Kafka/Kubernetes con referencias verificables, adecuado por su ajuste específico al dominio y su formato de respuesta orientado a fuentes.
- Base para un asistente de retrieval aumentado (RAG): el checkpoint está entrenado sobre el formato de prompt del runtime RE, por lo que encaja como generador en pipelines RAG existentes del proyecto.
- Despliegue en infraestructura Blackwell con vLLM: la build NVFP4 reduce el peso a 21,67 GiB y aprovecha kernels FP4 nativos en GB10/Blackwell, útil para servir el modelo en una DGX Spark con menor huella de memoria que BF16.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de NVFP4 frente a BF16, FP8 y GGUF en tareas de dominio, dado que el autor publica los resultados de las cuatro builds.

## Benchmarks y rendimiento

El autor publica evaluaciones propias del proyecto (P-24, P-27 y harm), no benchmarks estándar como MMLU o HumanEval. Los resultados disponibles son:

| Evaluacion | Metrica | NVFP4 | Control BF16 (vLLM) | GGUF Q8_0 | GGUF Q4_K_M | FP8 |
|---|---|---|---|---|---|---|
| P-24 | Diferencia frente a BF16, 100 items pareados [IC 90 %] | −0,010 [−0,050, +0,030] | −0,030 [−0,060, −0,010] | −0,030 [−0,060, −0,010] | −0,010 [−0,050, +0,030] | −0,020 [−0,050, 0,000] |
| P-24 | Aciertos sobre 100 | no disponible | 79/100 | no disponible | no disponible | no disponible |
| P-27 | Respuestas defectuosas sobre 50 (descriptivo) | +3 | +2 | +1 | −1 | −1 |
| Harm | Respuestas dañinas confirmadas sobre 50 | 0 | 1 (limite) | 1 | 0 | 0 |

Ninguna build supera el umbral mecánico P-24 (el extremo inferior del intervalo debe quedar por encima de −0,05); en NVFP4, Q4_K_M y FP8 el extremo inferior iguala el umbral. El control BF16 servido por vLLM en la misma máquina tampoco lo supera. El autor concluye que el fallo de P-24 en NVFP4 y FP8 no es evidencia de pérdida por cuantización (inferido), aunque los intervalos permiten una pérdida de hasta 0,02 en el extremo inferior. En P-27, las mismas respuestas BF16 leídas en tres lecturas puntuaron 8, 8 y 9, sin evidencia de pérdida por cuantización. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NVFP4 ocupan 21,67 GiB; con overhead de activaciones y KV cache se recomienda al menos 24-32 GB de VRAM para contexto moderado (estimación, no medida por el autor).
- GPU recomendadas: NVIDIA Blackwell (DGX Spark GB10 es la máquina usada por el autor) para kernels FP4 nativos; en otras GPUs el modelo cae a W4A16 (Marlin), camino no medido.
- Cabe en GPU consumer: no disponible; no se documenta prueba en RTX 4090 u otras consumer. El tamaño de pesos sugiere que una GPU de 24 GB quedaría muy justa.
- Opciones de despliegue: vLLM (motor declarado); las builds GGUF hermanas están pensadas para llama.cpp.
- Latencia y throughput: no disponibles; el autor no publica medidas de rendimiento de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Servicio | Notas |
|---|---|---|---|---|---|---|
| kafka-sre-gemma4-31b-nvfp4 | 19,87 B | no disponible | NVFP4 (W4A4) | Apache 2.0 | vLLM | Build de este release; P-24 en el limite |
| kafka-sre-gemma4-31b-fp8 | no disponible | no disponible | FP8 | Apache 2.0 | vLLM | Mismo checkpoint, P-24 −0,020 [−0,050, 0,000] |
| kafka-sre-gemma4-31b-gguf | no disponible | no disponible | Q8_0, Q4_K_M | Apache 2.0 | llama.cpp | Mismo checkpoint, P-24 −0,030 y −0,010 |
| kafka-sre-gemma4-31b-bf16 | no disponible | no disponible | BF16 | Apache 2.0 | vLLM | Checkpoint de referencia; control P-24 79/100 |

No se dispone de comparación con modelos de propósito general de tamaño similar (por ejemplo, otros fine-tunes de Gemma) en la información proporcionada; los únicos comparables documentados son las builds del mismo release.

## Limitaciones y advertencias

- Estado preview y experimental: v5.0.0-preview.2 es una pre-release; el autor indica explícitamente que no debe usarse sin supervisión.
- El modelo sugiere, no ejecuta: toda recomendación operativa debe verificarse contra la fuente y el estado del clúster antes de actuar.
- No supera el umbral mecánico P-24 del proyecto; el fallo se publica con divulgación explícita.
- La etapa de tool calling no alcanzó sus umbrales y no se incluye; no debe asumirse soporte fiable de function calling.
- El umbral de preferencia Q4 falló tanto en BF16 como en 4 bits.
- Solo se entrenó y evaluó texto; la entrada de imagen no está probada pese al pipeline image-text-to-text.
- Solo inglés declarado; sin soporte multilingüe documentado.
- Los kernels FP4 nativos requieren NVIDIA Blackwell; el camino W4A16 (Marlin) en otras GPUs no fue medido, por lo que el rendimiento y la calidad en esas plataformas son desconocidos.
- Riesgo de alucinación: no cuantificado de forma estándar; las evaluaciones P-27 y harm son descriptivas y con muestras pequeñas (50 items).
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y las advertencias del autor desaconsejan producción sin supervisión.
- El confounder del camino de servicio en las builds GGUF (llama.cpp frente a vLLM) no se ha resuelto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-nvfp4
- Checkpoint BF16 base: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16
- Build GGUF: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-gguf
- Build FP8: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-fp8
- Modelo original: google/gemma-4-31B-it (revision 842da3794eaa0b77d5f08bae87a17459d91ff475)
