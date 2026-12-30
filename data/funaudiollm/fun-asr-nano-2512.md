# FunAudioLLM/Fun-ASR-Nano-2512

## Resumen

Fun-ASR-Nano-2512 es un modelo de reconocimiento automático del habla (ASR) de extremo a extremo desarrollado por FunAudioLLM, el equipo responsable del ecosistema FunASR (que integra ASR, VAD, puntuación, diarización de hablantes, emoción y LLM-ASR). El modelo cuenta con 800 millones de parámetros y se distribuye bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales sin restricciones de uso.

Su relevancia radica en la combinación de un tamaño contenido (800M) con un entrenamiento masivo: decenas de millones de horas de audio. Cubre chino, inglés y japonés, con especial énfasis en el chino, que incluye 7 grupos dialectales (wu, cantonés, min, hakka, gan, xiang, jin) y 26 acentos regionales (henan, shanxi, hubei, sichuan, chongqing, yunnan, guizhou, guangdong, guangxi y más de 20 regiones adicionales). También incorpora reconocimiento de letras de canciones y de rap.

El modelo está pensado como alternativa open source a Whisper y se integra con el ecosistema FunASR, con soporte para streaming, hotwords, despliegue en vLLM y una variante GGUF para ejecución en CPU sin Python mediante llama.cpp. Ficha basada en la información pública disponible en Hugging Face y en la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR de extremo a extremo; familia FunASR) |
| Parametros totales | 800M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (en ASR se refiere a duración máxima de audio procesable; no especificada) |
| Tipos de cuantizacion | No disponible en la información proporcionada (existe variante GGUF para llama.cpp) |
| Idiomas soportados | Chino (incluye 7 grupos dialectales y 26 acentos regionales), inglés, japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | No especificado (librería `funasr`; variante GGUF disponible en repositorio separado) |

## Arquitectura y entrenamiento

Fun-ASR-Nano-2512 es un modelo de reconocimiento del habla de extremo a extremo, etiquetado como ASR end-to-end en la model card. No se detalla en la información proporcionada la arquitectura interna (tipo de transformer, encoder-decoder, etc.), pero el modelo pertenece al ecosistema FunASR y está etiquetado con palabras clave como "whisper-alternative" y "vllm", lo que indica compatibilidad con inferencia mediante vLLM.

El entrenamiento emplea datos personalizados de decenas de millones de horas de audio (dataset "custom"), con especial énfasis en la cobertura de dialectos y acentos chinos. No consta información sobre el uso de RLHF o DPO, ni sobre la composición detallada del dataset. El modelo forma parte de una familia con dos checkpoints: Fun-ASR-Nano-2512 (chino, inglés y japonés con cobertura dialectal y de acentos) y Fun-ASR-MLT-Nano-2512, que amplía a 31 idiomas (incluidos coreano, griego y otros).

Una innovación destacable es la capacidad de streaming y de hotwords (listas de palabras clave personalizables), así como el soporte de reconocimiento de letras de canciones y rap. El modelo está asociado a una publicación en arXiv (2509.12508).

## Capacidades

- Reconocimiento automático del habla de extremo a extremo en chino, inglés y japonés.
- Cobertura de 7 grupos dialectales chinos (wu, cantonés, min, hakka, gan, xiang, jin).
- Cobertura de 26 acentos regionales del chino (henan, shanxi, hubei, sichuan, chongqing, yunnan, guizhou, guangdong, guangxi y más de 20 regiones).
- Inglés y japonés con múltiples acentos regionales.
- Reconocimiento de letras de canciones y de rap.
- Soporte de streaming para transcripción en tiempo real.
- Soporte de hotwords para sesgar el reconocimiento hacia términos específicos.
- Compatibilidad con herramientas del ecosistema FunASR: VAD, puntuación, diarización de hablantes, detección de emoción/eventos.
- Despliegue en vLLM (etiqueta "vllm").
- Ejecución en CPU sin Python mediante llama.cpp con archivos GGUF.

## Casos de uso

- **Transcripción de audio multilingüe en producción**: el modelo cubre chino, inglés y japonés en un único checkpoint de 800M, lo que permite transcribir contenido mixto (por ejemplo, reuniones o podcasts con hablantes que alternan idiomas) sin cargar varios modelos.
- **Transcripción de contenido en dialectos y acentos chinos**: gracias a la cobertura de 7 grupos dialectales y 26 acentos regionales, es adecuado para servicios de subtitulado o transcripción de medios audiovisuales en regiones donde el dialecto es habitual (cantonés, sichuanés, etc.).
- **Atención al cliente y call centers**: la integración con VAD, puntuación y diarización del ecosistema FunASR permite transcribir conversaciones multi-hablante con marcas de tiempo, algo clave para análisis de calidad y cumplimiento normativo.
- **Transcripción en tiempo real con streaming**: la capacidad de streaming permite subtitular en vivo conferencias, clases o transmisiones, con latencia reducida al usar vLLM como backend de inferencia.
- **Transcripción de música y rap**: la función específica de reconocimiento de letras de canciones y rap convierte al modelo en candidato para plataformas de contenido musical o karaoke, un caso poco cubierto por ASR genéricos.
- **Despliegue en dispositivos sin GPU**: la variante GGUF y el soporte de llama.cpp en CPU permiten transcribir audio en entornos con recursos limitados, como portátiles o servidores sin acelerador, sin depender de Python.
- **Sesgo de vocabulario con hotwords**: en dominios con jerga especializada (medicina, derecho, merchandising), las listas de hotwords permiten mejorar el reconocimiento de términos concretos sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El campo `model-index` de la model card presenta la entrada `Fun-ASR-Nano-2512` con una lista de resultados vacía (`"results": []`), por lo que no hay cifras oficiales de WER u otras métricas para incluir en esta ficha.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 800M de parámetros, la inferencia en precisión completa (FP16/BF16) requiere aproximadamente 1.6-2 GB de VRAM solo para los pesos, a lo que se suman activaciones y caché, estimando un rango práctico de 2-4 GB según el backend y la longitud del audio.
- **GPU recomendadas**: tarjetas consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090; para servicio de alta concurrencia, A100 o H100 con vLLM.
- **Cabe en consumer GPU**: sí. Con 800M de parámetros, cabe holgadamente en cualquier GPU consumer con 4 GB o más de VRAM.
- **Opciones de despliegue**: vLLM (etiqueta vllm en la model card), llama.cpp con archivos GGUF (ejecución en CPU sin Python), librería FunASR, y el ecosistema FunASR completo (VAD, puntuación, diarización).
- **Latencia y throughput estimados**: no disponibles en la información proporcionada. La model card etiqueta el modelo como apto para tiempo real ("real-time") mediante streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Fun-ASR-Nano-2512 | 800M | zh (7 dialectos, 26 acentos), en, ja | Apache 2.0 | FunASR, vLLM, GGUF/llama.cpp | 10M+ horas de entrenamiento |
| Fun-ASR-MLT-Nano-2512 | 800M | 31 idiomas (incluye ko, vi, id, th, ar, hi...) | Apache 2.0 | FunASR, HF | Mismo tamaño, más idiomas, menos especialización dialectal china |
| SenseVoiceSmall | No disponible | No disponible en esta ficha | No disponible | FunASR | Alternativa del mismo ecosistema; compara directamente con Nano en el demo oficial |
| Whisper (OpenAI) | No disponible en esta ficha | No disponible | No disponible | No disponible | Referencia de mercado; el modelo se etiqueta como "whisper-alternative" |

Nota: los datos de SenseVoiceSmall y Whisper no se especifican en la información proporcionada; se listan como categorías comparables por su posición en el mercado de ASR open source.

## Limitaciones y advertencias

- **Idiomas limitados en este checkpoint**: solo chino, inglés y japonés. Para 31 idiomas (incluidos coreano, vietnamita, árabe, hindi, griego, etc.) hay que cargar el checkpoint separado Fun-ASR-MLT-Nano-2512.
- **Ruso fuera de alcance**: según la model card, el ruso queda fuera de las listas de idiomas de ambos modelos.
- **El argumento de idioma no cambia de checkpoint**: pasar un valor de idioma solo guía la transcripción con los pesos cargados; no permite cambiar de modelo.
- **Riesgo de alucinación**: no se dispone de métricas de WER ni de estudios de alucinación en ASR; en audio ruidoso o música, todo modelo ASR puede generar texto inventado. No hay datos oficiales que lo cuantifiquen.
- **Sesgos**: no hay información sobre sesgos demográficos o dialectales cuantificados; la cobertura de acentos chinos es amplia, pero no se documentan sesgos por género, edad o clase social.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento (dataset "custom") si se requiere trazabilidad.
- **Caveat de producción**: el tamaño del repositorio es de 6.1 GB, notablemente mayor que lo esperado para 800M parámetros, lo que sugiere pesos en precisión completa o múltiples artefactos; conviene revisar el contenido del repo antes de desplegar.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512)
- [README en chino simplificado](https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512/blob/main/README_zh.md)
- [Modelo en ModelScope](https://modelscope.cn/models/FunAudioLLM/Fun-ASR-Nano-2512)
- [Checkpoint MLT de 31 idiomas](https://huggingface.co/FunAudioLLM/Fun-ASR-MLT-Nano-2512)
- [Archivos GGUF para llama.cpp](https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-GGUF)
- [Repositorio FunASR (GitHub)](https://github.com/modelscope/FunASR)
- [Repositorio Fun-ASR (GitHub)](https://github.com/QwenAudio/Fun-ASR)
- [Repositorio SenseVoice](https://github.com/QwenAudio/SenseVoice)
- [Repositorio FunClip](https://github.com/modelscope/FunClip)
- [Documentación FunASR](https://www.funasr.com/en/docs/)
- [Homepage de FunASR](https://www.funasr.com/en/)
- [Guía de despliegue con llama.cpp](https://www.funasr.com/en/blog/funasr-llama-cpp-whisper-cpp-alternative.html)
- [Espacio demo en Hugging Face](https://funaudiollm-fun-asr-nano.hf.space/)
- [Paper arXiv 2509.12508](https://arxiv.org/abs/2509.12508)
- [Colección Fun-ASR en Hugging Face](https://huggingface.co/collections/FunAudioLLM/fun-asr-6b300d7f4f5cdcc24f0ede59)
