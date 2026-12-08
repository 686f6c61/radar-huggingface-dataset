# Aayush9029/cohere-transcribe-2.0-nano-metal

## Resumen

Cohere Transcribe 2.0 Nano (Metal) es una exportación de pesos preconvertidos del modelo de reconocimiento automático de voz CohereLabs/cohere-transcribe-2.0-nano, publicada por el desarrollador independiente Aayush9029. No se trata de un modelo nuevo ni de un fine-tuning sobre datos adicionales, sino de una redistribución del modelo base de Cohere Labs en un formato binario alineado a 16 KiB, pensado para ser mapeado en memoria directamente sobre búferes de GPU de Apple Silicon mediante Metal. El objetivo es eliminar la conversión en tiempo de ejecución y las dependencias de Python en el proceso de inferencia.

El modelo base es un sistema de transcripción de voz (pipeline automatic-speech-recognition) con arquitectura encoder-decoder de tipo Conformer en el encoder y decoder autorregresivo, con un vocabulario de 16.384 tokens y soporte para 14 idiomas más detección automática de idioma. El repositorio ocupa 0,9 GB y contiene los pesos en FP16 (con normas, sesgos y tablas mel en FP32), además de un índice de tensores y el vocabulario.

Su relevancia es acotada pero concreta: permite ejecutar transcripción multilingüe en Macs con chip M1–M5 sin stack de Python, algo útil para aplicaciones nativas de macOS que necesitan ASR local con baja latencia de arranque y sin dependencias externas. La licencia Apache 2.0 del modelo base se hereda en esta exportación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder; encoder Conformer con convoluciones depthwise y atencion, decoder autorregresivo con cross-attention |
| Parametros totales | no disponible (el repo contiene 625 tensores en ~845 MB de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 para pesos, FP32 para normas/sesgos/tablas mel; repacking 4-bit del decoder en el dispositivo al cargar |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, el, ar, ja, zh, ko, vi, mas deteccion automatica de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.bin` binario alineado a 16 KiB, `index.json` con offsets/shapes/dtypes, `vocab.json` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base CohereLabs/cohere-transcribe-2.0-nano: un encoder Conformer (convoluciones depthwise con BatchNorm, atención multi-cabeza y SwiGLU) que procesa características mel, y un decoder autorregresivo con cross-attention hacia el encoder. El vocabulario es de 16.384 tokens y el modelo incluye prompts de decoder específicos por idioma, además de un token de detección automática de idioma (`unklang`) con dos modos de salida, `verbatim` y `clean`.

Esta exportación no aporta entrenamiento nuevo: aplica transformaciones exactas hasta el redondeo FP16 sobre los pesos originales. Concretamente, pliega las BatchNorm del encoder en las convoluciones depthwise precedentes, concatena las matrices Q, K y V de atención, fusiona las matrices gate y up del SwiGLU, premultiplica las K y V de cross-attention del decoder por la proyección puente encoder-decoder, y omite las cabezas de alineación temporal (los pesos son solo para transcripción). El repacking 4-bit del decoder se realiza en la GPU al cargar. No hay información disponible sobre el volumen de datos de entrenamiento, composición del dataset ni uso de RLHF o DPO en el material proporcionado.

## Capacidades

- Transcripción de voz a texto en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma mediante el token `unklang`.
- Dos modos de decodificación de prompts: `verbatim` y `clean`.
- Ejecución nativa en Apple Silicon (M1–M5) mediante memory-mapping directo a búferes Metal, sin conversión en tiempo de ejecución.
- Sin dependencias de Python en inferencia.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Aplicaciones nativas de macOS con dictado local: integrar el modelo en una app Swift/Objective-C que cargue `weights.bin` con `mmap` y lo enlace a `MTLBuffer`, ofreciendo dictado sin conexión y sin stack de Python.
- Subtitulado de reuniones y videollamadas en local: transcribir audio en tiempo real en el propio Mac, evitando enviar contenido sensible a servicios en la nube.
- Herramientas de accesibilidad: transcripción en vivo para personas con dificultades auditivas en entornos macOS, con arranque rápido gracias a la ausencia de conversión de pesos.
- Indexación y búsqueda de archivos de audio: procesar grabaciones por lotes en un Mac para generar transcripciones buscables, aprovechando el soporte multilingüe para archivos en varios idiomas.
- Investigación en ASR sobre Apple Silicon: usar los pesos preconvertidos como base reproducible para experimentos de decodificación y evaluación en Metal, sin depender de PyTorch.
- Transcripción multilingüe de contenido audiovisual: procesar material en cualquiera de los 14 idiomas con detección automática, útil para equipos que trabajan con fuentes en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware: Apple Silicon M1–M5 exclusivamente; la alineación de página ARM64 de 16 KiB es común a todos los Macs con Apple Silicon.
- Sistema operativo: macOS 26 o superior, necesario para las operaciones tensoriales de Metal 4 (`MetalPerformancePrimitives`) que usa el encoder.
- VRAM/memoria unificada: el repositorio ocupa 0,9 GB; los pesos en FP16 son de ~845 MB, por lo que el modelo cabe holgadamente en la memoria unificada de cualquier Mac con Apple Silicon.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; esta exportación está pensada para Metal en Apple Silicon.
- Opciones de despliegue: Petal for macOS (https://github.com/Aayush9029/petal) y cohere-metal (https://github.com/BradleyFarquharson/cohere-metal). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Metal) | no disponible (~845 MB de pesos) | no disponible | 14 + deteccion automatica | Apache 2.0 | Binario alineado 16 KiB, Metal (macOS 26+) |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | 14 + deteccion automatica | Apache 2.0 | Pesos originales del modelo base |
| Whisper (variantes de OpenAI) | no disponible en esta ficha | no disponible | multilingue | MIT (variantes) | PyTorch, GGUF, etc. |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo transcripción: las cabezas de alineación temporal se omiten en la exportación, por lo que no hay timestamps por palabra.
- Plataforma restringida: requiere Apple Silicon y macOS 26 o superior; no es utilizable en GPU NVIDIA, AMD ni en Linux.
- Dependencia de motores concretos: el formato binario está diseñado para Petal y cohere-metal; otros frameworks no podrán cargarlo sin conversión.
- Sin benchmarks publicados: no hay evidencia de precisión (WER) en esta exportación, por lo que conviene validar contra el modelo base antes de usarla en producción.
- Riesgo de alucinación en audio ruidoso o con solapamiento de hablantes: como cualquier ASR autorregresivo, puede generar texto plausible no presente en el audio.
- Sesgos: no se documentan sesgos específicos en la información disponible; hereda los del modelo base de Cohere Labs.
- Idiomas: aunque cubre 14 idiomas, no se dispone de datos de calidad por idioma.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse la atribución al modelo base de Cohere Labs y respetarse las licencias de los motores (cohere-metal es MIT).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aayush9029/cohere-transcribe-2.0-nano-metal
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor Petal for macOS: https://github.com/Aayush9029/petal
- Motor cohere-metal: https://github.com/BradleyFarquharson/cohere-metal
