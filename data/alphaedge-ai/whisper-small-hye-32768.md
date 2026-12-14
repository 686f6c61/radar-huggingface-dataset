# alphaedge-ai/whisper-small-hye-32768

## Resumen

`whisper-small-hye-32768` es una versión podada (trimmed) de `openai/whisper-small`, desarrollada por alphaedge-ai, especializada en armenio (`hy`) mediante reducción del vocabulario. El modelo conserva la arquitectura encoder-decoder transformer original de Whisper, pero reduce el vocabulario de 51.865 a 32.768 tokens, lo que se traduce en un 36,82% menos de entradas en la matriz de embeddings y un 6,07% menos de parámetros totales (de 241.734.912 a 227.068.416).

La poda se realizó con el método de trimming documentado por Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes para el armenio. El resultado es un modelo de reconocimiento automático del habla (ASR) con una huella de memoria menor, pensado para despliegues en entornos con recursos limitados y para el idioma armenio específicamente.

Es relevante porque demuestra una técnica práctica de compresión de modelos ASR sin reentrenamiento completo, manteniendo la licencia Apache 2.0 y la compatibilidad con la librería `transformers`. El repositorio ocupa 0,5 GB y el modelo es compatible con endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer, seq2seq ASR) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada en la model card) |
| Idiomas soportados | armenio (`hy`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un encoder-decoder transformer con atención completa, entrenado originalmente por OpenAI con supervisión débil a gran escala (paper arXiv:2212.04356). Whisper procesa audio a 16 kHz y genera transcripciones mediante decodificación autoregresiva con tokens especiales de idioma y tarea.

La innovación de esta variante es la reducción del vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para seleccionar los 32.768 tokens más relevantes para el armenio, eliminando el resto de las 51.865 entradas originales. Esto reduce el tamaño de la matriz de embeddings y de la capa de salida, con una disminución del 6,07% en parámetros totales. No se indica en la información disponible si hubo fine-tuning adicional tras la poda ni datos sobre RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en armenio, con transcripción de audio a texto.
- Soporte de la tarea `transcribe` y parámetros de idioma (`language: "armenian"`) mediante `generate_kwargs`.
- Integración con el pipeline `automatic-speech-recognition` de `transformers`.
- Procesamiento de audio a 16 kHz (requisito de Whisper).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Capacidad multilingüe limitada: al haberse eliminado tokens de otros idiomas, el rendimiento fuera del armenio puede degradarse.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción estándar de Whisper.

## Casos de uso

- Transcripción de audio en armenio para medios de comunicación: el modelo convierte grabaciones de entrevistas o programas en texto, aprovechando su especialización en `hy` y su menor huella de memoria frente al modelo original.
- Subtitulado automático de vídeo en armenio: se puede integrar en pipelines de postproducción para generar subtítulos con el pipeline de `transformers` y el parámetro `task: "transcribe"`.
- Atención al cliente en armenio: transcripción de llamadas o mensajes de voz para su posterior análisis o enrutamiento, con un modelo más ligero que el original.
- Archivado y búsqueda de contenido oral: digitalización de grabaciones históricas o institucionales en armenio para indexación y búsqueda textual.
- Despliegue en entornos con recursos limitados: al reducir parámetros y vocabulario, el modelo es adecuado para servidores modestos o dispositivos edge donde el Whisper-small original resultaría más pesado.
- Investigación en ASR de bajos recursos: sirve como punto de partida para experimentos de poda de vocabulario en otros idiomas, replicando el método de trimming con el dataset `lbourdois/fineweb-2-trimming`.
- Integración en aplicaciones de accesibilidad: transcripción en tiempo casi real de voz a texto en armenio para usuarios con discapacidad auditiva, usando el pipeline de `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 227 millones de parámetros en safetensors (repo de 0,5 GB), la inferencia en fp32 requiere aproximadamente 0,9 GB de VRAM, y en fp16 alrededor de 0,45 GB (estimación basada en el tamaño de parámetros, no en datos publicados).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU consumer: sí, por el tamaño del modelo (227 M de parámetros), aunque no se especifican requisitos oficiales.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers`; compatibilidad con endpoints de inferencia. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-hye-32768 | 227.068.416 | no disponible (audio 30 s) | armenio (`hy`) | apache-2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | no disponible (audio 30 s) | multilingüe | apache-2.0 | Hugging Face |
| openai/whisper-tiny | no disponible en la información | no disponible (audio 30 s) | multilingüe | apache-2.0 | Hugging Face |

El modelo comparado principal es `openai/whisper-small`, del que deriva: reduce el vocabulario un 36,82% y los parámetros un 6,07%, a cambio de perder cobertura multilingüe fuera del armenio. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en armenio; al eliminar tokens de otros idiomas, su rendimiento en lenguas distintas del armenio puede degradarse notablemente.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de audio con ruido o silencio.
- No se han publicado benchmarks que confirmen que el rendimiento en armenio iguala al del modelo original, aunque la model card afirma que "debería comportarse de forma similar".
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `openai/whisper-small`.
- El modelo requiere audio remuestreado a 16 kHz; no procesar a esa frecuencia puede afectar la calidad de la transcripción.
- No se documentan datos sobre sesgos específicos del idioma armenio ni sobre el impacto de la poda en acentos o dialectos.
- El número de descargas (31) y likes (0) es bajo, lo que sugiere poca validación comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-hye-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
