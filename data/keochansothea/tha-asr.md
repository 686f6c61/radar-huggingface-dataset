# keochansothea/Tha-ASR

## Resumen

Tha-ASR es un modelo de reconocimiento automático del habla (ASR) basado en Whisper small y ajustado por keochansothea para transcribir khmer, inglés y discurso con cambio de código (code-switching) khmer-inglés dentro de la misma frase. Parte del modelo base `PhanithLIM/whisper-small-aug-28-april-lightning-v1`, a su vez un fine-tune de `openai/whisper-small`, y se distribuye con licencia MIT.

El modelo resuelve un problema concreto: la transcripción fiable de audio khmer, un idioma con poca cobertura en los sistemas ASR comerciales y con graves problemas de espaciado entre palabras, combinado con la mezcla frecuente de inglés en el habla real. La versión v2 reduce el WER en inglés del 11,09 % al 8,27 %, el CER en code-switching del 14,08 % al 4,46 % y mejora ligeramente el CER en khmer (del 12,74 % al 12,57 % en FLEURS).

Con 242 millones de parámetros, ventana de entrada de 30 segundos por llamada y pesos en safetensors de 967 MB en float32, es un modelo ligero que se puede ejecutar en GPU de consumo y en CPU. Su relevancia actual radica en que cubre un hueco lingüístico poco atendido con métricas publicadas y un pipeline de evaluación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small, transformer encoder-decoder, 12 + 12 capas |
| Parametros totales | 241.734.912 (242 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 s de audio por llamada (se recomienda <= 15 s para khmer); decodificador con 448 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en float32; compatible con cuantizacion posterior via transformers/GGUF) |
| Idiomas soportados | khmer (`km`), ingles (`en`) y code-switching khmer-ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, 967 MB) |

## Arquitectura y entrenamiento

Tha-ASR emplea la arquitectura Whisper small: un encoder-decoder transformer con 12 capas en el encoder y 12 en el decoder, con 242 millones de parámetros totales. La entrada es audio mono a 16 kHz, con un máximo de 30 segundos por llamada; la salida es texto sin marcas de tiempo, con khmer en escritura khmer e inglés en alfabeto latino, incluyendo puntuación.

El ajuste se realizó sobre `PhanithLIM/whisper-small-aug-28-april-lightning-v1` (un fine-tune de khmer de `openai/whisper-small`). Los conjuntos de datos declarados en la model card son `google/fleurs`, `rinabuoy/khm-asr-open`, `seanghay/km-speech-corpus`, `seanghay/khmer_mpwt_speech` y `seanghay/khmer_grkpp_speech`. No se especifica en la información disponible el número total de tokens de audio, la composición exacta de los datasets, ni si se aplicaron técnicas de RLHF, DPO o similares. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.); el ajuste se apoya en la decodificación estándar de Whisper con beam search de 5 haces.

## Capacidades

- Transcripción de audio en khmer, en inglés y en frases mixtas khmer-inglés (code-switching) dentro de la misma oración.
- Escritura de salida correcta por idioma: khmer en alfabeto khmer, inglés en latino, con puntuación.
- Detección de idioma entre khmer e inglés mediante comparación directa de los tokens de idioma, más fiable que la detección integrada de Whisper (que puede derivar a tailandés o laosiano).
- Procesamiento de audio de hasta 30 segundos por llamada; se recomienda dividir en fragmentos de 15 segundos o menos para khmer.
- No genera marcas de tiempo.
- No se declaran capacidades de tool calling, agentes, visión, audio de salida ni razonamiento multi-paso; es un modelo ASR puro.
- Soporte multilingüe limitado a los dos idiomas declarados (`km`, `en`).

## Casos de uso

- Transcripción de reuniones y llamadas en entornos donde se mezcla khmer e inglés: el modelo transcribe code-switching con un CER del 4,46 % en el conjunto de evaluación, lo que lo hace adecuado para actas automáticas bilingües.
- Subtitulado de vídeos y podcast en khmer: la salida en escritura khmer con puntuación permite generar subtítulos directamente, dividiendo el audio en fragmentos de 15 segundos.
- Atención al cliente en call centers de Camboya: transcripción de conversaciones de audio de hasta 30 segundos por turno, con detección automática de idioma para adaptar el procesamiento posterior.
- Investigación lingüística y corpus: generación de transcripciones para análisis de habla khmer en contextos bilingües, con una evaluacion documentada sobre FLEURS y khm-asr-open.
- Aplicaciones de accesibilidad: dictado por voz en khmer e inglés para usuarios que necesitan convertir voz en texto.
- Evaluación comparativa de sistemas ASR: el modelo sirve como línea base reproducible (beam search de 5, batch 4, `max_new_tokens=440`, normalización NFC) para comparar futuros fine-tunes de Whisper en khmer.
- Integración en aplicaciones web locales: el repositorio del autor incluye una aplicación web local, pensada para desplegar la transcripción sin servicios externos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y en la model card. Lower es mejor.

| Conjunto de test | Utterances | Metrica | v1 | Tha-ASR (v2) |
|---|---:|---|---:|---:|
| FLEURS Khmer (`km_kh`, test) | 765 | CER | 12,74 % | 12,57 % |
| khm-asr-open (test) | 765 | CER | 12,72 % | 12,35 % |
| FLEURS English (`en_us`, test) | 647 | WER | 11,09 % | 8,27 % |
| FLEURS English (`en_us`, test) | 647 | CER | 5,05 % | 3,72 % |
| Khmer-English code-switch (held out) | 534 | CER | 14,08 % | 4,46 % |

Condiciones de medida declaradas: audio limpio, beam search de 5 haces, batch size 4, `max_new_tokens=440` y token de idioma fijado al idioma de cada conjunto de test. El khmer se puntua con CER tras normalización Unicode NFC, eliminación de caracteres de ancho cero y sin contar espacios ni puntuación. El inglés se puntua con WER tras pasar a minúsculas y eliminar puntuación.

Advertencias del propio autor sobre los datos: 537 de las 765 frases de test de khm-asr-open aparecen también en FLEURS Khmer, por lo que ambos resultados se solapan en gran medida. El conjunto de code-switching se construyó con el mismo pipeline de datos que generó los datos de entrenamiento de code-switching y es pequeño, por lo que cabe esperar tasas de error mayores en habla espontánea mixta.

## Requisitos de hardware

- VRAM estimada: con pesos en float32 (967 MB) la inferencia requiere alrededor de 1-1,5 GB de VRAM; con cuantización a 8 bits o 4 bits (no publicada en la información disponible) podría bajar por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funcionan RTX 4090, RTX 3090, A100, H100 y GPUs de consumo más modestas como RTX 3060.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada moderna y también en CPU con latencias mayores.
- Opciones de despliegue: librería `transformers` de Hugging Face (uso documentado en la model card), así como despliegues compatibles con el formato safetensors; el pipeline del autor menciona el uso de Silero VAD con `faster-whisper` para la detección de pausas en grabaciones largas. El modelo declara compatibilidad con endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tha-ASR | 242 M | 30 s por llamada (<= 15 s recomendado en khmer) | km, en | MIT | Hugging Face |
| openai/whisper-small | 242 M | 30 s por llamada (<= 15 s recomendado en khmer) | 99 idiomas | MIT | Hugging Face |
| PhanithLIM/whisper-small-aug-28-april-lightning-v1 | 242 M | 30 s por llamada (<= 15 s recomendado en khmer) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face |

Tha-ASR y su modelo base comparten tamaño y arquitectura con `openai/whisper-small`; la diferencia principal es el ajuste específico para khmer e inglés y el rendimiento declarado en CER/WER. No se dispone de datos comparativos de otros modelos ASR de khmer en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación de code-switching fue construido con el mismo pipeline que los datos de entrenamiento y es pequeño (534 utterances); el rendimiento en habla espontánea mixta será peor de lo que sugiere el 4,46 % de CER.
- 537 de las 765 frases de test de khm-asr-open aparecen en FLEURS Khmer; los resultados en khmer están parcialmente solapados.
- La detección integrada de idioma de Whisper puede derivar a tailandés o laosiano en audio khmer; se recomienda usar la función de detección entre tokens `km` y `en` que documenta el autor.
- No genera marcas de tiempo; si se necesitan, hay que usar otro componente.
- El decodificador de Whisper solo admite 448 tokens, y el khmer necesita muchos tokens por segundo de habla; los audios largos deben fragmentarse en piezas de 15 segundos o menos, preferiblemente en pausas, para evitar bucles de repetición.
- No se documentan sesgos conocidos ni datos de composición de los datasets de entrenamiento; no se puede evaluar la representatividad de los datos.
- La licencia es MIT, sin restricciones documentadas para uso comercial.
- El modelo no ha sido verificado de forma independiente (`verified: false` en el model-index).

## Enlaces

- Hugging Face: https://huggingface.co/keochansothea/Tha-ASR
- Modelo base: https://huggingface.co/PhanithLIM/whisper-small-aug-28-april-lightning-v1
- Modelo original Whisper small: https://huggingface.co/openai/whisper-small
- Repositorio de codigo (entrenamiento, evaluacion y app web local): https://github.com/chestharastan/Tha-ASR
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset khm-asr-open: https://huggingface.co/datasets/rinabuoy/khm-asr-open
- Dataset km-speech-corpus: https://huggingface.co/datasets/seanghay/km-speech-corpus
- Dataset khmer_mpwt_speech: https://huggingface.co/datasets/seanghay/khmer_mpwt_speech
- Dataset khmer_grkpp_speech: https://huggingface.co/datasets/seanghay/khmer_grkpp_speech
