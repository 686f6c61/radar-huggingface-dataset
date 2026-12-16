# litert-community/Fun-ASR-Nano-2512

## Resumen

Fun-ASR-Nano-2512 (LiteRT-LM) es una conversión al formato `.litertlm` del modelo de reconocimiento automático del habla Fun-ASR-Nano-2512 de Tongyi Lab (Alibaba), publicada por la comunidad litert-community para su ejecución en dispositivo (on-device) mediante el runtime LiteRT-LM de Google. El modelo combina un codificador de audio SenseVoice SAN-M de 70 capas con un adaptador de 2 capas que alimenta un modelo de lenguaje Qwen3-0.6B, que genera la transcripción. La conversión agrupa audio y texto en un único archivo de 1,26 GB.

La relevancia de esta ficha radica en que permite ejecutar ASR de calidad en hardware de consumo (móviles, portátiles) sin depender de la nube, con soporte para chino (incluidos 7 dialectos y 26 acentos regionales), inglés y japonés, y con la posibilidad de pasar hotwords en el prompt para mejorar el reconocimiento de términos específicos. La licencia Apache-2.0 facilita su integración en productos comerciales.

El modelo está pensado para transcripciones de hasta 30 segundos por mensaje (ventana fija de 30,24 s); para audio más largo hay que trocear y usar conversaciones independientes por fragmento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio SenseVoice SAN-M (70 capas) + adaptador (2 capas) + LLM Qwen3-0.6B |
| Parametros totales | No disponible (el componente LLM es Qwen3-0.6B; el codificador de audio no declara número de parámetros) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio fija de 30,24 s, hasta 63 embeddings; el LLM es Qwen3-0.6B) |
| Tipos de cuantizacion | LM int8 dinámico (pesos) con tabla de embeddings int8 y activaciones fp32 para GPU; codificador de audio fp16 (cómputo fp32) |
| Idiomas soportados | Chino (7 dialectos, 26 acentos regionales), inglés, japonés |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en formato original de FunAudioLLM |

## Arquitectura y entrenamiento

La arquitectura es un pipeline ASR end-to-end: un front-end fbank + LFR, seguido de un codificador de audio SenseVoice SAN-M de 70 capas y un adaptador de 2 capas que proyecta las representaciones de audio al espacio del LLM. El LLM es Qwen3-0.6B, que recibe los embeddings de audio insertados en una plantilla ChatML y genera la transcripción como texto. El runtime LiteRT-LM procesa PCM de 16 kHz en tramas de 60 ms, ejecuta el codificador de audio y coloca los embeddings en el prompt sin modificar el runtime ni el conversor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada. La conversión a LiteRT-LM reescribe el grafo de prefill/decode para GPU manteniendo los pesos sin cambios (actualización del 17-11-2026). El archivo se ejecutó con LiteRT-LM 0.19.0 a 0.19.2; versiones anteriores no se probaron con esta versión.

## Capacidades

- Reconocimiento automático del habla (audio a texto) en chino, inglés y japonés.
- Soporte de dialectos y acentos del chino: 7 dialectos y 26 acentos regionales.
- Instrucciones de tarea mediante texto en el mismo mensaje: transcripción por defecto (`语音转写：`), transcripción sin normalización inversa de texto (`语音转写，不进行文本规整：`) y transcripción forzada a un idioma (`中文`, `英文`, `日文`).
- Hotwords en el prompt para mejorar el reconocimiento de nombres y términos específicos.
- Procesamiento de audio de hasta 30 segundos por mensaje (ventana fija de 30,24 s, hasta 63 embeddings).
- Sin marcas de tiempo: el checkpoint no incluye pesos de decodificador CTC, por lo que no hay rama CTC.
- Ejecución on-device mediante LiteRT-LM, con backend de GPU o CPU.

## Casos de uso

- Transcripción de notas de voz en móvil: el modelo cabe en 1,26 GB y se ejecuta en un Galaxy S26 con decodificación de 51,45 tokens/s en GPU (51,43 en la segunda ejecución) y 21,43–22,66 tokens/s en CPU tras un prefill de 1.024 tokens, lo que permite transcribir mensajes de hasta 30 s de forma local sin conexión.
- Subtitulado y actas de reuniones: troceando el audio en fragmentos de hasta 30 s (idealmente en pausas) y usando una conversación nueva por fragmento, se obtiene una WER de 10/143 en un clip de 60,2 s, igual que el modelo original; después se concatenan los textos.
- Atención al cliente con grabaciones: para llamadas o mensajes de voz en chino con acentos regionales, el soporte de 7 dialectos y 26 acentos permite transcribir sin depender de servicios en la nube.
- Reconocimiento de nombres propios y jerga: mediante hotwords en el prompt (por ejemplo, `[Birket Foster, John Collier]`) se corrige la transcripción de nombres; en una prueba de LibriSpeech la WER pasó de 10/68 a 8/68.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo real en dispositivos de consumo con backend CPU o GPU, sin necesidad de GPU dedicada.
- Pipelines de búsqueda y análisis de audio: transcripción por lotes de clips cortos en inglés o japonés con la instrucción de idioma correspondiente, integrable en flujos de indexación de contenido.
- Evaluación de calidad de ASR en dispositivo: comparación de la salida del runtime LiteRT-LM frente a la referencia en `funasr` 1.4.16 (fp32, decodificación greedy) para validar despliegues.

## Benchmarks y rendimiento

Los datos disponibles corresponden a pruebas de corrección y rendimiento del archivo convertido, no a benchmarks estándar publicados por el autor original.

| Prueba | Runtime / backend | Resultado |
|---|---|---|
| Texto idéntico a la referencia (25 clips: 5 de ejemplo zh/en/ja/ko/yue y 20 de LibriSpeech dev-clean) | LiteRT-LM 0.17.1 (Python), Apple M4 Max, CPU | 21/25 |
| WER en inglés (20 clips LibriSpeech, 448 palabras) | Referencia `funasr` 1.4.16 fp32 PyTorch | 4,46 % (20/448) |
| WER en inglés (20 clips LibriSpeech, 448 palabras) | LiteRT-LM 0.17.1 (Python), Apple M4 Max, CPU | 4,24 % (19/448) |
| WER en inglés con instrucción sin normalización inversa (20 clips, 448 palabras) | LiteRT-LM, CPU Mac | 17/448 (modelo original: 16/448; 16 de 20 transcripciones idénticas) |
| Velocidad de decodificación del LLM en Galaxy S26 (tras prefill de 1.024 tokens) | LiteRT-LM v0.19.0, GPU | 51,45 y 51,43 tokens/s |
| Velocidad de decodificación del LLM en Galaxy S26 (tras prefill de 1.024 tokens) | LiteRT-LM v0.19.0, CPU | 21,43–22,66 tokens/s (4 ejecuciones) |
| Clip de 60,2 s sin trocear (una sola ventana) | LiteRT-LM | WER 83/143 |
| Clip de 60,2 s troceado a 30,24 s en conversaciones separadas | LiteRT-LM | WER 10/143 (igual que el original) |
| Clip de 60,2 s en dos turnos de una misma conversación | LiteRT-LM | WER 22/143 (el segundo turno repite el inicio del primero) |

## Requisitos de hardware

- VRAM/RAM estimada: el archivo `.litertlm` ocupa 1,26 GB (codificador de audio 473 MB, prefill/decode Qwen3-0.6B int8 622 MB, embedder int8 159 MB, tokenizador 2,1 MB). El repo completo pesa 3,8 GB.
- GPU recomendadas: no se especifican GPU de escritorio; las pruebas documentadas usan un Galaxy S26 (GPU y CPU) y un Apple M4 Max (CPU).
- Cabe en hardware de consumo: sí, en móviles y portátiles; no requiere GPU dedicada.
- Opciones de despliegue: LiteRT-LM (runtime oficial, versiones 0.19.0 a 0.19.2 probadas con este archivo), demo web de LiteRT-LM en navegador (rama `web`, archivo de 1,26 GB), y el modelo base original mediante `funasr` 1.4.16.
- Latencia y throughput: 51,45 tokens/s en GPU y 21,43–22,66 tokens/s en CPU en Galaxy S26 tras prefill de 1.024 tokens; en la demo web, si falla la carga con "Failed to modify graph with delegate", hay que poner Audio en CPU en Experimental.
- Nota de formato: enviar PCM WAV mono de 16 kHz; el runtime también decodifica MP3, pero en 3 de 5 muestras oficiales el texto difería del obtenido decodificando a WAV con ffmpeg.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Fun-ASR-Nano-2512 (LiteRT-LM) | Qwen3-0.6B + encoder SAN-M | 30,24 s por mensaje | zh (7 dialectos, 26 acentos), en, ja | Apache-2.0 | `.litertlm`, LiteRT-LM on-device |
| FunAudioLLM/Fun-ASR-Nano-2512 (original) | Qwen3-0.6B + encoder SAN-M | No disponible | zh, en, ja | Apache-2.0 | Formato original, `funasr` 1.4.16 |
| Whisper (tamaños pequeños) | No disponible en la información | No disponible | Multilingüe | MIT (según versión) | No disponible en la información |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada; la única comparación documentada es frente al modelo original en `funasr` (WER 4,24 % del convertido frente a 4,46 % del original en 20 clips de LibriSpeech).

## Limitaciones y advertencias

- Ventana de audio fija de 30,24 s: un clip más largo en un solo mensaje se recorta y solo se transcribe la primera ventana (WER 83/143 en un clip de 60,2 s). Hay que trocear y usar una conversación nueva por fragmento; dos turnos en la misma conversación provocan repetición del inicio (WER 22/143).
- Sin marcas de tiempo: el checkpoint no incluye pesos de decodificador CTC, por lo que no hay rama CTC.
- El codificador toma la longitud del clip del último sample no nulo (el runtime no pasa longitud), así que el silencio digital al final se trata como padding; en las pruebas no cambió la transcripción.
- Precisión de nombres propios: los hotwords mejoran el reconocimiento (por ejemplo, "John Collier" en lugar de "Joan Collier"), pero no lo garantizan ("Birket" siguió saliendo como "Burkett", igual que en el original).
- Compatibilidad de runtime: este archivo solo se probó con LiteRT-LM 0.19.0 a 0.19.2; versiones anteriores no se probaron.
- En la demo web puede fallar la carga con "Failed to modify graph with delegate"; se recomienda configurar Audio en CPU bajo Experimental.
- La decodificación MP3 del runtime puede diferir de la decodificación a WAV con ffmpeg (3 de 5 muestras oficiales).
- Sesgos conocidos y riesgo de alucinación: no se documentan en la información disponible; al ser un modelo ASR con LLM generativo, la salida es texto generado y debe validarse en producción.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Fun-ASR-Nano-2512
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Fun-ASR-Nano-2512
