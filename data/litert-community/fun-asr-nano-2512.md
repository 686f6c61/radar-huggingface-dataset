# litert-community/Fun-ASR-Nano-2512

## Resumen

Fun-ASR-Nano-2512 es un modelo de reconocimiento automatico del habla (ASR) de extremo a extremo desarrollado por Tongyi Lab (Alibaba), convertido por la comunidad litert-community al formato LiteRT-LM (`.litertlm`) para su ejecucion en dispositivo. Combina un codificador de audio SenseVoice SAN-M de 70 capas y un adaptador de 2 capas con un modelo de lenguaje Qwen3-0.6B que genera la transcripcion final. Su proposito es ofrecer transcripcion de voz local y sin conexion en dispositivos de borde (moviles, portatiles) con un unico archivo de 1,26 GB.

El modelo cubre chino (con 7 dialectos y 26 acentos regionales), ingles y japones, y admite hotwords en el prompt para mejorar el reconociendo de nombres propios y terminos concretos. La version publicada el 2026-11-17 reescribe los grafos de prefill y decode para GPU sin modificar los pesos, lo que eleva la velocidad de decodificacion del LM de aproximadamente 26,7 a 51,4 tokens/s en una Galaxy S26.

Es relevante porque demuestra que un pipeline ASR completo (front-end fbank + LFR, encoder de audio, adaptador y LM) puede empaquetarse en un solo `.litertlm` y ejecutarse sobre el flujo de audio generico de LiteRT-LM sin cambios en el runtime ni en el conversor, con una licencia permisiva Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio SenseVoice SAN-M (70 capas) + adaptador (2 capas) + LLM Qwen3-0.6B |
| Parametros totales | No disponible (el LM es Qwen3-0.6B; el total del pipeline no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio fija de 30,24 s (504 frames de 960 muestras a 16 kHz, hasta 63 embeddings); contexto del LM no especificado |
| Tipos de cuantizacion | LM int8 dinamico (pesos) con tabla de embeddings int8 y activaciones fp32 para GPU; encoder de audio fp16 en pesos y fp32 en computo |
| Idiomas soportados | Chino (7 dialectos, 26 acentos regionales), ingles, japones |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); archivo unico de 1,26 GB |

Desglose del archivo `Fun-ASR-Nano-2512.litertlm`:

| Seccion | Contenido | Tamano |
|---|---|---|
| `tf_lite_audio_encoder_hw` | Front-end fbank + LFR, encoder SAN-M, adaptador | 473 MB |
| `tf_lite_prefill_decode` | Qwen3-0.6B en int8 | 622 MB |
| `tf_lite_embedder` | Tabla de embeddings de tokens en int8 | 159 MB |
| `HF_Tokenizer_Zlib` | Tokenizer de Qwen3 | 2,1 MB |
| `LlmMetadataProto` | Plantilla de prompt, tokens de parada, ajustes de audio | 1,7 KB |

## Arquitectura y entrenamiento

El modelo es un ASR de extremo a extremo con arquitectura encoder-adaptador-decoder LLM. El front-end convierte audio PCM de 16 kHz en caracteristicas fbank con LFR; el encoder SAN-M de SenseVoice (70 capas) procesa una ventana fija de 30,24 segundos y produce hasta 63 embeddings de audio. Un adaptador de 2 capas proyecta esos embeddings al espacio del modelo de lenguaje Qwen3-0.6B, que recibe las embeddings dentro de un prompt ChatML junto con la instruccion de tarea y genera la transcripcion como texto.

El checkpoint original no incluye pesos de decodificador CTC, por lo que esta version no dispone de rama CTC ni de marcas de tiempo. La conversacion a LiteRT-LM mantiene los pesos del modelo base y solo reescribe los grafos de prefill y decode para GPU. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en chino, ingles y japones, con soporte de 7 dialectos y 26 acentos regionales del chino.
- Instrucciones de tarea mediante texto en el mismo mensaje que el audio: transcripcion por defecto (`语音转写：`), transcripcion sin normalizacion inversa de texto (`语音转写，不进行文本规整：`) y transcripcion forzada a un idioma (`语音转写成英文：`, con `中文`, `英文`, `日文`).
- Hotwords en el prompt para sesgar el reconocimiento hacia terminos o nombres propios concretos.
- Entrada de audio PCM mono a 16 kHz en WAV; el runtime tambien puede decodificar MP3, aunque en 3 de 5 muestras MP3 oficiales el texto difirio del obtenido con el mismo audio convertido a WAV con ffmpeg.
- Ejecucion en dispositivo en un unico archivo `.litertlm` sobre LiteRT-LM, sin cambios en runtime ni conversor.
- No dispone de marcas de tiempo ni de rama CTC.
- No se han documentado capacidades de tool calling, agentes, vision ni audio de salida.

## Casos de uso

- Transcripcion local en moviles Android: el archivo de 1,26 GB se ejecuta sobre LiteRT-LM en el dispositivo, lo que permite dictado y notas de voz sin enviar audio a la nube y sin dependencia de conectividad.
- Subtitulado de clips cortos: con la ventana de 30,24 s del encoder, cada fragmento de hasta 30 s se transcribe en una conversacion independiente y los textos se concatenan; util para redes sociales y grabaciones breves.
- Reuniones y entrevistas: dividir el audio en segmentos de como maximo 30 s cortados en pausas y procesar cada segmento en una conversacion nueva; en una prueba de 60,2 s este metodo igualo el WER del modelo original (10/143).
- Reconocimiento con vocabulario especifico: el soporte de hotwords permite mejorar la transcripcion de nombres de personas, marcas o terminos tecnicos en dominios como atencion al cliente o transcripcion legal; en una prueba con LibriSpeech el WER paso de 10/68 a 8/68 al incluir dos hotwords.
- Procesamiento en edge sin GPU dedicada: el LM en int8 y el encoder fp16 permiten ejecutar la inferencia en CPU (21,4 a 22,7 tokens/s en una Galaxy S26 tras un prefill de 1.024 tokens), adecuado para dispositivos con recursos limitados.
- Integracion en aplicaciones de accesibilidad: transcripcion en tiempo casi real de voz a texto en japones, ingles o chino para personas con dificultades auditivas, con el audio procesado localmente.
- Pipelines de datos sin conexion: transcripcion masiva de grabaciones en portatiles con Apple Silicon (probado en LiteRT-LM 0.17.1 con Python sobre M4 Max, WER de 4,24 % en 20 clips de LibriSpeech dev-clean).

## Benchmarks y rendimiento

Resultados de correccion sobre 25 clips (5 clips de ejemplo del modelo en zh, en, ja, ko y yue, y 20 clips de LibriSpeech dev-clean con 448 palabras). Referencia: modelo original en `funasr` 1.4.16, fp32, decodificacion greedy. Todas las ejecuciones usan decodificacion greedy (top-k 1), una conversacion por clip y encoder de audio en CPU.

| Runtime | Backend del LM | Texto identico a la referencia | WER en ingles |
|---|---|---|---|
| Referencia: `funasr`, fp32 PyTorch | — | — | 4,46 % (20/448) |
| LiteRT-LM 0.17.1 (Python), Apple M4 Max | CPU | 21/25 | 4,24 % (19/448) |

Pruebas adicionales de la model card:

| Prueba | Resultado |
|---|---|
| 20 clips de LibriSpeech con instruccion sin normalizacion inversa (Mac CPU) | WER 17/448; original: 16/448; 16 de 20 transcripciones identicas |
| Clip de 60,2 s enviado en un solo mensaje | WER 83/143 (solo se transcribio la primera ventana) |
| Clip de 60,2 s dividido en dos conversaciones | WER 10/143 (igual que el original) |
| Clip de 60,2 s en dos turnos de una misma conversacion | WER 22/143 (el segundo turno repite el inicio del primero) |
| Hotwords en LibriSpeech | WER 10/68 a 8/68; original: 11/68 a 6/68 |

Rendimiento de decodificacion del LM en una Galaxy S26 (LiteRT-LM v0.19.0, tras un prefill de 1.024 tokens):

| Version del archivo | Backend | Tokens/s |
|---|---|---|
| Actual (grafos reescritos para GPU) | GPU | 51,45 y 51,43 en dos ejecuciones |
| Anterior | GPU | 26,75 y 26,76 en dos ejecuciones |
| Actual | CPU | 21,43 a 22,66 en cuatro ejecuciones |

El archivo actual solo se ha probado con LiteRT-LM 0.19.0 a 0.19.2; no se probo con runtimes anteriores.

## Requisitos de hardware

- Almacenamiento: 1,26 GB para el archivo `.litertlm` (el repo completo ocupa 3,8 GB).
- Memoria para inferencia: no se publica una cifra de VRAM o RAM; con pesos int8 en el LM (622 MB + 159 MB de embeddings) y encoder fp16 (473 MB), el archivo cabe integramente en dispositivos moviles como una Galaxy S26.
- GPU: no se especifican GPU de escritorio recomendadas; el modelo esta orientado a ejecucion en dispositivo con LiteRT-LM.
- Consumer GPU: no disponible; el uso previsto es movil y edge, con backend CPU o GPU en el dispositivo.
- Opciones de despliegue: LiteRT-LM (runtime oficial, versiones 0.19.0 a 0.19.2 para el archivo actual; 0.17.1 probado en Python sobre Apple M4 Max), demo web LiteRT-LM en el navegador (rama `web`, archivo de 1,26 GB) y el modelo original en `funasr` 1.4.16.
- Latencia y throughput: 51,4 tokens/s en GPU y 21,4 a 22,7 tokens/s en CPU en Galaxy S26 tras un prefill de 1.024 tokens; no se publican latencias de extremo a extremo del pipeline de audio.
- Si falla la carga con el error "Failed to modify graph with delegate", hay que configurar Audio en CPU en la seccion Experimental de la barra lateral del demo web.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Fun-ASR-Nano-2512 (LiteRT-LM) | Qwen3-0.6B + encoder SAN-M (total no disponible) | Ventana de audio de 30,24 s | zh (7 dialectos, 26 acentos), en, ja | Apache-2.0 | `.litertlm` | Version cuantizada para on-device; WER en ingles 4,24 % (19/448) |
| FunAudioLLM/Fun-ASR-Nano-2512 (original) | Mismos pesos en fp32 | Ventana de audio de 30,24 s | zh, en, ja | Apache-2.0 | PyTorch (funasr) | Referencia; WER en ingles 4,46 % (20/448); incluye rama CTC con marcas de tiempo |
| Otros modelos ASR on-device | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

La diferencia principal entre la version LiteRT-LM y el modelo original es el formato y el runtime: la version LiteRT-LM pierde la rama CTC (sin marcas de tiempo) y mantiene una precision practicamente identica en las pruebas realizadas (21 de 25 transcripciones identicas a la referencia).

## Limitaciones y advertencias

- Sin marcas de tiempo: el checkpoint no incluye pesos de decodificador CTC, por lo que no hay rama CTC ni alineamiento temporal.
- Ventana de audio fija de 30,24 s: un clip mas largo enviado en un solo mensaje se corta en varias ventanas y el modelo solo transcribe la primera (WER 83/143 en la prueba de 60,2 s). Es necesario dividir el audio en trozos de 30 s como maximo y usar una conversacion nueva por trozo; enviar varios trozos en turnos de una misma conversacion provoca repeticiones (WER 22/143).
- El encoder toma la longitud del clip a partir de la ultima muestra no nula, por lo que el silencio digital al final se trata como relleno.
- Entrada recomendada en PCM WAV mono a 16 kHz; con MP3 el texto puede diferir del audio convertido a WAV con ffmpeg en algunas muestras.
- Los hotwords no garantizan la grafia correcta: en la prueba, "Birket" siguio transcribiendose como "Burkett".
- Compatibilidad de runtime limitada: el archivo actual solo se ha probado con LiteRT-LM 0.19.0 a 0.19.2.
- Cobertura de idiomas limitada a chino, ingles y japones; no se documentan otros idiomas.
- El conjunto de evaluacion es pequeno (25 clips, 448 palabras en ingles), por lo que las cifras de WER tienen una base estadistica reducida.
- No se documentan sesgos concretos, riesgos de alucinacion del LM subyacente ni restricciones adicionales de la licencia Apache-2.0 (permite uso comercial con atribucion y conservacion del aviso de licencia).

## Enlaces

- Pagina en Hugging Face: https://huggingface.co/litert-community/Fun-ASR-Nano-2512
- Modelo base original: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Fun-ASR-Nano-2512
