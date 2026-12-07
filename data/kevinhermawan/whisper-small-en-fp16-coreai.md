# kevinhermawan/whisper-small.en-fp16-CoreAI

## Resumen

Whisper small.en para Core AI es una conversión del modelo de reconocimiento automático del habla (ASR) Whisper small.en de OpenAI al formato Core AI de Apple, pensada para inferencia en dispositivo (on-device). El modelo original forma parte de la familia Whisper, presentada en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022), y está entrenado sobre 680.000 horas de audio débilmente supervisado. Esta versión concreta la publica Kevin Hermawan como conversión de pesos a float16, sin reentrenamiento.

El modelo resuelve la transcripción de audio en inglés a texto con una ventana de 30 segundos por segmento, y su interés radica en que está empaquetado como artefactos Core AI (`.aimodel`) que permiten ejecutar el pipeline completo en hardware Apple sin depender de un runtime de Python. Al ser la variante `small.en`, está especializada exclusivamente en inglés y renuncia al multilingüismo del Whisper base a cambio de mejor precisión en ese idioma.

La relevancia actual es de nicho: se trata de una conversión de formato para desarrolladores que quieran integrar ASR local en aplicaciones macOS/iOS mediante Core AI. No aporta mejoras de precisión respecto al original; su valor es la portabilidad y la ejecución en dispositivo con pesos en float16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | no disponible (Whisper small ronda los 244 M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana; 448 tokens de posición en el decoder (arquitectura Whisper estándar) |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el modelo de features |
| Idiomas soportados | inglés (en) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Core AI (`.aimodel`), más `tokens.json`, `manifest.json` y `LICENSE` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un transformer encoder-decoder con atención estándar. El encoder procesa características log-mel extraídas de audio de 16 kHz mono en ventanas de 30 segundos, y el decoder genera tokens de texto de forma autorregresiva. El modelo original se entrenó con supervisión débil sobre un corpus multilingüe y multitarea de 680.000 horas, sin RLHF ni DPO; es un modelo puramente supervisado con decodificación por búsqueda greedy o beam search.

Esta conversión concreta no reentrena nada: divide el modelo en tres artefactos Core AI. `features.aimodel` convierte 30 segundos de muestras a 16 kHz en características log-mel (computa en float32 y emite float16). `encoder.aimodel` recibe esas características y devuelve las claves y valores de cross-attention de cada capa del decoder. `decoder.aimodel` recibe tokens y devuelve logits junto con las puntuaciones de cross-attention de las cabezas de alineación. El autor verifica que, sobre el audio de prueba `jfk.flac` de OpenAI, los tokens greedy de la conversión coinciden con los de `generate` de Transformers.

## Capacidades

- Reconocimiento automático del habla en inglés sobre ventanas de 30 segundos.
- Transcripción con marcas de tiempo a nivel de palabra mediante las cabezas de alineación expuestas en el decoder.
- Detección de actividad de voz y segmentación implícita vía tokens especiales en `manifest.json`.
- Ejecución completamente local en dispositivo, sin llamadas a servicios externos.
- Salida de logits y puntuaciones de cross-attention que permiten implementar decodificación greedy o beam search propia.
- No soporta tool calling, function calling ni razonamiento multi-step.
- No soporta otros idiomas distintos del inglés.
- No incluye visión, audio generativo ni modo thinking.

## Casos de uso

- Transcripción de notas de voz en apps macOS/iOS: el pipeline Core AI permite convertir grabaciones de hasta 30 segundos por segmento en texto sin salir del dispositivo, preservando la privacidad del usuario.
- Subtitulado local de vídeos en inglés: usando las cabezas de alineación se pueden generar timestamps por palabra para sincronizar subtítulos en un editor o reproductor.
- Dictado por voz en herramientas de productividad: integración en un editor de texto nativo que transcribe en tiempo real con latencia baja al ejecutarse en la GPU/Neural Engine de Apple.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones de reuniones en inglés para construir un índice de texto consultable localmente.
- Asistentes de accesibilidad: conversión de voz a texto para personas con dificultades auditivas en entornos sin conectividad.
- Preprocesado de datasets de audio: generación de transcripciones preliminares en pipelines de etiquetado que luego se revisan manualmente, aprovechando que el modelo corre en hardware consumer.
- Prototipado de agentes de voz: como componente ASR de un pipeline mayor (ASR → LLM → TTS) ejecutado íntegramente en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo confirma la equivalencia de tokens greedy frente a `generate` de Transformers sobre `jfk.flac`; no aporta cifras de WER ni comparativas numéricas.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para memoria unificada de Apple Silicon. El repo ocupa 0,5 GB en float16.
- GPU recomendadas: hardware Apple con soporte Core AI (chips de la familia M y equivalentes); no está pensado para GPU NVIDIA.
- Cabe en cualquier Mac o dispositivo Apple moderno con memoria unificada suficiente para alojar los tres artefactos (del orden de 0,5 GB más overhead del runtime).
- Opciones de despliegue: runtime Core AI de Apple; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que esperan formatos GGUF o safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Whisper small.en (Core AI, esta ficha) | no disponible (~244 M según arquitectura original) | 30 s de audio | inglés | MIT | Core AI |
| openai/whisper-small.en (original) | ~244 M | 30 s de audio | inglés | MIT | safetensors / PyTorch |
| openai/whisper-small (multilingüe) | ~244 M | 30 s de audio | multilingüe | MIT | safetensors / PyTorch |
| whisper.cpp (conversión GGUF/ggml de Whisper) | ~244 M | 30 s de audio | según variante | MIT | ggml |

La diferencia clave frente al original y a whisper.cpp es el formato de despliegue: esta versión solo es útil dentro del ecosistema Core AI de Apple, mientras que las otras opciones funcionan en CPU/GPU genéricas.

## Limitaciones y advertencias

- Solo inglés: no transcribe otros idiomas, a diferencia de Whisper small multilingüe.
- Ventana fija de 30 segundos: audios más largos requieren segmentación externa y gestión de solapamientos.
- Riesgo de alucinación en audio ruidoso o silencioso, comportamiento conocido de la familia Whisper.
- Sesgos heredados del corpus de entrenamiento original de OpenAI (680.000 horas débilmente supervisado), con posible peor rendimiento en acentos no representados.
- Licencia MIT permite uso comercial, pero se mantiene el copyright de OpenAI; el autor aclara que el repo no está afiliado a Apple ni a OpenAI.
- Dependencia total del runtime Core AI: no hay pesos en safetensors ni GGUF, lo que limita la portabilidad fuera del ecosistema Apple.
- Sin datos publicados de WER ni de latencia; conviene validar el rendimiento en el caso de uso concreto antes de producción.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinhermawan/whisper-small.en-fp16-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-small.en
- Paper de Whisper: https://arxiv.org/abs/2212.04356
