# GoodnotesLtd/multitalker-parakeet-streaming-0.6b-v1-coreml

## Resumen

Multitalker Parakeet streaming 0.6B v1 Core ML es una conversión al formato Core ML del modelo de reconocimiento automático del habla (ASR) `nvidia/multitalker-parakeet-streaming-0.6b-v1`, realizada por Goodnotes Ltd para su ejecución nativa en Macs con Apple Silicon. El modelo original lo desarrolla NVIDIA y pertenece a la familia Parakeet, basada en arquitectura transducer (RNN-T) con capacidad de streaming. Esta versión empaqueta el encoder y el decoder conjunto en artefactos `.mlmodelc` listos para Core ML, con pesos del encoder cuantizados a 8 bits.

La particularidad del modelo es que es *speaker-conditioned*: recibe el audio junto con la actividad de un hablante concreto (procedente de un diarizador) y transcribe únicamente las palabras de ese hablante. Goodnotes lo integra como segunda pasada correctora de su transcripción en vivo "Goodmeet". Con 0,6 mil millones de parámetros y un peso de repositorio de aproximadamente 0,6 GB, está pensado para inferencia local de baja latencia en hardware de consumo Apple.

La relevancia actual radica en la combinación de ASR en streaming, condicionamiento por hablante y despliegue en el dispositivo (on-device) sin depender de la nube, lo que resulta útil para aplicaciones de reuniones y transcripción en tiempo real con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer (RNN-T): encoder de streaming + redes de predicción y joint; conversión Core ML |
| Parametros totales | 0,6 mil millones (según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por chunks de streaming; tamaños en `metadata.json`) |
| Tipos de cuantizacion | Pesos del encoder a int8; variante de 16 bits documentada para validación de paridad |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | `.mlmodelc` (Core ML), tokenizer SentencePiece en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transducer (RNN-T) de NVIDIA de la familia Parakeet, diseñado para ASR en streaming. La conversión separa el modelo en dos artefactos: un encoder de streaming (`encoder_int8_dual.mlmodelc`) con pesos de 8 bits que se condiciona con la actividad del hablante, y un decoder conjunto (`decoder_joint.mlmodelc`) que agrupa las redes de predicción y joint. La conversión se realizó con coremltools 9.0 y torch 2.9.1 a partir del checkpoint NeMo de NVIDIA (revisión `8749fc71fd6e2d88ef230159bbf2aea69b524ee1`).

En cuanto a la fidelidad de la conversión, el modelo trazado coincide exactamente con la salida eager de PyTorch antes de la cuantización (coseno 1,0). Con pesos de 16 bits en CPU, la salida del encoder mantiene una similitud coseno de al menos 0,9994 respecto a PyTorch, según el registro `export.json`. No se detallan en la información disponible los datos de entrenamiento del modelo original (número de tokens, composición del corpus, uso de RLHF) ni innovaciones adicionales más allá del condicionamiento por hablante y el procesamiento por chunks.

## Capacidades

- Reconocimiento automático del habla en streaming (transcripción incremental por chunks).
- Condicionamiento por hablante: transcribe únicamente las palabras del hablante cuya actividad se le indica.
- Integración en pipelines de diarización de dos pasadas (diarizador + pasada correctora ASR).
- Ejecución on-device en Apple Silicon mediante Core ML.
- Tokenización SentencePiece incluida en el repositorio.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo ASR).
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales: pesos int8 para el encoder y metadatos de chunking y cachés en `metadata.json`.

## Casos de uso

- Transcripción de reuniones en vivo en macOS: el modelo procesa el audio por chunks y, con la actividad de cada hablante, genera la transcripción atribuida a cada participante; encaja en la segunda pasada de un sistema de dos etapas como Goodmeet.
- Corrección de transcripciones diarizadas: tras una primera pasada de diarización, se ejecuta este modelo por hablante para corregir palabras y mejorar la atribución, aprovechando el condicionamiento por actividad.
- Notas de voz con múltiples interlocutores en apps de escritorio: al ejecutarse on-device en Apple Silicon, permite transcribir entrevistas o grabaciones sin enviar audio a la nube.
- Subtitulado en directo local: el modo streaming y la baja huella (repo de ~0,6 GB) permiten generar subtítulos incrementales en una app de Mac.
- Privacidad y cumplimiento: al no requerir servicios externos, es adecuado para entornos con datos sensibles donde el audio no puede salir del dispositivo.
- Prototipado de ASR en ecosistema Apple: sirve como base para desarrolladores que quieran integrar ASR condicionado por hablante en apps macOS mediante Core ML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la paridad de conversión: coseno 1,0 frente a PyTorch eager antes de cuantizar y coseno ≥ 0,9994 con pesos de 16 bits en CPU para la salida del encoder.

## Requisitos de hardware

- VRAM/espacio: repositorio de aproximadamente 0,6 GB; el encoder int8 reduce la huella de memoria frente a pesos de 16 bits.
- GPU recomendadas: Macs con Apple Silicon (familia M); no se especifican modelos concretos en la información disponible.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon; no aplica a GPUs NVIDIA/AMD por el formato Core ML.
- Opciones de despliegue: Core ML en macOS (artefactos `.mlmodelc`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo ASR).
- Latencia y throughput: no disponibles; dependen del chunking definido en `metadata.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Multitalker Parakeet streaming 0.6B v1 Core ML (este) | 0,6 B | no disponible (streaming por chunks) | no disponible (paridad coseno ≥ 0,9994) | NVIDIA Open Model License | Core ML, Apple Silicon |
| nvidia/multitalker-parakeet-streaming-0.6b-v1 (original) | 0,6 B | no disponible | no disponible | NVIDIA Open Model License | NeMo / PyTorch |
| Otros modelos ASR de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia de la calidad del diarizador: el condicionamiento por hablante requiere una señal de actividad fiable; errores de diarización degradan la transcripción.
- Solo disponible en formato Core ML: no es ejecutable en GPUs NVIDIA ni en entornos Linux/Windows sin reconversión.
- Idiomas soportados no documentados en la información disponible; verificar antes de usarlo en producciones multilingües.
- Riesgo de alucinación inherente a los modelos ASR (inserciones o sustituciones en audio ruidoso); no se documentan métricas de WER en esta ficha.
- Licencia NVIDIA Open Model License: revisar sus condiciones para uso comercial y redistribución antes de integrarlo en producto.
- La cuantización int8 del encoder introduce una pequeña desviación respecto a PyTorch (coseno ≥ 0,9994 con 16 bits); validar la precisión final en el dominio de uso.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de adopción aún muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GoodnotesLtd/multitalker-parakeet-streaming-0.6b-v1-coreml
- Modelo base: https://huggingface.co/nvidia/multitalker-parakeet-streaming-0.6b-v1
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Core ML: https://developer.apple.com/documentation/coreml
- coremltools: https://github.com/apple/coremltools
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
