# ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF

## Resumen

Cohere-Transcribe-2.0-Nano-GGUF es una conversión a formato GGUF del modelo CohereLabs/cohere-transcribe-2.0-nano, un sistema de reconocimiento automático del habla (ASR) de Cohere Labs con arquitectura Conformer + Transformer. La conversión la mantiene ArifiLabs y está pensada para ejecutarse con llama-voice.cpp, un runtime nativo en C++20 basado en ggml, sin dependencias de Python.

El modelo original tiene 455,9 millones de parámetros y soporta 14 idiomas. ArifiLabs publica tres cuantizaciones (Q4_K, Q5_0 y Q8_0) con optimizaciones orientadas a streaming en tiempo real: decodificación AlignAtt sin reentrenamiento, alineamiento de palabras CTC disperso y batching dinámico nativo. El resultado son velocidades de 78,7x tiempo real en CPU y 177,4x tiempo real en Vulkan con batch.

Su relevancia actual radica en que ofrece transcripción multilingüe de baja latencia en hardware modesto (desde 273 MiB de pesos), con licencia Apache-2.0 en los pesos y un runtime MIT con una cláusula de exclusión para Anthropic/Claude.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer + Transformer (ASR, codificador convolucional + atención) |
| Parametros totales | 455.944.695 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (273,4 MiB), Q5_0 (315,2 MiB), Q8_0 (467,1 MiB); el README menciona también F16 (896 MiB) |
| Idiomas soportados | 14: en, fr, de, it, es, pt, el, nl, pl, ar, vi, zh, ja, ko |
| Licencia | Apache-2.0 (pesos); runtime y conversores bajo MITNC-1.0 (MIT + exclusión para Anthropic/Claude) |
| Formato de pesos | GGUF (nativo para llama-voice.cpp); el modelo original en PyTorch/safetensors |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR Conformer + Transformer desarrollado por Cohere Labs. La arquitectura Conformer combina bloques convolucionales con mecanismos de atención para capturar dependencias locales y globales en la señal de audio, y el componente Transformer procesa las representaciones para generar la transcripción. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

ArifiLabs añade sobre la conversión tres innovaciones técnicas sin reentrenamiento: decodificación AlignAtt en streaming (que reduce la latencia un 37 %), alineamiento de palabras CTC disperso (que reduce el tiempo de alineamiento un 84,9 % y el RSS en 35,5 MiB) y batching dinámico nativo. El runtime llama-voice.cpp está escrito en C++20 sobre ggml y no requiere Python.

## Capacidades

- Transcripción de voz a texto (ASR) en 14 idiomas: inglés, francés, alemán, italiano, español, portugués, griego, neerlandés, polaco, árabe, vietnamita, chino, japonés y coreano.
- Streaming en tiempo real mediante decodificación AlignAtt, con latencia reducida un 37 % respecto a la decodificación estándar.
- Alineamiento de palabras a nivel de token mediante CTC disperso, útil para subtitulado con marcas temporales.
- Batching dinámico para procesar múltiples flujos de audio simultáneamente.
- Procesamiento de ficheros WAV, FLAC y MP3 desde la CLI.
- Ejecución sin Python en CPU pura o con aceleración Vulkan (GPU/iGPU).
- Integración con Whisper-Large-v3-Turbo-GGUF como fallback para idiomas fuera de los 14 soportados (opción `--lazy-whisper-stt`, 0 MiB de VRAM en reposo).
- No dispone de tool calling, capacidades de agente, visión ni modo de razonamiento: es exclusivamente un modelo ASR.

## Casos de uso

- Subtitulado y transcripción en tiempo real: el modelo procesa audio en streaming con AlignAtt y alineamiento CTC, lo que permite generar subtítulos con marcas temporales en directo sobre CPU o iGPU.
- Dictado offline en escritorio: con 273 MiB en Q4_K, cabe en cualquier equipo y transcribe en CPU a 39,5x tiempo real en modo single, adecuado para aplicaciones de escritorio sin GPU.
- Atención al cliente con transcripción de llamadas: el batching dinámico y los 14 idiomas permiten transcribir múltiples llamadas concurrentes en un servidor modesto, con 177,4x tiempo real en Vulkan por batch.
- Actas de reuniones multilingües: la combinación de 14 idiomas y alineamiento de palabras facilita generar transcripciones con hablantes y marcas de tiempo para reuniones internacionales.
- Pipeline de accesibilidad para vídeo: integrado en un pipeline de CI/CD o de procesado de medios, transcribe catálogos de vídeo completos en CPU pura (78,7x tiempo real en batch Q4_K) sin depender de servicios en la nube.
- Transcripción embebida en dispositivos: el tamaño reducido (273-315 MiB) y la ausencia de Python permiten incluirlo en dispositivos con recursos limitados o entornos air-gapped.
- Procesado de audio en servidores sin GPU: la cuantización Q4_K rinde 78,7x tiempo real en batch en CPU pura, suficiente para transcripción por lotes de archivos de audio en infraestructura sin aceleración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (WER, MMLU u otros) en la información disponible. Los únicos datos de rendimiento publicados son de velocidad:

| Metrica | Q4_K (CPU) | Q5_0 (Vulkan) |
|---|---|---|
| Throughput batch | 78,7x tiempo real | 177,4x tiempo real |
| Throughput single | 39,5x tiempo real | 56,4x tiempo real |
| Reduccion de latencia (AlignAtt) | -37 % | -37 % |
| Reduccion de tiempo de alineamiento (CTC disperso) | -84,9 % | -84,9 % |
| Reduccion de RSS (CTC disperso) | -35,5 MiB | -35,5 MiB |

## Requisitos de hardware

- VRAM/RAM estimada: 273 MiB (Q4_K), 315 MiB (Q5_0), 467 MiB (Q8_0), 896 MiB (F16). Cabe en cualquier GPU consumer y en equipos sin GPU.
- GPU recomendadas: no se especifican modelos concretos; el README indica Vulkan para GPU/iGPU y CPU pura como alternativa. Con 315 MiB en Q5_0 funciona en cualquier iGPU con soporte Vulkan.
- Cabe en GPU consumer: sí, en todas, dado el tamaño reducido de los pesos.
- Opciones de despliegue: llama-voice.cpp (runtime nativo C++20/ggml, CLI `llama-voice-cli`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 78,7x tiempo real en batch y 39,5x en single con Q4_K en CPU pura; 177,4x en batch y 56,4x en single con Q5_0 en Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-Nano-GGUF | 455,9 M | no disponible | 14 | Apache-2.0 (pesos) | GGUF |
| Cohere-Transcribe-2.0-GGUF (2B) | ~2 B (según README) | no disponible | no disponible | Apache-2.0 (upstream) | GGUF |
| Whisper-Large-v3-Turbo-GGUF | no disponible | no disponible | no disponible (fallback para idiomas fuera de los 14) | no disponible | GGUF |

El README recomienda la variante Nano para tareas en tiempo real y la variante 2B para dictado offline y actas de reuniones con máxima precisión. Whisper-Large-v3-Turbo-GGUF se propone como fallback para idiomas fuera de los 14 soportados por Cohere. No se dispone de datos de benchmarks comparativos entre ellos.

## Limitaciones y advertencias

- Solo cubre 14 idiomas; para el resto hay que recurrir a un modelo de fallback como Whisper-Large-v3-Turbo-GGUF.
- No se han publicado métricas de precisión (WER) en la información disponible, por lo que no se puede evaluar la calidad de transcripción frente a alternativas.
- El runtime llama-voice.cpp y los conversores están bajo MITNC-1.0, una licencia MIT con exclusión para Anthropic/Claude; los equipos con escáneres de cumplimiento que marquen `LicenseRef-MITNC-1.0` deben contactar con el autor para confirmación por escrito.
- El modelo es exclusivamente ASR: no soporta tool calling, agentes, visión ni razonamiento.
- La longitud de contexto no está documentada, lo que limita el diseño de pipelines que dependan de audio de duración muy larga.
- Al ser una cuantización, las variantes Q4_K y Q5_0 pueden degradar ligeramente la precisión frente al modelo original en PyTorch/safetensors; no se publican datos de esa degradación.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; se recomienda verificar los checksums SHA-256 publicados antes de usar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runtime llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Licencia del runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/LICENSE
- Colección Local Voice AI (GGUF): https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product Hub: https://arifilabs.com/llama-voice-cpp/
