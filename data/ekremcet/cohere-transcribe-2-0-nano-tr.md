# ekremcet/cohere-transcribe-2.0-nano-tr

## Resumen

Cohere Transcribe 2.0 Nano TR es un ajuste fino (fine-tune) de reconocimiento automático del habla (ASR) en turco, desarrollado por ekremcet sobre el modelo base CohereLabs/cohere-transcribe-2.0-nano. El modelo resuelve un problema concreto: el modelo base fue preentrenado en 14 idiomas sin incluir el turco, lo que producía un WER del 103,51 % en FLEURS-TR en modo zero-shot (salida prácticamente inutilizable). El ajuste fino completo en bfloat16 reduce ese WER al 13,46 % en decodificación greedy y al 13,02 % con beam search de 4.

La arquitectura es un encoder FastConformer de 24 capas con un decoder GQA de 4 capas, con 455.985.527 parámetros totales (~912 MB en bfloat16). El modelo ocupa un espacio muy reducido, lo que permite inferencia en menos de 1,5 GB de VRAM en GPU y velocidades de 37x a 55x tiempo real en GPU y de 6x a 11x en CPU. Está orientado a transcripción telefónica y entornos ruidosos, con soporte nativo de puntuación, mayúsculas y números.

Su relevancia actual radica en que cubre un hueco de idioma en la familia Cohere Transcribe con una licencia permisiva (Apache 2.0) y un coste computacional muy bajo, lo que lo hace apto para despliegues en producción de transcripción en turco sin necesidad de infraestructura pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder de 24 capas) + decoder GQA de 4 capas |
| Parametros totales | 455.985.527 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 (nativo); no se documentan otras cuantizaciones |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, CohereAsrV2Processor) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Cohere ASR v2: un encoder FastConformer de 24 capas y un decoder con atención de query agrupada (GQA) de 4 capas. El modelo base fue preentrenado en 14 idiomas sin turco, pero su tokenizer reservaba el token `<|tr|>` (id=186) con fallback de bytes UTF-8 sin pérdida, lo que permitió el ajuste fino directo. El entrenamiento se realizó con ajuste fino completo en bfloat16 sobre más de 540.000 enunciados en turco.

El conjunto de entrenamiento combina habla leída limpia, habla espontánea, dígitos y nombres, simulación de telefonía a 8 kHz con codificación μ-law, ruido de fondo real con SNR entre 3 y 22 dB, negativos de silencio/ruido para evitar alucinaciones y SpecAugment. Se actualizó el `chat_template.jinja` para registrar `'tr'` de forma nativa, de modo que `processor.apply_transcription_request(audio=wav, language="tr")` y `language=None` funcionan directamente. El modelo predice puntuación, mayúsculas, apóstrofos y números, con soporte para los modos `verbatim` y `clean`.

## Capacidades

- Reconocimiento automático del habla en turco con salida puntuada y con mayúsculas.
- Soporte nativo de `language="tr"` y `language=None` en el procesador CohereAsrV2.
- Modos de transcripción `verbatim` y `clean`.
- Robusto frente a telefonía (8 kHz, μ-law) y ruido de fondo (SNR 3-22 dB).
- Prevención de alucinaciones en silencio y ruido mediante negativos de entrenamiento.
- Compatibilidad directa con `transformers >= 5.27` y `AutoModelForSpeechSeq2Seq`.
- No dispone de capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de llamadas telefónicas: el modelo está entrenado específicamente con simulación de telefonía a 8 kHz y μ-law, por lo que es adecuado para centros de contacto y sistemas de atención al cliente que necesiten transcribir llamadas en turco con calidad consistente.
- Subtitulado y transcripción de contenido audiovisual en turco: la salida con puntuación y mayúsculas reduce el postprocesado necesario para generar subtítulos o actas de reuniones.
- Sistemas de voz a texto en producción de bajo coste: con menos de 1,5 GB de VRAM y velocidades de 37x-55x tiempo real en GPU, puede desplegarse en instancias modestas o incluso en CPU (6x-11x tiempo real) para servicios de transcripción por lotes.
- Análisis de grabaciones en entornos ruidosos: el entrenamiento con ruido real (SNR 3-22 dB) lo hace apto para transcripción de audio capturado en campo, call centers o dispositivos móviles.
- Pipelines de accesibilidad: generación de transcripciones en tiempo real para personas con discapacidad auditiva en contenidos en turco, aprovechando la baja latencia del modelo.
- Procesamiento de archivos históricos o archivísticos en turco: la robustez frente a ruido y la capacidad de manejar habla espontánea permiten transcribir grabaciones de calidad variable.
- Integración en aplicaciones móviles o edge: el tamaño reducido (~912 MB en bf16) y la licencia Apache 2.0 facilitan su inclusión en productos comerciales con requisitos de privacidad que exijan inferencia local.

## Benchmarks y rendimiento

Resultados publicados en FLEURS-TR test (n=715), WER/CER normalizados en minúsculas y sin puntuación:

| Modelo | Decodificación | WER ↓ | CER ↓ |
|---|---|---:|---:|
| CohereLabs/cohere-transcribe-2.0-nano (zero-shot) | Greedy | 103,51 % | 81,99 % |
| ekremcet/cohere-transcribe-2.0-nano-tr | Greedy | 13,46 % | 4,14 % |
| ekremcet/cohere-transcribe-2.0-nano-tr | Beam (num_beams=4) | 13,02 % | 3,90 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1,5 GB en GPU con bfloat16.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM; el modelo cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores, así como en A100, H100 o L4 para despliegues de mayor volumen.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con 2 GB o más de VRAM.
- Opciones de despliegue: `transformers >= 5.27` con `AutoModelForSpeechSeq2Seq`; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (son motores orientados a LLM, no a ASR).
- Latencia y throughput estimados: 37x-55x tiempo real en GPU y 6x-11x tiempo real en CPU moderna con fp32, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | WER FLEURS-TR |
|---|---|---|---|---|
| ekremcet/cohere-transcribe-2.0-nano-tr | 456 M | Turco | Apache 2.0 | 13,02 % (beam=4) |
| CohereLabs/cohere-transcribe-2.0-nano | 456 M | 14 (sin turco) | Apache 2.0 | 103,51 % (zero-shot) |
| Whisper large-v3 (referencia de la categoría) | ~1.550 M | Multilingüe | MIT | No disponible en la información proporcionada |

La comparativa con Whisper large-v3 se incluye como referencia de categoría, pero no se dispone de su WER en FLEURS-TR en la información proporcionada. El modelo base de Cohere es el único comparable directo con datos publicados, y la mejora en turco es de aproximadamente 90 puntos porcentuales de WER.

## Limitaciones y advertencias

- El modelo solo soporta turco; no es multilingüe y no debe usarse para otros idiomas.
- El WER del 13 % en FLEURS-TR indica que aún hay margen de error en habla limpia; en condiciones más adversas el error puede aumentar.
- No se documentan sesgos específicos, pero al estar entrenado con datos de habla turca puede presentar sesgos dialectales o de registro (por ejemplo, peor rendimiento en acentos regionales poco representados).
- Riesgo de alucinación mitigado con negativos de silencio/ruido, pero no eliminado; conviene validar en producción con audio real.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, heredada del modelo base.
- Requiere `transformers >= 5.27`; versiones anteriores no son compatibles con el procesador CohereAsrV2.
- No se documentan cuantizaciones alternativas (GGUF, int8, etc.), lo que limita el despliegue en entornos sin soporte de bfloat16.
- La longitud de contexto no está documentada; para audios largos será necesario segmentar.

## Enlaces

- Hugging Face: https://huggingface.co/ekremcet/cohere-transcribe-2.0-nano-tr
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Muestras de audio: https://huggingface.co/ekremcet/cohere-transcribe-2.0-nano-tr/resolve/main/samples/sample_1.wav (y sample_2.wav, sample_3.wav)
