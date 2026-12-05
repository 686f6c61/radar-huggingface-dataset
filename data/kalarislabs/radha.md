# Kalarislabs/Radha

## Resumen

Radha (Radha-STT v1, `Kalarislabs/Radha`) es un modelo de reconocimiento automático del habla (ASR) desarrollado por Kalaris Labs como un ajuste fino del modelo base `Qwen/Qwen3-ASR-0.6B` de Alibaba. Se distribuye bajo licencia Apache 2.0 y está orientado a un despliegue que abarca desde CPUs de borde hasta GPUs de estación de trabajo y servidores en la nube, con especial énfasis en inglés, hindi y habla espontánea con mezcla de idiomas (hinglish) e idiomas indic.

El modelo se encuentra en estado de pre-lanzamiento: la model card indica explícitamente que los pesos definitivos y los resultados de evaluación se publicarán cuando finalice el pipeline de entrenamiento (SFT multi-tarea, post-entrenamiento con RL tipo GSPO/Entity-GRPO y destilación on-policy desde un profesor de 1.7B). Por tanto, las cifras de rendimiento del modelo ajustado aún no están disponibles y los únicos datos publicados corresponden a los modelos base y profesor de Qwen.

Su relevancia radica en la propuesta de un ASR ligero (0.6B parámetros, ~1.88 GB en BF16) con doble modo de salida (transcripción literal palabra a palabra y dictado limpio), sesgo contextual mediante hotwords y exportaciones cuantizadas a GGUF, ONNX INT8 y MLX para ejecución en CPU. La familia Qwen3-ASR base cubre aproximadamente 52 idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer ASR (heredada de Qwen3-ASR-0.6B); detalles internos no disponibles |
| Parámetros totales | 0.6B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, FP8, GGUF Q4_K_M, GGUF Q8_0, ONNX INT8, MLX (Apple Silicon) |
| Idiomas soportados | ~52 idiomas en el modelo base (incluye inglés, hindi, inglés indio e idiomas indic regionales); tags de la ficha: en, hi, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers), GGUF, ONNX, MLX |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `Qwen/Qwen3-ASR-0.6B` (Apache 2.0, ~52 idiomas) y se entrena en tres etapas según la model card. La primera es un SFT multi-tarea con ajuste completo de parámetros en BF16 mediante `ms-swift`, sobre habla indic espontánea, hinglish con ruido, dominios ingleses del Open ASR Leaderboard (AMI, VoxPopuli, LoquaciousSet, LibriSpeech), objetivos emparejados Plus (verbatim palabra a palabra) y Clean (dictado estilo Wispr-Flow), un 45% de prompting con hotwords contextuales con un 50% de distractores difíciles y un 5% de negativos de silencio.

La segunda etapa es post-entrenamiento con RL usando `ms-swift` y `vLLM`: GSPO a nivel de secuencia (con `--rlhf_type grpo --importance_sampling_level sequence`) optimizando una recompensa compuesta sobre WER normalizado por escritura, Entity-GRPO (recall de hotwords menos penalización por falsos positivos), fidelidad acústica (supresión de bucles, inserciones y alucinaciones en silencio) y UX de dictado. La tercera etapa es destilación on-policy (OPD) desde el profesor `Qwen/Qwen3-ASR-1.7B` sobre dominios de WER alto (Earnings-22, AMI, LibriSpeech-other y acentos indic con ruido). El pipeline incorpora una puerta de paridad de cuantización que exige una desviación relativa de SN-WER ≤ 5% frente a BF16 en particiones de validación idénticas.

## Capacidades

- Reconocimiento automático del habla multilingüe (inglés, hindi e idiomas indic, con soporte de hinglish).
- Doble modo de salida: transcripción literal palabra a palabra (Plus) y dictado limpio (Clean).
- Sesgo contextual mediante hotwords, con entrenamiento específico para recall de entidades y penalización de falsos positivos.
- Supresión de alucinaciones en silencio y de bucles/inserciones, entrenada explícitamente como parte de la recompensa.
- Ejecución en CPU de borde mediante GGUF y llama.cpp con streaming por chunks y VAD (Silero-VAD).
- Despliegue en GPU con vLLM en BF16 y FP8.
- Soporte de Apple Silicon vía MLX.
- No se documentan capacidades de visión, audio más allá de ASR, tool calling ni razonamiento multi-paso.

## Casos de uso

- Dictado de texto en aplicaciones de escritorio y móviles: el modo Clean está entrenado para producir transcripciones limpias estilo Wispr-Flow, adecuadas para inserción directa en editores.
- Transcripción verbatim para subtitulado y actas: el modo Plus preserva disfluencias y palabras exactas, útil en subtitulado, análisis de entrevistas y documentación legal.
- ASR en dispositivos de borde sin GPU: las exportaciones GGUF Q4_K_M (~400–450 MB) y ONNX INT8 permiten ejecución en CPUs modernas con llama.cpp y VAD por chunks, sin depender de la nube.
- Reconocimiento de habla hinglish e indic en atención al cliente: el ajuste sobre habla indic espontánea y hinglish con ruido lo hace adecuado para centros de contacto en India y diáspora.
- Biasing contextual en dominios con vocabulario cerrado: el prompting con hotwords y Entity-GRPO permiten mejorar el recall de nombres propios, productos o términos técnicos en transcripciones de reuniones y soporte.
- Transcripción de reuniones y audio largo en servidores: despliegue con vLLM en BF16/FP8 para throughput en GPUs de estación de trabajo y nube.
- Preprocesado de datos de voz para pipelines de ML: generación de transcripciones a escala con cuantización controlada por la puerta de paridad SN-WER.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo ajustado en la información disponible. La model card incluye únicamente cifras de los modelos base y profesor, además de un objetivo de precisión declarado:

| Modelo | Parámetros (BF16) | Licencia | Idiomas | Open ASR Avg WER (7 sets) | Notas |
|---|---|---|---|---|---|
| `Qwen/Qwen3-ASR-0.6B` (base) | 0.6B (~1.88 GB) | Apache 2.0 | 52 | 5.16% (publicado) | Checkpoint de partida |
| `Qwen/Qwen3-ASR-1.7B` (profesor) | 1.7B (~4.70 GB) | Apache 2.0 | 52 | 4.43% (publicado) | Profesor de la etapa 3 |
| `Underdog-Bark-3.0-Pro` (referencia) | 0.6B (~1.25 GB) | CC-BY-NC-4.0 | Solo inglés | 4.29% (publicado) | Objetivo de precisión |
| `Kalarislabs/Radha` v1 (objetivo) | 0.6B | Apache 2.0 | 52 + hinglish/indic | Pendiente de entrenamiento | Objetivo: <4.29% WER y <2.95% DisfluencySpeech verbatim |

## Requisitos de hardware

- VRAM estimada en BF16: ~1.88 GB de pesos (más overhead de activaciones y KV cache); FP8 reduce aproximadamente a la mitad el peso de los pesos.
- GPU recomendadas para servidor: A100, H100 y GPUs de estación de trabajo con vLLM en BF16/FP8.
- Consumer GPU: el tamaño de 0.6B permite ejecución en GPUs de consumo con holgura; no se especifican modelos concretos en la información disponible.
- CPU de borde: GGUF Q4_K_M (~400–450 MB) y Q8_0 (~700–850 MB) vía llama.cpp/ggml con Silero-VAD para streaming por chunks; ONNX INT8 como alternativa.
- Apple Silicon: exportación MLX.
- Despliegue: vLLM (BF16/FP8), llama.cpp, ONNX Runtime, MLX; TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Kalarislabs/Radha` v1 | 0.6B | No disponible | 52 + hinglish/indic | Pendiente | Apache 2.0 | Pre-lanzamiento (sin pesos publicados) |
| `Qwen/Qwen3-ASR-0.6B` | 0.6B | No disponible | 52 | 5.16% WER medio (7 sets) | Apache 2.0 | Publicado |
| `Qwen/Qwen3-ASR-1.7B` | 1.7B | No disponible | 52 | 4.43% WER medio (7 sets) | Apache 2.0 | Publicado |
| `Underdog-Bark-3.0-Pro` | 0.6B | No disponible | Solo inglés | 4.29% WER medio (7 sets) | CC-BY-NC-4.0 | Publicado |

## Limitaciones y advertencias

- Estado de pre-lanzamiento: los pesos y resultados de evaluación del modelo ajustado aún no están publicados; la model card indica que se publicarán tras completar el pipeline de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base, puede reproducir sesgos acústicos y lingüísticos del corpus de entrenamiento.
- Riesgo de alucinación: el pipeline incluye supresión de alucinaciones en silencio, pero persiste el riesgo inherente de inserciones y bucles en audio ruidoso.
- Cobertura de idiomas: el foco está en inglés, hindi, hinglish e indic; el rendimiento en otras lenguas de los 52 idiomas del modelo base no está verificado tras el ajuste.
- Licencia Apache 2.0: permite uso comercial, pero las exportaciones cuantizadas deben respetar la puerta de paridad SN-WER ≤ 5% frente a BF16 declarada por el autor.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kalarislabs/Radha
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
