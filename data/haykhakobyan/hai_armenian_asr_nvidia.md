# haykhakobyan/HAI_armenian_asr_nvidia

## Resumen

HAI_armenian_asr_nvidia es un modelo de reconocimiento automático del habla (ASR) para armenio, desarrollado por el usuario haykhakobyan como un fine-tuning del modelo `nvidia/stt_hy_fastconformer_hybrid_large_pc` de NVIDIA. El modelo parte de la arquitectura FastConformer en configuración híbrida (RNNT + CTC), una de las variantes más eficientes de NeMo para tareas de transcripción, y se ha ajustado sobre el dataset `haykhakobyan/youtube_speech_dataset`, presumiblemente con audio en armenio extraído de YouTube.

El objetivo es ofrecer un sistema de transcripción específico para armenio, un idioma con recursos limitados en el ecosistema ASR open source, partiendo de un modelo base que ya incluye capacidades multilingües y de puntuación/capitalización. El modelo se distribuye en formato NeMo (`.nemo`) con un tamaño de repositorio de 0,5 GB, lo que sugiere pesos en precisión mixta o FP16.

Es relevante para desarrolladores que necesiten ASR en armenio sin depender de servicios en la nube, aunque su acceso está restringido (gated) y su licencia Polyform Strict 1.0.0 limita el uso comercial. El número de descargas (1) y likes (2) indica que es un modelo muy reciente y con adopción aún mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido (RNNT + CTC), NeMo |
| Parametros totales | no disponible (modelo base "large", típicamente ~110M en FastConformer large) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (FastConformer large suele aceptar audio de hasta ~20-30 s por segmento) |
| Tipos de cuantizacion | no disponible (pesos en formato NeMo, probablemente FP16/BF16) |
| Idiomas soportados | armenio (hy) |
| Licencia | Polyform Strict License 1.0.0 |
| Formato de pesos | NeMo (`.nemo`), no se indica GGUF ni safetensors |
| Modelo base | nvidia/stt_hy_fastconformer_hybrid_large_pc |
| Tamaño del repositorio | 0,5 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo se basa en FastConformer, una variante de Conformer con atención de submuestreo (subsampling) que reduce la longitud de la secuencia antes de las capas de atención, lo que disminuye el coste computacional en tareas de audio largo. La configuración es híbrida: combina una cabeza RNNT (transducer) y una cabeza CTC sobre el mismo encoder, lo que permite elegir entre decodificación de mayor calidad (RNNT) o decodificación rápida y paralela (CTC) según el caso de uso.

El fine-tuning se ha realizado sobre el dataset `haykhakobyan/youtube_speech_dataset`, que por el nombre sugiere audio en armenio recolectado de YouTube. No se dispone de información sobre el número de horas de audio, la composición del dataset, si se aplicaron técnicas de augmentación (speed perturbation, SpecAugment) ni si hubo etapas de RLHF o ajuste con puntuación. El modelo base de NVIDIA ya incorpora capacidades de puntuación y capitalización (sufijo `_pc`), que probablemente se conservan tras el fine-tuning.

No se han publicado detalles sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Transcripción de voz a texto en armenio (ASR monolingüe).
- Decodificación híbrida: RNNT para máxima precisión y CTC para inferencia más rápida.
- Puntuación y capitalización automática (heredadas del modelo base `_pc`).
- Procesamiento de audio por segmentos (típico en FastConformer, ventanas de decenas de segundos).
- No se indica soporte de tool calling, function calling ni agentes.
- No se indica soporte multilingüe más allá del armenio.
- No se indica soporte de visión, audio-vision ni modo "thinking".

## Casos de uso

- Transcripción de contenido audiovisual en armenio: el modelo puede transcribir vídeos de YouTube o podcasts en armenio, aprovechando el dataset de origen para dominios coloquiales y conversacionales.
- Subtitulado automático: generación de subtítulos para plataformas de vídeo en armenio, con puntuación incluida gracias a la cabeza `_pc` del modelo base.
- Archivado y búsqueda de audio: transcripción de grabaciones históricas o archivos sonoros en armenio para permitir búsqueda por texto.
- Asistentes de voz para armenio: integración en pipelines de ASR para comandos de voz o dictado en aplicaciones locales.
- Análisis de llamadas o reuniones: transcripción de audio de reuniones en armenio para generar actas o resúmenes posteriores (el resumen requeriría un LLM adicional).
- Investigación en ASR de bajos recursos: punto de partida para experimentos con armenio, comparación de técnicas de fine-tuning o evaluación de FastConformer en idiomas con pocos datos.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenido en armenio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; un FastConformer large en FP16 suele requerir del orden de 1-2 GB de VRAM, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible. Por el tamaño del modelo base, cabría esperar que funcione en GPUs consumer (RTX 3060, RTX 4090), pero no se especifica.
- ¿Cabe en GPU consumer? Probablemente sí, dado el tamaño del repositorio (0,5 GB), pero no se confirma.
- Opciones de despliegue: NeMo (librería nativa), con posibilidad de exportación a ONNX o TensorRT no documentada en la ficha.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| haykhakobyan/HAI_armenian_asr_nvidia | no disponible (base large) | no disponible | armenio | Polyform Strict 1.0.0 | Gated en HF |
| nvidia/stt_hy_fastconformer_hybrid_large_pc | ~110M (large) | no disponible | armenio (hy) | NVIDIA Open Model License (habitual) | Público en HF |
| whisper-large-v3 | ~1550M | 30 s | multilingüe (incluye armenio) | MIT | Público en HF |

El modelo base de NVIDIA es la alternativa más directa: mismo idioma y arquitectura, pero sin el fine-tuning específico sobre el dataset de YouTube. Whisper large-v3 es una alternativa multilingüe con licencia permisiva, aunque con mayor coste computacional y menor especialización en armenio. No se dispone de datos de rendimiento comparativo para afirmar cuál es mejor en armenio.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede complicar la integración automatizada en CI/CD.
- Licencia Polyform Strict 1.0.0: no permite uso comercial sin licencia adicional; revisar términos antes de desplegar en producción.
- Entrenado presumiblemente sobre audio de YouTube: posible sesgo hacia dominios coloquiales, ruido de fondo y variedades dialectales presentes en el dataset; puede degradarse en audio limpio de estudio o dominios técnicos.
- Riesgo de alucinación en ASR: en segmentos con ruido o silencio, los modelos transducer/CTC pueden generar texto espurio.
- Sin datos de evaluación publicados: no hay métricas WER/CER que permitan estimar la calidad real.
- Modelo monolingüe en armenio: no transcribirá audio en otros idiomas.
- Adopción mínima (1 descarga, 2 likes): poca validación por parte de la comunidad.
- Fecha de creación futura (2026-11-30): verificar la vigencia y posibles actualizaciones del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/haykhakobyan/HAI_armenian_asr_nvidia
- Modelo base: https://huggingface.co/nvidia/stt_hy_fastconformer_hybrid_large_pc
- Dataset de fine-tuning: https://huggingface.co/datasets/haykhakobyan/youtube_speech_dataset
- NeMo (NVIDIA): https://github.com/NVIDIA/NeMo
- Licencia Polyform Strict 1.0.0: https://polyformproject.org/licenses/strict/1.0.0/
