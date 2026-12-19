# FunAudioLLM/Fun-ASR-Nano-2512

## Resumen

Fun-ASR-Nano-2512 es un modelo de reconocimiento automático del habla (ASR) *end-to-end* de 800 millones de parámetros desarrollado por FunAudioLLM, el equipo detrás del ecosistema FunASR. Está diseñado para transcribir audio en chino, inglés y japonés, con especial énfasis en la cobertura del chino: incluye 26 acentos regionales y siete grupos dialectales (wu, cantonés, min, hakka, gan, xiang y jin), además de reconocimiento de letras de canciones y de rap.

El checkpoint se publica bajo licencia Apache 2.0 y se distribuye a través de la librería FunASR, con soporte declarado para despliegue en vLLM y para ejecución en CPU mediante archivos GGUF y llama.cpp. Su tamaño reducido (800M de parámetros) lo sitúa como alternativa ligera a Whisper para escenarios de transcripción en tiempo real, *streaming* y uso de *hotwords* (listas de palabras clave para sesgar la decodificación).

La relevancia actual del modelo radica en dos factores: por un lado, cubre un hueco poco atendido en ASR open source, como es la transcripción precisa de dialectos y acentos regionales chinos; por otro, ofrece una ruta de despliegue completa (Hugging Face, ModelScope, vLLM, llama.cpp) con licencia permisiva, lo que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR end-to-end de la familia Fun-ASR) |
| Parametros totales | 800M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existen pesos GGUF para ejecucion en CPU) |
| Idiomas soportados | chino (incluye 7 dialectos y 26 acentos regionales), ingles, japones; el checkpoint MLT hermano cubre 31 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 6,1 GB; version GGUF publicada aparte) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo; se describe como un sistema ASR *end-to-end* integrado en el ecosistema FunASR, que agrupa ASR, VAD (detección de actividad de voz), puntuación, diarización de hablantes, emoción/eventos y LLM-ASR. El modelo tiene 800M de parámetros y se entrenó con "decenas de millones de horas" de audio para chino, inglés y japonés, según declara el autor.

Entre las capacidades técnicas destacadas por el autor figuran el reconocimiento en *streaming*, el uso de *hotwords* para sesgar la transcripción hacia términos específicos y el reconocimiento de letras de canciones y rap. El checkpoint hermano Fun-ASR-MLT-Nano-2512, con los mismos 800M de parámetros, amplía la cobertura a 31 idiomas (coreano, vietnamita, indonesio, tailandés, malayo, filipino, árabe, hindi y varios idiomas europeos) y se entrenó con cientos de miles de horas de audio. No se especifican en la información disponible detalles sobre el dataset de entrenamiento, el uso de RLHF/DPO ni innovaciones concretas de decodificación.

## Capacidades

- Reconocimiento automático del habla *end-to-end* en chino, inglés y japonés.
- Cobertura del chino con 26 acentos regionales (Henan, Shanxi, Hubei, Sichuan, Chongqing, Yunnan, Guizhou, Guangdong, Guangxi y más de 20 regiones adicionales) y siete grupos dialectales: wu, cantonés, min, hakka, gan, xiang y jin.
- Reconocimiento de acentos regionales en inglés y japonés.
- Reconocimiento de letras de canciones y de habla rap.
- Modo *streaming* para transcripción en tiempo real.
- Soporte de *hotwords* para sesgar la decodificación hacia vocabulario específico.
- Integración con el ecosistema FunASR (VAD, puntuación, diarización de hablantes, emoción/eventos).
- Despliegue en vLLM y ejecución en CPU mediante GGUF y llama.cpp.
- No se documentan en la información disponible capacidades de *tool calling*, agentes, visión ni audio generativo.

## Casos de uso

- Transcripción de atención al cliente en chino: el modelo reconoce acentos regionales y dialectos, lo que permite transcribir llamadas de usuarios de distintas provincias sin necesidad de modelos específicos por región.
- Subtitulado y transcripción de contenido audiovisual en tiempo real: el soporte de *streaming* permite generar subtítulos conforme se reproduce el audio, útil para plataformas de vídeo y retransmisiones.
- Reconocimiento de letras de canciones y rap: capacidad declarada explícitamente por el autor, aplicable a servicios de karaoke, identificación de letras o indexación de catálogos musicales.
- Sesgado de vocabulario con *hotwords*: en dominios con terminología propia (médico, legal, nombres de producto), las listas de palabras clave mejoran la precisión de la transcripción sin reentrenar el modelo.
- Despliegue en CPU sin Python: mediante los archivos GGUF y llama.cpp se puede ejecutar la transcripción en entornos sin GPU, útil para dispositivos de borde o servidores sin acelerador.
- Integración en pipelines FunASR completos: combinado con VAD, puntuación y diarización de hablantes, permite generar transcripciones estructuradas con turnos de habla para actas de reuniones o análisis de llamadas.
- Procesamiento de audio multilingüe en inglés y japonés: adecuado para transcripción de contenido en esos idiomas con variantes regionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card figura con la lista de resultados vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 800M de parámetros, la inferencia en precisión completa requeriría del orden de 2-3 GB, aunque este dato no está confirmado por el autor.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no confirmada en la información disponible.
- Ejecución en CPU: soportada mediante archivos GGUF y llama.cpp, según enlaces de la model card.
- Opciones de despliegue: FunASR (librería nativa), vLLM, llama.cpp con GGUF; demo en Hugging Face Spaces y ModelScope Studio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Fun-ASR-Nano-2512 | 800M | chino (7 dialectos, 26 acentos), ingles, japones | Apache 2.0 | *Streaming*, *hotwords*, letras y rap |
| Fun-ASR-MLT-Nano-2512 | 800M | 31 idiomas (incluye coreano, vietnamita, tailandes, arabe, hindi y varios europeos) | Apache 2.0 | Mismo tamano, cobertura multilingue ampliada |
| Whisper (familia) | no disponible en la informacion | multilingue | MIT (segun la informacion disponible del ecosistema) | Alternativa citada por el autor en las etiquetas del modelo |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint reconoce únicamente chino, inglés y japonés; para los 31 idiomas del ecosistema hay que cargar el checkpoint separado Fun-ASR-MLT-Nano-2512.
- El argumento de idioma guía la transcripción con los pesos cargados, pero cambiarlo no conmuta entre checkpoints.
- El ruso queda fuera de las listas de idiomas publicadas para ambos modelos.
- No hay resultados de benchmarks publicados en la información disponible, por lo que el rendimiento relativo frente a Whisper u otras alternativas no está verificado de forma independiente.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- La arquitectura interna, la composición del dataset de entrenamiento y los detalles de cuantización no están disponibles en la model card.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos y datasets del ecosistema FunASR que se integren junto al checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Modelo en ModelScope: https://modelscope.cn/models/FunAudioLLM/Fun-ASR-Nano-2512
- Checkpoint multilingüe hermano: https://huggingface.co/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- Archivos GGUF: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-GGUF
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/FunAudioLLM/Fun-ASR-Nano
- Demo en ModelScope Studio: https://modelscope.cn/studios/FunAudioLLM/Fun-ASR-Nano
- Repositorio FunASR: https://github.com/modelscope/FunASR
- Repositorio Fun-ASR: https://github.com/QwenAudio/Fun-ASR
- Repositorio SenseVoice: https://github.com/QwenAudio/SenseVoice
- Repositorio FunClip: https://github.com/modelscope/FunClip
- Documentación FunASR: https://www.funasr.com/en/docs/
- Página principal: https://www.funasr.com/en/
- Guía de despliegue con llama.cpp: https://www.funasr.com/en/blog/funasr-llama-cpp-whisper-cpp-alternative.html
- Runtime llama.cpp: https://github.com/QwenAudio/Fun-ASR/tree/main/runtime/llama.cpp
- Paper (referencia arXiv): https://arxiv.org/abs/2509.12508
