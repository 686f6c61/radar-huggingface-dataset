# litert-community/Fun-ASR-Nano-2512

## Resumen

Fun-ASR-Nano-2512 en formato LiteRT-LM es una conversión del modelo de reconocimiento automático del habla (ASR) Fun-ASR-Nano-2512 de Tongyi Lab (Alibaba), empaquetada por la comunidad litert-community para ejecutarse en dispositivo con el runtime LiteRT-LM de Google. El modelo combina un codificador de audio SenseVoice SAN-M de 70 capas y un adaptador de 2 capas con un modelo de lenguaje Qwen3-0.6B que genera la transcripción, todo en un único archivo `.litertlm` de 1,26 GB con entrada de audio y salida de texto.

Resuelve el problema de la transcripción de voz en local, sin depender de la nube y con latencia baja en dispositivos móviles y edge. Cubre chino (con 7 dialectos y 26 acentos regionales), inglés y japonés, y admite "hotwords" en el prompt para sesgar la transcripción hacia vocabulario específico. Su relevancia actual radica en que demuestra que un pipeline ASR completo (front-end fbank + LFR, codificador, adaptador y LM) puede ejecutarse en un móvil con el camino de audio genérico de LiteRT-LM sin modificar el runtime.

La versión del 17 de noviembre de 2026 reescribe los grafos de prefill/decode para GPU sin cambiar los pesos, lo que multiplica por aproximadamente dos el rendimiento de decodificación del LM en GPU respecto al archivo anterior (51,45 frente a 26,75 tokens/s en un Galaxy S26).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio SenseVoice SAN-M (70 capas) + adaptador (2 capas) + LM Qwen3-0.6B (transformer decoder) |
| Parametros totales | No disponible de forma explícita; el LM es Qwen3-0.6B y el codificador de audio ocupa 473 MB en fp16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio fija de 30,24 s (504 frames de 960 muestras a 16 kHz, hasta 63 embeddings); contexto de texto no disponible |
| Tipos de cuantizacion | LM int8 dinámico (pesos) con tabla de embeddings int8 y activaciones fp32 declaradas para GPU; codificador de audio fp16 con cómputo fp32 |
| Idiomas soportados | Chino (7 dialectos y 26 acentos regionales), inglés y japonés |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), archivo único de 1,26 GB |

Desglose de secciones del archivo:

| Seccion | Contenido | Tamano |
|---|---|---|
| `tf_lite_audio_encoder_hw` | Front-end fbank + LFR, codificador SAN-M, adaptador | 473 MB |
| `tf_lite_prefill_decode` | Qwen3-0.6B, int8 | 622 MB |
| `tf_lite_embedder` | Tabla de embeddings de tokens, int8 | 159 MB |
| `HF_Tokenizer_Zlib` | Tokenizador Qwen3 | 2,1 MB |
| `LlmMetadataProto` | Plantilla de prompt, tokens de parada, ajustes de audio | 1,7 KB |

## Arquitectura y entrenamiento

El modelo es un ASR extremo a extremo del tipo encoder-adaptor-decoder. El front-end extrae características fbank con LFR (low frame rate) y las introduce en un codificador de audio SenseVoice SAN-M de 70 capas, que produce hasta 63 embeddings para una ventana fija de 30,24 s. Un adaptador de 2 capas proyecta esas representaciones al espacio del modelo de lenguaje Qwen3-0.6B, que genera la transcripción token a token de forma autorregresiva.

El runtime LiteRT-LM utiliza un camino de audio genérico: corta PCM de 16 kHz en frames de 60 ms, ejecuta el codificador del archivo e inyecta los embeddings de audio en un prompt con formato ChatML, sin cambios en el runtime ni en el conversor. La variante del 17 de noviembre de 2026 reescribe los grafos de prefill/decode para ejecutarse en GPU manteniendo idénticos todos los pesos.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. El checkpoint no incluye pesos de decodificador CTC, por lo que la variante LiteRT-LM carece de rama CTC y no produce timestamps.

## Capacidades

- Reconocimiento automático del habla en chino, inglés y japonés, con cobertura de 7 dialectos y 26 acentos regionales del chino.
- Transcripción con normalización de texto inversa (ITN) activada por defecto, o desactivable mediante instrucción explícita.
- Selección de idioma de salida mediante instrucción (`中文`, `英文`, `日文`).
- Soporte de "hotwords" en el prompt: lista de términos que sesga la transcripción hacia nombres propios o vocabulario de dominio.
- Procesamiento de audio de hasta 30 s por mensaje (ventana del codificador de 30,24 s).
- Modo de conversación de un solo turno por clip recomendado para audio largo (división manual en piezas).
- No soporta timestamps ni marcas temporales (sin rama CTC).
- No dispone de capacidades de visión, tool calling ni agentes multi-paso: es un modelo de audio a texto.

## Casos de uso

- Transcripción local en móvil sin conexión: el archivo único de 1,26 GB se ejecuta con LiteRT-LM en dispositivos Android de gama alta (medido en Galaxy S26) y permite dictado o notas de voz sin enviar audio a la nube, con 51,45 tokens/s en GPU en decodificación.
- Actas y notas de reuniones por segmentos: dividir el audio en piezas de hasta 30 s en pausas naturales, enviar cada pieza en una conversación nueva y unir los textos; en una prueba de 60,2 s este procedimiento igualó al modelo original (WER 10/143 frente a 10/143).
- Transcripción de contenido en inglés para subtítulos: con la instrucción de omitir la normalización de texto, el modelo obtuvo un WER en inglés de 17/448 en 20 clips de LibriSpeech, muy cercano al modelo original (16/448).
- Reconocimiento de nombres propios con hotwords: en entornos médicos, jurídicos o de atención al cliente, inyectar la lista de términos esperados en el prompt corrigió "Joan Collier" a "John Collier" y redujo el WER del clip de 10/68 a 8/68.
- Aplicaciones de asistencia en idiomas asiáticos: la cobertura de chino con dialectos y acentos, inglés y japonés permite atender a usuarios que alternan entre mandarín y japonés con un único modelo embebido.
- Pipelines de voz en edge con latencia controlada: integrar el archivo `.litertlm` en una app nativa o en el chat web de LiteRT-LM para dictado en tiempo casi real, con la cautela de que las grabaciones MP3 pueden divergir de su decodificación a WAV en 3 de 5 muestras oficiales.
- Prototipado en navegador: la demo web de LiteRT-LM permite cargar el modelo y enviar clips de hasta 30 s para evaluar la calidad de transcripción antes de integrarlo en producción.

## Benchmarks y rendimiento

| Prueba | Runtime / backend | Texto idéntico a referencia | WER inglés |
|---|---|---|---|
| Referencia: `funasr` 1.4.16, PyTorch fp32, greedy | — | — | 4,46 % (20/448) |
| LiteRT-LM 0.17.1 (Python), Apple M4 Max | CPU | 21/25 clips | 4,24 % (19/448) |

La tabla de la model card queda truncada en el punto correspondiente al último backend, por lo que los resultados restantes no están disponibles.

Rendimiento de decodificación del LM en un Galaxy S26 (LiteRT-LM v0.19.0, prefill de 1.024 tokens):

| Dispositivo | Backend | Tokens/s (archivo actual) | Tokens/s (archivo anterior) |
|---|---|---|---|
| Galaxy S26 | GPU | 51,45 y 51,43 | 26,75 y 26,76 |
| Galaxy S26 | CPU | 21,43 a 22,66 (4 ejecuciones) | no disponible |

Prueba de audio largo (clip de 60,2 s):

| Estrategia | WER |
|---|---|
| Clip completo en un mensaje (solo se transcribe la primera ventana) | 83/143 |
| Corte a 30,24 s, una conversación nueva por pieza | 10/143 |
| Dos piezas en dos turnos de la misma conversación | 22/143 (el segundo turno repite el inicio del primero) |
| Referencia original sobre el clip completo | 10/143 |

## Requisitos de hardware

- VRAM/RAM estimada: el archivo `.litertlm` ocupa 1,26 GB en disco; el modelo está diseñado para ejecutarse en memoria de dispositivo (edge/móvil) con cuantización int8 del LM y fp16 del codificador de audio.
- Aceleración: GPU del dispositivo declarada como backend para el grafo de prefill/decode en la versión del 17 de noviembre de 2026; el codificador de audio se ejecutó en CPU en todas las pruebas de corrección de la model card.
- Cabe en GPU de consumo: sí, por tamaño; las pruebas publicadas son en Galaxy S26 (GPU y CPU) y en Apple M4 Max (CPU con LiteRT-LM en Python). No se publican cifras para RTX 4090, A100 ni H100, por lo que la idoneidad concreta en esas tarjetas no está disponible.
- Opciones de despliegue: runtime LiteRT-LM (versiones 0.19.0 a 0.19.2 probadas con el archivo actual; las anteriores no se probaron), chat web de LiteRT-LM y accesos vía Python. No se mencionan vLLM, llama.cpp ni Ollama para este formato.
- Latencia y throughput: decodificación del LM a 51,45 tokens/s en GPU y 21,43–22,66 tokens/s en CPU en Galaxy S26 tras un prefill de 1.024 tokens; no se publican latencias de inferencia de audio extremo a extremo.
- En la demo web, si falla la carga con "Failed to modify graph with delegate", hay que fijar **Audio** en **CPU** bajo **Experimental** en la parte inferior de la barra lateral.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Fun-ASR-Nano-2512 (LiteRT-LM, este modelo) | Codificador SAN-M 70 capas + Qwen3-0.6B | 30,24 s por ventana | Apache-2.0 | Hugging Face (litert-community), runtime LiteRT-LM | WER inglés 4,24–4,46 % en LibriSpeech dev-clean; 51,45 tokens/s GPU en Galaxy S26 |
| FunAudioLLM/Fun-ASR-Nano-2512 (original) | Mismo modelo en PyTorch/funasr | Igual (30 s por ventana) | Apache-2.0 | Hugging Face; runtime `funasr` 1.4.16 | WER inglés 4,46 % (20/448); no se publican cifras de velocidad en la información disponible |
| Otros modelos ASR comparables del mismo tamaño | No disponible | No disponible | No disponible | No disponible | No disponible |

La diferencia práctica entre la variante LiteRT-LM y el original es el formato y el runtime: la primera se ejecuta en dispositivo con un único archivo `.litertlm` y soporta hotwords mediante plantilla de prompt; la segunda requiere PyTorch/`funasr`. La precisión es prácticamente equivalente en las pruebas de LibriSpeech dev-clean (19/448 frente a 20/448 en errores de palabra). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Ventana de audio fija: un mensaje solo procesa una ventana de 30,24 s. Si se envía un clip más largo en un único mensaje, el runtime lo corta en varias ventanas y el modelo solo transcribe la primera (WER 83/143 en un clip de 60,2 s).
- Conversación de un solo turno: dos piezas en dos turnos de la misma conversación producen repetición del inicio del primer turno (WER 22/143).
- Sin timestamps: el checkpoint no tiene pesos de decodificador CTC, por lo que no se pueden obtener marcas temporales.
- Formato de audio: se recomienda PCM WAV mono a 16 kHz. El runtime puede decodificar MP3, pero en 3 de 5 muestras oficiales el texto difirió del obtenido al decodificar a WAV con ffmpeg.
- Silencio final: el codificador toma la longitud del clip hasta la última muestra no nula, por lo que el silencio digital al final se trata como relleno; en las pruebas no cambió la transcripción.
- Hotwords incompletos: con los hotwords "Birket Foster" y "John Collier", el modelo escribió "Burkett" en lugar de "Birket", igual que el modelo original.
- Compatibilidad de runtime: el archivo actual solo se probó con LiteRT-LM 0.19.0 a 0.19.2; las versiones anteriores no se probaron.
- Riesgo de alucinación y sesgo: no se documentan en la información proporcionada.
- Licencia: Apache-2.0, permisiva para uso comercial con atribución y aviso de cambios; no se incluyen restricciones adicionales en la información disponible.
- Caveat de producción: la demo web puede fallar al cargar si el delegado de GPU no funciona; es necesario configurar el backend de audio en CPU.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Fun-ASR-Nano-2512
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Fun-ASR-Nano-2512
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
