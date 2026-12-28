# maternion/Muse-Glimmer-1.5-30B-IQ4R-QAD-Radiance

## Resumen

Muse Glimmer 1.5 30B IQ4R QAD para Radiance es una conversión comunitaria cuantizada del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por el usuario `maternion` en Hugging Face. Se trata de un contenedor único en formato `.rad` orientado al runtime Radiance, construido a partir de la versión INT4 QAD del modelo base y con el asistente DFlash2 integrado para decodificación especulativa. El pipeline declarado es `image-text-to-text`, por lo que cubre tareas de visión y lenguaje.

El modelo resuelve el problema de ejecutar un modelo multimodal de aproximadamente 30.000 millones de parámetros en hardware con VRAM limitada, especialmente GPUs AMD, mediante cuantización de baja precisión con rotación FWHT y cuantización consciente de cuantización (QAD). El contenedor recomendado, `Muse-Glimmer-1.5-30B-IQ4R-QAD.rad`, ocupa 18,93 GiB y emplea 4,75 bits por peso en el tronco del modelo de lenguaje, con una divergencia KL media de 0,006003 frente a la referencia IQ8R.

Es relevante ahora porque el autor ha corregido el 28/12/2026 un problema de metadatos que afectaba al tool calling (faltaba `<|eot|>` como token de fin de turno), y porque existen tres contenedores con distintos compromisos de calidad y tamaño: IQ4R (recomendado), IQ5R (mayor calidad, 21,97 GiB) e IQ8R (referencia casi sin pérdida, 34,04 GiB). No es un lanzamiento oficial de Meta, sino una conversión independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión + modelo de lenguaje); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 30.000 millones (según el nombre del modelo; desglose exacto no disponible) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4R (4,75 bpw en LM, trellis computado U4/U5, K/V en U5, U6 en salidas de atención de capas 48-51, embedding asimétrico U6, visión int8, cabeza GPTQ int8); IQ5R (U5 capas 0-26, U6 capas 27-51, visión int8); IQ8R (códigos i8, grupo 256, rotación FWHT, visión BF16) |
| Idiomas soportados | No disponibles en la metadata; la evaluación incluye documentos multilingües |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (formato propietario de Radiance); derivado de GGUF `UD-Q4_K_XL` de Unsloth |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original (número de capas, tipo de atención, dimensiones ocultas), más allá de que se trata de un modelo multimodal de aproximadamente 30.000 millones de parámetros con torre de visión y con un asistente DFlash2 integrado para decodificación especulativa. El modelo base `meta-models/Muse-Glimmer-1.5-30B-INT4` fue entrenado con cuantización consciente de cuantización (QAD) con pesos empaquetados en 4 bits y tamaño de grupo 256, lo que significa que sus pesos ya están adaptados a la baja precisión y difieren de la distribución del modelo BF16 original.

La conversión a Radiance parte de un GGUF dinámico `UD-Q4_K_XL` de Unsloth generado a partir del checkpoint INT4 QAD, con correcciones de diseño propias de Radiance. El contenedor IQ4R usa un tronco trellis computado con bandas U4/U5, todas las K/V en U5, salidas de atención en U6 en las capas 48-51, embedding de tokens asimétrico en U6, torre de visión en int8 y cabeza GPTQ en int8. El IQ5R emplea trellis computado U5 en las capas 0-26 y U6 en las 27-51, con `tcq=16` y rotación FWHT de 128 elementos, y ejecuciones trellis de 512 filas en `ffn_gate_up` y `ffn_down`. La evaluación de calidad se realizó sobre 38.639 posiciones de siguiente token en 149 documentos reservados, con prefill i8 en KV, sin decodificación especulativa y sin medios.

## Capacidades

- Generación de texto y razonamiento en modo conversacional multimodal (imagen y texto como entrada).
- Comprensión de imágenes e integración de texto e imagen en la misma conversación.
- Tool calling en estilo OpenAI y seguimiento de resultados de herramientas, verificado tras la corrección de los contenedores del 27/12/2026.
- Decodificación especulativa mediante el asistente DFlash2 integrado, con cabeza de borrador de 2 bits en IQ8R.
- Plantilla de chat parcheada y conjunto completo de tokens de fin de turno (`<|eot|>`).
- Capacidad multilingüe, con documentos multilingües incluidos en la evaluación de fidelidad.
- Capacidades de código, matemáticas y JSON de function calling (fuentes evaluadas: `code`, `math`, `hermes-fc-json`).
- No se menciona soporte de audio ni de otras modalidades fuera de imagen y texto.

## Casos de uso

- **Atención al cliente multimodal**: el modelo puede procesar capturas de pantalla o fotografías enviadas por el usuario junto con texto, manteniendo conversaciones multi-turno con tool calling para consultar sistemas internos.
- **Análisis documental con imágenes**: extracción y resumen de información de documentos escaneados o gráficos, aprovechando la torre de visión int8 y la generación de texto.
- **Asistentes de código en IDE**: con tool calling verificado y evaluación específica en la fuente `code` (98,44 % de acuerdo top-1 en IQ4R), puede emplearse para autocompletado, explicación y edición de código dentro de flujos de desarrollo.
- **Automatización de function calling**: pipelines que generan y encadenan llamadas a herramientas en formato JSON OpenAI, con una fidelidad del 96,76 % de acuerdo top-1 en la fuente `hermes-fc-json`.
- **Resolución y asistencia matemática**: con un acuerdo top-1 del 98,43 % en la fuente `math` para IQ4R, adecuado para explicaciones paso a paso y comprobaciones simbólicas integradas en sistemas educativos o de análisis.
- **Despliegue en GPUs AMD con VRAM limitada**: el contenedor IQ4R de 18,93 GiB permite ejecutar un modelo de 30B en hardware que no podría alojar el BF16 ni el IQ8R de 34,04 GiB.
- **Generación especulativa de baja latencia**: el asistente DFlash2 integrado acelera la generación en producción sin servicios externos de borrador.
- **Procesamiento multilingüe**: con un acuerdo top-1 del 96,23 % en IQ4R y 97,83 % en IQ5R sobre la fuente multilingüe, apto para aplicaciones en varios idiomas dentro de los límites de la evaluación realizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card aporta métricas de fidelidad de cuantización (divergencia KL y perplejidad) frente a la referencia IQ8R, no resultados de tareas como MMLU o HumanEval.

| Métrica | IQ8R (referencia) | IQ4R | IQ5R |
|---|---:|---:|---:|
| Mean KLD | 0 | 0,006003 | 0,003413 |
| Median KLD | 0 | 0,001137 | 0,000549 |
| p90 KLD | 0 | 0,012488 | 0,006617 |
| p95 KLD | 0 | 0,022168 | 0,012731 |
| p99 KLD | 0 | 0,070968 | 0,043545 |
| p99,9 KLD | 0 | 0,2969 | 0,1935 |
| p99,99 KLD | 0 | 1,4774 | 0,8785 |
| Max KLD | 0 | 2,3380 | 1,1498 |
| Acuerdo top-1 | 100 % | 97,187 % | 97,855 % |
| Perplejidad | 6,1954 | 6,2094 (x1,0023) | 6,2017 (x1,0010) |

Por fuente para IQ4R (acuerdo top-1): `code` 98,44 %, `hermes-fc-json` 96,76 %, `math` 98,43 %, `multilingual` 96,23 %, `prose` 96,30 %. El autor advierte que la cola agrupada puede subestimar la divergencia sobre el vocabulario completo y que estas cifras describen únicamente el conjunto de evaluación y no miden precisión en tareas.

## Requisitos de hardware

- **VRAM estimada**: IQ4R 18,93 GiB; IQ5R 21,97 GiB; IQ8R 34,04 GiB. Cabe añadir la memoria de la ventana KV y de la torre de visión; no se proporcionan cifras concretas de VRAM total para inferencia.
- **GPUs recomendadas**: el autor orienta explícitamente la conversión a hardware AMD (etiqueta `amd`), sin especificar modelos. No se indican GPU concretas como A100, H100 o RTX 4090.
- **Consumer GPU**: con 18,93 GiB, IQ4R no cabe en GPUs de 16 GB o menos; requiere al menos una GPU de 24 GB, y el autor menciona la opción de descarga a memoria del host (offload) para IQ5R en sistemas con más VRAM o con offload.
- **Despliegue**: runtime Radiance (librería `radiance`), con utilidades como `rad-info` y el script `patch-rad-eot.py`; los contenedores `.rad` no son compatibles con vLLM, llama.cpp, Ollama ni TGI, que usan GGUF o safetensors. El nombre del repositorio indica 212,3 GB, por lo que la descarga completa del repositorio es considerablemente mayor que un único contenedor.
- **Latencia y rendimiento**: no disponibles. El contenedor integra decodificación especulativa con DFlash2, pero no se publican cifras de throughput ni latencia.

## Comparativa con modelos similares

| Modelo / variante | Tamaño | Contexto | Calidad respecto a referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B IQ4R (QAD) | 18,93 GiB, 4,75 bpw LM | No disponible | KLD media 0,006003; top-1 97,187 % | Apache 2.0 | Hugging Face, formato `.rad` |
| Muse Glimmer 1.5 30B IQ5R (QAD) | 21,97 GiB | No disponible | KLD media 0,003413; top-1 97,855 % | Apache 2.0 | Hugging Face, formato `.rad` |
| Muse Glimmer 1.5 30B IQ8R (QAD) | 34,04 GiB | No disponible | Referencia (KLD 0) | Apache 2.0 | Hugging Face, formato `.rad` |
| Muse Glimmer 1.5 30B INT4 (Meta) | No disponible | No disponible | Origen del QAD; distribución de pesos distinta del BF16 | No disponible en la información | Modelo base referenciado |
| Muse Glimmer 1.5 30B BF16 (Meta) | No disponible | No disponible | Modelo original, sin QAD | No disponible en la información | Modelo base referenciado |

No se dispone de datos de modelos comparables de otros autores (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria independiente, no un lanzamiento de Meta; no cuenta con soporte oficial del fabricante.
- Las métricas de calidad son de fidelidad de cuantización (KLD, perplejidad) y no de precisión en tareas; no hay datos de MMLU, HumanEval, GSM8K u otros.
- La evaluación se realizó con prefill i8, sin decodificación especulativa y sin medios; por tanto, no caracteriza el comportamiento real con imágenes ni con el asistente DFlash2 activo.
- La cola agrupada de la evaluación puede subestimar la divergencia sobre el vocabulario completo.
- Contenedores anteriores al 27/12/2026 tienen un fallo de metadatos que provoca repetición de llamadas a herramientas; es necesario redescargar o aplicar `patch-rad-eot.py`.
- IQ4R es un contenedor renombrado: hasta el 28/12/2026 el archivo llamado IQ4R era en realidad el IQ5R, por lo que hay riesgo de confusión con descargas antiguas; conviene comprobar el tamaño y el nombre del archivo.
- Licencia Apache 2.0 para el contenedor; no se indican restricciones adicionales, pero el uso comercial debe verificar también las condiciones del modelo base de Meta.
- Idioma: no se publica la lista de idiomas soportados; la evaluación multilingüe es limitada (7.850 posiciones, con el acuerdo top-1 más bajo del conjunto en IQ4R).
- No se dispone de longitud de contexto documentada, sesgos conocidos ni tasas de alucinación medidas.
- El formato `.rad` limita el despliegue al runtime Radiance, lo que reduce la portabilidad frente a GGUF o safetensors.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maternion/Muse-Glimmer-1.5-30B-IQ4R-QAD-Radiance
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Modelo base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo BF16 original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
