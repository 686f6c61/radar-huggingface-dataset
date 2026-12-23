# mortenfc/cohere-transcribe-2-nordic

## Resumen

`mortenfc/cohere-transcribe-2-nordic` es un modelo de reconocimiento automático del habla (ASR) publicado por el desarrollador independiente mortenfc, derivado de `CohereLabs/cohere-transcribe-2.0`. Su objetivo es extender la cobertura del modelo base a las lenguas nordicas (danes, sueco, noruego bokmal y finlandes) sin degradar el rendimiento en los 14 idiomas nativos de Cohere 2.0, y con un enfasis explicito en audio ruidoso y de campo lejano (far-field), tipico de microfonos de movil.

La arquitectura es un encoder-decoder dual con encoder compartido: un FastConformer adaptado de 1.97B parametros y 48 capas, mas dos cabezas de decodificacion, una ruta nativa de 14 idiomas con el decoder cross-attention original de Cohere (151M) y una ruta nordica con un puente Conformer-Lite de 51.6M y un decoder derivado de Qwen3 0.6B. El total de pesos ronda los 2.15B parametros en `bfloat16` (unos 4.9 GB), empaquetados en un repositorio de 11.6 GB.

Su relevancia actual radica en que ofrece una licencia Apache-2.0 (comercial-friendly) para ASR multilingue con soporte nordico, entrenado solo con datasets publicos de uso comercial, y con resultados publicados en un leaderboard propio de ejecucion en CPU de movil mediante GGUF `q8_0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder dual con encoder compartido: FastConformer (48 capas) + decoder cross-attention nativo (14 idiomas) + puente Conformer-Lite y decoder Qwen3 0.6B (4 idiomas nordicos) |
| Parametros totales | 2.147.302.279 (~2.15B), segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; no se especifica ventana de audio maxima) |
| Tipos de cuantizacion | GGUF `q8_0` y `q5_0` mencionados en benchmarks; `bfloat16` en pesos originales |
| Idiomas soportados | 18: da, sv, nb, no, fi (ruta nordica) + ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (ruta nativa) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `nordic_decoder/bridge.safetensors`, `nordic_decoder/qwen3_llm/`, `nordic_decoder/ctc/`) y GGUF para despliegue en dispositivo |

## Arquitectura y entrenamiento

El modelo parte de `CohereLabs/cohere-transcribe-2.0` y aplica LoRA lineal sobre las 480 capas lineales del encoder, con dos etapas (Stage 6 con rango 128 y Stage 8 con rango 256 y "denoised soup"), fusionadas en un blend 50/50 en espacio de pesos (`unified_s6s8_a50`) y consolidadas en `bfloat16`. El entrenamiento incluye alineamiento de denoising clean-to-noisy por pares y un bloqueo de taps de idioma nativo (`L8`, `L24`, `L48`) para preservar la precision en los 14 idiomas originales. Solo se emplearon datasets publicos de uso comercial, sin datos no comerciales.

La ruta nordica lee los tres taps del encoder a 12.5 Hz, los fusiona y remuestrea a 13.0 Hz mediante un puente Conformer-Lite de 4 capas y 51.6M parametros, y decodifica con un Qwen3 0.6B adaptado con LoRA, derivado de `mortenfc/rumble-2-flash-farfield` tras eliminar su torre de audio de 185M. Se incluye una cabeza CTC auxiliar a 13 Hz en `bfloat16` para timestamps de palabra por alineamiento forzado en habla nordica. La ruta nativa usa el decoder cross-attention stock de 151M y la cabeza de alineamiento CTC+WB de 10 ms, y funciona directamente con `AutoModelForSpeechSeq2Seq` de `transformers`.

## Capacidades

- Reconocimiento automatico del habla en 18 idiomas, con ruta dedicada para danes, sueco, noruego bokmal y finlandes.
- Enfoque especifico en audio ruidoso y de campo lejano (far-field), con resistencia a alucinacion en ventanas de puro ruido.
- Timestamps de palabra: alineamiento de 10 ms en la ruta nativa (ingles) y CTC forzado a 13 Hz en la ruta nordica.
- Integracion con `transformers` mediante `AutoModelForSpeechSeq2Seq.from_pretrained`.
- Empaquetado para ejecucion en dispositivo (on-device) en moviles Android con chip de IA compatible, via GGUF.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de conversaciones en movil: la app Auto Record Moments ejecuta el modelo en dispositivo para convertir conversaciones en texto con atribucion de hablante y nombres; el rendimiento en CPU de Snapdragon 8 Elite (RTF 0.158 en ingles, 0.216 en danes) lo hace viable en tiempo real.
- Actas y notas de reuniones en empresas nordicas: la ruta dedicada a da/sv/nb/fi con timestamps CTC permite generar transcripciones alineadas por palabra en entornos de sala con ruido de fondo (`home` 6 dB, `cafe` 3 dB).
- Subtitulado y postproduccion de audio: los timestamps de 10 ms (ruta nativa) y 13 Hz (ruta nordica) facilitan la sincronizacion de subtitulos en contenido multilingue europeo.
- Atencion al cliente con grabaciones telefonicas o de microfono lejano: el entrenamiento con denoising clean-to-noisy y la baja tasa de falsos positivos en ruido (0.0 WPM en 9/9 ventanas nordicas de puro ruido) reducen transcripciones fantasma en llamadas con silencios.
- Sistemas de diarizacion y analisis de reuniones: combinado con un diarizador externo (el benchmark usa ReDimNet2), el modelo aporta texto y marcas temporales por palabra para atribuir intervenciones.
- Pipelines de accesibilidad en tiempo real: la licencia Apache-2.0 y el soporte GGUF permiten desplegar en dispositivos de bajo consumo sin restricciones comerciales, por ejemplo para subtitulado en directo de clases o charlas.
- Procesamiento por lotes multilingue en servidor: la ruta nativa de 14 idiomas permite transcribir contenido en arabe, japones, coreano, chino, etc., con el mismo checkpoint y sin cambiar de modelo.

## Benchmarks y rendimiento

Resultados publicados en el leaderboard on-device del autor (GGUF `q8_0` en CrispASR, decodificacion greedy, 24 pistas far-field simuladas de microfono de movil: `cafe` 3 dB, `pocket` 4 dB, `home` 6 dB):

| Modelo | WER medio 4 idiomas | EN | DA | SV | NB | Cafe | Pocket | Home | Speaker Acc% | Spk\|Match% | Noise WPM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Este modelo (`q8_0` CPU, greedy) | 18.5% | 13.7% | 19.5% | 26.2% | 14.8% | 27.9% | 14.7% | 12.9% | 80.0% | 96.0% | 3.2 (0.0 nordico) |
| `mortenfc/rumble-2-flash-farfield` (`q8_0` CPU) | 23.1% | 17.0% | 27.6% | 27.9% | 20.0% | 33.9% | 19.6% | 15.9% | 62.4% | 78.0% | 6.7 |
| `Reson8/Rumble-2-Flash` (`q8_0` CPU) | 23.5% | 17.2% | 28.1% | 28.5% | 20.3% | 34.8% | 20.1% | 15.6% | 62.0% | 77.9% | 8.2 |
| `TheStageAI/thewhisper-large-v3-turbo` (`q5_0` CPU) | 35.0% | 20.2% | 27.7% | 27.5% | 64.5% | 46.3% | 32.1% | 26.5% | 51.2% | 76.4% | 17.8 |
| `CohereLabs/cohere-transcribe-2.0` (`q8_0` CPU, ref EN) | — | 12.9% | — | — | — | (EN: 23.7%) | (EN: 8.4%) | (EN: 6.5%) | (EN: 85.0%) | (EN: 94.9%) | (EN: 12.7) |

Otros datos publicados:

- Posicion #1/15 en el leaderboard on-device CPU oficial (68.4/100), #1 en precision 4 idiomas (18.5% WER), #1 en atribucion de hablante (80.0%) y timing de palabra (96.0%).
- Resistencia a alucinacion en puro ruido: 0.0 WPM en las 9/9 ventanas nordicas sin habla y 0.0 WPM en 80 clips ESC-50 fold-5 y ruido sintetico (greedy y `beam=4`); 13.0 WPM en ruido puro en ingles.
- Velocidad en CPU Snapdragon 8 Elite: RTF 0.158 (6.35x tiempo real) en `cafe/en_us_A`, RTF 0.216 (4.63x) en `cafe/da_dk_A`, pico de RSS 4.76 GB, paridad ARM64 vs x86 (9.18% vs 9.18%).
- La model card incluye una tabla de resultados en FLEURS `test` (limpio y mezclas far-field ruidosas, `beam=4`) frente a `mortenfc/rumble-2-flash-farfield`, pero los valores numericos de esa tabla no aparecen completos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 2.15B parametros en `bfloat16` el peso ronda los 4.3-4.9 GB; en GGUF `q8_0` el pico de RSS medido en CPU movil es de 4.76 GB.
- GPU recomendadas: no se especifican en la informacion disponible. El benchmark publicado es de CPU (Snapdragon 8 Elite, ARM64 y x86), no de GPU.
- Cabe en GPU consumer: no disponible; por tamano de pesos es plausible en tarjetas con 8 GB o mas en cuantizacion, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: `transformers` (`AutoModelForSpeechSeq2Seq`), GGUF via CrispASR (mencionado en los benchmarks), y ejecucion on-device en Android con chip de IA compatible. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: RTF 0.158 (6.35x tiempo real) en ingles y RTF 0.216 (4.63x) en danes sobre Snapdragon 8 Elite CPU con `q8_0` y decodificacion greedy; pico de memoria de 4.76 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | WER 4 idiomas (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mortenfc/cohere-transcribe-2-nordic` | ~2.15B | ASR, 18 idiomas, audio far-field | 18.5% | Apache-2.0 | Hugging Face, GGUF, on-device |
| `mortenfc/rumble-2-flash-farfield` | no disponible | ASR far-field, base del decoder nordico | 23.1% | no disponible en la informacion | Hugging Face |
| `Reson8/Rumble-2-Flash` | no disponible | ASR | 23.5% | no disponible en la informacion | Hugging Face |
| `TheStageAI/thewhisper-large-v3-turbo` | no disponible | ASR Whisper large-v3-turbo | 35.0% | no disponible en la informacion | Hugging Face |
| `CohereLabs/cohere-transcribe-2.0` | no disponible | ASR 14 idiomas nativos | solo EN: 12.9% (referencia) | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks publicados son del propio autor y se centran en un escenario concreto (microfono de movil simulado, ruido DEMAND, IRs MIT, diarizador fijo ReDimNet2); no hay evaluacion independiente en la informacion disponible.
- La ruta nordica depende de un decoder Qwen3 0.6B adaptado y un puente Conformer-Lite propios; no funciona con el flujo estandar `AutoModelForSpeechSeq2Seq` sin cargar los artefactos de `nordic_decoder/`.
- No se documenta la longitud maxima de audio soportada ni el comportamiento en audios muy largos.
- En ruido puro en ingles se observan 13.0 WPM de palabras fantasma (frente a 0.0 WPM en nordico), por lo que en produccion conviene aplicar deteccion de actividad vocal o umbrales de confianza en la ruta nativa.
- El WER en sueco (26.2%) y en condiciones `cafe` (27.9%) es notablemente superior al de otros idiomas y condiciones; conviene validar en el dominio concreto antes de desplegar.
- No se dispone de informacion sobre sesgos demograficos, acentos no cubiertos ni rendimiento fuera de los 18 idiomas listados.
- La licencia Apache-2.0 permite uso comercial, pero los modelos base y datasets de terceros pueden tener sus propias condiciones; no se detallan en la informacion disponible.
- El repositorio ocupa 11.6 GB, muy por encima del peso en `bfloat16` (~4.9 GB), por lo que hay que seleccionar que subconjunto de pesos descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mortenfc/cohere-transcribe-2-nordic
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base secundario: https://huggingface.co/mortenfc/rumble-2-flash-farfield
- Space del benchmark on-device: https://huggingface.co/spaces/mortenfc/phone-asr-bench
- Leaderboard web: https://autorecordmoments.com/benchmark/
- App Android Auto Record Moments: https://play.google.com/store/apps/details?id=com.mfc.recentaudiobuffer
