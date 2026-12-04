# 70sh1/gigaam-v4-e2e-rnnt-gguf

## Resumen

GigaAM-v4 es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el equipo SberDevices de ai-sage, basado en una arquitectura Zapformer con cabecera transducer RNN-T. Este repositorio concreto, publicado por el usuario 70sh1, contiene la conversion a formato GGUF del checkpoint oficial `ai-sage/GigaAM-v4` en su variante `e2e` con decodificacion RNN-T, empaquetada para el motor de inferencia transcribe.cpp. El modelo resuelve transcripcion de voz offline en ruso e ingles con salida ya puntuada y con mayusculas.

La relevancia de esta ficha radica en que permite ejecutar un modelo de reconocimiento de voz de calidad competitiva en hardware de consumo, sin GPU dedicada, gracias a su tamano reducido (239 millones de parametros) y a las cuantizaciones GGUF (Q8_0 de 243 MiB y F32 de 912 MiB). El modelo base se entreno con 7 millones de horas de audio sin etiquetar y 58.000 horas de audio supervisado, lo que lo situa entre los modelos ASR especializados en ruso con mejor relacion calidad/tamano.

Conviene senalar que el autor de esta conversion indica en la propia model card que existe una release canonica en el repositorio `handy-computer/gigaam-v4-e2e-rnnt-gguf`, que deberia preferirse para nuevas descargas. Esta ficha documenta el repositorio de 70sh1, pero la informacion tecnica es aplicable a ambas conversiones, ya que comparten origen y validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (encoder de 3 etapas 4/11/4, dims 768/1024/768) + cabecera RNN-T transducer con LSTM de 1 capa |
| Parametros totales | 239.090.433 (aproximadamente 238M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de entrenamiento de 25 s de audio; audio mas largo se procesa en ventanas solapadas |
| Tipos de cuantizacion | Q8_0, F32 (el repo canonico anade F16, Q6_K, Q5_K_M, Q4_K_M) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (para transcribe.cpp) |
| Tamano del repo | 1,2 GB |
| Tokenizer | SentencePiece de 1024 piezas, salida con mayusculas y puntuacion |
| Frecuencia de muestreo | 16 kHz mono WAV |
| Modo streaming | no (este port es offline; el modelo base soporta streaming de 160/320/640 ms) |
| Traduccion | no |

## Arquitectura y entrenamiento

El modelo emplea un encoder Zapformer de tres etapas con dimensiones 768/1024/768 y un factor de apilamiento/desapilamiento de frames 2x en la primera etapa. Sobre el encoder se situa una cabecera transducer RNN-T con una unica capa LSTM que realiza decodificacion greedy. El modelo base GigaAM-v4 se preentreno de forma auto-supervisada con 7 millones de horas de audio sin etiquetar y posteriormente se ajusto con 58.000 horas de audio supervisado. La variante `e2e` produce transcripciones finales directamente, con mayusculas y puntuacion, a partir de un tokenizer SentencePiece de 1024 piezas.

La innovacion principal del modelo base es su naturaleza dual-head: comparte encoder entre cabeceras RNN-T y CTC, y soporta tanto contexto completo como streaming con latencias de 160, 320 y 640 ms. Esta conversion concreta, sin embargo, implementa unicamente el modo offline con decodificacion RNN-T greedy. El autor de la conversion valido la paridad numerica del encoder frente a PyTorch (max_abs 0.000570, similitud coseno 1.000000) y obtuvo coincidencia exacta caracter por caracter en 6 clips de prueba en ruso e ingles, incluyendo un clip largo de 33,8 s procesado por ventanas.

## Capacidades

- Transcripcion de voz offline en ruso e ingles con salida puntuada y con mayusculas.
- Decodificacion RNN-T greedy end-to-end, sin necesidad de modelo de lenguaje externo.
- Procesamiento de audio de duracion arbitraria mediante ventanas solapadas (la ventana de entrenamiento es de 25 s).
- Manejo de audio en formato 16 kHz mono WAV (requiere conversion previa con ffmpeg para otros formatos).
- Ejecucion en CPU y en Metal (Apple Silicon) a traves de transcribe.cpp.
- No soporta streaming en este port.
- No realiza traduccion entre idiomas.
- No soporta tool calling ni function calling (es un modelo puramente ASR).
- No es un modelo de agentes ni de razonamiento multi-paso.

## Casos de uso

- Transcripcion de reuniones y notas de voz en ruso: el modelo procesa audio de duracion arbitraria mediante ventanas solapadas y devuelve texto puntuado listo para acta, con ejecucion en CPU que evita depender de servicios en la nube.
- Subtitulado offline de contenido audiovisual en ruso e ingles: al ser un modelo pequeno (243 MiB en Q8_0) puede integrarse en pipelines de postproduccion que transcriben lotes de archivos sin GPU dedicada.
- Asistentes de voz embebidos en dispositivos de consumo: su reducido tamano y su velocidad (45x-132x tiempo real en Apple M4 Metal Q8_0) permiten transcripcion local en portatiles y equipos de sobremesa.
- Analisis de llamadas de callcenter en ruso: el modelo base reporta un WER de 6,71% en datos de callcenter, lo que lo hace adecuado para transcripcion de conversaciones telefonicas y posterior analitica.
- Accesibilidad para personas con habla degradada: el modelo base reporta 12,88% de WER en habla con trastornos, un resultado notablemente mejor que alternativas como Whisper large-v3 (33,69%) en ese dominio.
- Archivado y busqueda de audio historico: transcripcion masiva de grabaciones para indexacion y busqueda por texto, aprovechando la licencia MIT y la ausencia de coste por inferencia.
- Prototipado rapido de aplicaciones ASR: la integracion con transcribe.cpp y la disponibilidad de GGUFs permiten montar un pipeline de transcripcion en minutos con un unico binario.

## Benchmarks y rendimiento

Resultados de WER (%) en ruso reportados en la model card del modelo base (menor es mejor, todos con salida E2E de contexto completo):

| Conjunto de prueba | GigaAM-v4 RNN-T | GigaAM-v3 RNN-T | Whisper large-v3 | Nemotron 30B-A4B | Parakeet Ultra | Qwen3-ASR 1.7B |
|---|---:|---:|---:|---:|---:|---:|
| Golos Crowd | 4,56 | 7,43 | 12,22 | 4,36 | 2,86 | 13,14 |
| Golos Farfield | 3,62 | 4,97 | 16,11 | 8,25 | 6,47 | 20,22 |
| Russian LibriSpeech | 3,69 | 5,77 | 8,61 | 9,16 | 9,19 | 15,16 |
| Mozilla Common Voice 27 | 2,29 | 2,24 | 5,88 | 4,81 | 5,41 | 7,55 |
| Disordered Speech | 12,88 | 18,68 | 33,69 | 35,45 | 32,13 | 44,29 |
| Callcenter | 6,71 | no disponible | no disponible | no disponible | no disponible | no disponible |

Resultados de validacion de esta conversion GGUF (FLEURS test, Metal, batch-size 8):

| Cuantizacion | WER RU | WER EN |
|---|---:|---:|
| Q8_0 | 4,36% | 4,90% |
| F32 | 4,35% | 4,92% |
| Referencia PyTorch | 4,34% | 4,92% |

Rendimiento de inferencia: aproximadamente 45x-132x tiempo real en Apple M4 con Metal y cuantizacion Q8_0.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en Q8_0 (243 MiB de pesos) y aproximadamente 1 GB en F32 (912 MiB); cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En Apple Silicon se aprovecha Metal (M4 reportado). Cualquier GPU consumer con mas de 2 GB de VRAM es suficiente.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050 en adelante, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), integracion con Hex mediante importacion de modelo. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 45x-132x tiempo real en Apple M4 Metal Q8_0. No se dispone de datos para otras plataformas.
- Requisito de motor: transcribe.cpp en `main` o primera release posterior a v0.5.2 (las versiones <= 0.5.2 solo soportan el encoder Conformer de GigaAM-v3).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | WER Golos Crowd (RU) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| GigaAM-v4 RNN-T (este) | 238M | 25 s (ventanas) | 4,56 | MIT | GGUF en HF |
| GigaAM-v3 RNN-T | 222M | no disponible | 7,43 | no disponible | HF |
| Whisper large-v3 | 1,5B | 30 s | 12,22 | MIT | Amplia (multiples formatos) |
| Parakeet Ultra | 627M | no disponible | 2,86 | no disponible | HF |
| Qwen3-ASR 1.7B | 2B | no disponible | 13,14 | no disponible | HF |

GigaAM-v4 RNN-T ofrece el mejor equilibrio entre tamano (238M) y calidad en ruso de su categoria, superando a Whisper large-v3 (1,5B) en todos los conjuntos de prueba rusos reportados y quedando por detras de Parakeet Ultra en Golos Crowd pero por delante en Golos Farfield, Russian LibriSpeech y Common Voice.

## Limitaciones y advertencias

- Solo soporta ruso e ingles; no es multilingue fuera de esos dos idiomas.
- No soporta streaming en este port, aunque el modelo base si lo contempla.
- No realiza traduccion; transcribe en el idioma original del audio.
- La ventana de entrenamiento es de 25 s; audio mas largo se procesa por ventanas solapadas, lo que puede introducir errores en las fronteras.
- Requiere audio en 16 kHz mono WAV; es necesario convertir otros formatos con ffmpeg.
- La decodificacion es greedy, sin modelo de lenguaje externo, lo que puede penalizar en dominios muy especificos frente a sistemas con rescoring.
- Riesgo de alucinacion en audio con ruido extremo o silencios largos, comun en modelos ASR.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; el rendimiento varia notablemente entre dominios (callcenter 6,71% frente a habla con trastornos 12,88%).
- Licencia MIT permite uso comercial sin restricciones adicionales, heredada del modelo base.
- El autor de esta conversion recomienda usar el repositorio canonico `handy-computer/gigaam-v4-e2e-rnnt-gguf` para nuevas descargas.
- Requiere transcribe.cpp en `main` o posterior a v0.5.2; versiones anteriores no soportan el encoder Zapformer.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/70sh1/gigaam-v4-e2e-rnnt-gguf
- Repositorio canonico recomendado: https://huggingface.co/handy-computer/gigaam-v4-e2e-rnnt-gguf
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Commit del modelo base usado: https://huggingface.co/ai-sage/GigaAM-v4/commit/180301a192bb45bc2b2ca122e0d4aab24ffe7a96
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Pull request de soporte Zapformer: https://github.com/handy-computer/transcribe.cpp/pull/285
- Fork de conversion: https://github.com/70sh1/transcribe.cpp/tree/4d860cd81b0b4cf89973d14e6a42d8891ca47f81
- Integracion con Hex: https://github.com/70sh1/hex/tree/gigaam-v4
- Issue de Hex: https://github.com/anomalyco/hex/issues/2989
- Descarga Q8_0: https://huggingface.co/70sh1/gigaam-v4-e2e-rnnt-gguf/resolve/main/gigaam-v4-e2e-rnnt-Q8_0.gguf
- Descarga F32: https://huggingface.co/70sh1/gigaam-v4-e2e-rnnt-gguf/resolve/main/gigaam-v4-e2e-rnnt-F32.gguf
