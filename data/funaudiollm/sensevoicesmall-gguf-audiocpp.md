# FunAudioLLM/SenseVoiceSmall-GGUF-audiocpp

## Resumen

SenseVoiceSmall-GGUF-audiocpp es una exportación en formato GGUF del modelo de reconocimiento automático del habla SenseVoiceSmall, desarrollado por FunAudioLLM (equipo vinculado a QwenAudio y al ecosistema FunASR). El modelo original es un encoder de ASR no autorregresivo de 234 millones de parámetros que transcribe audio en chino, inglés, cantonés, japonés y coreano, con detección de idioma y de eventos acústicos.

Esta variante concreta está empaquetada para el runtime audio.cpp, una implementación en C++ basada en ggml orientada a ejecución en CPU. El archivo GGUF es autocontenido: incorpora la especificación `sense_asr` schema-v1, metadatos de SenseVoice, vocabulario SentencePiece, tensores CMVN y 919 tensores del modelo, de modo que se carga sin necesidad de `--model-spec-override`.

Su relevancia práctica es que permite transcripción local en CPU sin dependencias de Python ni de GPU, con un único archivo de 254 MB en cuantización Q8_0. Es una opción adecuada para despliegues en dispositivos, transcripción offline y pipelines donde el coste de inferencia en servidor no está justificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de ASR no autorregresivo (SenseVoiceSmall, familia FunASR) exportado a GGUF para audio.cpp |
| Parametros totales | 233.999.728 (aproximadamente 234 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; no se especifica ventana en tokens) |
| Tipos de cuantizacion | Q8_0 (única variante publicada en este repositorio) |
| Idiomas soportados | Chino (zh), inglés (en), cantonés (yue), japonés (ja), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `sensevoice-small-q8-audiocpp-v1.gguf`, 254.211.200 bytes) |

## Arquitectura y entrenamiento

SenseVoiceSmall es un modelo de reconocimiento del habla de tipo encoder no autorregresivo, entrenado dentro del ecosistema FunASR. A diferencia de los modelos seq2seq con decoder, produce la transcripción en una pasada, lo que reduce la latencia de inferencia. El paquete GGUF exportado incluye los tensores CMVN (normalización de medias y varianzas) necesarios para el preprocesado de características acústicas, el vocabulario SentencePiece y 919 tensores del modelo.

La exportación se realizó desde `FunAudioLLM/SenseVoiceSmall`, revisión `3847d57b6bdf2dd8875cb1508d2af43d80a16bf7`, mediante el exportador oficial `runtime/llama.cpp/export_sensevoice_gguf.py` con `--wtype q8_0` y `--model-spec`. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que la transcripción de ejemplo obtenida con el archivo Q8 coincidió con la del modelo original cargado con una especificación externa.

## Capacidades

- Reconocimiento automático del habla (ASR) en chino, inglés, cantonés, japonés y coreano.
- Detección automática de idioma en la entrada de audio.
- Detección de eventos acústicos (el modelo original SenseVoice incluye esta capacidad; el repositorio no detalla el conjunto exacto de etiquetas).
- Inferencia en CPU mediante el runtime audio.cpp, sin GPU ni Python.
- Procesamiento de audio WAV mono a 16 kHz (el ejemplo del autor remuestrea con FFmpeg a `-ar 16000 -ac 1`).
- Salida de transcripción a fichero de texto mediante `--text-out`.
- Opción `audio_chunk_mode=none` para procesar el audio como un bloque único.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso: es un modelo puramente de transcripción.

## Casos de uso

- Transcripción local en escritorio: un usuario descarga el binario de audio.cpp y el GGUF de 254 MB y transcribe grabaciones en su propio equipo sin enviar audio a servidores externos. Es adecuado por el tamaño reducido y la ejecución en CPU.
- Subtitulado y actas de reuniones en entornos sin GPU: el modelo procesa audio WAV mono a 16 kHz y genera un fichero de texto, integrable en scripts de postprocesado.
- Atención al cliente en mercados asiáticos: cubre chino, cantonés, japonés y coreano en un único modelo, lo que simplifica el despliegue multilingüe frente a mantener varios modelos por idioma.
- Pipelines de CI/CD para pruebas de voz: al ser un binario C++ autocontenido, puede ejecutarse en runners sin Python para validar regresiones de transcripción sobre un conjunto fijo de audios.
- Transcripción offline en dispositivos con recursos limitados (edge): el peso de 254 MB en Q8_0 permite ejecución en CPU de portátiles y mini-PC.
- Archivado y búsqueda de contenido hablado: transcripción masiva de grabaciones para indexación posterior en sistemas de búsqueda textual.
- Evaluación comparativa de runtimes: útil para comparar la calidad del export GGUF frente al modelo original (el autor documenta una diferencia concreta en una palabra: "开饭" frente a "开放" en el ejemplo publicado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento cualitativo es la comparación de transcripción del ejemplo del autor entre Q8 en Apple silicon con audio.cpp v0.9.9 y la demo en CPU del modelo original, donde ambos capturaron el horario pero difirieron en una palabra ("开饭" frente a "开放"). No se proporcionan cifras de latencia, throughput ni WER.

## Requisitos de hardware

- VRAM estimada: no aplica en el backend CPU; el archivo Q8_0 ocupa 254.211.200 bytes (aproximadamente 242 MiB) y debe caber en RAM junto con el runtime.
- GPU recomendadas: no se documenta backend GPU en la información proporcionada; el ejemplo oficial usa `--backend cpu`.
- Cabe en cualquier equipo consumer: el tamaño de 254 MB es compatible con portátiles, mini-PC y dispositivos edge; el autor reporta ejecución en Apple silicon.
- Opciones de despliegue: binario `audiocpp_cli` de las releases de audio.cpp (macOS y Linux en el ejemplo), con dependencias de curl y FFmpeg para la descarga y el remuestreo. El repositorio advierte que el runtime FunASR llama.cpp usa un paquete GGUF distinto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| SenseVoiceSmall-GGUF-audiocpp (este) | 234 M | zh, en, yue, ja, ko | No disponible | Apache 2.0 | GGUF para audio.cpp, CPU |
| SenseVoiceSmall (original) | 234 M | zh, en, yue, ja, ko | No disponible | Apache 2.0 | Pesos originales FunASR / PyTorch |
| SenseVoiceSmall-GGUF (FunASR llama.cpp) | 234 M | zh, en, yue, ja, ko | No disponible | Apache 2.0 | GGUF para llama.cpp, paquete distinto |

La diferencia entre las tres variantes es el runtime y el empaquetado, no el modelo base. No se dispone de datos de benchmarks que permitan comparar la calidad de transcripción entre ellas ni frente a otros modelos de ASR.

## Limitaciones y advertencias

- Solo se publica la cuantización Q8_0; no hay variantes de menor precisión para reducir aún más el peso.
- El ejemplo del autor muestra una discrepancia de transcripción frente al modelo original ("开饭" frente a "开放"), por lo que conviene validar la precisión del export en el dominio de uso antes de producción.
- El repositorio advierte explícitamente de que el runtime FunASR llama.cpp utiliza un paquete GGUF diferente; mezclar binarios y archivos de ambos ecosistemas puede fallar.
- El formato de entrada esperado en el ejemplo es WAV mono a 16 kHz; otros formatos o frecuencias requieren remuestreo previo (FFmpeg en el ejemplo).
- Cobertura lingüística limitada a cinco idiomas (zh, en, yue, ja, ko); no se documenta soporte de otros idiomas.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de ASR, los errores se manifiestan como sustituciones u omisiones en la transcripción.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia.
- No se especifican requisitos de memoria RAM del runtime ni límites máximos de duración de audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FunAudioLLM/SenseVoiceSmall-GGUF-audiocpp
- Modelo original: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Demo en el navegador: https://huggingface.co/spaces/FunAudioLLM/SenseVoice
- Código fuente SenseVoice y exportador: https://github.com/QwenAudio/SenseVoice
- Exportador llama.cpp: https://github.com/QwenAudio/SenseVoice/tree/main/runtime/llama.cpp
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
- Releases de audio.cpp: https://github.com/0xShug0/audio.cpp/releases
- FunASR: https://github.com/modelscope/FunASR
- Guía de despliegue local (inglés): https://www.funasr.com/en/deploy/audio-cpp.html
- Guía de despliegue local (chino): https://www.funasr.com/deploy/audio-cpp.html
- Guías de despliegue industrial FunASR: https://www.funasr.com/
- Paquete GGUF para FunASR llama.cpp: https://huggingface.co/FunAudioLLM/SenseVoiceSmall-GGUF
