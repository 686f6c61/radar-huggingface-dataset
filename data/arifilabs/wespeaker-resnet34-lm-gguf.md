# ArifiLabs/WeSpeaker-ResNet34-LM-GGUF

## Resumen

WeSpeaker-ResNet34-LM-GGUF es una cuantización en formato GGUF del modelo de reconocimiento y verificación de hablante `Wespeaker/wespeaker-voxceleb-resnet34-LM`, desarrollado originalmente por WeNet/WeSpeaker y empaquetado por ArifiLabs para su uso con el runtime nativo en C++20 `llama-voice.cpp`. Se trata de una red ResNet34-LM orientada a la extracción de embeddings de hablante de 256 dimensiones, no de un modelo generativo de lenguaje: su función es producir una huella de voz (voiceprint) a partir de audio para identificar o verificar quién habla.

El paquete ocupa 12,7 MiB en precisión F16 y está pensado para ejecutarse íntegramente en CPU (0 MiB de VRAM), lo que lo hace adecuado para sistemas embebidos, servidores domésticos y pipelines de audio en tiempo real sin acelerador gráfico. El autor reporta 37,3x de velocidad en tiempo real sobre CPU y lo sitúa como el primero de siete modelos de hablante evaluados en un conjunto de 122 clips reales de campo lejano, con 0,00 % de EER y AUC de 1,0000.

Su relevancia actual radica en que ofrece una alternativa ligera y sin dependencias de Python para tareas de identificación de hablante y bloqueo de eco en aplicaciones de voz locales, integrable junto a otros modelos de la colección de voz de ArifiLabs.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet34-LM (red convolucional para embeddings de hablante) |
| Parámetros totales | 6.630.080 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de lenguaje) |
| Tipos de cuantización | F16 (único archivo publicado) |
| Idiomas soportados | inglés (según metadatos del Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es `wespeaker-voxceleb-resnet34-LM`, una red ResNet34 con capa de agregación estadística (LM, *logarithmic mean*) que produce embeddings de hablante de 256 dimensiones. Está diseñada para tareas de *speaker recognition* y *speaker verification*, no para generación de texto. El entrenamiento original procede del proyecto WeSpeaker/WeNet sobre datos de VoxCeleb, aunque la model card de esta cuantización no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron etapas de ajuste fino adicionales.

La aportación de ArifiLabs consiste en la conversión a GGUF mediante `tools/convert_wespeaker_to_gguf.py` y la integración en el runtime C++20 `llama-voice.cpp` (módulo `src/models/speaker_id.cpp`), con soporte para *Adaptive VoicePrints* con triple guarda, agrupación automática de invitados y memoria por hablante. No se documentan innovaciones arquitectónicas sobre el modelo original; el valor añadido está en el empaquetado y el runtime.

## Capacidades

- Extracción de embeddings de hablante de 256 dimensiones a partir de audio.
- Reconocimiento de hablante (identificación entre un conjunto de voces registradas).
- Verificación de hablante (comprobación de si dos fragmentos pertenecen a la misma persona).
- Generación de *voiceprints* y tarjetas de persona por hablante.
- Bloqueo de eco propio (TTS self-echo) en aplicaciones de voz.
- Agrupación automática de invitados (*auto-guest clustering*).
- Ejecución en CPU pura sin VRAM (0 MiB) con runtime C++20.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso, al no ser un modelo de lenguaje.

## Casos de uso

- Identificación de hablante en el hogar: el modelo genera voiceprints de los miembros de la familia y permite etiquetar quién habla en grabaciones o flujos de audio domésticos, ejecutándose en CPU sin GPU.
- Verificación biométrica de voz en aplicaciones locales: se comparan embeddings de 256 dimensiones para confirmar la identidad del usuario antes de desbloquear funciones o acceder a datos.
- Bloqueo de eco en asistentes de voz: el sistema detecta cuándo el audio entrante proviene del propio TTS y lo descarta, evitando bucles de retroalimentación.
- Segmentación de reuniones con etiquetas de hablante: combinado con `Nemotron-3-Diarization-GGUF`, permite construir líneas temporales de reuniones con múltiples hablantes solapados y nombres asignados.
- Transcripción con atribución de hablante: se integra en pipelines de ASR para anotar cada segmento transcrito con la identidad del hablante detectada.
- Sistemas embebidos y edge computing: al ocupar 12,7 MiB y no requerir VRAM, es viable en dispositivos con recursos limitados para autenticación de voz offline.
- Análisis forense o archivístico de audio: agrupar fragmentos de una colección por similitud de voz para localizar intervenciones de una misma persona.

## Benchmarks y rendimiento

El autor reporta los siguientes resultados en la model card, obtenidos sobre 122 clips reales de campo lejano:

| Métrica | Valor |
|---|---|
| EER (Equal Error Rate) | 0,00 % |
| AUC | 1,0000 |
| Posición en benchmark de 7 modelos | #1 |
| Velocidad en CPU | 37,3x tiempo real |
| VRAM en GPU | 0 MiB |

No se han publicado resultados de benchmarks estándar (VoxCeleb EER, MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB (ejecución íntegra en CPU).
- GPU recomendadas: no requiere GPU; el runtime emplea CPU por defecto (`--speaker-id-cpu`).
- Cabe en cualquier equipo consumer, incluidos dispositivos embebidos, gracias a su tamaño de 12,7 MiB en F16.
- Opciones de despliegue: `llama-voice-cli` y `llama-voice-server` del proyecto `ArifiLabs/llama-voice.cpp`; no se mencionan vLLM, llama.cpp estándar, Ollama ni TGI.
- Latencia y throughput: 37,3x tiempo real en CPU pura según el autor (no se especifica la CPU empleada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeSpeaker-ResNet34-LM-GGUF (este) | 6,63 M | no aplica | 0,00 % EER, AUC 1,0000 en 122 clips (autor) | Apache-2.0 | GGUF, 12,7 MiB |
| Wespeaker/wespeaker-voxceleb-resnet34-LM | 6,63 M (original) | no aplica | no disponible en la información | Apache-2.0 | pesos originales en HF |
| Nemotron-3-Diarization-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF (complementario, no sustituto) |

No se dispone de datos suficientes para comparar con otros modelos de hablante de la misma categoría (por ejemplo, ECAPA-TDNN o x-vector) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde instrucciones; su único propósito es la extracción de embeddings de hablante.
- El benchmark reportado (0,00 % EER, AUC 1,0000) procede de un conjunto propio de 122 clips y no de un benchmark estándar como VoxCeleb; debe interpretarse con cautela.
- Los metadatos declaran únicamente inglés como idioma soportado, aunque la tarea es acústica y no lingüística.
- Riesgo de degradación en condiciones de ruido, campo lejano extremo o solapamiento de voces; el autor recomienda combinarlo con un modelo de diarización para reuniones con varios hablantes.
- La licencia de los pesos es Apache-2.0, pero el runtime, los conversores y la documentación de ArifiLabs se distribuyen bajo MITNC-1.0 (MIT con exclusión para Anthropic/Claude), lo que puede requerir revisión en equipos de cumplimiento corporativo.
- No se documentan sesgos específicos ni tasas de alucinación (no aplica al no ser generativo).
- El repositorio figura con tamaño 0.0 GB en los metadatos del Hub pese a contener un archivo de 12,7 MiB, lo que puede indicar un cálculo incompleto del tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/WeSpeaker-ResNet34-LM-GGUF
- Modelo original: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM
- Runtime C++20: https://github.com/ArifiLabs/llama-voice.cpp
- Licencia del runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/LICENSE
- Colección de voz GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product Hub: https://arifilabs.com/llama-voice-cpp/
