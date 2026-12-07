# GetmanY1/wav2vec2-base-conformer-12l-fi-471k

## Resumen

wav2vec2-base-conformer-12l-fi-471k es un modelo de representación de voz (feature extraction) auto-supervisado para finlandés, desarrollado por Yaroslav Getman y colaboradores del grupo de investigación Aalto Speech (Universidad de Aalto) en el marco del trabajo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL". Sustituye el encoder Transformer estándar de wav2vec 2.0 por un encoder Conformer de 12 capas, manteniendo el mismo presupuesto de parámetros (96,7M) que los baselines Transformer de 12 capas.

El modelo se preentrena sobre 471.000 horas de habla finlandesa procedentes de archivos de radiodifusión (KUVI/KAVI), el corpus del Parlamento finlandés, VoxPopuli y Lahjoita puhetta. No incluye cabecera CTC ni tokenizer: es un extractor de representaciones que debe afinarse sobre voz transcrita para tareas de ASR.

Su relevancia radica en que demuestra que, a igualdad de parámetros, la arquitectura Conformer supera de forma consistente al Transformer en ASR finlandés, especialmente en dominios difíciles como voz broadcast real (KAVI) y Common Voice, con mejoras de WER de varios puntos porcentuales. Es un recurso de referencia para investigación en modelos fundacionales de voz en lenguas de bajos recursos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con encoder Conformer (fairseq) |
| Parámetros totales | 96.042.688 (~96,7M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; ventana de atención no especificada en la información) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32/fp16; el autor no documenta variantes GGUF/INT8) |
| Idiomas soportados | finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,8 GB); incluye además `fairseq/checkpoint.pt` original |

## Arquitectura y entrenamiento

El encoder es un Conformer de 12 capas con dimensión de modelo 576 y dimensión feed-forward 2048, que combina atención multi-cabeza con convoluciones (convolución depthwise) para capturar dependencias locales y globales en la señal de audio. La entrada es audio mono a 16 kHz con `do_normalize=False`. El modelo requiere `trust_remote_code=True` porque incluye código de modelado personalizado que reproduce el encoder de fairseq.

El preentrenamiento se realizó con 125.000 actualizaciones, tasa de aprendizaje 6e-4 y aproximadamente 3 minutos de audio por GPU en 512 GPUs. Los datos brutos (2,1M horas de audio broadcast) pasaron por detección de actividad de voz, deduplicación basada en transcripciones y filtrado por confianza de ASR (τ = −0,10), resultando en las 471.000 horas finales. No se menciona RLHF/DPO (no aplica a modelos SSL de voz). El checkpoint original de fairseq se conserva en el repositorio y se carga con un fork del framework.

## Capacidades

- Extracción de representaciones acústicas auto-supervisadas para finlandés.
- Base para fine-tuning en reconocimiento automático de voz (ASR) mediante cabecera CTC o atención.
- Fine-tuning en tareas de habla: identificación de hablante, verificación, detección de emociones, keyword spotting.
- No incluye capacidades de generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al finlandés (entrenado monolingüe).
- No tiene modo thinking, visión ni audio generativo.
- Es un modelo de solo encoder, sin decoder ni cabeza de clasificación incluida.

## Casos de uso

- Reconocimiento automático de voz en finlandés: fine-tuning con una cabecera CTC sobre transcripciones para construir un sistema ASR de dominio general; adecuado por sus 471K horas de preentrenamiento y su WER competitivo en Common Voice y FLEURS.
- Transcripción de archivos audiovisuales de radiodifusión: el modelo se preentrenó con audio broadcast real (KUVI/KAVI), por lo que es especialmente robusto en ese dominio (WER 23,71 en KAVI, frente a 27,45 del baseline Transformer de 158K horas).
- Subtitulado automático de contenido del Parlamento finlandés: su buen rendimiento en el corpus parlamentario (WER 8,07 en FP'20) lo hace idóneo para transcripción de sesiones y actas.
- Investigación en modelos fundacionales de voz para lenguas de bajos recursos: sirve como punto de partida reproducible (código y configuraciones públicos en aalto-speech) para experimentar con arquitecturas Conformer en otros idiomas.
- Extracción de embeddings para búsqueda por voz o clustering de hablantes: las representaciones latentes pueden usarse en pipelines de diarización o recuperación de audio.
- Evaluación comparativa de arquitecturas: al compartir presupuesto de parámetros con los baselines Transformer y E-Branchformer del paper, permite aislar el efecto de la arquitectura en el rendimiento ASR.
- Preentrenamiento para dominios especializados: fine-tuning sobre corpus pequeños (médico, legal) aprovechando el conocimiento acústico adquirido en 471K horas.

## Benchmarks y rendimiento

Resultados de WER (%) de los modelos Base afinados, según la Tabla III del paper. LP = Lahjoita puhetta, FP = Finnish Parliament, CV = Common Voice 16.1, KAVI = voz broadcast real.

| Modelo | Params | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer 12 capas (baseline previo, 158K h) | 95,0M | 22,27 | 10,92 | 8,42 | 10,61 | 13,27 | 27,45 |
| Transformer 12 capas | 95,0M | 22,28 | 10,72 | 8,70 | 9,74 | 13,02 | 24,85 |
| Transformer 18 capas | 95,1M | 21,33 | 10,64 | 8,66 | 8,99 | 12,71 | 23,91 |
| **Conformer 12 capas (este modelo)** | 96,7M | 18,89 | 10,08 | 8,07 | 6,46 | 11,20 | 23,71 |
| Conformer 17 capas | 96,5M | **18,50** | 9,83 | 7,94 | **5,69** | **10,56** | 22,71 |
| E-Branchformer 12 capas | 98,4M | 19,14 | 10,10 | **7,80** | 6,91 | 11,53 | 22,89 |
| E-Branchformer 17 capas | 96,6M | 18,80 | **9,54** | 7,85 | 6,19 | 11,09 | **22,44** |

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,4 GB en fp32 (96M parámetros), ~0,2 GB en fp16; el repo ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en CPU para inferencia puntual.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU modernas.
- Opciones de despliegue: transformers con `trust_remote_code=True` (vía principal); fairseq con el fork del autor para el checkpoint original; exportación a ONNX no documentada.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 96M parámetros, la inferencia es ligera, pero el coste real depende de la longitud del audio y del hardware.

## Comparativa con modelos similares

| Modelo | Params | Contexto/idioma | WER CV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conformer 12 capas (este modelo) | 96,7M | finlandés | 6,46 | Apache 2.0 | Hugging Face |
| Transformer 12 capas (mismo paper) | 95,0M | finlandés | 9,74 | Apache 2.0 | Hugging Face |
| E-Branchformer 12 capas (mismo paper) | 98,4M | finlandés | 6,91 | Apache 2.0 | Hugging Face |
| Conformer 17 capas (mismo paper) | 96,5M | finlandés | 5,69 | Apache 2.0 | Hugging Face |

No se dispone de comparación con modelos SSL de voz finlandeses de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en finlandés: no es utilizable directamente en otros idiomas sin reentrenamiento o fine-tuning.
- No incluye cabecera CTC ni tokenizer: no produce transcripciones sin fine-tuning previo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el código antes de usarlo en producción.
- Riesgo de sesgo hacia el dominio broadcast (radio y televisión pública): el rendimiento puede degradarse en audio telefónico, ruido de fondo severo o habla con acento no representado.
- Riesgo de alucinación en el sentido de transcripciones erróneas cuando se afina; como extractor de features no genera texto, pero los sistemas ASR construidos sobre él pueden producir hipótesis incorrectas en segmentos ruidosos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base no está listo para producción sin fine-tuning y validación en el dominio objetivo.
- No hay datos publicados sobre cuantización ni despliegue en llama.cpp/Ollama, por lo que las opciones de optimización son limitadas a las documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-conformer-12l-fi-471k
- Versión afinada para ASR: https://huggingface.co/GetmanY1/wav2vec2-base-conformer-12l-fi-471k-finetuned
- Paper: https://arxiv.org/abs/2610.13102
- Código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq: https://github.com/Getmany1/fairseq
- Perfil del autor: https://huggingface.co/GetmanY1
- LinkedIn del autor: https://www.linkedin.com/in/yaroslav-getman/
