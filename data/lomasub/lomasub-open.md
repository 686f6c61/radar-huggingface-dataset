# lomasub/lomasub-open

## Resumen

Lomasub-open es un modelo de reconocimiento automático del habla (ASR) especializado en tailandés, desarrollado por el usuario lomasub y publicado bajo licencia Apache 2.0. Se trata de un fine-tuning de `openai/whisper-small` (166 millones de parámetros) entrenado mediante destilación de conocimiento desde un servicio comercial propietario del mismo autor, con el objetivo de ofrecer una alternativa ligera y precisa para transcripción en tailandés desplegable en CPU.

El modelo destaca por su eficiencia: con 9 veces menos parámetros que Whisper large-v3, obtiene el menor CER (Character Error Rate) de todos los modelos abiertos comparados en los conjuntos TVSpeech (3,60 %) y GigaSpeech2 (6,00 %), superando incluso a Typhoon Whisper Large-v3, un modelo 9 veces más grande. Incorpora además un tokenizador ampliado con 4.000 palabras frecuentes en tailandés que reduce en torno al 65 % los tokens decodificados.

Su relevancia actual radica en que demuestra que un modelo de 166M puede competir con modelos de más de 1.500M en una lengua de recursos medios como el tailandés, con opciones de despliegue muy ligeras (incluida una cuantización de 4 bits de 103 MB para whisper.cpp) y velocidades de 8,3 a 10 veces tiempo real en cuatro núcleos de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) con tokenizador ampliado |
| Parametros totales | 166.132.992 (aproximadamente 166M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Ventanas de audio de hasta 30 segundos por segmento; audio largo mediante chunking de 30 s |
| Tipos de cuantizacion | bfloat16 (safetensors) y 4 bits q4_0 (whisper.cpp, ggml) |
| Idiomas soportados | Tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers/vLLM) y ggml (whisper.cpp) |

## Arquitectura y entrenamiento

Lomasub-open se basa en la arquitectura estándar de Whisper small, un transformer encoder-decoder con 166M de parámetros, adaptada al tailandés mediante fine-tuning y destilación de conocimiento. El autor indica que el modelo se entrenó a partir de un servicio comercial propietario (denominado "Lomasub (teacher)" en las tablas comparativas), aplicando destilación sobre el conjunto de datos `lomasub/thai_asr_corrected`, que contiene referencias corregidas y verificadas de audio para tailandés.

La innovación técnica más destacable es la ampliación del vocabulario de Whisper con 4.000 palabras frecuentes en tailandés. Esto reduce aproximadamente un 65 % el número de tokens decodificados, lo que se traduce en menor latencia y menor tasa de errores en una lengua sin separación explícita de palabras. El modelo se distribuye como un checkpoint estándar de Whisper, por lo que carga sin modificaciones en transformers y vLLM, y también como un fichero ggml cuantizado a 4 bits compatible con whisper.cpp sin parches. El autor no detalla el número exacto de tokens de entrenamiento ni la composición completa del dataset en la información disponible.

## Capacidades

- Reconocimiento automático del habla en tailandés con alta precisión (CER de 2,51 % a 6,00 % según el conjunto).
- Transcripción de audio de hasta 30 segundos por ventana; audio más largo mediante chunking automático con `chunk_length_s=30`.
- Decodificación sin bucles al final de cada ventana de 30 segundos, lo que facilita el procesamiento de audio largo sin recortes manuales.
- Tokenizador específico para tailandés que reduce la longitud de las secuencias decodificadas.
- Compatibilidad con el pipeline `automatic-speech-recognition` de transformers (requiere transformers 5, probado con 5.17).
- Compatibilidad con vLLM y whisper.cpp (cuantización 4 bits).
- No dispone de capacidades de visión, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de audio en tiempo casi real en CPU: con 8,3 veces tiempo real en cuatro núcleos (float32) y 10,0 veces con la cuantización de 4 bits, el modelo es adecuado para dictado y transcripción en equipos sin GPU.
- Subtitulado y transcripción de contenido audiovisual en tailandés: el procesamiento por ventanas de 30 segundos con parada limpia al final de cada ventana permite transcribir vídeos o podcasts largos sin segmentación manual.
- Atención al cliente por voz en tailandés: el modelo puede integrarse en pipelines de ASR para transcribir llamadas o mensajes de voz antes de pasarlos a un sistema de comprensión o a un LLM.
- Dictado en aplicaciones de escritorio: existe una variante específica para la aplicación Hex (`lomasub/lomasub-open-hex`), pensada para dictado local.
- Despliegue en dispositivos con recursos limitados: el fichero ggml de 103 MB en 4 bits funciona en whisper.cpp sin Python, lo que permite ejecutarlo en entornos embebidos o servidores modestos.
- Evaluación y benchmarking de ASR en tailandés: el modelo y el dataset corregido asociado sirven como referencia para comparar otros sistemas ASR en esta lengua.
- Procesamiento por lotes de grabaciones de televisión o radio: el buen rendimiento en TVSpeech (CER 3,60 %) lo hace adecuado para transcribir contenido broadcast en tailandés.

## Benchmarks y rendimiento

Resultados declarados por el autor (CER en %, menor es mejor, puntuación dual-reference sobre referencias verificadas de `lomasub/thai_asr_corrected`):

| Modelo | Parametros | TVSpeech | GigaSpeech2 | FLEURS |
|---|---:|---:|---:|---:|
| Lomasub-open (este modelo) | 166M | 3,60 | 6,00 | 2,51 |
| Typhoon Whisper Large-v3 | 1.543M | 4,21 | 6,29 | 2,38 |
| Typhoon Whisper Turbo | 809M | 4,65 | 7,32 | 2,95 |
| Pathumma Whisper Large-v3 | 1.543M | 5,55 | 8,36 | 2,83 |
| Qwen3-ASR-1.7B | 2.349M | 6,34 | 8,19 | 3,04 |
| Typhoon ASR Real-time | 115M | 6,50 | 9,67 | 4,57 |
| Thonburian Whisper Medium | 764M | 8,35 | 10,74 | 3,14 |
| iApp OpenThai2.0-ASR-Streaming | 640M | 8,49 | 11,05 | 4,37 |
| Qwen3-ASR-0.6B | 938M | 8,82 | 11,67 | 5,08 |
| Whisper large-v3 | 1.543M | 10,48 | 12,89 | 4,69 |
| Whisper large-v3-turbo | 809M | 15,40 | 20,02 | 9,79 |
| Whisper small | 242M | 30,43 | 32,71 | 20,74 |

Servicios comerciales de referencia (sin tamaño publicado):

| Servicio | TVSpeech | GigaSpeech2 | FLEURS |
|---|---:|---:|---:|
| Lomasub (teacher) | 2,65 | 3,52 | 1,20 |
| MAI Transcribe 2 | 2,97 | 2,67 | 1,04 |
| ElevenLabs Scribe v2 | 3,10 | 3,34 | 1,22 |
| Paxa STT-Lite | 2,96 | 2,94 | 1,25 |
| Gemini 3.5 Live | 4,65 | 7,90 | 1,38 |
| OpenAI gpt-transcribe | 6,01 | 8,17 | 2,09 |

Tamaños de los conjuntos de evaluación: TVSpeech 570 clips, GigaSpeech2 500 segmentos de test en tailandés, FLEURS 495 clips de test en tailandés. Las métricas del model-index están marcadas como `verified: false`. El autor indica que las puntuaciones sobre las etiquetas originales están en el paper (no incluido en la información disponible).

Velocidad en CPU (cuatro núcleos): 8,3 veces tiempo real con transformers en float32 y 10,0 veces con el fichero de 4 bits en whisper.cpp. La cuantización de 4 bits mantiene un CER en FLEURS de 2,44 % frente a 2,51 % del modelo en bfloat16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo en bfloat16 ocupa 332 MB en disco, por lo que cabe holgadamente en cualquier GPU con unos pocos GB de VRAM (estimación orientativa: menos de 1 GB).
- GPU recomendadas: cualquier GPU moderna sirve; el modelo está diseñado principalmente para CPU. En GPU, se puede usar vLLM o transformers sin requisitos especiales.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual (RTX 3060, RTX 4090, etc.), dado su tamaño reducido.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`, requiere transformers 5), vLLM, whisper.cpp (fichero ggml de 4 bits de 103 MB, sin Python).
- Latencia y throughput: 8,3 veces tiempo real en cuatro núcleos de CPU con transformers en float32; 10,0 veces con whisper.cpp en 4 bits (RTFx, segundos de audio transcritos por segundo). No se proporcionan cifras de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | TVSpeech CER | GigaSpeech2 CER | FLEURS CER | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| Lomasub-open | 166M | 30 s por ventana | 3,60 | 6,00 | 2,51 | Apache 2.0 | Hugging Face (safetensors y ggml) |
| Typhoon Whisper Large-v3 | 1.543M | 30 s por ventana | 4,21 | 6,29 | 2,38 | no disponible en la informacion | Hugging Face |
| Typhoon ASR Real-time | 115M | no disponible | 6,50 | 9,67 | 4,57 | no disponible en la informacion | Hugging Face |
| Whisper small (base) | 242M | 30 s por ventana | 30,43 | 32,71 | 20,74 | MIT (modelo original de OpenAI) | Hugging Face |

Lomasub-open ofrece el mejor CER en TVSpeech y GigaSpeech2 entre los modelos abiertos comparados, con un tamaño 9 veces menor que Typhoon Whisper Large-v3. En FLEURS queda a 0,13 puntos del mejor modelo abierto (Typhoon Whisper Large-v3). Frente a su modelo base Whisper small, la mejora es drástica (de 30,43 % a 3,60 % en TVSpeech).

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en tailandés; no se ha entrenado ni evaluado para otros idiomas.
- Los resultados de benchmarks están declarados por el autor y marcados como `verified: false` en el model-index; no han sido verificados de forma independiente.
- El modelo se entrenó mediante destilación de un servicio comercial propietario, por lo que la calidad puede reflejar sesgos o limitaciones del sistema docente.
- No se detalla la composición completa del dataset de entrenamiento ni el número de horas o tokens utilizados, lo que dificulta evaluar posibles sesgos de dominio (por ejemplo, sobre-representación de audio de televisión).
- El procesamiento de audio se limita a ventanas de 30 segundos; para audio más largo es necesario usar chunking, y la coherencia entre segmentos puede resentirse en ausencia de contexto entre ventanas.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos con silencio, ruido o audio no inteligible, especialmente en tailandés.
- Aunque la licencia Apache 2.0 permite uso comercial, el origen del entrenamiento (destilación de un servicio propietario) podría plantear dudas legales en algunos contextos; el autor no proporciona detalles sobre los términos del servicio docente.
- Requiere transformers 5 (probado con 5.17); versiones anteriores pueden no cargar el modelo correctamente.
- No se proporcionan datos sobre el rendimiento en audio con ruido, acentos regionales o habla espontánea fuera de los conjuntos de evaluación publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lomasub/lomasub-open
- Dataset de evaluación y entrenamiento: https://huggingface.co/datasets/lomasub/thai_asr_corrected
- Variante para dictado con Hex: https://huggingface.co/lomasub/lomasub-open-hex
- Fichero ggml 4 bits: https://huggingface.co/lomasub/lomasub-open/resolve/main/ggml-lomasub-open-q4_0.bin
- Repositorio whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Repositorio de la aplicación Hex: https://github.com/anomalyco/hex
- Modelo base: https://huggingface.co/openai/whisper-small
