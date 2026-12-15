# ndk-303/lifemate-gipformer-v2

## Resumen

LifeMate Gipformer v2 es un modelo de reconocimiento automático del habla (ASR) basado en Zipformer Transducer (RNN-T + CTC) para vietnamita e inglés con cambio de código (code-switching), afinado por el usuario ndk-303 a partir del modelo base `g-group-ai-lab/gipformer1.5-68M-rnnt`. Está especializado en el dominio LifeMate y entrenado sobre el conjunto de datos `aiai-laboratory/zaic-2026-lifemate-splited`.

El modelo resuelve el problema del reconocimiento de voz en escenarios donde el hablante alterna entre vietnamita e inglés dentro de una misma frase, un caso frecuente en entornos técnicos y de atención al cliente en Vietnam. Con 68 millones de parámetros y exportaciones ONNX en FP32 para `sherpa-onnx`, está pensado para inferencia en CPU sin necesidad de GPU.

Su relevancia actual radica en la mejora sustancial frente al modelo base: el WER en el conjunto de validación completo baja del 15,36% al 8,03%, y la coincidencia exacta sube del 27,03% al 52,24%, lo que lo hace adecuado para despliegues de producción en dispositivos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer Transducer (RNN-T + CTC) |
| Parámetros totales | 68M (según el nombre del modelo base `gipformer1.5-68M-rnnt`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP32 (exportaciones ONNX); no se mencionan otras cuantizaciones |
| Idiomas soportados | Vietnamita (vi) e inglés (en), con cambio de código |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx, joiner.onnx) y PyTorch (model.pt) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Zipformer Transducer que combina RNN-T y CTC. El entrenamiento se realizó durante 12 épocas sobre 3.941 clips de entrenamiento con duración máxima de 120 segundos, usando SpecAugment, RNN-T podado, una pérdida CTC con peso 0,2 y una pérdida simple con peso 0,5. El optimizador fue ScaledAdam con `base_lr=0.0025` y planificador Eden, con `batch_count=50000.0` convergido.

El preprocesamiento incluyó la eliminación de puntuación, la canonicalización de la colocación de tonos vietnamitas mediante `underthesea.text_normalize` y la expansión de numerales arábigos a palabras habladas en vietnamita, de modo que el vocabulario SentencePiece de 2.000 tokens BPE codifica el 100% de las transcripciones con 0 tokens `<unk>`. El checkpoint final es el promedio de las tres mejores épocas por WER de validación (`top3_avg_[10, 8, 9]`), trazado a ONNX en FP32.

## Capacidades

- Reconocimiento automático del habla en vietnamita e inglés con cambio de código intra-frase.
- Decodificación mediante `modified_beam_search` con `max_active_paths=4` en `sherpa-onnx`.
- Inferencia en CPU con `provider="cpu"` y `num_threads` configurable.
- Exportación ONNX lista para despliegue en dispositivos con recursos limitados.
- Soporte de vocabulario SentencePiece de 2.000 tokens BPE.
- No se mencionan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Atención al cliente en vietnamita con términos técnicos en inglés: el modelo transcribe conversaciones donde el usuario mezcla ambos idiomas, gracias a su entrenamiento específico en code-switching con un F1 de inglés del 68,37%.
- Transcripción de llamadas en el dominio LifeMate: al estar afinado sobre el conjunto `zaic-2026-lifemate-splited`, captura el vocabulario y las expresiones propias de ese dominio con un WER del 8,03%.
- Subtitulado en tiempo real en dispositivos de borde: las exportaciones ONNX en FP32 y la inferencia en CPU permiten ejecutar el modelo sin GPU en equipos con recursos limitados.
- Asistentes de voz embebidos: el tamaño de 68M parámetros y el formato `sherpa-onnx` facilitan la integración en aplicaciones móviles o sistemas empotrados.
- Generación de actas y notas de reuniones bilingües: la coincidencia exacta del 52,24% reduce la necesidad de corrección manual en transcripciones de reuniones con terminología mixta.
- Pipelines de análisis de audio en producción: la API de `sherpa-onnx` con `OfflineRecognizer.from_transducer` permite integrar el modelo en servicios backend basados en CPU.

## Benchmarks y rendimiento

Evaluación con `sherpa-onnx`, `modified_beam_search`, `max_active_paths=4`:

| Subconjunto | Modelo | WER | CER | Exact Match | En Recall | En F1 | CS-utt WER | VI-only WER |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Val All (1.095) | Gipformer 1.5 Baseline | 15,36% | 9,64% | 27,03% | 36,72% | 40,96% | 20,49% | 12,70% |
| Val All (1.095) | LifeMate Gipformer v2 | 8,03% | 5,68% | 52,24% | 66,31% | 68,37% | 11,28% | 6,35% |
| Val Current (311) | Gipformer 1.5 Baseline | 15,58% | 10,12% | 13,50% | 37,39% | 42,68% | 18,89% | 12,40% |
| Val Current (311) | LifeMate Gipformer v2 | 8,99% | 6,53% | 33,12% | 64,35% | 66,67% | 10,38% | 7,65% |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está diseñado para inferencia en CPU (`provider="cpu"`).
- GPU recomendadas: no se especifican; el despliegue documentado usa CPU con `num_threads=4`.
- Cabe en GPU de consumo: no aplica directamente, ya que el uso documentado es en CPU; con 68M parámetros en FP32 ocuparía aproximadamente 0,27 GB de pesos, por lo que cabría en cualquier GPU de consumo.
- Opciones de despliegue: `sherpa-onnx` (documentado), con exportaciones ONNX; también se incluye `model.pt` de Icefall PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER Val All | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LifeMate Gipformer v2 | 68M | No disponible | 8,03% | MIT | Hugging Face (`ndk-303/lifemate-gipformer-v2`) |
| Gipformer 1.5 Baseline (`g-group-ai-lab/gipformer1.5-68M-rnnt`) | 68M | No disponible | 15,36% | MIT | Hugging Face |
| Otros modelos ASR vietnamita-inglés | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está especializado en el dominio LifeMate; su rendimiento fuera de ese dominio puede degradarse.
- El conjunto de entrenamiento es reducido (3.941 clips), lo que puede limitar la generalización a acentos, ruido o vocabulario no vistos.
- Solo soporta vietnamita e inglés; no se documentan otros idiomas.
- No se han publicado datos sobre sesgos, alucinaciones o robustez ante audio de baja calidad.
- La licencia MIT permite uso comercial, pero el autor indica que sigue la licencia del modelo base `g-group-ai-lab/gipformer1.5-68M-rnnt`.
- El repositorio figura como privado en el ejemplo de uso (`token=True`), lo que puede afectar la disponibilidad pública.
- No se documentan requisitos de contexto ni limitaciones de longitud de audio más allá de `max_duration=120s` durante el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ndk-303/lifemate-gipformer-v2
- Modelo base: https://huggingface.co/g-group-ai-lab/gipformer1.5-68M-rnnt
- Dataset: https://huggingface.co/datasets/aiai-laboratory/zaic-2026-lifemate-splited
- Código de entrenamiento y exportación: https://github.com/AIAI-Laboratory/asr-error-correction/blob/main/scripts/08_finetune_gipformer.py
- Repositorio alternativo del modelo: https://huggingface.co/aiai-laboratory/lifemate-gipformer-v2
