# ekremcet/cohere-transcribe-2.0-nano-tr

## Resumen

`ekremcet/cohere-transcribe-2.0-nano-tr` es un ajuste fino (fine-tune) de reconocimiento automático del habla (ASR) para turco, construido sobre el modelo `CohereLabs/cohere-transcribe-2.0-nano` de Cohere Labs. El modelo base, de 456 millones de parámetros, combina un codificador FastConformer de 24 capas con un decodificador GQA de 4 capas, y fue preentrenado en 14 idiomas sin incluir el turco. Este fine-tune, desarrollado por el usuario ekremcet, cubre ese hueco: reduce el WER en el conjunto sellado `FLEURS-TR test` de un 103,51 % (cero-shot) a un 13,46 % en decodificación greedy y un 13,02 % con beam search de 4.

El modelo resuelve un problema concreto: disponer de transcripción de voz en turco de calidad, con puntuación, mayúsculas y números, en un paquete compacto (unos 912 MB en bfloat16) que cabe en tarjetas gráficas de consumo y funciona en tiempo real tanto en GPU (37×–55× tiempo real) como en CPU (6×–11× tiempo real). Es relevante para desarrolladores que necesiten ASR en turco para telefonía, atención al cliente o transcripción de contenido, sin depender de APIs propietarias.

La licencia Apache 2.0, heredada del modelo base, y la compatibilidad directa con `transformers` (procesador `CohereAsrV2Processor`) facilitan su integración en producción. El modelo se entrenó sobre más de 540 000 enunciados en turco que combinan habla leída, habla espontánea, dígitos y nombres, simulación de telefonía a 8 kHz con compresión μ-law, ruido real (SNR 3–22 dB) y negativos anti-alucinación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder de 24 capas) + decoder GQA (4 capas) |
| Parametros totales | 455.985.527 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la informacion) |
| Tipos de cuantizacion | bfloat16 en el repositorio; fp32 en CPU segun la model card; otras cuantizaciones no disponibles |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del base `cohere-transcribe-2.0-nano`: un codificador FastConformer de 24 capas que procesa el audio y un decodificador autorregresivo de 4 capas con atención de consultas agrupadas (GQA). El tokenizador del modelo base reserva el token `<|tr|>` (id=186) con respaldo de bytes UTF-8 sin pérdida, lo que permitió el ajuste fino aunque el turco no estuviera entre los 14 idiomas de preentrenamiento. El fine-tune se realizó con actualización completa de parámetros en bfloat16.

El entrenamiento utilizó más de 540 000 enunciados en turco con una composición deliberadamente heterogénea: habla leída limpia, habla espontánea, secuencias de dígitos y nombres propios, simulación de telefonía a 8 kHz de ancho de banda con compresión μ-law, ruido de fondo real con relaciones señal-ruido entre 3 y 22 dB, ejemplos negativos de silencio y ruido para mitigar alucinaciones, y aumentación de datos con SpecAugment. El modelo también se actualizó para registrar `'tr'` de forma nativa en `chat_template.jinja`, de modo que `apply_transcription_request` funciona tanto con `language="tr"` como con `language=None`. La model card no detalla el uso de RLHF o DPO, ni el número exacto de tokens de audio procesados.

## Capacidades

- Transcripción de voz en turco con mayúsculas, apóstrofos, números y puntuación natural (modo `<|pnc|>`).
- Dos modos de transcripción: `verbatim` (literal) y `clean` (limpio).
- Robustez ante telefonía y entornos ruidosos: entrenado con simulación a 8 kHz, μ-law y ruido real de 3 a 22 dB de SNR.
- Mitigación de alucinaciones en silencio o ruido mediante ejemplos negativos de entrenamiento.
- Compatibilidad directa con `transformers` (versión 5.27 o superior) a través de `AutoProcessor` y `AutoModelForSpeechSeq2Seq`.
- Decodificación greedy (más rápida) o beam search con `num_beams=4` (mayor precisión).
- Inferencia eficiente: menos de 1,5 GB de VRAM en GPU y velocidad 6×–11× tiempo real en CPU moderna con fp32.
- No se documentan capacidades de traducción, diarización de hablantes ni detección de idioma.

## Casos de uso

- Transcripción de llamadas de atención al cliente: el modelo está entrenado con simulación de telefonía a 8 kHz y μ-law, por lo que puede procesar audio telefónico real y devolver transcripciones con puntuación listas para análisis o registro.
- Subtitulado de contenido audiovisual en turco: con una velocidad de 37×–55× tiempo real en GPU, puede transcribir vídeos largos en minutos y generar subtítulos con mayúsculas y puntuación correctas.
- Dictado y notas de voz: su tamaño compacto (912 MB en bf16) permite desplegarlo en portátiles con GPU de consumo para transcribir grabaciones personales o reuniones.
- Análisis de calidad en centros de llamadas: al ser robusto al ruido (SNR 3–22 dB), puede transcribir grabaciones con ruido de fondo para extraer métricas de conversación y cumplimiento.
- Procesamiento por lotes en CPU: con 6×–11× tiempo real en CPU, es viable transcribir archivos de audio en servidores sin GPU para pipelines de bajo coste.
- Transcripción de nombres y dígitos: el entrenamiento incluye secuencias de dígitos y nombres propios, útil para verificación de identidad o extracción de datos en formularios hablados.
- Integración en aplicaciones de accesibilidad: transcripción en tiempo real de conversaciones presenciales o llamadas para personas con discapacidad auditiva, gracias a su baja latencia en GPU.

## Benchmarks y rendimiento

Resultados sobre el conjunto sellado `FLEURS-TR test` (n=715), con WER y CER normalizados en minúsculas y sin puntuación:

| Modelo | Decodificacion | WER ↓ | CER ↓ |
|---|---|---:|---:|
| `CohereLabs/cohere-transcribe-2.0-nano` (cero-shot) | Greedy | 103,51 % | 81,99 % |
| `ekremcet/cohere-transcribe-2.0-nano-tr` | Greedy | 13,46 % | 4,14 % |
| `ekremcet/cohere-transcribe-2.0-nano-tr` | Beam (num_beams=4) | 13,02 % | 3,90 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, no aplicables a un modelo ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: menos de 1,5 GB en GPU con bfloat16 (el modelo pesa unos 912 MB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 4090, A100, H100 y GPUs de consumo modernas. No se especifican modelos concretos en la model card.
- Cabe en GPU de consumo: sí, dado su reducido tamaño (912 MB en bf16).
- Despliegue: `transformers` 5.27 o superior con `AutoProcessor` y `AutoModelForSpeechSeq2Seq`; la model card no menciona vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo ASR estos motores no son aplicables de forma estándar.
- Latencia y throughput: 37×–55× tiempo real en GPU y 6×–11× tiempo real en CPU moderna con fp32, según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER FLEURS-TR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ekremcet/cohere-transcribe-2.0-nano-tr` | 456 M | Turco | 13,02 % (beam=4) | Apache 2.0 | Hugging Face |
| `CohereLabs/cohere-transcribe-2.0-nano` | 456 M | 14 idiomas (sin turco) | 103,51 % (cero-shot) | Apache 2.0 | Hugging Face |
| Whisper (variantes) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos ASR en turco en la informacion proporcionada para establecer una comparativa más amplia.

## Limitaciones y advertencias

- El modelo solo soporta turco; no se documentan capacidades multilingües ni traducción.
- Riesgo de alucinación en silencios o ruido extremo, aunque se entrenó con negativos anti-alucinación para mitigarlo.
- El WER del 13 % en FLEURS-TR implica que aún hay errores notables en habla espontánea o con acentos no representados en el entrenamiento.
- No se documentan sesgos específicos de género, edad o dialecto; el rendimiento puede variar según la variedad de turco.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones del modelo original de Cohere Labs.
- Requiere `transformers` 5.27 o superior, lo que puede limitar su uso en entornos con versiones antiguas.
- No se especifica la ventana máxima de audio procesable, lo que puede afectar a la transcripción de audios muy largos sin segmentación previa.
- El modelo tiene pocas descargas (28) y ningún "like" en el momento de la consulta, por lo que su validación por la comunidad es aún limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekremcet/cohere-transcribe-2.0-nano-tr
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
