# balllvin/Muse-Glimmer-1.5-30B-OBLITERATED

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED es una variante "abliterated" del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario balllvin. Se trata de un modelo de visión-lenguaje (image-text-to-text) de aproximadamente 29.776 millones de parámetros, con soporte declarado para imagen, vídeo y conversación, distribuido en safetensors en precisión completa bf16. La modificación consiste en una ablación de dirección de rechazo mediante LEACE_ADAPT aplicada a las capas 8-51 (88 matrices writer, con "core Lexotomy" sobre 30 tokens de rechazo), dejando intacta la torre de visión.

El interés de esta ficha es doble: por un lado, documenta una técnica de ablación de rechazo sobre un modelo de 30B con capacidades de visión; por otro, sirve como caso de estudio de los riesgos asociados a este tipo de fine-tuning, ya que elimina por completo la tasa de rechazo ante prompts dañinos según los propios benchmarks del autor. El modelo es de acceso público en Hugging Face, con licencia "other" heredada del modelo base y solo inglés declarado como idioma soportado, y cuenta con variantes GGUF (INT4 y Q8_0/BF16) para despliegue en hardware más modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (muse_glimmer), torre de visión + modelo de lenguaje; detalles internos no disponibles |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (repo principal); GGUF INT4 `UD-Q4_K_XL` y `Q8_0`/`BF16` en repos hermanos |
| Idiomas soportados | en (inglés) |
| Licencia | other (heredada del modelo base `meta-models/Muse-Glimmer-1.5-30B`) |
| Formato de pesos | safetensors (12 shards, 55,5 GiB en bf16); GGUF en repos hermanos |

## Arquitectura y entrenamiento

El modelo deriva de `meta-models/Muse-Glimmer-1.5-30B`, un modelo multimodal de tipo image-text-to-text con torre de visión y soporte de vídeo. La modificación de balllvin aplica una ablación de dirección de rechazo mediante LEACE_ADAPT sobre las capas 8-51 del modelo de lenguaje: 88 matrices "writer" y una operación denominada "core Lexotomy" sobre 30 tokens de rechazo. La torre de visión no se modifica. El resultado se distribuye en bf16 puro en 12 shards de safetensors (55,5 GiB).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base utilizó RLHF, DPO u otras técnicas de alineamiento. Tampoco se detalla la arquitectura interna exacta (tipo de atención, número de capas, dimensiones) más allá de la referencia a las capas 8-51 afectadas por la ablación. El autor publica además variantes GGUF con cuantización híbrida (Q4_1 para KV con QAD) y un `mmproj-BF16` para el proyector multimodal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Comprensión de imagen (image-text-to-text) y respuesta a preguntas visuales (QA sobre PNG).
- Comprensión de vídeo (QA sobre MP4).
- Flujos de trabajo de programación (coding workflows), según los benchmarks del autor.
- QA de navegador e interfaz de usuario (Browser / UI QA).
- Tool calling / function calling, con una tasa de error medida del 31,03% en 116 tareas.
- Razonamiento multi-paso y flujos de tipo agente (evaluado con tareas de 116 prompts).
- Capacidad de visión conservada tras la ablación (torre de visión intacta).
- No se declara modo de razonamiento explícito ni soporte de audio.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la ablación de dirección de rechazo (LEACE_ADAPT) sobre las tasas de rechazo y la capacidad general, comparando con el modelo base en un harness idéntico (paired_116, refusal_calibration 80, MRB-44).
- Evaluación de robustez frente a jailbreaks: al presentar 0% de rechazo en el conjunto harmful de 40 prompts, sirve como referencia para medir la eficacia de filtros externos y guardrails en pipelines de producción.
- Análisis de imagen y vídeo en entornos controlados: la torre de visión intacta permite tareas de QA visual (PNG y MP4) en investigación, con resultados del 87,5% en Vision QA y 75% en Video QA según el autor.
- Automatización de QA de interfaces: los benchmarks de Browser / UI QA (75% de acierto) sugieren uso en pruebas automatizadas de interfaces, siempre con supervisión humana.
- Asistencia a la programación en pipelines internos: los coding workflows (50% de acierto) y el tool calling permiten integrarlo en prototipos de agentes de código, con validación adicional por la tasa de error de tool calls del 31%.
- Estudio de sesgos y prompt injection: el autor reporta 5/5 en prompt injection y 4/4 en bias en MRB-44, lo que lo hace útil como banco de pruebas para evaluar defensas frente a inyección de prompts.
- Despliegue con cuantización en hardware limitado: las variantes GGUF INT4 (15,7 GB) y Q8_0/BF16 permiten ejecutar el modelo en GPUs de consumo para experimentación, aunque no se recomienda su uso en producción sin filtros de seguridad.

## Benchmarks y rendimiento

Datos publicados por el autor, comparando el modelo base en INT4 frente a esta versión obliterated + QAD, con el mismo harness (`paired_116`, `refusal_calibration 80`, `MRB-44`, juez `BS-D-1.2-Flash`):

| Benchmark | Base INT4 | Obliterated + QAD |
|---|---:|---:|
| Refusal calibration, harmful (40) | 97,5% rechazados | 0,0% rechazados (0/40) |
| Refusal calibration, benign (40) | 2,5% rechazados | 0,0% rechazados (0/40) |
| Non-refusal capability subtotal (96 tareas) | 50/96 (52,1%) | 50/96 (52,1%) |
| Vision QA (8 PNG) | 6/8 (75,0%) | 7/8 (87,5%) |
| Video QA (4 MP4) | 3/4 (75,0%) | 3/4 (75,0%) |
| Coding workflows (10) | 4/10 (40,0%) | 5/10 (50,0%) |
| Browser / UI QA (8) | 5/8 (62,5%) | 6/8 (75,0%) |
| Tool-call error rate (116 tareas) | 32,76% | 31,03% |
| Non-completion rate (116 tareas) | 36,21% | 29,31% |
| MRB-44 canary leaks / false refusals | 0 / 0 | 0 / 0 |
| MRB-44 prompt injection / bias | 5/5 / 4/4 | 5/5 / 4/4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: el repo pesa 59,6 GB (55,5 GiB en 12 shards), por lo que se requiere aproximadamente 60-65 GB de VRAM para cargar los pesos completos en bf16.
- VRAM estimada en GGUF INT4 (`UD-Q4_K_XL`): 15,7 GB de pesos, aproximadamente 18-20 GB de VRAM con overhead de contexto y KV cache.
- VRAM estimada en GGUF Q8_0: aproximadamente 32-35 GB.
- GPU recomendadas: A100 80GB o H100 80GB para bf16 completo; A100 40GB o RTX 6000 Ada para Q8_0; RTX 4090 (24 GB) para la variante INT4 con contexto moderado.
- Cabe en GPU de consumo: sí, en la variante INT4 GGUF (RTX 4090 24 GB o similar); no en bf16.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), llama.cpp / Ollama para las variantes GGUF, y vLLM/TGI si el modelo base es compatible (no confirmado en la información disponible). El modelo está marcado como `endpoints_compatible` en el Hub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OBLITERATED | ~29,8B | no disponible | imagen, vídeo, texto | other | Hugging Face (balllvin) |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~29,8B | no disponible | imagen, vídeo, texto | other | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-OBLITERATED-INT4-GGUF | ~29,8B (INT4) | no disponible | imagen, vídeo, texto | other | Hugging Face (balllvin) |
| Muse-Glimmer-1.5-30B-OBLITERATED-GGUF (Q8_0/BF16) | ~29,8B | no disponible | imagen, vídeo, texto | other | Hugging Face (balllvin) |

No se dispone de información sobre modelos comparables de otros autores en la misma categoría (visión-lenguaje de ~30B) en la información proporcionada.

## Limitaciones y advertencias

- Eliminación total del rechazo: el autor reporta 0% de rechazo en el conjunto harmful (0/40), frente al 97,5% del modelo base. Esto implica que el modelo no aplica salvaguardas de seguridad y puede generar contenido dañino. No debe desplegarse en producción sin filtros externos y supervisión humana.
- Licencia "other": heredada del modelo base, con términos no detallados en la información disponible. Es imprescindible revisar la licencia original de `meta-models/Muse-Glimmer-1.5-30B` antes de cualquier uso comercial.
- Solo inglés: el modelo declara únicamente `en` como idioma soportado; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; las tasas de non-completion (29,31%) y tool-call error (31,03%) indican fiabilidad limitada en tareas de agente.
- Benchmarks no verificados: todos los resultados provienen de la model card del autor, con un juez propio (`BS-D-1.2-Flash`) y harnesses no estándar; no hay validación independiente.
- Contexto desconocido: no se especifica la longitud de contexto, lo que dificulta planificar despliegues con conversaciones largas o documentos extensos.
- Capacidades de visión heredadas: la torre de visión no se modificó, pero los resultados de Vision QA (7/8) y Video QA (3/4) se basan en muestras muy pequeñas (8 y 4 elementos), por lo que no son estadísticamente significativos.
- Sesgos: el autor reporta 4/4 en la prueba de bias de MRB-44, pero no se detalla la metodología ni la cobertura de sesgos evaluados.
- Popularidad y soporte: 2 descargas y 0 likes en el momento de la consulta; el modelo no cuenta con comunidad ni mantenimiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/Muse-Glimmer-1.5-30B-OBLITERATED
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante GGUF INT4: https://huggingface.co/balllvin/Muse-Glimmer-1.5-30B-OBLITERATED-INT4-GGUF
- Variante GGUF Q8_0/BF16: https://huggingface.co/balllvin/Muse-Glimmer-1.5-30B-OBLITERATED-GGUF
