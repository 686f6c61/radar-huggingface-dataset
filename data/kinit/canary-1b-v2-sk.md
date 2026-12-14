# kinit/canary-1b-v2-sk

## Resumen

kinit/canary-1b-v2-sk es un ajuste fino completo (full fine-tuning) del modelo de reconocimiento automático del habla nvidia/canary-1b-v2, desarrollado por el equipo KInIT para transcripción de eslovaco. El modelo parte de la arquitectura FastConformer (codificador) más decoder Transformer (encoder-decoder basado en atención), con aproximadamente 978 millones de parámetros, 32 capas de codificador y 8 de decoder. Su propósito es mejorar la precisión en eslovaco respecto al modelo base, que no está optimizado para este idioma.

La relevancia del modelo radica en la mejora medida: reduce el WER en eslovaco un 40,9% en Common Voice 24 y un 55,7% en el conjunto de evaluación interno de KInIT respecto al base, manteniendo la puntuación y las mayúsculas en la transcripción. A cambio, sacrifica las capacidades multilingües y de traducción del modelo original. Está publicado con licencia CC-BY-4.0 y se distribuye en formato NeMo, con un tamaño de repositorio de 10,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder + Transformer decoder (encoder-decoder basado en atención), 32 capas de encoder / 8 de decoder |
| Parametros totales | ~978M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | eslovaco (sk) únicamente |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (librería nemo); no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura encoder-decoder basada en atención: un codificador FastConformer de 32 capas y un decoder Transformer de 8 capas, con ~978M de parámetros totales. Se realizó un ajuste fino completo (todos los parámetros) sobre un corpus interno curado de habla eslovaca compilado en KInIT, que combina conjuntos públicos (SloPalSpeech, Mozilla Common Voice 24.0, TEDxSK y JumpSK, FLEURS, grabaciones de sesiones de consejos municipales, literatura leída) con grabaciones internas de KInIT. Las grabaciones con datos personales se anonimizaron antes de su uso, y las muestras se filtraron por calidad mediante un umbral basado en CER validado con varios modelos ASR.

El entrenamiento se realizó durante 3 épocas con tasa de aprendizaje 1e-4, scheduler de decaimiento polinómico con warmup, optimizador AdamW, tamaño de lote efectivo 64, precisión bf16-mixed y clipping de gradiente 1.0, usando NVIDIA NeMo con PyTorch Lightning. El 75% de las muestras se aumentaron con ruido sintético (ruido telefónico, habla de fondo, ruido de fondo, ruido blanco y pérdida de paquetes) para mejorar la robustez en condiciones de grabación reales.

## Capacidades

- Reconocimiento automático del habla (ASR) en eslovaco con puntuación y mayúsculas.
- Transcripción robusta ante condiciones de grabación reales gracias al aumento con ruido.
- No detecta el idioma: requiere indicar el idioma de origen (`source_lang`), por lo que está pensado exclusivamente para eslovaco.
- No conserva la capacidad de traducción de voz (AST) del modelo base.
- No es un modelo generativo de texto ni de razonamiento; su tarea es exclusivamente ASR.
- Capacidades multilingües: no disponibles (solo eslovaco).

## Casos de uso

- Transcripción de reuniones y sesiones municipales: el modelo se entrenó con grabaciones de consejos municipales, por lo que es adecuado para transcribir actas y reuniones administrativas con ruido ambiental.
- Subtitulado y transcripción de contenido audiovisual eslovaco: puede generar transcripciones con puntuación y mayúsculas para vídeos, pódcasts o charlas TEDx.
- Digitalización de literatura leída y audiolibros: el corpus incluye literatura leída, lo que lo hace apto para transcribir grabaciones de lectura.
- Atención al cliente y centros de contacto: la robustez frente a ruido telefónico y pérdida de paquetes lo hace útil para transcribir llamadas.
- Sistemas de accesibilidad para personas con discapacidad auditiva: transcripción en tiempo real de conversaciones en eslovaco.
- Investigación en PLN eslovaco: disponible en el catálogo SLAIH como recurso para experimentos de ASR y evaluación comparativa en eslovaco.

## Benchmarks y rendimiento

| Modelo | CV24 WER ↓ | CV24 CER ↓ | Internal WER ↓ | Internal CER ↓ |
|---|---:|---:|---:|---:|
| kinit/canary-1b-v2-sk | 8,27% | 2,35% | 6,37% | 3,31% |
| nvidia/canary-1b-v2 | 14,00% | 4,06% | 14,39% | 6,88% |

| Modelo | Base: WER ↓ | Fine-tuned: WER ↓ |
|---|---:|---:|
| Canary 1B v2 | 14,39% | 6,37% |
| Parakeet TDT 0.6B v3 | 24,32% | 6,52% |

Conjuntos de evaluación: CV24 (Common Voice 24.0 test split, 5.239 muestras, público) e Internal (conjunto reservado de KInIT, 9.317 muestras, estratificado por dominio y género del hablante, un tercio limpio y dos tercios con ruido; no público).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~978M de parámetros, el peso en bf16 ronda los 2 GB, y el repositorio completo ocupa 10,2 GB.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en el clúster HPC Devana.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más (estimación basada en el tamaño, no confirmada en la información disponible).
- Opciones de despliegue: NVIDIA NeMo (framework oficial); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER interno | Licencia | Idiomas |
|---|---|---|---|---|---|
| kinit/canary-1b-v2-sk | ~978M | no disponible | 6,37% | CC-BY-4.0 | eslovaco |
| kinit/parakeet-tdt-0.6b-v3-sk | ~0,6B | no disponible | 6,52% | no disponible | eslovaco + checo, inglés, polaco, ucraniano, húngaro, alemán cercanos al base |
| nvidia/canary-1b-v2 | ~978M | no disponible | 14,39% | no disponible | multilingüe |

Parakeet es más rápido, detecta el idioma por sí mismo y conserva mejor otros idiomas; Canary obtiene un WER ligeramente inferior en eslovaco pero no detecta el idioma ni conserva la traducción de voz. La colección KInIT ASR incluye además seis ajustes finos de Whisper en eslovaco de distintos tamaños.

## Limitaciones y advertencias

- Solo eslovaco: no debe usarse con audio de otros idiomas; para ello debe emplearse el modelo base o un ajuste fino del idioma correspondiente.
- No conserva la capacidad de traducción de voz (AST) del modelo base.
- No detecta el idioma automáticamente; es obligatorio indicar `source_lang`.
- No es apto para transcripción en contextos críticos de seguridad sin revisión humana.
- El ajuste fino reduce el rendimiento multilingüe del modelo base.
- Riesgo de alucinación y de errores en condiciones de audio muy degradadas no evaluadas.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se indican restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/kinit/canary-1b-v2-sk
- Modelo base: https://huggingface.co/nvidia/canary-1b-v2
- Parakeet SK: https://huggingface.co/kinit/parakeet-tdt-0.6b-v3-sk
- Whisper Large v3 Turbo SK: https://huggingface.co/kinit/whisper-large-v3-turbo-sk
- Whisper LoRA SK: https://huggingface.co/kinit/whisper-large-v3-turbo-sk-lora
- Colección KInIT ASR: https://huggingface.co/collections/kinit/automatic-speech-recognition
- Catálogo SLAIH: https://slaih.sk/en/catalog/canary-1b-v2-sk
- Dataset SloPalSpeech: https://huggingface.co/datasets/NaiveNeuron/SloPalSpeech
- Common Voice 24.0: https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/CHANGELOG.md#corpus-240
- TEDxSK y JumpSK: https://nlp.kemt.fei.tuke.sk/speech/tedx
- FLEURS: https://huggingface.co/datasets/google/fleurs
- KInIT: https://huggingface.co/kinit
