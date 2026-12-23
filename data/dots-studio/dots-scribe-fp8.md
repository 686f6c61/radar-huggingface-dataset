# dots-studio/dots.scribe-fp8

## Resumen

dots.scribe-fp8 es un modelo de reconocimiento automático del habla (ASR) con diarización de hablantes y atribución de hablante, desarrollado por dots studio. Está afinado a partir de Qwen/Qwen3-Omni-30B-A3B-Instruct y se distribuye en formato FP8 con licencia Apache 2.0. Su propuesta principal es el tratamiento de habla solapada en conversaciones multipartícipe (el clásico problema de "cóctel"), detectando y transcribiendo hablantes concurrentes en lugar de descartar interrupciones, y devolviendo quién habló, cuándo y qué dijo en un único objeto JSON válido según esquema.

El modelo se apoya en la arquitectura MoE del Thinker de Qwen3-Omni, con aproximadamente 31.700 millones de parámetros totales según los metadatos del Hub. La model card reporta un 91,90 % de recall de solapamiento sostenido y un 5,43 % de DER en el benchmark ciego CHiME-8 NOTSOFAR-1 (160 sesiones), además de un 84,57 % de recall de solapamiento en seis particiones de reuniones bilingües. El contexto declarado en el entrenamiento SFT es de 64K tokens, con un límite por defecto de 20 minutos de audio por petición en el modelo de 30B.

Es relevante ahora porque propone una alternativa end-to-end a los pipelines tradicionales de ASR más diarizador externo con ventanas deslizantes, y porque el ecosistema (checkpoint BF16, variante mini destilada de 1,7B, informe técnico y receta de audio largo) se ha publicado de forma coordinada en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3-Omni MoE Thinker), pipeline `qwen3_omni_moe` |
| Parametros totales | 31.719.205.488 (~31,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K tokens (contexto de entrenamiento SFT); 20 minutos de audio por petición por defecto en el modelo de 30B |
| Tipos de cuantizacion | FP8 (checkpoint publicado); existe checkpoint BF16 en `dots-studio/dots.scribe` |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con `transformers` y vLLM) |

## Arquitectura y entrenamiento

dots.scribe se construye sobre el Thinker de la arquitectura Qwen3-Omni MoE, un modelo multimodal de mezcla de expertos. El pipeline declarado en el Hub es `qwen3_omni_moe` y el checkpoint es un ajuste fino (`finetune`) del modelo base Qwen/Qwen3-Omni-30B-A3B-Instruct. El autor no detalla en la información disponible el número de expertos, la dimensión oculta ni la configuración exacta de atención.

El entrenamiento combina, según el informe técnico citado en la model card, alineamiento temporal decimal intercalado (TM2S), generación sintética de datos multipartícipe en pista dual, SFT con contexto de 64K y post-entrenamiento con GSPO-token. La evaluación cubre reuniones bilingües, CHiME-8 NOTSOFAR-1, conversaciones fuera de dominio y ASR de hablante único. La model card menciona además que la variante mini se destiló desde el modelo de 30B y se entrenó con el mismo enfoque de refuerzo.

## Capacidades

- Reconocimiento automático del habla (ASR) en chino e inglés, con salida de transcripción.
- Diarización de hablantes y ASR con atribución de hablante (speaker-attributed ASR) en un único paso.
- Detección y transcripción de habla solapada: 91,90 % de recall de solapamiento sostenido (métrica `SOR@0.6s`, solapamiento ≥600 ms con ≥50 % de cobertura) en CHiME-8 NOTSOFAR-1.
- Salida estructurada en JSON válido según esquema, además de formatos RTTM, SRT y VTT.
- Procesamiento de audio largo: 20 minutos por petición por defecto en el modelo de 30B, con receta experimental para audio de escala horaria.
- Compatibilidad con vLLM (v0.32.0 indicado en la model card) y con `transformers`.
- Sin ventanas deslizantes ni diarizador externo: el pipeline es end-to-end.
- Soporte de tool calling, agentes, visión o modo de razonamiento extendido: no disponible en la información proporcionada para este ajuste.

## Casos de uso

- Actas de reuniones multipartícipe: el modelo transcribe y atribuye cada intervención a su hablante en una sola pasada, con detección explícita de interrupciones y solapamientos, lo que permite generar actas con marcas de tiempo y hablante sin post-procesado de diarización.
- Subtitulado y transcripción de contenido audiovisual: la salida directa en SRT y VTT con marcas de hablante simplifica la generación de subtítulos para vídeo en inglés y chino.
- Análisis de grabaciones de atención al cliente: la combinación de ASR con atribución de hablante permite separar agente y cliente en llamadas, incluso cuando se pisan, y exportar a JSON para su ingestión en sistemas de analítica.
- Sistemas de búsqueda y recuperación sobre audio: la salida JSON con hablante, tiempo y texto facilita indexar transcripciones con metadatos y construir búsqueda por hablante o por intervalo temporal.
- Investigación en diálogo y solapamiento: el modelo sirve como referencia end-to-end para experimentos sobre detección de habla concurrente, con métricas publicadas (SOR, DER, tcp) que permiten comparación directa.
- Generación de conjuntos de datos etiquetados: el esquema JSON y los formatos RTTM permiten usar el modelo para preetiquetar audio y producir datos de entrenamiento para diarizadores o sistemas ASR propios.
- Cumplimiento y trazabilidad de reuniones: la salida con atribución de hablante y marcas de tiempo permite auditorías de quién dijo qué y cuándo en entornos con requisitos de registro.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado | Notas |
|---|---|---|
| CHiME-8 NOTSOFAR-1 (ciego, 160 sesiones) | 91,90 % SOR@0.6s | Recall de solapamiento sostenido (≥600 ms, ≥50 % cobertura) |
| CHiME-8 NOTSOFAR-1 | 5,43 % DER@0.25s | Error de diarización |
| CHiME-8 NOTSOFAR-1 | 23,25 % tcp@5s | Métrica de tiempo de cambio de hablante |
| 6 particiones de reuniones bilingües | 84,57 % recall de solapamiento | +21 a +67 puntos sobre modelos end-to-end competidores, según la model card |
| dots.scribe-mini (referencia de la familia) | 14,88 % cpWER/cpCER y 6,26 % DER | Promedio en seis particiones de reuniones; no corresponde al modelo de 30B |

No se han publicado en la información disponible resultados de benchmarks generales de texto (MMLU, HumanEval, GSM8K) para este ajuste.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 34,5 GB en FP8, por lo que la inferencia en FP8 requiere del orden de 35 GB de VRAM más overhead de activaciones y KV cache; el checkpoint BF16 equivalente necesitaría aproximadamente el doble.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para FP8 sin cuantización adicional; A100 40 GB o L40S 48 GB pueden requerir cuidado con el overhead de contexto largo.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) en FP8 sin cuantización adicional; no se dispone de datos de cuantizaciones GGUF para este checkpoint.
- Opciones de despliegue: vLLM (v0.32.0 indicado en la model card), `transformers`; no se mencionan Ollama, llama.cpp ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dots.scribe-fp8 | ~31,7B (MoE) | 64K tokens; 20 min de audio por defecto | ASR + diarización end-to-end con detección de solapamiento | Apache 2.0 | Hugging Face y HF Spaces |
| dots.scribe-mini | 1,7B (base Qwen3-ASR-1.7B) | Hasta 40 min de audio por defecto | Destilado del 30B, mismo enfoque | no disponible en la información | Hugging Face |
| MOSS | no disponible | no disponible | Comparado en los benchmarks de la familia | no disponible | no disponible |
| Nemotron 3.5 | no disponible | no disponible | Comparado en los benchmarks de la familia | no disponible | no disponible |

La model card menciona comparaciones frente a MOSS y Nemotron 3.5 en el contexto de la variante mini, pero no se detallan sus especificaciones en la información disponible.

## Limitaciones y advertencias

- Idiomas: solo chino e inglés; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinación en audio de baja calidad, ruido o hablantes no vistos en entrenamiento: no se publican tasas de error por condición acústica en la información disponible.
- Sesgos: no se documentan análisis de sesgo por acento, género o edad en la model card.
- Límite de audio: 20 minutos por petición por defecto en el modelo de 30B; la receta para audio de escala horaria es experimental y requiere comprobaciones de chunks incompletos y reconciliación de turnos en fronteras.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones heredadas del modelo base Qwen3-Omni-30B-A3B-Instruct.
- El checkpoint FP8 puede introducir pérdida de precisión frente al BF16; no se publican métricas comparativas FP8 frente a BF16 en la información disponible.
- Requiere infraestructura de GPU de gama alta (≈35 GB de VRAM en FP8); no es desplegable en GPUs de consumo sin cuantización adicional.
- Los benchmarks reportados son mayoritariamente de reuniones y dominios de habla solapada; el rendimiento en ASR de hablante único y fuera de dominio se evalúa en el informe técnico, pero no se detalla en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dots-studio/dots.scribe-fp8
- Checkpoint BF16: https://huggingface.co/dots-studio/dots.scribe
- Variante mini: https://huggingface.co/dots-studio/dots.scribe-mini
- Colección dots.scribe: https://huggingface.co/collections/dots-studio/dotsscribe
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/dots-studio/dots-scribe
- Demo interactiva (9 ejemplos): https://studio-dots-ai.github.io/dots.scribe/
- Repositorio GitHub: https://github.com/studio-dots-ai/dots.scribe
- Documentación de uso: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- Informe técnico (PDF): https://arxiv.org/pdf/2612.37240
- Sitio de dots studio: https://studio.dots.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
