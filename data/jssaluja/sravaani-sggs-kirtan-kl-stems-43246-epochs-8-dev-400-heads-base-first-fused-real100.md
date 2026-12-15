# jssaluja/sravaani-sggs-kirtan-kl-stems-43246-epochs-8-dev-400-heads-base-first-fused-real100

## Resumen

SraVaani Sggs Kirtan KL Stems es un modelo de reconocimiento automático del habla (ASR) en panyabí, desarrollado por el usuario jssaluja, especializado en transcripción de kirtan (canto devocional sij) y paath (recitación de las escrituras). Se trata de un fine-tuning del modelo base `sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first`, entrenado mediante destilación de conocimiento (KL) usando una copia congelada del propio modelo base como profesor.

La innovación principal es que el estudiante aprende internamente a separar voces e instrumentos (stems) sin necesidad de ejecutar un separador externo en inferencia: el profesor escucha voces separadas con BS-RoFormer más una mezcla de instrumentos, mientras que el estudiante recibe la grabación real en el 100% de los clips de kirtan. El modelo está construido sobre una arquitectura FastConformer con cabeza CTC y cuenta con 433.489.503 parámetros entrenables. Su relevancia radica en abordar el problema específico de la transcripción de audio religioso con música y reverberación de sala, un dominio con poca cobertura en modelos ASR generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabeza CTC (encoder + head + auxiliary heads) |
| Parametros totales | 433.489.503 (parámetros entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pa (panyabí) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`final/model.pt`), compatible con exportación ONNX y Core ML |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer, un transformer convolucional eficiente para ASR, con una cabeza CTC principal y cabezas auxiliares (`base_head` y `first_head`). El entrenamiento se realizó mediante destilación de conocimiento desde una copia congelada del modelo base como profesor, con pérdida KL más L1 sobre el encoder. Los pesos de pérdida fueron `kl=0.5`, `ctc=1`, `enc=1` y `aux={'base_head': 0.3, 'first_head': 0.3}`.

El conjunto de entrenamiento combinó 2.637 stems de kirtan core y 40.609 clips de Sukhpal no-raag, en proporción 50/50 por lote. La aumentación de datos incluyó reverberación de sala (media y grande), cambio de tono de +2 semitonos, filtrado de banda telefónica, variación de volumen de ±6 dB y velocidades de 0,9 y 1,0. Se aplicó replay de 3.000 clips de paath hablado limpio (25%) y 311 clips de música (2,5%). Se descartaron clips cuando el NCER del profesor superaba el 10% en su versión limpia o el 80% en la versión del estudiante. El optimizador fue AdamW con `lr=1e-05` (warmup + cosine), 8 épocas, 500 pasos por época y `batch_size=8`.

## Capacidades

- Reconocimiento automático del habla en panyabí, específicamente en dominios de kirtan y paath.
- Transcripción robusta frente a música instrumental y reverberación de sala (aprendizaje interno de separación de stems).
- Salida CTC con alineamiento temporal.
- Cabezas auxiliares para supervisión multi-nivel (`base_head`, `first_head`).
- Exportación a ONNX y Core ML para despliegue en dispositivos.
- No dispone de tool calling, capacidades de agente, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción de grabaciones de kirtan en gurdwaras: el modelo procesa directamente la grabación real (con voces e instrumentos mezclados) sin requerir un separador externo, gracias al aprendizaje interno de separación de stems.
- Archivado y búsqueda de recitaciones de paath: con un NCER de 0,12% en validación de paath limpio, es adecuado para indexar y buscar texto en grabaciones de escrituras sij.
- Subtitulado automático de vídeos devocionales: la ventana de entrenamiento con reverberación de sala permite transcribir grabaciones de hall con calidad aceptable (NCER de 14,28% en dev hall).
- Aplicaciones móviles de lectura de escrituras: la exportación a Core ML y ONNX permite integrar el modelo en dispositivos con recursos limitados.
- Investigación en ASR multilingüe de bajos recursos: sirve como referencia para destilación con separación de stems aprendida.
- Control de calidad de grabaciones: detectar clips con NCER elevado para revisión humana en pipelines de transcripción.

## Benchmarks y rendimiento

| Conjunto | Clips | Profesor WER / CER / nCER | Estudiante WER / CER / nCER |
|---|---:|---|---|
| Kirtan (oficial) | 677 | 18,43% / 7,77% / 6,53% | 18,82% / 8,13% / 7,00% |
| Kirtan (oficial), versión hall fija | 677 | 48,58% / 25,55% / 23,91% | 47,60% / 25,68% / 24,25% |
| Paath (oficial) | 1569 | 12,15% / 3,59% / 1,86% | 12,58% / 3,74% / 1,98% |
| Paath (oficial), versión hall fija | 1569 | 53,11% / 25,31% / 22,69% | 46,31% / 21,33% / 18,93% |
| Música held-out (salidas no vacías) | 81 | 0 | 0 |

Mejor época (menor NCER medio de dev, real + hall, paath mantenido): época 1.
- Kirtan dev (400 clips): WER 2,77%, nCER 0,67%.
- Mismos clips con versión hall fija: WER 29,20%, nCER 14,28%.
- Paath val (200 clips): WER 0,85%, nCER 0,12%; versión hall fija nCER 2,27%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 433 millones de parámetros, una estimación razonable en FP16 sería de aproximadamente 1-2 GB, pero no se ha confirmado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de parámetros cabría en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: exportación a ONNX y Core ML; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El modelo base (`jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first`) actúa como referencia directa: el estudiante iguala o mejora al profesor en la mayoría de métricas (por ejemplo, paath hall nCER 18,93% frente a 22,69%), pero no se dispone de comparativas con otros modelos ASR en panyabí.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- El modelo está especializado en panyabí y en dominios religiosos (kirtan y paath); su rendimiento en panyabí general o en otros idiomas no está documentado.
- En versiones con reverberación de sala fija, el WER y el NCER se degradan notablemente (por ejemplo, kirtan hall: nCER 24,25% frente a 7,00% en la versión oficial).
- El conjunto de música held-out produce salidas vacías en el 100% de los casos (0/81 con salidas no vacías), lo que indica que el modelo no transcribe música sin voz.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no documentados.
- El tamaño del repositorio es de 49,0 GB, lo que puede dificultar su descarga y despliegue.
- La época óptima es la 1, lo que sugiere sobreajuste en épocas posteriores; se recomienda usar los pesos de la época 1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sravaani-sggs-kirtan-kl-stems-43246-epochs-8-dev-400-heads-base-first-fused-real100
- Modelo base: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first
- Plan de entrenamiento: `KIRTAN_ROBUST_SRAVAANI_PLAN.md` en el repositorio `jsaluja/gurbani-asr-tools` (no se proporciona URL directa).
