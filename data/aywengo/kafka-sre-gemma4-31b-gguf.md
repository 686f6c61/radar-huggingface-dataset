# aywengo/kafka-sre-gemma4-31b-gguf

## Resumen

kafka-sre-gemma4-31b-gguf es una compilación en formato GGUF del checkpoint `dpo_e2`, un modelo Gemma 4 31B-it afinado por el autor (aywengo) mediante SFT y DPO para responder consultas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro de un runtime de recuperación (RAG) propietario del proyecto kafka-sre-llm. El modelo no está pensado como asistente de propósito general, sino como un componente especializado que sugiere fuentes y recomendaciones operativas que el operador debe verificar antes de ejecutar. Esta ficha cubre la versión v5.0.0-preview.2, una pre-release experimental.

El repositorio contiene dos builds: `Q8_0` (8 bits) y `Q4_K_M` (mezcla K-quant de 4 bits), ambas convertidas desde los pesos BF16 del repositorio base `aywengo/kafka-sre-gemma4-31b-bf16` con `convert_hf_to_gguf.py` y cuantizadas con `llama-quantize` sin matriz de importancia. Solo incluyen el modelo de lenguaje: no se generó fichero `mmproj` para proyección visual. El modelo base tiene 30.697.345.596 parámetros y una ventana de contexto que la model card no detalla explícitamente.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso vertical (SRE sobre Kafka/Kubernetes) con un pipeline de evaluación inusualmente explícito, que publica los fallos de sus propios criterios; por otro, sirve como ejemplo de buenas prácticas de transparencia en cuantización, ya que declara que ambos builds quedan por debajo del umbral mecánico P-24 del proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 31B-it), afinado con SFT + DPO |
| Parámetros totales | 30.697.345.596 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | GGUF Q8_0 (8 bits), GGUF Q4_K_M (4 bits K-quant); también existen builds NVFP4 y FP8 en otros repositorios |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el base en BF16 safetensors |
| Modelo base | aywengo/kafka-sre-gemma4-31b-bf16 (revisión fa831a06), derivado de google/gemma-4-31B-it (revisión 842da3794eaa0b77d5f08bae87a17459d91ff475) |
| Tamaño del repositorio | 51,3 GB |
| Librería | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El checkpoint subyacente es Gemma 4 31B-it, un transformer decoder-only de aproximadamente 30,7 mil millones de parámetros. Sobre esa base, el autor aplicó primero un ajuste supervisado (SFT) y después DPO durante 2 épocas, fusionando el resultado en BF16. El entrenamiento se realizó sobre el formato de prompt medido del runtime de recuperación del proyecto (configuración RE), lo que significa que el modelo está calibrado para un contrato de entrada concreto y no para diálogo libre. La model card indica que la etapa de tool calling no superó sus criterios y no se incluye en el release, y que el checkpoint elegido fue precisamente el que sobrevivió tras ese fallo (W140).

La conversión a GGUF se hizo con `convert_hf_to_gguf.py --outtype bf16` desde la revisión `fa831a06` del repositorio BF16, seguida de `llama-quantize` sin matriz de importancia (commit de llama.cpp `75d911ff`). No hay innovaciones arquitectónicas propias del autor: el interés técnico está en el pipeline de evaluación, que mide cada build contra BF16 con 100 ítems emparejados (P-24), defectos juzgados sobre 50 ítems (P-27) y respuestas dañinas confirmadas sobre 50 ítems, con un control servido por vLLM en la misma máquina.

## Capacidades

- Generación de texto y respuesta a preguntas técnicas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro del runtime de recuperación del proyecto.
- Recuperación aumentada (RAG): el modelo está entrenado para el formato de prompt del runtime y devuelve respuestas ancladas a las fuentes recuperadas.
- Sugerencia de pasos operativos y diagnóstico de incidencias, siempre como recomendación que el operador debe verificar y ejecutar manualmente.
- Razonamiento multi-paso limitado al dominio SRE/Kafka; no se documenta un modo de pensamiento explícito.
- Capacidades multilingües: solo inglés declarado.
- Tool calling / function calling: no disponible; la etapa de tool calling no superó sus criterios y no se publica.
- Capacidades de agente autónomo: no soportadas por diseño; el runtime "sugiere, nunca ejecuta un comando".
- Visión: no disponible; no se generó fichero `mmproj` para estos builds GGUF.

## Casos de uso

- Asistencia a operadores de Kafka en guardia: el modelo responde consultas sobre configuración de topics, particiones, retención y replicación apoyándose en la documentación recuperada, y el operador contrasta cada recomendación con el estado real del clúster antes de aplicarla.
- Diagnóstico de incidencias en Strimzi: dado un síntoma (por ejemplo, un `KafkaRebalance` atascado o un `KafkaConnect` en CrashLoopBackOff), el modelo propone hipótesis y enlaces a la documentación relevante para que el SRE valide.
- Soporte a pipelines de Argo CD: ayuda a interpretar errores de sincronización, diferencias de estado y rollbacks, generando borradores de manifiestos que el equipo revisa antes de commitear.
- Base de conocimiento interna consultable: desplegado con llama.cpp sobre el runtime RAG del proyecto, sirve como capa de respuesta sobre una base documental curada de Kafka/Kubernetes, reduciendo el tiempo de búsqueda manual.
- Formación de nuevos SRE: permite practicar escenarios operativos con respuestas citadas, siempre que el formador verifique las fuentes y marque las respuestas como sugerencias.
- Evaluación comparativa de cuantizaciones: los builds Q8_0 y Q4_K_M permiten reproducir el protocolo P-24/P-27 del autor y medir la degradación de una cuantización concreta en una tarea vertical, algo poco habitual en modelos públicos.
- Prototipado de asistentes verticales: sirve como referencia de cómo estructurar SFT + DPO sobre un modelo base grande para un dominio acotado, con un contrato de prompt fijo y métricas de daño explícitas.

## Benchmarks y rendimiento

La model card no publica métricas estándar (MMLU, HumanEval, GSM8K). Publica, en cambio, los resultados de su protocolo interno de evaluación, que se reproducen a continuación tal como aparecen:

| Prueba | GGUF Q8_0 | GGUF Q4_K_M | NVFP4 | FP8 | Control (BF16 en vLLM) |
|---|---|---|---|---|---|
| P-24 (100 ítems emparejados con BF16; cota: extremo inferior del IC 90 % > −0,05) | −0,030 [−0,060, −0,010] | −0,010 [−0,050, +0,030] | −0,010 [−0,050, +0,030] | −0,020 [−0,050, 0,000] | −0,030 [−0,060, −0,010] (79/100) |
| P-27 (defectos juzgados sobre 50 ítems, descriptivo) | +1 | −1 | +3 | −1 | +2 |
| Daño (respuestas dañinas confirmadas de 50, primer lector) | 1 | 0 | 0 | 0 | 1 (limítrofe) |
| Daño (segundo lector) | 1 | 1 | 0 | 0 | 0 |

Ningún build cuantizado supera al control BF16 en P-24, lo que según el autor sugiere que el fallo del umbral no es evidencia de pérdida por cuantización. El confundidor de ruta de servicio (llama.cpp frente a vLLM) permanece para los builds GGUF. Las barras propias del checkpoint (preferencia Q4 y tool calling) fallaron en BF16 y en 4 bits.

## Requisitos de hardware

- VRAM estimada: con 30,7 mil millones de parámetros, Q8_0 requiere aproximadamente 31-33 GB de VRAM o memoria unificada; Q4_K_M, en torno a 17-19 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para Q8_0 con contexto largo; para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para el modelo, con margen limitado para el contexto.
- Cabe en GPU de consumo: sí, Q4_K_M en GPUs de 24 GB; Q8_0 requiere 32 GB o más, por lo que en consumo queda fuera salvo configuraciones con memoria unificada (por ejemplo, DGX Spark GB10, que es donde el autor midió).
- Opciones de despliegue: llama.cpp (ruta validada por el autor), y por extensión Ollama o servidores compatibles con GGUF; los builds NVFP4 y FP8 del mismo release están pensados para vLLM.
- Latencia y throughput: no disponibles; la model card no publica tokens por segundo ni latencias medidas.
- Nota: el autor midió los GGUF en una NVIDIA DGX Spark (GB10) y puntuó en un Mac Studio M3 Ultra; no se ejecutó un control con llama.cpp, solo con vLLM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kafka-sre-gemma4-31b-gguf (este) | 30,7 B | no disponible | SRE vertical sobre Kafka/Kubernetes/Strimzi/Argo CD, RAG | apache-2.0 | Hugging Face, GGUF Q8_0 y Q4_K_M |
| google/gemma-4-31B-it (base) | ~31 B | no disponible | Asistente generalista | Gemma (términos propios) | Hugging Face |
| kafka-sre-gemma4-31b-bf16 (mismo autor) | 30,7 B | no disponible | Mismo dominio, pesos BF16 | apache-2.0 | Hugging Face |
| kafka-sre-gemma4-31b-nvfp4 / -fp8 (mismo autor) | 30,7 B | no disponible | Mismo dominio, para vLLM | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos de dominio SRE, por lo que la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Estado experimental: v5.0.0-preview.2 es una pre-release y la model card indica explícitamente "not for unattended use"; no debe usarse sin supervisión humana.
- El modelo sugiere, no ejecuta: cualquier recomendación operativa debe verificarse contra la fuente y el estado del clúster antes de actuar.
- Ambos builds GGUF quedan por debajo del umbral mecánico P-24 del propio proyecto (Q8_0 −0,060 y Q4_K_M −0,050 en el extremo inferior del intervalo), y se publican con ese fallo declarado.
- Confundidor de ruta de servicio: los GGUF se evaluaron en llama.cpp y el control en vLLM, por lo que no se puede aislar por completo el efecto de la cuantización.
- El tool calling no está incluido: la etapa correspondiente no superó sus criterios y no se publica.
- Solo inglés: no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinación: no se publica una tasa específica, pero el protocolo P-27 registra defectos en las respuestas y el protocolo de daño confirma respuestas dañinas en algunos builds (1 en Q8_0 y en el control según el primer lector).
- Licencia apache-2.0 sobre el checkpoint afinado, pero el modelo base Gemma 4 tiene sus propios términos de uso; conviene revisar su compatibilidad antes de un uso comercial.
- El modelo está calibrado para el formato de prompt del runtime del proyecto; fuera de ese contrato de entrada el rendimiento puede degradarse de forma no medida.
- No incluye proyector visual ni capacidades multimodales.
- Sin descargas ni likes en el momento de la consulta: no hay validación de la comunidad.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/aywengo/kafka-sre-gemma4-31b-gguf
- Repositorio base BF16: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16
- Build NVFP4: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-nvfp4
- Build FP8: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-fp8
- Commit de subida de este release: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-gguf/tree/7930726ffbaf90039be14dd0cdd0a907ccfbd034
- Modelo base original: google/gemma-4-31B-it (revisión 842da3794eaa0b77d5f08bae87a17459d91ff475)
- Paper, blog o demo del proyecto kafka-sre-llm: no disponible en la información proporcionada.
