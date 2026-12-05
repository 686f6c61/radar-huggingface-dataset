# jssaluja/fb-mms-1b-sggs-ccer-train-196521-epochs-15-test-2246

## Resumen

El modelo `jssaluja/fb-mms-1b-sggs-ccer-train-196521-epochs-15-test-2246` es un ajuste fino (fine-tuning) del modelo multilingüe de reconocimiento automático de voz `facebook/mms-1b-all`, desarrollado por Meta AI. Lo publica el usuario jssaluja y está especializado en la transcripción de audio en idioma panyabí (código ISO `pan`), presumiblemente orientado a dominios concretos como recitación religiosa sij (los nombres de métricas "Paath Ncer" y "Kirtan Ncer" así lo sugieren). El modelo resuelve la tarea de ASR (automatic speech recognition) y se distribuye bajo licencia CC BY-NC 4.0, es decir, no permite uso comercial.

Arquitectónicamente se apoya en la familia Wav2Vec2-BERT / MMS de Meta, con 964,7 millones de parámetros totales y pesos en formato safetensors. El entrenamiento se realizó durante 15 épocas sobre un dataset no especificado en la model card (aparece como "None"), con un batch de 16, learning rate 1e-3, optimizador AdamW y precisión mixta nativa. El checkpoint final reporta un WER de 0,3453, un CER de 0,0948 y un CCER de 0,1037 sobre el conjunto de evaluación.

Su relevancia es acotada: se trata de un modelo de nicho, con muy pocas descargas (163) y sin likes, útil como referencia para quien necesite ASR en panyabí con un checkpoint ya entrenado, pero sin documentación sobre el corpus de entrenamiento ni validación externa más allá de las métricas del propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (familia MMS-1B de Meta), ajuste fino supervisado |
| Parámetros totales | 964.731.841 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada típica de MMS, no declarada) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32/fp16 según entrenamiento con AMP) |
| Idiomas soportados | panyabí (`pan`) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 3,9 GB |
| Modelo base | facebook/mms-1b-all |
| Librería | transformers 4.51.3 |
| Framework de entrenamiento | PyTorch 2.11.0+cu130, Datasets 3.6.0, Tokenizers 0.21.4 |
| Pipeline | automatic-speech-recognition |
| TensorBoard | sí (tag `tensorboard`) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/mms-1b-all`, un checkpoint de la familia Massively Multilingual Speech de Meta basado en Wav2Vec2 con adaptadores por idioma. El ajuste fino se realizó sobre la arquitectura completa (964,7 M de parámetros), no sobre un adaptador ligero, lo que explica el tamaño de 3,9 GB del repositorio. La entrada es audio en bruto y la salida es texto transcrito; no se documenta el uso de un decoder externo ni de un modelo de lenguaje acoplado.

El procedimiento de entrenamiento, según la model card, emplea 15 épocas, batch de 16, learning rate 1e-3 con scheduler lineal, AdamW (betas 0,9/0,999, epsilon 1e-8), semilla 42 y precisión mixta nativa (AMP). El dataset de entrenamiento no se identifica ("None dataset"). Las métricas de validación por época muestran una mejora monótona del WER desde 0,4761 en la época 1 hasta 0,3453 en la época 15, y del CER desde 0,1327 hasta 0,0948, sin señales claras de sobreajuste en la curva de validación. Se reportan además métricas desagregadas "Paath Ncer" y "Kirtan Ncer", lo que sugiere subconjuntos de evaluación correspondientes a recitación (paath) y canto devocional (kirtan), aunque no se detalla su composición.

No se documenta el número de tokens de audio, la composición del corpus, ni si hubo etapas de RLHF o DPO (no aplicables en ASR supervisado clásico). Tampoco se describe ninguna innovación técnica más allá del ajuste fino estándar con `Trainer` de Hugging Face.

## Capacidades

- Reconocimiento automático de voz (ASR) en panyabí, con salida de transcripción textual.
- Cálculo de métricas estándar de ASR: WER, WIL, MER, CER, NCER y CCER.
- Evaluación desagregada por subconjuntos (Paath y Kirtan), útil para auditar rendimiento en registros específicos.
- Compatible con `transformers` y con `endpoints_compatible`, por lo que puede desplegarse en Hugging Face Inference Endpoints.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente acústico-a-texto.
- No es multimodal: no procesa imagen ni texto como entrada, solo audio.
- Capacidades multilingües limitadas al panyabí en este checkpoint (el modelo base es multilingüe, pero el ajuste fino está orientado a `pan`).

## Casos de uso

- Transcripción de recitación religiosa sij (paath): el modelo se ha evaluado específicamente con la métrica "Paath Ncer" (0,0318 en la época final), lo que indica que está calibrado para este registro concreto y puede usarse para subtitular o indexar grabaciones devocionales.
- Transcripción de kirtan (canto devocional): la métrica "Kirtan Ncer" (0,1622) muestra un rendimiento notablemente peor que en paath, por lo que su uso en este dominio debe acompañarse de revisión humana o de un modelo de rescoring.
- Archivado y búsqueda de audio en panyabí: permite convertir grabaciones históricas o entrevistas a texto indexable, aunque con un WER de ~34,5 % requiere corrección posterior.
- Generación de subtítulos automáticos para vídeo en panyabí: utilizable en flujos no comerciales (licencia CC BY-NC 4.0), con revisión humana dada la tasa de error.
- Investigación en ASR de bajos recursos: sirve como baseline para comparar técnicas de adaptación sobre `mms-1b-all` en panyabí.
- Análisis lingüístico y corpus: alineación audio-texto para estudios fonéticos o sociolingüísticos, asumiendo el ruido del CER (~9,5 %).
- Prototipado en entornos de investigación con `transformers` o `Inference Endpoints`, dado el tamaño manejable (≈1 B parámetros) frente a modelos ASR más grandes.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de evaluación (época 15, checkpoint final):

| Métrica | Valor |
|---|---|
| Loss (validación) | 0,3655 |
| WER | 0,3453 |
| WIL | 0,5462 |
| MER | 0,3394 |
| CER | 0,0948 |
| NCER | 0,0508 |
| CCER | 0,1037 |
| Paath NCER | 0,0318 |
| Kirtan NCER | 0,1622 |

Evolución del WER y CER por época (extracto):

| Época | WER | CER | Validation loss |
|---|---|---|---|
| 1 | 0,4761 | 0,1327 | 0,4931 |
| 5 | 0,4014 | 0,1107 | 0,4158 |
| 10 | 0,3695 | 0,1012 | 0,3843 |
| 15 | 0,3453 | 0,0948 | 0,3655 |

El `model-index` de la model card está vacío (`results: []`), por lo que no hay comparación oficial con otros modelos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2 GB en fp16 (964,7 M parámetros × 2 bytes), ~4 GB en fp32.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para batch grande o baja latencia, A10G, L4, A100 o H100.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4070/4080/4090 y equivalentes.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), Hugging Face Inference Endpoints (tag `endpoints_compatible`), vLLM no aplica (no es un modelo de lenguaje), llama.cpp/Ollama no soportan Wav2Vec2 de forma nativa; TGI no está orientado a ASR.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia cualitativa, un modelo Wav2Vec2 de ~1 B parámetros procesa audio en tiempo real o más rápido en GPU moderna, pero no hay cifras declaradas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | WER panyabí | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jssaluja/fb-mms-1b-sggs-ccer-train-196521-epochs-15-test-2246 | 964,7 M | no disponible | 0,3453 (eval. propia) | CC BY-NC 4.0 | Hugging Face |
| facebook/mms-1b-all | ~1 B | ventana Wav2Vec2 estándar | no disponible (multilingüe, sin cifra por idioma en esta ficha) | CC BY-NC 4.0 | Hugging Face |
| Whisper large-v3 (OpenAI) | ~1,55 B | 30 s por ventana | no disponible para panyabí en esta ficha | MIT | Hugging Face / OpenAI |
| SeamlessM4T v2 (Meta) | ~2,3 B | variable | no disponible para panyabí en esta ficha | CC BY-NC 4.0 | Hugging Face |

La comparación es limitada: no hay cifras públicas de WER en panyabí para los alternativos en la información disponible, y el modelo aquí descrito no ha sido evaluado contra ellos en la propia model card.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial. Cualquier despliegue en producto o servicio de pago requiere autorización expresa del autor y de Meta como titular del modelo base.
- WER de 0,3453: aproximadamente uno de cada tres errores a nivel de palabra; insuficiente para producción sin revisión humana o post-procesado.
- Rendimiento muy desigual por subconjunto: Kirtan NCER (0,1622) es cinco veces peor que Paath NCER (0,0318); el modelo no es homogéneo en todos los registros del panyabí.
- Dataset de entrenamiento no documentado: imposible auditar sesgos, cobertura dialectal o posibles filtraciones entre train y test.
- Riesgo de alucinación en ASR: en segmentos con ruido, música o silencios largos, el modelo puede generar texto plausible pero incorrecto.
- Idiomas: solo panyabí; no se garantiza comportamiento en otros idiomas del modelo base.
- Sin métricas de robustez: no se reportan resultados con ruido de fondo, acentos regionales o audio telefónico.
- Modelo de nicho con 0 likes y 163 descargas: sin validación comunitaria independiente.
- Fecha de creación en la metadata (2026-11-26) posterior a la fecha actual, lo que sugiere un posible error de la plataforma o del autor; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/fb-mms-1b-sggs-ccer-train-196521-epochs-15-test-2246
- Modelo base: https://huggingface.co/facebook/mms-1b-all
- Paper de MMS (Meta AI): https://arxiv.org/abs/2305.13516
- Repositorio de MMS en GitHub: https://github.com/facebookresearch/fairseq/tree/main/examples/mms
- Documentación de Wav2Vec2 en transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
- Leaderboard de ASR de Hugging Face: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
