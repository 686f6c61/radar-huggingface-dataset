# litert-community/Phonon-2

## Resumen
Phonon-2 es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado originalmente por FermionResearch y distribuido en este repositorio por la comunidad litert-community como una conversión optimizada para LiteRT (el runtime de TensorFlow Lite para dispositivos móviles y edge). El modelo original está basado en la arquitectura Parakeet con decodificación TDT (Token-and-Duration Transducer), que combina un encoder conformer con redes de predicción y joint para transcribir audio de 16 kHz.

El problema que resuelve es la transcripción de voz en tiempo real en dispositivos móviles sin depender de la nube. La conversión a LiteRT permite ejecutar el encoder en la NPU de un Qualcomm SM8850 (Snapdragon de gama alta) a 178 veces más rápido que el tiempo real, con una tasa de error de palabras (WER) de 1,726 % en LibriSpeech test-clean, prácticamente idéntica a la ejecución en float32 con PyTorch (1,736 %). También ofrece rutas para GPU y CPU.

La relevancia actual radica en que demuestra que modelos ASR de más de mil millones de parámetros pueden ejecutarse íntegramente en el dispositivo con cuantización mixta (float16 en NPU/GPU, int8 en CPU), eliminando la latencia de red y los costes de inferencia en servidor para aplicaciones de dictado, subtitulado y asistentes de voz.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder conformer (Parakeet) + decoder TDT (prediction network + joint network) |
| Parametros totales | No disponible (el encoder f16 ocupa ~1,4 GB; el decoder i8 ~17,9 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de hasta 30 s (479.840 muestras a 16 kHz); buckets de 5, 7,5, 10, 15, 20, 25 y 30 s |
| Tipos de cuantizacion | float16 (NPU/GPU), int8 con escalas por canal de salida en capas lineales y convoluciones 1x1 (CPU); convoluciones depthwise y tablas de posición relativa en float32 |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | TFLite (LiteRT); tokenizer en JSON |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Parakeet con decoder TDT: un encoder conformer que procesa características log-mel (128 bins Slaney, STFT de 512 puntos, ventana Hann de 400 muestras, hop de 160) y un decoder compuesto por una red de predicción y una red conjunta que emiten tokens y duraciones de forma greedy. El front-end mel se ejecuta en CPU mediante grafos TFLite independientes para cada duración de ventana.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La conversión a LiteRT se realizó con litert-torch 0.9.4 para LiteRT 2.3.0, con compilación ahead-of-time para la NPU Qualcomm SM8850 (QAIRT 2.50.0.260828). Los grafos de encoder comparten buffers idénticos entre ventanas para reducir el tamaño del archivo (1,45 GB en lugar de 8,46 GB para los siete grafos float16). El tokenizador proviene de nvidia/parakeet-tdt-0.6b-v3.

## Capacidades
- Transcripción de voz a texto en inglés a partir de audio mono de 16 kHz.
- Procesamiento por ventanas de hasta 30 s con buckets adaptativos (5, 7,5, 10, 15, 20, 25 y 30 s) que evitan el trabajo de padding en audios cortos.
- Ejecución en NPU (Qualcomm SM8850), GPU (Pixel 11 Pro) y CPU de escritorio desde Python.
- Decodificación TDT greedy que emite tokens y duraciones sin necesidad de beam search.
- Aceleración de 178x respecto al tiempo real en NPU de Galaxy S26.
- No dispone de soporte de tool calling, agentes, visión, audio de salida ni capacidades multilingües más allá del inglés.

## Casos de uso
- Dictado en aplicaciones móviles: el modelo transcribe audio de 16 kHz en ventanas de hasta 30 s directamente en la NPU del dispositivo, permitiendo dictado sin conexión y sin enviar audio a servidores.
- Subtitulado en tiempo real de vídeos y reuniones: la velocidad de 178x tiempo real en NPU permite transcribir flujos de audio con latencia mínima, adecuado para subtítulos en directo.
- Asistentes de voz on-device: integrado en un asistente móvil, el modelo convierte comandos de voz en texto para su posterior procesamiento por un LLM local, manteniendo la privacidad del usuario.
- Transcripción de notas de voz: aplicaciones de grabación pueden transcribir notas de hasta 30 s por ventana en el propio teléfono, sin costes de API ni dependencia de red.
- Accesibilidad para personas con discapacidad auditiva: conversión de conversaciones presenciales en texto en tiempo real en el dispositivo, con la ventaja de funcionar sin conectividad.
- Procesamiento por lotes en servidor con CPU: la variante int8 permite transcribir grandes volúmenes de audio en servidores sin GPU, reduciendo costes de infraestructura.
- Integración en pipelines de análisis de llamadas: transcripción de grabaciones de atención al cliente en edge o servidor para extracción posterior de entidades y análisis de sentimiento.

## Benchmarks y rendimiento
Los únicos datos disponibles en la información proporcionada son los siguientes:

| Benchmark | Resultado | Contexto |
|---|---|---|
| LibriSpeech test-clean (WER) | 1,726 % | NPU Galaxy S26 (SM8850) |
| LibriSpeech test-clean (WER) | 1,736 % | PyTorch float32 de referencia |
| Velocidad de transcripción | 178x tiempo real | NPU Galaxy S26 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo exclusivamente ASR.

## Requisitos de hardware
- VRAM/RAM estimada: el encoder float16 ocupa ~1,2-1,45 GB según la ventana; el encoder int8 ocupa ~0,62-0,90 GB; el decoder i8 ~17,9 MB; el front-end mel es despreciable (1,3-2,9 MB).
- GPU recomendadas: NPU Qualcomm SM8850 (Snapdragon de gama alta) para la variante compilada; GPU de Pixel 11 Pro para la variante float16 sin compilar; CPU de escritorio desde Python para la variante int8.
- Cabe en GPU consumer: sí, la variante float16 (~1,4 GB) cabe en GPUs con 2 GB o más de VRAM, aunque la ruta optimizada es la NPU móvil.
- Opciones de despliegue: LiteRT (TFLite) con runner C++ para Android (`ultra_asr_runner_p8.cc`), ejecución desde Python en CPU de escritorio, y compilación ahead-of-time para NPU SM8850. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 178x tiempo real en NPU de Galaxy S26 (2026-11-08); no se proporcionan cifras de latencia en GPU o CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phonon-2 (LiteRT) | No disponible (~1,4 GB f16) | Ventanas de 30 s | WER 1,726 % LibriSpeech test-clean (NPU) | CC-BY-4.0 | Hugging Face, LiteRT |
| FermionResearch/Phonon-2 (original) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | No disponible | No disponible | No disponible | Hugging Face |
| litert-community/parakeet-ultra | No disponible | Ventanas de 30 s | No disponible | No disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento para los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias
- Solo soporta inglés; no hay capacidades multilingües.
- El audio se corta en ventanas fijas de 30 s sin detección de pausas, por lo que palabras que cruzan un corte pueden dividirse, perderse o repetirse.
- Ventanas inferiores a 320 muestras (dos tramas mel) se descartan sin texto.
- Riesgo de alucinación inherente a modelos ASR en audio ruidoso o con acentos no representados en el entrenamiento; no se dispone de datos sobre sesgos específicos.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar al autor y mantener la licencia.
- La variante compilada para NPU solo funciona en el chip Qualcomm SM8850; en otros dispositivos hay que usar las variantes GPU o CPU.
- El archivo de encoder float16 sin compilar para GPU requiere configuración específica (`--gpu-share-constants 1`) para compartir constantes entre grafos.
- No se han publicado datos sobre el dataset de entrenamiento ni sobre el proceso de cuantización del modelo base, lo que limita la reproducibilidad.

## Enlaces
- Hugging Face: https://huggingface.co/litert-community/Phonon-2
- Modelo base: https://huggingface.co/FermionResearch/Phonon-2
- Repositorio relacionado: https://huggingface.co/litert-community/parakeet-ultra
- Repositorio relacionado: https://huggingface.co/litert-community/parakeet-redux
- Tokenizador de referencia: nvidia/parakeet-tdt-0.6b-v3 (en Hugging Face)
