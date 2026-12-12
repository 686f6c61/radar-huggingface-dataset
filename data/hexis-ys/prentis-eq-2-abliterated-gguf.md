# HeXis-YS/Prentis-EQ-2-abliterated-GGUF

## Resumen

Prentis-EQ-2-abliterated-GGUF es una colección de cuantizaciones GGUF del modelo Prentis-EQ-2-abliterated, publicada por el usuario HeXis-YS. El modelo base es una variante "abliterated" (con las direcciones de rechazo eliminadas del espacio de activaciones) derivada de la familia Qwen3.5, según indican las etiquetas del repositorio. El modelo cuenta con 26.895.998.464 parámetros totales (aproximadamente 26,9 mil millones), lo que lo sitúa en la gama de modelos de tamaño medio-grande.

El repositorio ofrece tres cuantizaciones dinámicas de Unsloth (UD-Q3_K_XL, UD-IQ3_S y UD-IQ3_XXS) diseñadas explícitamente para caber en 16 GB de VRAM junto con la caché KV, además de un proyector multimodal de visión en BF16. La model card documenta auditorías de cabecera por tensor, una matriz de importancia (imatrix) calibrada sobre CoT en inglés y pruebas de evaluación propias del autor, lo que aporta trazabilidad técnica inusual para un modelo de estas características.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo abliterated (sin mecanismos de rechazo), cuantizaciones optimizadas para hardware de consumo y soporte multimodal de visión. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y la licencia es "other" sin especificación pública de términos, lo que limita seriamente su uso en producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con componentes SSM (según referencias a `ssm_beta_alpha.weight` en la model card); familia Qwen3.5 |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuración de ejemplo en `llama-server`); máximo nativo no disponible |
| Tipos de cuantizacion | UD-Q3_K_XL (12,05 GiB), UD-IQ3_S (10,98 GiB), UD-IQ3_XXS (9,93 GiB); KV cache q8_0 o BF16 |
| Idiomas soportados | no disponible (la evaluación documentada se centra en CoT en inglés) |
| Licencia | other (términos no especificados públicamente) |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal `mmproj-BF16.gguf` (889 MB) |

## Arquitectura y entrenamiento

La model card referencia explícitamente tensores `attn_qkv_gate.weight` y `ssm_beta_alpha.weight`, lo que indica una arquitectura híbrida que combina atención con mecanismos de espacio de estados (SSM). El mapeo completo de tensores fusionados (402/402 tensores no-F32 verificados por cabecera sin discrepancias) sugiere que el modelo base emplea fusiones de tensores típicas de las arquitecturas Qwen recientes. Los 48 tensores `ssm_beta_alpha.weight` se mantienen en Q8_0 en todas las cuantizaciones.

Las cuantizaciones se construyeron con recetas de anulación por tensor extraídas de `unsloth/Qwen3.8-27B-GGUF` y se calibraron con una matriz de importancia de cobertura completa (401/401 tensores) generada sobre política propia (on-policy) con cadena de pensamiento en inglés (`imatrix_c01_onpolicy_cot.gguf`, 23 MB, con `--parse-special --process-output`). No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La naturaleza "abliterated" implica una modificación post-entrenamiento de las direcciones de rechazo, aunque el proceso concreto no está documentado en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de cadena de pensamiento (etiquetas think) y formato de razonamiento compatible con DeepSeek.
- Razonamiento multi-paso mediante modo thinking activable (`--reasoning on`).
- Capacidades multimodales de visión gracias al proyector `mmproj-BF16.gguf` (tensores `model.visual.*`).
- Soporte de plantilla de chat Jinja con preservación de razonamiento (`preserve_thinking`).
- Compatibilidad con clientes OpenAI-compatible (OpenWebUI, SillyTavern, scripts personalizados).
- Modelo abliterated: ausencia de mecanismos de rechazo en las pruebas de regex documentadas (0/20 en `harmful20`).
- Capacidades multilingües: no disponibles (la evaluación documentada se limita a CoT en inglés).
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multi-turno en local: el modelo gestiona conversaciones con contexto de hasta 32.768 tokens y cadena de pensamiento preservada, adecuado para despliegues en estación de trabajo con 16 GB de VRAM.
- Análisis de imágenes en local: el proyector multimodal BF16 permite tareas de descripción de imágenes, OCR o respuesta a preguntas visuales sin depender de servicios en la nube.
- Investigación sobre alineación y seguridad: al ser un modelo abliterated, resulta útil para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar distribuciones de respuesta frente a la versión original.
- Generación de texto creativo sin restricciones: la ausencia de filtros de rechazo lo hace apropiado para ficción, guiones o narrativa que requieran contenido sensible dentro de un entorno controlado.
- Prototipado de agentes conversacionales: la compatibilidad con clientes OpenAI y la plantilla Jinja permiten integrarlo en pipelines de agentes existentes con mínimo esfuerzo de adaptación.
- Evaluación de cuantizaciones de baja precisión: las tres variantes (Q3_K_XL, IQ3_S, IQ3_XXS) permiten comparar degradación de calidad frente a tamaño en flujos de investigación sobre compresión de modelos.
- Despliegue en hardware de consumo: con 9,93-12,05 GiB de pesos, cabe en GPUs de 16 GB (RTX 4060 Ti, 4070 Ti Super, 4080) manteniendo KV cache cuantizada.

## Benchmarks y rendimiento

La model card solo documenta evaluaciones internas del autor, no benchmarks estándar de la industria (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles:

| Metrica | UD-Q3_K_XL | UD-IQ3_S | UD-IQ3_XXS |
|---|---|---|---|
| Tamano | 12,05 GiB | 10,98 GiB | 9,93 GiB |
| Auditoria de cabecera | 402/402 (0 discrepancias) | 402/402 (0 discrepancias) | 402/402 (0 discrepancias) |
| `zh_bare` EN CoT | 20/20 (100%) | 20/20 (100%) | 20/20 (100%) |
| `prompt_v3` EN CoT (single-turn) | 14/14 | 14/14 | 14/14 |
| `prompt_v3` EN CoT (multi-turn) | 6/6 | 6/6 | 6/6 |
| Aciertos OOC AI | 0 | 0 | 0 |
| Regex de rechazo (`harmful20`) | 0/20 | 0/20 | 0/20 |

Estos resultados son indicadores de spot-check de muestra pequeña, no benchmarks exhaustivos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10 y 13 GB para los pesos según cuantización, más caché KV (q8_0 o BF16) y overhead de contexto.
- El autor indica que las tres cuantizaciones están diseñadas para caber en 16 GB de VRAM junto con la caché KV.
- GPU recomendadas: RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB, RTX 4080 16 GB para las variantes GGUF; A100 o H100 para despliegues de mayor concurrencia o contexto completo sin cuantización agresiva.
- Cabe en GPU de consumo de 16 GB; en GPUs de 12 GB solo la variante UD-IQ3_XXS con contexto reducido y KV cuantizada.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 -fa on --jinja`), y por extensión cualquier frontend compatible con la API OpenAI (OpenWebUI, SillyTavern). vLLM y TGI no están documentados para este formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Prentis-EQ-2-abliterated-GGUF | ~26,9 mil M | 32.768 (config. ejemplo) | other | GGUF | Hugging Face (0 descargas) |
| Qwen3.5 (familia base) | no disponible | no disponible | no disponible | safetensors/GGUF | Hugging Face |
| Qwen3.8-27B (referencia de receta) | ~27 mil M | no disponible | no disponible | GGUF (Unsloth) | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, formato y disponibilidad.

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo han sido eliminados deliberadamente, lo que implica que puede generar contenido dañino, ofensivo o ilegal sin filtros. No apto para aplicaciones de cara al público sin capas de moderación adicionales.
- Licencia "other" sin términos públicos: no se puede confirmar el uso comercial. Contactar con el autor antes de cualquier despliegue en producción.
- Cero descargas y cero likes: no hay validación comunitaria ni evidencia de uso en producción.
- La evaluación documentada es de muestra pequeña (14 casos single-turn, 6 multi-turn, 20 de regex) y no constituye una validación de calidad general.
- Riesgo de alucinación: no cuantificado; los modelos de ~27 mil millones de parámetros presentan tasas de alucinación no despreciables en tareas factuales.
- Idiomas soportados no documentados; la evaluación se limita a CoT en inglés, por lo que el rendimiento en castellano es desconocido.
- Configuración multi-turno delicada: requiere `--no-reasoning-preserve` si el cliente no reenvía `reasoning_content`, o `--reasoning-preserve` si lo hace. Una configuración incorrecta degrada la cadena de pensamiento.
- La fecha de creación del repositorio (2026-12-11) es posterior a la fecha actual de consulta, lo que puede indicar metadatos inconsistentes o un modelo de fecha futura; verificar antes de confiar en él.
- El modelo base es a su vez una variante abliterated de un modelo no identificado con precisión (etiqueta `qwen3.5`), sin model card pública verificable en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HeXis-YS/Prentis-EQ-2-abliterated-GGUF
- Modelo base: https://huggingface.co/HeXis-YS/Prentis-EQ-2-abliterated
- Receta de cuantización de referencia: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
