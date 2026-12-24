# ArifiLabs/llama-voice-gguf

## Resumen

`ArifiLabs/llama-voice-gguf` es un paquete de descarga "todo en uno" en formato GGUF que respalda el comando `llama-voice-cli --download` de los perfiles `lite`, `balanced` y `studio` del proyecto open source [ArifiLabs/llama-voice.cpp](https://github.com/ArifiLabs/llama-voice.cpp). No es un modelo de lenguaje conversacional al uso: es un ensamblaje de peso que reúne los GGUFs necesarios de una pipeline completa de voz local (limpieza de señal, detección de actividad vocal y turnos, STT, identificación y diarización de hablantes, TTS y códecs de audio) y actúa además como índice maestro de los 25 repositorios GGUF de voz individuales que publica el mismo autor.

El paquete se distribuye como librería `gguf` y pipeline `audio-to-audio`, con licencia Apache-2.0, un total de 455.944.695 parámetros según los metadatos del Hub y un tamaño de repositorio de 2,5 GB. Los perfiles de descarga son `lite` (485 MiB, solo CPU), `balanced` (834 MiB, orientado a domótica y clonación) y `studio` (986 MiB, reuniones de hasta 8 hablantes y audio de 48 kHz), de modo que el usuario solo descarga los GGUF verificados por SHA-256 que necesita, sin depender de Python.

Su relevancia actual está en que propone una alternativa de inferencia de voz completamente local, verificada en `llama-voice.cpp v0.7.3` con rendimientos declarados de 161x a 654x RT en CPU sin uso de VRAM, lo que habilita asistentes de voz, dictado y procesado de reuniones en máquinas sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (empaquetado de múltiples modelos GGUF de pipeline de voz; no se detalla la arquitectura interna de cada componente en la información proporcionada) |
| Parametros totales | 455.944.695 (metadatos Hub, suma del paquete) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; se menciona explícitamente `Q5_0` en el modelo OmniVoice citado en la model card. No se detalla el conjunto completo de cuantizaciones del paquete |
| Idiomas soportados | No disponibles a nivel de repo. En la model card se citan: 99 idiomas (Whisper Large v3 Turbo, Whisper Tiny), 14 idiomas (Cohere Transcribe 2.0 Nano y 2B), 9 idiomas (Kokoro-82M), 600+ idiomas (OmniVoice) y francés/bosnio como ejemplos de clonación |
| Licencia | Apache-2.0 (paquete principal); los repos referenciados tienen licencias mixtas: Apache-2.0, MIT, BSD-2-Clause, OpenMDW-1.1, Breeze-NC y CC-BY-NC-4.0 |
| Formato de pesos | GGUF (verificados por SHA-256) |

## Arquitectura y entrenamiento

El repositorio no expone una arquitectura única de red neuronal, sino un empaquetado por etapas de inferencia de voz. Según la model card, la pipeline se organiza en cinco fases: (1) limpieza —denoisers causales de 16/48 kHz en `DPDFNet-GGUF` y extracción de hablante objetivo en solapamiento de 24 ms en `VoxLock-GGUF`—; (2) gestión de turnos —VAD más detección de fin de turno en `SAVA-GGUF` (25,5M parámetros), `Silero-VAD-v5-GGUF` (1,18 MiB), turn-taking estéreo full-duplex `Srota-Turn-GGUF`, wake word `openWakeWord-GGUF` y clasificador de conversación ambiental `Sidechat-GGUF`—; (3) STT —`Cohere-Transcribe-2.0-Nano-GGUF` (14 idiomas), `Cohere-Transcribe-2.0-GGUF` (2B parámetros), `Whisper-Large-v3-Turbo-GGUF` (582 MiB, 99 idiomas) y `Whisper-Tiny-GGUF` (36,9 MiB), además de `Moonshine-Streaming-Medium-GGUF` en inglés con Conformer en streaming—; (4) identificación —`WeSpeaker-ResNet34-LM-GGUF` para huella de voz y `Nemotron-3-Diarization-GGUF` para diarización con solapamiento de hasta 8 hablantes—; y (5) síntesis —`OmniVoice-GGUF`, `Qwen3-TTS-12Hz-GGUF`, `Breeze-TTS-2-GGUF`, `Kokoro-82M-GGUF`, `Kale-TTS-1-Nano-GGUF`, `Reverb-TTS-GGUF` y el códec `Higgs-Audio-V2-Codec-GGUF`.

En cuanto a entrenamiento, la información proporcionada no documenta el corpus, el número de tokens ni si hubo RLHF o DPO en los modelos subyacentes; solo se indican prestaciones de inferencia verificadas en `llama-voice.cpp v0.7.3`, como la decodificación de audio con códec `Higgs-Audio-V2`, la utilización de `Auto-relock` con AEC Bluetooth de 400 ms y el uso de 0 bytes de pesos en GPU (0 MiB de VRAM) en los perfiles CPU. Se mencionan también innovaciones de la cadena: `Breeze-TTS-2` con Dual-CFG teatral y marcadores inline del tipo `(laugh)`/`(sigh)`, `Kokoro-82M` con 54 voces y 9 idiomas en un solo paquete, y `Kale-TTS-1-Nano` de 22,6 MiB solo CPU con 118,5x RT.

## Capacidades

- Procesado completo de voz local: denoising, extracción de hablante objetivo, VAD, detección de fin de turno, wake word y clasificación de conversación ambiental.
- Reconocimiento automático del habla (STT) con varios modelos seleccionables: 14 idiomas en la familia Cohere Transcribe y 99 idiomas en la familia Whisper; inglés en streaming con Moonshine Conformer.
- Identificación biométrica de hablantes mediante huella de voz (`WeSpeaker-ResNet34-LM`) y diarización con solapamiento de hasta 8 hablantes (`Nemotron-3-Diarization`).
- Síntesis de voz (TTS): clonación zero-shot a partir de 5 s de audio y Voice Design con 600+ idiomas en `OmniVoice`; streaming de 12 Hz con instrucciones en `Qwen3-TTS-12Hz` (512 ms hasta el primer audio); 54 voces y 9 idiomas en `Kokoro-82M`; TTS minimalista de 22,6 MiB en `Kale-TTS-1-Nano`; clonación multilingüe por difusión enmascarada a 12x RT en `Reverb-TTS`.
- Códec de audio `Higgs-Audio-V2-Codec` requerido por la cadena de audio-a-audio.
- Integración con Wyoming y `llama-voice.cpp` como runtime nativo sin Python.
- Audio de alta cadencia: 48 kHz en el perfil `studio` y filtros causales de 16/48 kHz en la limpieza.
- Independencia de GPU: perfil `lite` solo CPU y varios componentes con 0 MiB de VRAM en uso.

## Casos de uso

- Asistente de voz para domótica: la combinación `DPDFNet-8` + `Cohere 2.0 Nano` + `LavaSR v2`/`AP-BWE` está pensada por el autor para respuestas en vivo por debajo de 200 ms sin competir con un LLM de texto local, lo que encaja en dispositivos tipo Raspberry Pi o mini-PC sin GPU.
- Dictado continuo en escritorio: `Cohere-Transcribe-2.0-GGUF` (2B, 57,7x RT) y `Cohere-Transcribe-2.0-Nano-GGUF` (177x RT con Vulkan, 79x RT en CPU) cubren 14 idiomas y se pueden encadenar con `SAVA-GGUF` para segmentar intervenciones de forma automática.
- Transcripción de reuniones con atribución de hablante: `Nemotron-3-Diarization-GGUF` (8 hablantes con solapamiento, 360,7x RT en Vulkan) más `WeSpeaker-ResNet34-LM` para reconocer voces y `Whisper-Large-v3-Turbo-GGUF` como respaldo en 99 idiomas.
- Locución y doblaje para vídeo y pódcast: `Breeze-TTS-2` con marcadores `(laugh)`/`(sigh)` y `Overtone Base 48 kHz` proporcionan timbre y expresividad, siempre dentro del uso no comercial que impone la licencia Breeze-NC.
- Clonación de voz multilingüe en el borde: `OmniVoice Q5_0` (414 MiB, ~4x RT) más `Overtone Base 48 kHz` permite generar variantes regionales o imitar una voz a partir de 5 s de audio en un portátil sin GPU.
- Alertas y avisos locales de baja latencia: `Kokoro-82M` (162 MiB, 22,8x RT) o `Kale-TTS-1-Nano` (22,6 MiB, 91x CPU) sirven para leer resultados de cálculo o código en una máquina de 8 GB sin aceleración.
- Aplicaciones de tipo kiosco o asistente siempre encendido: `openWakeWord-GGUF` (4,71 MiB, cinco palabras de activación, ~3% de CPU) y `Sidechat-GGUF` (37,3 MiB) filtran ruido de fondo de televisión o conversaciones ajenas antes de activar el turno.
- Integración con Home Assistant y otros clientes Wyoming: el runtime `llama-voice-cli` y el soporte de Wyoming permiten colgar la pipeline como servicio local de voz sin levantar Python ni dependencias externas.

## Benchmarks y rendimiento

La información disponible no incluye métricas como MMLU, HumanEval o GSM8K —no son modelos de lenguaje—, pero sí rendimientos en tiempo real (RT), tiempo hasta el primer audio (TTFA) y tamaño. Se resumen a continuación los datos citados en la model card:

| Componente | Dato | Notas |
|---|---|---|
| Paquete completo `llama-voice.cpp v0.7.3` | 161x a 654x RT en CPU (0 MiB GPU) | Auto-relock 400 ms BT AEC |
| Perfil `lite` | 485 MiB | Solo CPU |
| Perfil `balanced` | 834 MiB | Domótica y clonación |
| Perfil `studio` | 986 MiB | 8 hablantes y 48 kHz |
| `SAVA-GGUF` (VAD + EOT) | 29,3x RT | 1 núcleo de CPU |
| `Silero-VAD-v5-GGUF` | 1.819x RT | 1,18 MiB |
| `Srota-Turn-GGUF` | 8,35 ms | Turn-taking estéreo full-duplex |
| `openWakeWord-GGUF` | ~3% CPU | 4,71 MiB, 24/7 |
| `Cohere-Transcribe-2.0-Nano-GGUF` | 177x RT (Vulkan) / 79x RT (CPU) | 14 idiomas |
| `Cohere-Transcribe-2.0-GGUF` | 57,7x RT | 2B parámetros |
| `Nemotron-3-Diarization-GGUF` | 360,7x RT (Vulkan) / 140x RT (CPU) | 8 hablantes con solapamiento |
| `OmniVoice-GGUF` | 4,52x RT / ~4x RT en Q5_0 | 414 MiB, 600+ idiomas |
| `Qwen3-TTS-12Hz-GGUF` | 512 ms TTFA | Streaming, `--instruct` |
| `Kokoro-82M-GGUF` | 22,8x RT | 54 voces, 9 idiomas |
| `Kale-TTS-1-Nano-GGUF` | 118,5x RT / 91x CPU | 22,6 MiB, solo CPU |
| `Reverb-TTS-GGUF` | 12x RT | Clonación multilingüe por difusión |

No se han publicado resultados de benchmarks de precisión (WER, MOS, DER) en la información proporcionada.

## Requisitos de hardware

- VRAM: 0 MiB en inferencia CPU-only para el perfil `lite`, según el autor (0 bytes de pesos en GPU en la medición de referencia). No se da VRAM estimada para los perfiles `balanced` y `studio`; el repo ocupa 2,5 GB, por lo que el almacenamiento necesario está entre 0,5 y 1 GB por perfil descargado, más las copias verificadas.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información proporcionada. Se menciona aceleración Vulkan en las métricas de `Cohere-Transcribe-2.0-Nano-GGUF` y `Nemotron-3-Diarization-GGUF`, lo que sugiere GPUs de escritorio y APUs con soporte Vulkan; el resto de las cifras son sobre CPU.
- ¿Cabe en GPU de consumo? El diseño está pensado para ejecutarse sin GPU; con hasta 986 MiB por perfil, cualquier equipamiento con unos pocos GB de RAM/VRAM podría albergar el paquete. No se confirma un binomio concreto GPU/modelo en la información disponible.
- Despliegue: runtime nativo `llama-voice-cli` de `llama-voice.cpp` (con descarga verificada por SHA-256), integración Wyoming y ficheros GGUF utilizables por herramientas compatibles con GGUF. No se menciona soporte explícito de vLLM, Ollama o TGI.
- Latencia y throughput: las cifras RT anteriores (161x a 654x RT en CPU, 512 ms TTFA en `Qwen3-TTS-12Hz`, 8,35 ms de turn-taking en `Srota-Turn`, respuestas por debajo de 200 ms en domótica) son las indicadas por el autor; no hay latencias específicas por perfil publicadas.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos equivalentes de empaquetado de voz todo-en-uno con los que comparar directamente. A modo de referencia, se listan los componentes que el propio autor considera alternativas dentro de su catálogo de 25 repos:

| Modelo / solución | Parámetros | Idiomas | Rendimiento declarado | Licencia |
|---|---|---|---|---|
| `ArifiLabs/llama-voice-gguf` (este paquete) | 455,9M (metadatos Hub) | Depende del perfil; hasta 99 en STT y 600+ en TTS | 161x–654x RT CPU (runtime v0.7.3) | Apache-2.0 |
| `Cohere-Transcribe-2.0-GGUF` (STT alternativo) | 2B | 14 | 57,7x RT | Apache-2.0 |
| `Whisper-Large-v3-Turbo-GGUF` (STT alternativo) | No disponible | 99 | No disponible (582 MiB; 0 VRAM en reposo) | MIT |
| `OmniVoice-GGUF` (TTS alternativo) | No disponible | 600+ | ~4x RT en Q5_0 (414 MiB) | Apache-2.0 |

No disponible para una comparativa con soluciones fuera del catálogo del autor.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no se deben esperar capacidades de razonamiento, generación de código o matemáticas; el pipeline es exclusivamente audio-a-audio.
- Licencias mixtas en los modelos referenciados: `Breeze-TTS-2` usa Breeze-NC y `Reverb-TTS-GGUF` usa CC-BY-NC-4.0, es decir, restricciones de uso no comercial en esos dos componentes. Otros son Apache-2.0, MIT, BSD-2-Clause y OpenMDW-1.1; conviene revisar cada componente antes de un despliegue comercial.
- Los perfiles `balanced` y `studio` incluyen componentes con licencia NC; un uso comercial estricto debería limitarse a los componentes Apache-2.0/MIT.
- El paquete se describe como un "bundle" de descarga y un índice; no es un único modelo entrenado de forma conjunta, por lo que la calidad final depende de la combinación elegida y del runtime `llama-voice.cpp` (probado en la versión específica v0.7.3).
- Las métricas de rendimiento (RT, TTFA, 161x–654x RT) son cifras declaradas por el autor y no han sido verificadas de forma independiente en la información disponible; pueden variar según hardware, sistema operativo y configuración de cuantización.
- No se documentan sesgos, tasas de error (WER, DER, MOS) ni alucinaciones de transcripción o síntesis; la model card no aporta evaluaciones de calidad objetiva.
- En TTS, los componentes con clonación de voz (`OmniVoice`, `Reverb-TTS`) permiten imitar voces a partir de 5 s de audio; el uso de la clonación plantea riesgos legales y éticos que no quedan cubiertos por la licencia técnica.
- No se especifica compatibilidad con runtimes distintos de `llama-voice.cpp`; la afirmación de que los GGUF son utilizables por otras herramientas no se detalla.
- La información sobre LONGITUD de contexto, arquitecturas internas de cada modelo y cuantizaciones concretas por componente no está disponible en los datos proporcionados.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/llama-voice-gguf
- Repositorio del runtime: https://github.com/ArifiLabs/llama-voice.cpp
- Comparativas en vivo con los 25 modelos: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Colección ArifiLabs Local Voice AI (GGUF): https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- DPDFNet-GGUF: https://huggingface.co/ArifiLabs/DPDFNet-GGUF
- VoxLock-GGUF: https://huggingface.co/ArifiLabs/VoxLock-GGUF
- SAVA-GGUF: https://huggingface.co/ArifiLabs/SAVA-GGUF
- Silero-VAD-v5-GGUF: https://huggingface.co/ArifiLabs/Silero-VAD-v5-GGUF
- Srota-Turn-GGUF: https://huggingface.co/ArifiLabs/Srota-Turn-GGUF
- openWakeWord-GGUF: https://huggingface.co/ArifiLabs/openWakeWord-GGUF
- Sidechat-GGUF: https://huggingface.co/ArifiLabs/Sidechat-GGUF
- Cohere-Transcribe-2.0-Nano-GGUF: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF
- Cohere-Transcribe-2.0-GGUF: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-GGUF
- Whisper-Large-v3-Turbo-GGUF: https://huggingface.co/ArifiLabs/Whisper-Large-v3-Turbo-GGUF
- Whisper-Tiny-GGUF: https://huggingface.co/ArifiLabs/Whisper-Tiny-GGUF
- Moonshine-Streaming-Medium-GGUF: https://huggingface.co/ArifiLabs/Moonshine-Streaming-Medium-GGUF
- WeSpeaker-ResNet34-LM-GGUF: https://huggingface.co/ArifiLabs/WeSpeaker-ResNet34-LM-GGUF
- Nemotron-3-Diarization-GGUF: https://huggingface.co/ArifiLabs/Nemotron-3-Diarization-GGUF
- OmniVoice-GGUF: https://huggingface.co/ArifiLabs/OmniVoice-GGUF
- Qwen3-TTS-12Hz-GGUF: https://huggingface.co/ArifiLabs/Qwen3-TTS-12Hz-GGUF
- Breeze-TTS-2-GGUF: https://huggingface.co/ArifiLabs/Breeze-TTS-2-GGUF
- Kokoro-82M-GGUF: https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF
- Kale-TTS-1-Nano-GGUF: https://huggingface.co/ArifiLabs/Kale-TTS-1-Nano-GGUF
- Reverb-TTS-GGUF: https://huggingface.co/ArifiLabs/Reverb-TTS-GGUF
- Higgs-Audio-V2-Codec-GGUF: https://huggingface.co/ArifiLabs/Higgs-Audio-V2-Codec-GGUF
