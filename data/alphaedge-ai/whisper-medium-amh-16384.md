# alphaedge-ai/whisper-medium-amh-16384

## Resumen

`whisper-medium-amh-16384` es una versión podada (*trimmed*) del modelo `openai/whisper-medium` de OpenAI, especializada en reconocimiento automático del habla (ASR) para amárico (`am`). La desarrolla el usuario `alphaedge-ai` aplicando la técnica de *vocabulary trimming* documentada por Hugging Face: se reduce el vocabulario del tokenizador de 51.865 a 16.384 tokens, conservando únicamente los tokens relevantes para el amárico y eliminando el resto. El resultado es un modelo un 4,76 % más pequeño en parámetros (727.525.376 frente a 763.857.920) y con una huella de memoria notablemente menor, manteniendo la arquitectura y los pesos del modelo original.

La reducción del vocabulario se realizó minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Al tratarse de un podado del vocabulario, el modelo conserva la arquitectura encoder-decoder Transformer de Whisper y la mayor parte de su comportamiento, pero pierde capacidad para otros idiomas cuyos tokens fueron eliminados. Es relevante para despliegues de ASR en amárico con restricciones de memoria, aunque su adopción es todavía muy baja (25 descargas, 0 likes) y no cuenta con benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder Transformer) |
| Parametros totales | 727.525.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | am (amárico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-medium`: un Transformer encoder-decoder con 24 capas de encoder y 24 de decoder, entrenado originalmente por OpenAI sobre 680.000 horas de audio débilmente supervisado (paper arXiv:2212.04356). La innovación de esta versión no está en el entrenamiento, sino en el podado del vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens más frecuentes en amárico, y se recortó el vocabulario de 51.865 a 16.384 tokens (reducción del 68,41 %). Los pesos del modelo se ajustaron en consecuencia, pasando de 763.857.920 a 727.525.376 parámetros.

No se ha realizado un reentrenamiento completo ni fine-tuning adicional documentado; el modelo es una versión cuantizada/podada del original (`base_model_relation: quantized`). La ventana de audio de Whisper es de 30 segundos por segmento, con muestreo a 16 kHz.

## Capacidades

- Reconocimiento automático del habla (transcripción) en amárico.
- Traducción de audio a texto dentro del pipeline de Whisper (tarea `transcribe` configurada en el ejemplo de uso).
- Procesamiento de audio a 16 kHz mediante `AutoProcessor` y `pipeline` de `transformers`.
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción estándar de Whisper.
- Capacidad multilingüe limitada: el podado elimina tokens de otros idiomas, por lo que el rendimiento fuera del amárico puede degradarse.

## Casos de uso

- Transcripción de audio en amárico para servicios de subtitulado: el modelo puede generar subtítulos a partir de grabaciones de hasta 30 segundos por segmento, con una huella de memoria reducida respecto al Whisper-medium original.
- Atención al cliente en amárico: integración en pipelines de ASR para transcribir llamadas o mensajes de voz y alimentar sistemas de respuesta automatizada.
- Archivado y búsqueda de contenido audiovisual en amárico: transcripción masiva de grabaciones para indexación y búsqueda textual.
- Aplicaciones móviles o de borde con recursos limitados: al reducir el vocabulario un 68,41 %, el modelo ocupa menos memoria y es más viable en dispositivos con restricciones de VRAM/RAM.
- Investigación lingüística en amárico: generación de corpus transcritos para estudios de fonética, morfología o análisis de discurso.
- Accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en contextos de habla amárica.
- Integración en pipelines de CI/CD de datos: transcripción automatizada de entrevistas o reuniones en amárico para su posterior análisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 727.525.376 parámetros; en fp32 (≈2,9 GB) y en fp16/bf16 (≈1,5 GB). La cuantización a 8 bits o 4 bits reduciría aún más el consumo, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son adecuadas. Cabe en GPU de consumo.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), potencialmente `vLLM`/`TGI` no documentados para ASR; `llama.cpp`/`Ollama` no aplican a Whisper de forma estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-medium-amh-16384` | 727.525.376 | no disponible (30 s audio) | am | apache-2.0 | Hugging Face |
| `openai/whisper-medium` | 763.857.920 | no disponible (30 s audio) | multilingüe | apache-2.0 | Hugging Face |
| `openai/whisper-small` | no disponible en la información | no disponible (30 s audio) | multilingüe | apache-2.0 | Hugging Face |

La ventaja de esta versión frente a `openai/whisper-medium` es su menor tamaño (4,76 % menos parámetros) y vocabulario reducido (68,41 % menos tokens), lo que reduce la memoria; la desventaja es la pérdida de capacidad multilingüe.

## Limitaciones y advertencias

- El podado del vocabulario elimina tokens de otros idiomas; el rendimiento fuera del amárico puede ser deficiente.
- No hay benchmarks publicados que validen la calidad de transcripción en amárico frente al modelo original.
- Riesgo de alucinación propio de los modelos Whisper en segmentos de audio ambiguos o con ruido.
- La ventana de audio está limitada a 30 segundos por segmento; audios más largos requieren segmentación.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base de OpenAI.
- Adopción muy baja (25 descargas, 0 likes) y sin validación comunitaria; se recomienda evaluar antes de usar en producción.
- El modelo está marcado como `region:eu`, lo que puede implicar consideraciones de despliegue en la UE no detalladas.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-amh-16384
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Whisper: https://arxiv.org/abs/2212.04356
