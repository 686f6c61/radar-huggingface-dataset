# alphaedge-ai/whisper-medium-pol-16384

## Resumen

`whisper-medium-pol-16384` es una versión recortada (trimmed) de `openai/whisper-medium` especializada en polaco, publicada por alphaedge-ai. Aplica la técnica de trimming de vocabulario descrita por Hugging Face: se reduce el vocabulario del tokenizador de 51.865 a 16.384 tokens eliminando los tokens poco frecuentes en polaco, lo que reduce el número de parámetros del modelo en un 4,76 % (de 763.857.920 a 727.525.376 parámetros) y disminuye la huella de memoria.

El modelo mantiene la arquitectura Whisper original (encoder-decoder transformer para reconocimiento automático del habla) y está pensado para transcripción de audio en polaco con un coste de memoria menor que el modelo base. La selección de tokens se realizó minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

Es relevante porque muestra una vía práctica de compresión de modelos ASR sin reentrenamiento completo: el recorte del vocabulario reduce el tamaño del embedding y de la cabeza de salida, manteniendo un rendimiento esperado similar al original en el idioma objetivo, a costa de degradar el rendimiento en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para ASR) |
| Parametros totales | 727.525.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | pl (polaco) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales: tamaño del repositorio 1,5 GB; vocabulario reducido de 51.865 a 16.384 tokens (reducción del 68,41 %); modelo base `openai/whisper-medium`; relación con el base: quantized/trimmed.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI: un encoder y un decoder transformer entrenados para tareas de reconocimiento automático del habla y traducción, con entrada de audio remuestreada a 16 kHz y ventanas de 30 segundos. No se ha reentrenado desde cero: es un derivado del checkpoint `openai/whisper-medium` al que se le ha aplicado trimming de vocabulario.

El proceso de trimming consiste en identificar los tokens del vocabulario más relevantes para el polaco minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, eliminar el resto y recortar en consecuencia las matrices de embedding y de proyección de salida. El resultado reduce el vocabulario un 68,41 % y los parámetros totales un 4,76 %. No se documentan etapas adicionales de fine-tuning, RLHF ni DPO en la información disponible.

## Capacidades

- Reconocimiento automático del habla (ASR) en polaco a partir de audio a 16 kHz.
- Transcripción de audio con ventanas de hasta 30 segundos por segmento, según el diseño de Whisper.
- Tarea de transcripción configurable mediante `generate_kwargs` (`language: polish`, `task: transcribe`).
- Integración con la librería `transformers` mediante `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y el pipeline `automatic-speech-recognition`.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas en polaco: el modelo procesa audio en segmentos de 30 segundos y genera texto en polaco, con una huella de memoria menor que el Whisper medium completo, adecuado para despliegues con recursos limitados.
- Subtitulado automático de vídeo en polaco: se puede encadenar el pipeline ASR con un generador de subtítulos (SRT/VTT) para producir transcripciones con marcas temporales.
- Atención al cliente con voz en polaco: integrado en un pipeline de telefonía o VoIP, transcribe las intervenciones del usuario para alimentar un sistema de respuesta o de análisis posterior.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de grabaciones en polaco para indexar y permitir búsqueda por texto sobre el archivo.
- Generación de actas y resúmenes: la transcripción sirve de entrada a un LLM posterior que resume o extrae acciones; el modelo ASR se encarga solo de la conversión voz-texto.
- Investigación en ASR de bajos recursos: sirve como punto de partida para estudiar el efecto del trimming de vocabulario en el rendimiento de Whisper sobre un idioma concreto.
- Despliegue en entornos con memoria restringida: al reducir el vocabulario y el número de parámetros, es una opción para inferencia en GPU de gama media o en CPU con cuantización posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,9 GB solo para pesos (727,5 M de parámetros); en fp16/bf16 alrededor de 1,5 GB, más overhead de activaciones y del pipeline.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas según el volumen de concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más en fp16; en CPU es viable con cuantización.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de inferencia del Hub; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (Whisper no es un modelo de texto estándar para esos servidores).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-medium-pol-16384 | 727.525.376 | 16.384 | pl | apache-2.0 | Versión trimmed de whisper-medium |
| openai/whisper-medium | 763.857.920 | 51.865 | multilingüe | apache-2.0 | Modelo base original |
| openai/whisper-small | no disponible en la información | no disponible | multilingüe | apache-2.0 | Alternativa de menor tamaño de la familia Whisper |

La comparativa se limita a la familia Whisper; no se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en polaco; el rendimiento en otros idiomas puede degradarse notablemente, ya que esos tokens ya no existen en el vocabulario.
- No se han publicado métricas (WER, etc.) que confirmen que el rendimiento en polaco sea equivalente al del modelo base; la model card afirma que "debería" comportarse de forma similar, sin datos que lo respalden.
- Riesgo de alucinación propio de Whisper en audio ruidoso, silencioso o con música de fondo.
- La ventana de audio está limitada a 30 segundos por segmento, según el diseño de Whisper; audios más largos requieren segmentación previa.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia.
- El modelo tiene muy pocas descargas (33) y ningún like en el momento de la consulta; no hay evidencia comunitaria de validación en producción.
- No se documentan cuantizaciones publicadas ni soporte para servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-pol-16384
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
