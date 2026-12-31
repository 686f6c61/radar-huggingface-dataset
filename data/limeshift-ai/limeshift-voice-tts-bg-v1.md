# limeshift-ai/limeshift-voice-tts-bg-v1

## Resumen

limeshift-voice-tts-bg-v1 es un modelo de sintesis de voz (text-to-speech) en bulgaro con clonacion de voz zero-shot, desarrollado por limeshift.ai como un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base. El modelo genera audio a 24 kHz a partir de texto y una referencia de voz, con soporte nativo para bulgaro e ingles.

Su relevancia radica en que ofrece pesos abiertos bajo licencia Apache-2.0 con datos de entrenamiento libres de restricciones comerciales, algo poco habitual en TTS de calidad para idiomas con poca representacion como el bulgaro. El ajuste se realizo sobre 45,13 horas de audio de estudio en bulgaro e ingles, con el codificador de hablante (speaker_encoder ECAPA-TDNN) congelado y una combinacion Top-2 Model Soup.

Segun la model card del autor, el modelo reduce el WER de ida y vuelta con TinyASR en un 69,0% relativo respecto al base zero-shot (de 44,18% a 13,70%) y alcanza una similitud coseno de 0,9853 en ECAPA-TDNN para clonacion de voz, compitiendo con motores propietarios como Apple Daria o Microsoft Azure KalinaNeural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_tts (12 Hz), fine-tuned desde Qwen/Qwen3-TTS-12Hz-1.7B-Base |
| Parametros totales | 1.928.677.440 (~1,93 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bulgaro (bg), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-TTS-12Hz-1.7B-Base, un modelo de sintesis de voz con arquitectura qwen3_tts a 12 Hz de tasa de frames y aproximadamente 1,93 mil millones de parametros. El ajuste fino se realizo sobre 45,13 horas de habla grabada en estudio a 24 kHz en bulgaro e ingles, con metricas acusticas reportadas de contenido en 8-12 kHz de -17,98 dB y una relacion senal-ruido (SNR) media de 38,44 dB. No se detalla el numero total de tokens ni la composicion exacta del dataset mas alla de esas horas de audio.

Durante el ajuste supervisado (SFT) se mantuvo congelado el codificador de hablante ECAPA-TDNN (speaker_encoder), lo que segun el autor preserva la capacidad de clonacion zero-shot hasta una similitud coseno media de 0,9853 (minimo 0,9798) sobre un hablante bulgaro no visto a 24 kHz. Ademas, se aplico una tecnica de Top-2 Model Soup (soup_best) para combinar los dos mejores checkpoints del proceso de entrenamiento. La model card no proporciona detalles sobre datos de RLHF, DPO ni sobre innovaciones de decodificacion especulativa.

## Capacidades

- Sintesis de texto a voz (TTS) a 24 kHz con calidad de estudio.
- Clonacion de voz zero-shot: a partir de una muestra de referencia de unos 6,06 s a 24 kHz, reproduce la voz del hablante.
- Pronunciacion nativa de bulgaro, incluida la reduccion vocalica de la schwa (ъ) con un 0,0% de WER reportado.
- Lectura de numeros y moneda en euros (1,95583) con un 0,0% de WER reportado.
- Correcta gestion del acento lexico en pares minimos (p ej. pára / pará), con un 3,85% de WER.
- Prosodia conversacional (6,67% de WER, empatado en primera posicion segun la model card).
- Expansion de abreviaturas formales (p. ej. БНБ, т.е.).
- Code-switching bulgaro-ingles en frases tecnicas (p. ej. terminos de Kubernetes y releases).
- No se menciona soporte de tool calling, agentes, vision ni audio de entrada (es un modelo exclusivamente TTS).

## Casos de uso

- Audiolibros y narracion en bulgaro: el modelo genera voz a 24 kHz con prosodia conversacional y correcta expansion de abreviaturas y numeros, adecuado para contenido editorial y lectura larga.
- Atencion al cliente automatizada en bulgaro: con clonacion zero-shot se puede usar la voz de marca de una empresa a partir de una breve muestra de referencia, manteniendo consistencia en campanas de voz.
- Locucion para publicidad y medios: la fidelidad espectral en 8-12 kHz (-24,45 dB, 54,2% de ratio) y la SNR de 38,44 dB en entrenamiento ofrecen agudos mas brillantes, apropiados para piezas publicitarias.
- Accesibilidad y lectura de pantalla: la pronunciacion correcta de numeros, moneda euro y acento lexico reduce los errores de comprension en lecturas de interfaz y documentos.
- Prototipado de asistentes de voz multilingues bulgaro-ingles: el code-switching nativo permite leer frases tecnicas mixtas sin cambiar de motor.
- Investigacion en TTS de bajos recursos: el modelo ofrece pesos abiertos Apache-2.0 y datos libres de restricciones comerciales, util como punto de partida para nuevos ajustes en otros idiomas.
- Generacion de voces para videojuegos o contenidos interactivos: la clonacion zero-shot permite asignar voces distintas a personajes con una sola muestra de referencia.

## Benchmarks y rendimiento

Datos tomados de BG-Speech-Bench v1.0 (24 clips congelados, 6 sistemas), evaluados con TinyASR independiente y limeshift-voice-asr-bg-v1:

| Sistema TTS | Pesos abiertos | Clonacion de voz | ECAPA Sim 24 kHz | Ratio 8-12 kHz | WER / CER TinyASR | WER limeshift-voice-asr |
|---|---|---|---:|---:|---:|---:|
| Qwen/Qwen3-TTS-12Hz-1.7B-Base (zero-shot) | Apache-2.0 | Si | 0,9827 | -25,46 dB (37,5%) | 44,18% / 17,27% | 37,67% |
| limeshift.ai v1 prototipo (6,3 h CV22) | Apache-2.0 | Si | 0,9759 | -30,89 dB (4,2%) | 16,44% / 8,76% | 16,78% |
| Apple macOS Daria (proprietario offline) | Cerrado | Fija | — | -25,69 dB (45,8%) | 15,07% / 9,12% | 12,33% |
| limeshift-ai/limeshift-voice-tts-bg-v1 | Apache-2.0 | Si (24 kHz) | 0,9853 | -24,45 dB (54,2%) | 13,70% / 8,45% | 14,38% |
| Microsoft Edge/Azure KalinaNeural (nube) | Cerrado | Fija | — | -11,95 dB (100%) | 13,36% / 7,61% | 13,36% |
| Google gTTS bg (nube) | Cerrado | Fija | — | -17,99 dB (100%) | 12,67% / 7,97% | 13,01% |

Desglose por categoria (WER con TinyASR independiente):

| Categoria | Base zero-shot | limeshift-voice-tts-bg-v1 | Edge KalinaNeural | Apple Daria |
|---|---:|---:|---:|---:|
| Schwa (ъ) | no disponible | 0,0% | no disponible | no disponible |
| Numeros y moneda euro | no disponible | 0,0% | no disponible | no disponible |
| Pares minimos de acento lexico | no disponible | 3,85% | 5,77% | 5,77% |
| Prosodia conversacional | no disponible | 6,67% | no disponible | no disponible |

Nota: la model card incluye imagenes de graficas (assets) con desgloses adicionales que no se han podido extraer en texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1,93 mil millones de parametros, una carga en FP16 rondaria los 4 GB y en cuantizacion de 8 bits unos 2-2,5 GB, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponibles. El tamano del repositorio es de 4,6 GB.
- Compatibilidad con GPU consumer: no confirmada en la model card.
- Opciones de despliegue: no se menciona vLLM, llama.cpp, Ollama ni TGI; la informacion disponible solo indica el pipeline text-to-speech de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Clonacion de voz | Licencia | WER TinyASR (bulgaro) |
|---|---:|---|---|---|---:|
| limeshift-ai/limeshift-voice-tts-bg-v1 | 1,93 B | bg, en | Si (zero-shot, 24 kHz) | Apache-2.0 | 13,70% |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,7 B (aprox.) | no disponible | Si (zero-shot) | Apache-2.0 | 44,18% |
| Microsoft Edge/Azure KalinaNeural | cerrado | bg | Fija | Cerrado | 13,36% |
| Apple macOS Daria | cerrado | bg | Fija | Cerrado | 15,07% |
| Google gTTS bg | cerrado | bg | Fija | Cerrado | 12,67% |

El modelo de limeshift mejora notáblemente al base zero-shot en bulgaro, se situa por delante de Apple Daria y a 0,34 puntos porcentuales de KalinaNeural, manteniendo pesos abiertos y clonacion de voz.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la informacion disponible.
- Riesgo de alucinacion: propio de modelos TTS; el WER de ida y vuelta del 13,70% indica errores de pronunciacion o transcripcion en algunos casos.
- Limitaciones de idioma: solo soporta bulgaro e ingles; no se garantiza calidad en otros idiomas.
- El contexto de texto (longitud de entrada) no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card recomienda verificar los derechos sobre las voces clonadas de terceros.
- La clonacion zero-shot de voces reales puede tener implicaciones legales y eticas; no se proporciona guia al respecto.
- No se especifica el plan de cuantizacion ni el soporte en motores de industriales como vLLM o llama.cpp.
- El entrenamiento se realizo con 45,13 h de audio en bulgaro e ingles, pero no se detalla la composicion exacta; el rendimiento en dominios muy distintos puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/limeshift-ai/limeshift-voice-tts-bg-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Modelo ASR companero: https://huggingface.co/limeshift-ai/limeshift-voice-asr-bg-v1
- Web del autor: https://limeshift.ai
