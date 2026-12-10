# jssaluja/fb-mms-1b-punjabi-ccer-train-113953-epochs-15-test-1569

## Resumen

El modelo `jssaluja/fb-mms-1b-punjabi-ccer-train-113953-epochs-15-test-1569` es un ajuste fino (fine-tuning) del modelo multilingüe de reconocimiento automático del habla `facebook/mms-1b-all` de Meta, especializado en transcripción de punyabí (código ISO `pan`). Lo publica el usuario `jssaluja` en Hugging Face y su finalidad es la transcripción de audio en punyabí sobre un corpus privado de 113.953 muestras de entrenamiento y 1.569 de test.

El modelo conserva la arquitectura wav2vec2 de la familia MMS, con cerca de 965 millones de parámetros totales (964.734.403 según safetensors), y se distribuye en formato safetensors con un peso de repositorio de 3,9 GB. Se ha entrenado durante 15 épocas con AdamW, learning rate 0,001, batch de 16 y precisión mixta nativa (AMP), según los hiperparámetros documentados en la model card.

Es relevante porque los recursos ASR de calidad para punyabí son escasos y este ajuste ofrece métricas concretas sobre un conjunto de evaluación: WER de 0,3182, CER de 0,0813, MER de 0,3137 y WIL de 0,5094. La licencia es `cc-by-nc-4.0`, por lo que no admite uso comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (familia MMS, `facebook/mms-1b-all`) |
| Parametros totales | 964.734.403 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada determinada por la configuración del procesador wav2vec2) |
| Tipos de cuantizacion | no disponible (solo se documentan pesos safetensors en fp32/fp16) |
| Idiomas soportados | punyabí (`pan`) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors |
| Libreria | transformers (4.51.3) |
| Framework de entrenamiento | PyTorch 2.6.0+cu124, Datasets 3.6.0, Tokenizers 0.21.4 |
| Pipeline | automatic-speech-recognition |
| Tarea | ASR (reconocimiento automático del habla) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/mms-1b-all`, un checkpoint wav2vec2 de aproximadamente mil millones de parámetros entrenado por Meta sobre habla multilingüe. La arquitectura es un codificador convolucional de extracción de características seguido de un transformer de contexto con adaptadores por idioma en la familia MMS; en este ajuste se ha especializado el modelo para punyabí mediante fine-tuning supervisado sobre audio privado.

El entrenamiento se realizó durante 15 épocas (106.830 pasos, 7.122 pasos por época), con learning rate 0,001, optimizador AdamW (`betas=(0.9, 0.999)`, `epsilon=1e-08`), scheduler lineal, batch de entrenamiento 16, batch de evaluación 8, semilla 42 y AMP nativo. La pérdida de validación desciende de 0,3874 en la época 1 a 0,2574 en la época 14, y se mantiene en ese valor en la época 15, lo que indica convergencia y ausencia de sobreajuste apreciable en las métricas de validación. No se documentan datos sobre composición del corpus, horas de audio, ni si hubo aumento de datos o técnicas de regularización adicionales.

## Capacidades

- Reconocimiento automático del habla en punyabí a partir de audio en formato compatible con el procesador wav2vec2.
- Transcripción a nivel de carácter y de palabra, con métricas de error publicadas (WER, CER, MER, WIL, NCER, CCER).
- Manejo de habla continua: el WIL de 0,5094 y el MER de 0,3137 indican que el modelo reconoce parcialmente los límites de palabra, aunque con margen de mejora.
- No soporta tool calling ni function calling (es un modelo ASR, no un LLM).
- No soporta razonamiento multi-paso ni agentes.
- Capacidad multilingüe: limitada al punyabí en este ajuste, aunque el modelo base es multilingüe.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones y entrevistas en punyabí: el modelo puede convertir audio de conversaciones en texto con un WER de referencia del 31,8 %, adecuado para borradores que luego se revisan manualmente.
- Subtitulado automático de vídeo en punyabí: con un CER del 8,13 %, la salida es suficientemente legible para generar subtítulos preliminares que un editor humano corrige.
- Indexación y búsqueda de archivos de audio: transcribir un archivo de grabaciones en punyabí para permitir búsqueda por texto sobre el contenido hablado.
- Investigación lingüística y corpus de habla: generar transcripciones a escala para análisis fonético y léxico en punyabí, dado el bajo CER del modelo.
- Atención al cliente en centros de llamadas en punyabí: transcripción de grabaciones para control de calidad y análisis de sentimiento, siempre que el uso sea no comercial por la licencia.
- Evaluación comparativa de ASR para lenguas de bajos recursos: servir como línea base reproducible con métricas publicadas para comparar con otros ajustes de MMS o Whisper en punyabí.
- Accesibilidad: generación de transcripciones en directo para personas con discapacidad auditiva en contextos de habla punyabí, con revisión humana por el nivel de WER.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el conjunto de evaluación (1.569 muestras de test):

| Metrica | Valor |
|---|---|
| Loss (validacion) | 0,2574 |
| WER | 0,3182 |
| WIL | 0,5094 |
| MER | 0,3137 |
| CER | 0,0813 |
| NCER | 0,0337 |
| CCER | 0,0873 |

Evolución de las métricas principales durante el entrenamiento (épocas seleccionadas):

| Epoca | WER | CER | MER | WIL | Validation loss |
|---|---|---|---|---|---|
| 1 | 0,4623 | 0,1204 | 0,4406 | 0,6687 | 0,3874 |
| 5 | 0,3563 | 0,0912 | 0,3505 | 0,5571 | 0,2813 |
| 10 | 0,3307 | 0,0846 | 0,3263 | 0,5269 | 0,2674 |
| 14 | 0,3182 | 0,0813 | 0,3137 | 0,5094 | 0,2574 |
| 15 | 0,3182 | 0,0813 | 0,3137 | 0,5094 | 0,2574 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,9 GB solo para pesos, más activaciones; en la práctica se recomienda al menos 6-8 GB de VRAM.
- VRAM estimada en fp16: alrededor de 2 GB para pesos, con margen adicional para el procesador de audio y el batch.
- GPU recomendadas: NVIDIA A100, H100 o L40S para throughput alto; RTX 4090, RTX 3090 o RTX A6000 para inferencia en un solo dispositivo.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 o superiores; también en GPUs con 8 GB si se usa fp16 y batches pequeños.
- Opciones de despliegue: transformers con pipeline `automatic-speech-recognition`, TGI (Text Generation Inference no aplica a ASR; usar servidores de inferencia compatibles con transformers), vLLM no soporta wav2vec2 de forma nativa, llama.cpp no soporta este modelo; alternativas prácticas son un servidor FastAPI con transformers o Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | WER punyabi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jssaluja/fb-mms-1b-punjabi-ccer-train-113953-epochs-15-test-1569 | 964,7 M | audio wav2vec2 | 0,3182 (test propio) | cc-by-nc-4.0 | Hugging Face |
| facebook/mms-1b-all | ~1 B | audio wav2vec2 | no disponible | CC-BY-NC 4.0 | Hugging Face |
| openai/whisper-large-v3 | 1,55 B | audio 30 s | no disponible | MIT | Hugging Face |
| openai/whisper-small | 244 M | audio 30 s | no disponible | MIT | Hugging Face |

No se dispone de resultados de WER en punyabí para los modelos comparados en la información proporcionada, por lo que la comparación numérica directa no es posible.

## Limitaciones y advertencias

- Licencia `cc-by-nc-4.0`: prohíbe el uso comercial sin autorización expresa; cualquier despliegue en producción con fines lucrativos requiere licencia adicional.
- WER del 31,8 % en el conjunto de test: nivel alto para producción sin revisión humana; el modelo es más adecuado para borradores o tareas asistidas.
- WIL del 50,9 %: la segmentación de palabras es débil, lo que afecta a la legibilidad de transcripciones largas.
- Corpus de entrenamiento privado y no documentado: no se conocen la composición, el dominio (conversacional, lectura, noticias) ni la distribución de hablantes, lo que limita la evaluación de generalización.
- Sesgos potenciales: al entrenarse sobre datos privados sin documentar, puede haber sesgos de género, edad, dialecto o acento no identificados.
- Riesgo de alucinación: en ASR, el modelo puede generar palabras plausibles en segmentos de audio ruidoso o con habla solapada.
- Idiomas: solo se declara punyabí (`pan`); no se garantiza comportamiento correcto en otros idiomas aunque el modelo base sea multilingüe.
- Sin métricas de benchmarks en el model-index (`results: []`): las cifras provienen de la model card y no de una evaluación independiente.
- Modelo con 10 descargas y 0 likes: sin validación por parte de la comunidad; se recomienda evaluar en el dominio objetivo antes de usarlo.
- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"), lo que reduce la trazabilidad del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/fb-mms-1b-punjabi-ccer-train-113953-epochs-15-test-1569
- Modelo base: https://huggingface.co/facebook/mms-1b-all
- Paper de MMS (Meta): https://arxiv.org/abs/2305.13516
- Repositorio de MMS en GitHub: https://github.com/facebookresearch/fairseq/tree/main/examples/mms
- Documentación de wav2vec2 en transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
- Leaderboard de ASR en Hugging Face: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
