# IteraCompute/Voxtral-Mini-4B-Realtime-2602-MXFP4

## Resumen

Voxtral-Mini-4B-Realtime-2602-MXFP4 es una cuantización de pesos en formato MXFP4 (perfil `compressed-tensors`, W4A4/W4A16) del modelo multimodal `mistralai/Voxtral-Mini-4B-Realtime-2602` de Mistral AI, publicada por IteraCompute. El modelo base es un modelo de voz y lenguaje en tiempo real de tipo any-to-any, orientado a reconocimiento automático de voz y comprensión de audio con generación de texto, con unos 4.000 millones de parámetros según la nomenclatura del modelo.

La aportación de esta versión es la reducción de huella de memoria: el artefacto pasa de 8,25 GiB (8,86 GB) en BF16 a 4,11 GiB (4,42 GB), un -50,2 %, con 182 matrices lineales cuantizadas a MXFP4 (1,50 GiB empaquetados) y 2,61 GiB de módulos sensibles (embeddings, proyecciones de salida, normas de atención y FFN, y la condicional AdaRMSNorm) preservados en BF16/FP32. El objetivo declarado es ejecutar el modelo en una única GPU de consumo de 8-12 GB.

Es relevante porque, según la model card, no existían versiones previas en NVFP4, MXFP4 ni FP8 del modelo upstream, y porque el formato `compressed-tensors` es compatible con vLLM, lo que facilita el despliegue en servidores de inferencia de voz en streaming.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `voxtral_realtime` de Mistral AI (modelo multimodal de audio y texto); detalles internos de capas no disponibles |
| Parámetros totales | Aproximadamente 4.000 millones según el nombre del modelo; recuento no verificado |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP4 (OCP MXFP4, perfiles W4A4 y W4A16) mediante `compressed-tensors`; módulos sensibles en BF16/FP32 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo upstream) |
| Formato de pesos | `safetensors`, 1 shard, con metadatos `compressed-tensors`; librería `transformers` |

Datos adicionales del artefacto: tamaño del repositorio 4,4 GB; 4,11 GiB (4,42 GB) medidos; 182 matrices lineales cuantizadas a MXFP4; SQNR medio de reconstrucción de pesos de 19,031 dB (mínimo 18,90 dB, equivalente a un RMSE del 11,18 %); revisiones de integridad mediante `SHA256SUMS` y comprobación de cero valores NaN/Inf.

## Arquitectura y entrenamiento

El modelo upstream pertenece a la familia `voxtral_realtime` de Mistral AI, un modelo de audio y texto en tiempo real con etiqueta de pipeline `any-to-any`. La model card de esta cuantización no detalla la arquitectura interna de capas, el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; esos datos deben consultarse en la ficha del modelo base `mistralai/Voxtral-Mini-4B-Realtime-2602`.

La innovación técnica de esta versión es la cuantización consciente de la arquitectura: en lugar de aplicar MXFP4 de forma uniforme, se protegen en precisión nativa BF16/FP32 los módulos con mayor impacto en la calidad audio. En concreto, la condicional AdaRMSNorm (`ada_rms_norm_t_cond`), las normas de atención y FFN, los embeddings y las proyecciones de salida, que suman 2,61 GiB. Solo las 182 matrices lineales restantes se convierten a MXFP4. La verificación se limitó a SQNR por tensor en reconstrucción offline, integridad estructural y ausencia de NaN/Inf; no se realizó una evaluación de precisión por tareas. El modelo base se fija a la revisión `8160ae27f7475eb76809dc4ac296817a05fc60e8`.

## Capacidades

- Reconocimiento automático de voz (ASR) y comprensión de audio en tiempo real, con procesamiento en streaming según la etiqueta `realtime`.
- Modelo any-to-any: entrada de audio y salida de texto dentro de un pipeline multimodal.
- Generación de texto asociada a la entrada de audio, orientada a casos de voz conversacional.
- Idiomas: inglés y chino, según los metadatos del repositorio.
- Cuantización MXFP4 compatible con vLLM a través de `compressed-tensors`, orientada a despliegue con baja memoria.
- Compatibilidad declarada con `transformers` y con endpoints de inferencia (`endpoints_compatible`).

## Casos de uso

- Transcripción en tiempo real de reuniones y llamadas: el modelo está etiquetado como `realtime` y `speech`, por lo que admite alimentar audio en streaming y obtener texto incremental, apto para actas y subtitulado con baja latencia de memoria en una GPU de 8-12 GB.
- Asistente de voz local en escritorio: al ocupar 4,11 GiB en MXFP4, cabe en una GPU de consumo junto con un asistente tipo chat, lo que permite transcripción y respuesta sin depender de la nube.
- Atención al cliente telefónica: transcripción y comprensión de turnos de audio en inglés o chino, integrada en un servidor vLLM con `compressed-tensors` para atender varias sesiones con un solo acelerador.
- Moderación y análisis de audio en plataformas de contenido: procesar flujos de audio para detectar contenido relevante y generar transcripciones anotadas, reduciendo los requisitos de VRAM respecto al modelo BF16.
- Subtitulado y accesibilidad: generación de subtítulos en vivo para vídeo y eventos, con el modelo ejecutándose en una GPU de consumo en lugar de un nodo de datacenter.
- Pipelines de voz para agentes: usar el modelo como etapa de ASR y comprensión de audio dentro de un agente mayor, aprovechando la compatibilidad con `transformers` y con endpoints compatibles para encadenar llamadas.
- Evaluación y desarrollo en estaciones de trabajo: investigadores que quieran reproducir pruebas con el modelo de 4B en una única RTX 4090 o GPU de 12 GB sin necesidad de hardware de 24-80 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` del autor declara una entrada con la lista `results` vacía, por lo que no existen métricas de tareas (MMLU, HumanEval, GSM8K, WER, etc.) que se puedan reportar.

La única métrica disponible es la de reconstrucción de pesos: SQNR medio de 19,031 dB (mínimo 18,90 dB, RMSE equivalente del 11,18 %) sobre las 182 matrices cuantizadas a MXFP4.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,11 GiB de pesos en MXFP4; con caché KV y overhead de runtime, el objetivo declarado por el autor es una única GPU de consumo de 8-12 GB. No se desglosa el consumo de memoria de la caché KV ni de los búferes de audio.
- GPU recomendadas: el autor indica explícitamente tarjetas de consumo de 8-12 GB; no se publican recomendaciones para A100, H100 ni otras GPUs de datacenter.
- Cabe en GPU de consumo: sí, en el rango de 8-12 GB según el objetivo declarado; el tamaño de contexto no está disponible, por lo que la escalabilidad de la caché KV en esas tarjetas no se puede calcular.
- Opciones de despliegue: vLLM mediante `compressed-tensors` (compatibilidad declarada); `transformers` con los pesos en `safetensors`. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card indica únicamente que se debe ejecutar la evaluación downstream en el hardware objetivo antes de desplegar en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Voxtral-Mini-4B-Realtime-2602-MXFP4 | ~4B (no verificado) | No disponible | Sin benchmarks publicados; SQNR 19,031 dB | Apache-2.0 | Hugging Face, `transformers`, vLLM |
| mistralai/Voxtral-Mini-4B-Realtime-2602 (BF16) | ~4B (no verificado) | No disponible | Sin datos en la información disponible | Apache-2.0 | Hugging Face, ~1,62 millones de descargas/mes y 1.065 likes según la model card |
| IteraCompute/Voxtral-Mini-4B-Realtime-2602-NVFP4 | ~4B (no verificado) | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se han encontrado en la información proporcionada modelos comparables de otros autores de la misma categoría (ASR en tiempo real de ~4B). La única comparación directa disponible es entre las variantes del propio modelo: BF16 (8,25 GiB) frente a MXFP4 (4,11 GiB).

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta ningún análisis de sesgos en la información disponible; al estar limitado a inglés y chino, no cubre otras lenguas.
- Riesgo de alucinación y de errores de transcripción: la cuantización MXFP4 introduce un error de reconstrucción con SQNR medio de 19,031 dB (RMSE equivalente del 11,18 %), que puede degradar la precisión en tareas de ASR. El autor no reporta métricas de calidad por tareas y recomienda evaluar en el hardware objetivo antes de producción.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible; los idiomas soportados son únicamente inglés y chino.
- Restricciones de licencia: Apache-2.0 heredada del modelo upstream, lo que permite uso comercial con atribución; el autor no añade restricciones adicionales en la model card.
- Caveats de producción: la model card incluye estado "no verificado" en los metadatos de parámetros; no se ofrecen garantías de rendimiento ni cifras de latencia. Además, parte del contenido del repositorio es material comercial de IteraCompute (API de pago con un 8 % de recargo no reembolsable de servicio de pago y una aplicación de escritorio), no características técnicas del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Voxtral-Mini-4B-Realtime-2602-MXFP4
- Modelo upstream: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Variante NVFP4: https://huggingface.co/IteraCompute/Voxtral-Mini-4B-Realtime-2602-NVFP4
- Perfil de Hugging Face de IteraCompute: https://huggingface.co/IteraCompute
- Repositorio `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- Plataforma API de IteraCompute: https://iteracompute.com/models/
- IteraBot (aplicación de escritorio): https://iteracompute.com/harness/ y https://apps.microsoft.com/detail/9MT45W3LQC6N
- Documentación de API: https://iteracompute.com/docs.html
