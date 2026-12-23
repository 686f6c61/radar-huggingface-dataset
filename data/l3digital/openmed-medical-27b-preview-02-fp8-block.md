# L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block

## Resumen

OpenMed-Medical-27B-Preview-02-FP8-Block es una conversión a FP8 (bloques de 128x128) del checkpoint médico OpenMed-Medical-27B-Preview-02, un fine-tune de Qwen3.8-27B realizado por OpenMed. La conversión la firma L3Digital, que publica builds FP8 independientes y no revisados por OpenMed ni por el equipo de Qwen. El modelo tiene 27.781.427.952 parámetros (unos 27,8 B) y está pensado para generación de texto con razonamiento previo a la respuesta.

El interés de esta versión concreta es el ahorro de memoria: los pesos ocupan 30,9 GB en 18 shards safetensors frente a los 55,6 GB de los ficheros FP16 del original, con las capas lineales grandes cuantizadas y el resto (embeddings, `lm_head`, normas, torre de visión) intacto en 16 bits. El contexto nativo es de 262.144 tokens y el autor reporta haber probado entradas de hasta 257.898 tokens. La cuantización es sin calibración (`model_free_ptq`, esquema `FP8_BLOCK`), por lo que no hay datos de calibración ni ajuste posterior.

Se trata de un preview experimental de investigación médica, no de una herramienta clínica, y la validación publicada consiste solo en comprobaciones de puesta en marcha, sin benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de Qwen3.8-27B con capas de atención y capas gated DeltaNet |
| Parámetros totales | 27.781.427.952 (27,8 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; entrada más larga probada: 257.898 tokens |
| Tipos de cuantización | FP8 e4m3 en bloques 128x128 con una escala por bloque (pesos); activaciones cuantizadas dinámicamente en grupos de 128 valores por token |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato compressed-tensors, 18 shards, 30,9 GB (28,7 GiB) |

Detalles adicionales de la conversión: 407 tensores convertidos a FP8 (proyecciones de atención, proyecciones gated DeltaNet `in_proj_qkv`, `in_proj_z` y `out_proj`, proyecciones MLP y las proyecciones de atención y MLP de la capa de predicción multi-token) y 792 tensores mantenidos en 16 bits byte a byte (torre de visión y mergers, embeddings de tokens, `lm_head`, todas las normas y los tensores pequeños de gated DeltaNet).

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, una arquitectura híbrida que combina capas de atención con capas gated DeltaNet, e incorpora una capa de predicción multi-token (MTP) que puede usarse para decodificación especulativa con un drafter DFlash 2 opcional, no incluido en este repositorio. OpenMed realizó el fine-tune médico sobre ese checkpoint; esta versión es una cuantización de ese fine-tune, no un modelo entrenado desde cero.

La conversión se hizo con `llm-compressor` 0.15.0 mediante `model_free_ptq` y esquema `FP8_BLOCK`, guardando en compressed-tensors 0.20.1. El proceso se ejecutó en CPU y sin datos de calibración: no se usó ningún dataset para ajustar escalas ni para afinar el modelo. La tokenizer, la plantilla de chat y los ficheros de configuración son los originales de OpenMed, sin modificar. El repositorio incluye un fichero `SHA256SUMS` con el hash de cada shard.

## Capacidades

- Generación de texto con razonamiento activado por defecto: el modelo razona antes de responder.
- Dominio médico: es un fine-tune médico de Qwen3.8-27B, orientado a contenido clínico y biomédico.
- Contexto largo: ventana nativa de 262.144 tokens, con una prueba documentada de 257.898 tokens de entrada.
- Tool calling / function calling: el autor reporta que se ha parseado correctamente una llamada a función.
- Capacidad multimodal: el repositorio incluye la torre de visión, pero la visión está desactivada y no se ha probado.
- Decodificación especulativa: compatible con un drafter DFlash 2 opcional que no se distribuye en este repo.
- Multilingüe: limitado a inglés según los metadatos del modelo.

## Casos de uso

- Asistente de documentación clínica: resumir historiales, notas de evolución o informes de laboratorio en inglés aprovechando la ventana de 262.144 tokens, que permite procesar expedientes completos sin trocear.
- Búsqueda y respuesta sobre corpus médicos extensos: ingestión de guías clínicas o artículos completos en una sola pasada y generación de respuestas con citas al contexto, gracias al contexto nativo de 262.144 tokens.
- Prototipado de agentes con herramientas en pipelines de investigación: el soporte de function calling verificado permite conectar el modelo a APIs de terminología médica (por ejemplo, consultas a ontologías) en flujos multi-paso.
- Evaluación comparativa de cuantizaciones: al ser una conversión FP8 sin calibración del mismo checkpoint, sirve para medir la degradación de precisión frente al original FP16 en tareas médicas, con un ahorro de 24,7 GB de pesos.
- Despliegue en servidores con SGLang: el build está construido y probado para SGLang 0.5.24.dev1, de modo que encaja en infraestructuras de servicio de inferencia que ya usen ese motor y GPUs Blackwell de 96 GB.
- Generación de borradores de texto médico para revisión humana: redacción de secciones descriptivas o explicaciones para pacientes en inglés, siempre con revisión profesional posterior.
- Investigación sobre razonamiento médico: el modo de razonamiento por defecto permite estudiar cadenas de razonamiento en preguntas clínicas, aunque sin benchmarks publicados que respalden su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la validación se limita a comprobaciones de puesta en marcha ("setup checks only, no benchmarks run"). Tampoco hay datos de latencia o throughput medidos.

## Requisitos de hardware

- VRAM medida: 28,5 GB de pesos en GPU tras la carga, con contexto configurado a 262.144 tokens, sobre una RTX PRO 6000 Blackwell de 96 GB. La RAM del host no se midió.
- GPU probada: una única RTX PRO 6000 Blackwell (96 GB). Otras GPUs no se han probado.
- Cabe en GPU de consumo: no disponible; no hay pruebas en RTX 4090 ni similares, y el contexto de 262.144 tokens exige memoria de KV cache muy superior a la de una GPU de 24 GB.
- Motor de inferencia: probado solo con SGLang 0.5.24.dev1. Otros motores (vLLM, llama.cpp, Ollama, TGI) no se han probado y el formato compressed-tensors con FP8 por bloques no es compatible con llama.cpp ni Ollama en la información disponible.
- Decodificación especulativa: requiere un drafter DFlash 2 opcional, no incluido.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block | 27,8 B | 262.144 | FP8 por bloques 128x128 | Apache 2.0 | Hugging Face, 87 descargas |
| OpenMed/OpenMed-Medical-27B-Preview-02 (original) | 27,8 B | 262.144 | FP16 (55,6 GB) | Apache 2.0 | Hugging Face |
| L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block | no disponible | no disponible | FP8 por bloques 128x128 | Apache 2.0 | Hugging Face |

El original en FP16 es la referencia directa: misma arquitectura y mismo fine-tune, pero con el doble de peso en disco y en memoria. La conversión de Preview 03 es el otro build del mismo autor; la model card no detalla sus diferencias técnicas. No hay datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Es un preview experimental de investigación médica, no una herramienta clínica: no debe usarse para diagnóstico ni decisiones terapéuticas.
- La conversión es independiente y no ha sido revisada ni respaldada por OpenMed ni por el equipo de Qwen.
- La cuantización FP8 se hizo sin datos de calibración, por lo que puede haber degradación de precisión no medida frente al original FP16.
- Solo se ha validado en SGLang 0.5.24.dev1 sobre una RTX PRO 6000 Blackwell; cualquier otro motor o GPU está sin probar.
- La visión está desactivada y no se ha probado, pese a incluir la torre de visión en los pesos.
- El soporte de herramientas se limita a una llamada a función parseada; no hay validación de flujos de agentes multi-paso.
- Idioma: solo inglés según los metadatos; no hay evaluación en castellano.
- Riesgo de alucinación: no se ha medido; en dominio médico el riesgo es especialmente relevante y exige supervisión humana.
- No hay benchmarks publicados que respalden la calidad del modelo base ni de esta cuantización.
- Licencia Apache 2.0: permite uso comercial, pero la condición de preview experimental y la ausencia de validación clínica deben tenerse en cuenta en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block
- Modelo base: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-02
- Conversión de Preview 03: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block
- Colección de builds FP8 de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-fp8-model-releases-6b26c4194f572e3dc373bdb8
- Perfil del autor: https://huggingface.co/L3Digital
- Perfil de OpenMed: https://huggingface.co/OpenMed
