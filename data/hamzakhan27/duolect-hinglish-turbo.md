# Hamzakhan27/duolect-hinglish-turbo

## Resumen

Duolect es un modelo de reconocimiento automático del habla (ASR) especializado en *code-switching* hindi-inglés (hinglish), es decir, el habla mezclada que usan de forma cotidiana muchos hablantes de la India. Lo desarrolla el usuario Hamzakhan27 y parte de `openai/whisper-large-v3-turbo`, al que se ha aplicado un ajuste fino para transcribir enunciados donde aparecen palabras en hindi (en escritura devanagari) y en inglés (en alfabeto latino) dentro de la misma frase, sin traducir nada.

El modelo resuelve un problema concreto: los Whisper genéricos degradan mucho su tasa de error (WER) cuando el audio mezcla idiomas y, además, tienden a transliterar o traducir el inglés. Duolect mantiene la mezcla de escrituras tal como se pronuncia. Con 808.878.080 parámetros de pesos y un tamaño de repositorio de 1,6 GB, se distribuye en dos formatos: safetensors en fp16 para `transformers` y CTranslate2 float16 para `faster-whisper`.

Es relevante ahora porque ofrece una alternativa ligera (809M) que supera en el conjunto ciego de MUCS 2021 a entradas del propio reto y a modelos abiertos de hinglish de mayor tamaño, con una licencia CC BY-SA 4.0 que permite uso comercial con atribución y *share-alike*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) de la familia large-v3-turbo, ajuste fino de `openai/whisper-large-v3-turbo` |
| Parametros totales | 808.878.080 (809M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento (estándar de Whisper); el modelo card recomienda trocear en piezas de 15 s o menos para audio largo |
| Tipos de cuantizacion | fp16 (safetensors), CTranslate2 float16, `int8_float16` (GPU) e `int8` (CPU) en faster-whisper |
| Idiomas soportados | hi (hindi), en (inglés), con mezcla code-switched en una misma transcripción |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (transformers, fp16) y CTranslate2 float16 (repo `-ct2`) |

## Arquitectura y entrenamiento

La base es Whisper large-v3-turbo, un transformer encoder-decoder para ASR con una ventana de audio de 30 segundos por invocación. El ajuste fino se ha realizado sobre pares de audio y transcripción de habla hindi-inglés code-switched, manteniendo el inglés en alfabeto latino y el hindi en devanagari. No se detalla en la información disponible el número de tokens de audio, la composición exacta del dataset ni si se empleó RLHF o DPO; el modelo card sí indica que la evaluación de habla casual usa IndicVoices y que ninguno de esos hablantes aparece en los datos de entrenamiento.

La innovación técnica principal es de especialización, no de arquitectura: el ajuste preserva la mezcla de escrituras y evita la traducción implícita que hace Whisper. El autor recomienda forzar `language="hi"` y desactivar `condition_on_previous_text`; además, añadir 0,2 s de silencio inicial mejora el resultado. Para audio largo se propone `BatchedInferencePipeline` con troceado de 15 s y filtro VAD (umbral 0,3).

## Capacidades

- Transcripción de voz a texto con mezcla de hindi (devanagari) e inglés (latino) en una sola salida.
- Reconocimiento de habla espontánea y conversacional, no solo lectura.
- Procesamiento por lotes de audio largo mediante troceado y VAD en faster-whisper.
- Compatibilidad con `transformers` (`pipeline("automatic-speech-recognition")`) y con `faster-whisper` / CTranslate2.
- Compatible con *endpoints* de Hugging Face (`endpoints_compatible`).
- No dispone de tool calling, agentes, visión, audio generativo ni modo de razonamiento: es exclusivamente ASR.
- Capacidad multilingüe limitada a hindi e inglés (y su mezcla); no se documenta soporte para otros idiomas.

## Casos de uso

- **Transcripción de atención al cliente en centros de contacto indios**: el modelo puede procesar llamadas donde el cliente alterna hindi e inglés y devolver una transcripción fiel con ambas escrituras, lo que facilita el análisis posterior de calidad y el archivo de tickets.
- **Subtitulado de vídeos y pódcasts en hinglish**: con troceado a 15 s y VAD se generan segmentos con marcas de tiempo (`s.start` / `s.end`), aptos para subtítulos sin necesidad de traducción.
- **Generación de actas y notas de reuniones**: reuniones informales de equipos indios donde se mezclan idiomas se transcriben sin traducir, preservando el contenido original para búsqueda y resumen posterior.
- **Procesamiento de audio de formación y tutoriales**: el conjunto ciego de MUCS 2021 procede en gran parte de Spoken Tutorial; el modelo es adecuado para transcribir material educativo técnico con terminología inglesa embebida en hindi.
- **Indexación y búsqueda sobre archivos de audio**: al mantener ambos alfabetos, se puede construir un índice de texto buscable sin perder términos en inglés o hindi.
- **Integración en pipelines de CI/CD o de datos**: el formato CTranslate2 float16 permite desplegar el modelo en servicios con GPU modesta o CPU (`compute_type="int8"`) para transcripción por lotes, con throughput superior al de modelos de 1,5B.
- **Evaluación lingüística y estudios de code-switching**: el modelo sirve como ASR de referencia para investigar fenómenos de mezcla de lenguas, dado que respeta la escritura original.

## Benchmarks y rendimiento

Los resultados publicados por el autor, decodificados con faster-whisper a beam 5 (salvo Srota, ejecutado en transformers), son los siguientes.

MUCS 2021 Hindi-English *blind test* (scorer oficial):

| Modelo | WER | T-WER |
|---|---|---|
| Duolect (4.026 clips) | 13,81 | 13,14 |
| Mejor entrada del reto 2021 (JHU-CLSP / GoVivace) | 16,43 | 15,51 |
| Baseline del reto | 25,53 | 23,80 |

Mismos 1.000 clips ciegos (cada cuarto clip) para todos los modelos:

| Modelo | Tamaño | WER | T-WER |
|---|---|---|---|
| Duolect | 809M | 13,85 | 13,27 |
| Trelis/whisper-hinglish-preview | 1,55B (large-v3) | 14,04 | 13,90 |
| DKube-asr-hinglish-v1-0.8B | 809M | 22,63 | 20,99 |
| Srota (Qwen3-ASR 0.6B Hinglish) | 0,6B | 24,91 | 23,48 |
| Whisper large-v3-turbo sin ajuste | 809M | 31,96 | 26,48 |

Habla conversacional casual (IndicVoices Hindi test, 450 clips, 256 hablantes):

| Modelo | WER | Script-ignored WER |
|---|---|---|
| Duolect | 19,6 | 18,7 |
| Trelis (large-v3) | 19,8 | 17,3 |
| Srota | 44,8 | 41,2 |
| DKube | 49,5 | 45,3 |
| Whisper large-v3-turbo sin ajuste | 46,9 | 40,7 |

En HiACC (hindi-inglés con acento, 800 clips, 44 hablantes) la tabla del modelo card aparece truncada en la información disponible; no se pueden reproducir los valores completos. El autor indica que Duolect supera a DKube en HiACC por unos 7 puntos de WER.

## Requisitos de hardware

- **VRAM estimada**: en fp16, unos 1,6 GB de pesos más memoria de activaciones; en `int8_float16` se reduce aproximadamente a la mitad del peso.
- **GPU recomendadas**: cualquier GPU con 4 GB o más de VRAM es suficiente; funcionan A100, H100, L4, T4 y RTX 4090 sin problema. Es un modelo pequeño para su categoría.
- **Consumer GPU**: sí, cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y similares; también puede ejecutarse en CPU con `compute_type="int8"`.
- **Opciones de despliegue**: `faster-whisper` (recomendado, con `BatchedInferencePipeline`), `transformers` con `pipeline`, y CTranslate2 directamente. No se documenta despliegue con vLLM, TGI ni Ollama.
- **Latencia y throughput**: el autor afirma que es 1,76 veces más rápido que el modelo de 1,55B con el que se compara en habla casual; no se publican cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | WER MUCS blind (1.000 clips) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duolect | 809M | 30 s por segmento | 13,85 | CC BY-SA 4.0 | Hugging Face (transformers y CTranslate2) |
| Trelis/whisper-hinglish-preview | 1,55B | 30 s por segmento | 14,04 | no disponible en la información | Hugging Face |
| DKube-asr-hinglish-v1-0.8B | 809M | 30 s por segmento | 22,63 | no disponible en la información | Hugging Face |
| Srota (Qwen3-ASR 0.6B Hinglish) | 0,6B | no disponible | 24,91 | no disponible en la información | Hugging Face |
| Whisper large-v3-turbo sin ajuste | 809M | 30 s por segmento | 31,96 | no disponible en la información | Hugging Face / OpenAI |

Duolect iguala o supera a Trelis (el doble de tamaño) en MUCS y en habla casual, y queda por delante de DKube y Srota en todos los conjuntos reportados, salvo en el *test split* de MUCS donde Srota obtiene mejor resultado según el autor.

## Limitaciones y advertencias

- **Detección automática de idioma**: el autor advierte de que, si no se fuerza `language="hi"`, las frases con mucho inglés pueden traducirse o escribirse íntegramente en alfabeto latino.
- **Riesgo de alucinación en ASR**: como todo Whisper, puede inventar texto en silencios o audio ruidoso; se recomienda VAD y `condition_on_previous_text=False`.
- **Solo hindi e inglés**: no se ha entrenado ni evaluado para otros idiomas ni para mezclas distintas.
- **Script-ignored WER**: en habla casual, Trelis obtiene 1,4 puntos mejor en esta métrica, lo que sugiere que la elección de escritura de Duolect puede penalizar en algunos casos.
- **Licencia CC BY-SA 4.0**: permite uso comercial, pero exige atribución y que las obras derivadas se distribuyan con la misma licencia (*share-alike*), lo que puede ser restrictivo para productos propietarios.
- **Datos de entrenamiento no documentados**: no se especifica el corpus ni el volumen, lo que dificulta evaluar sesgos y cobertura.
- **Contexto de audio limitado**: ventana de 30 s por segmento; el audio largo requiere troceado manual o con VAD.
- **Repo con pocas descargas y sin likes**: 36 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria todavía escasa.

## Enlaces

- [Hugging Face: Hamzakhan27/duolect-hinglish-turbo](https://huggingface.co/Hamzakhan27/duolect-hinglish-turbo)
- [Hugging Face: Hamzakhan27/duolect-hinglish-turbo-ct2](https://huggingface.co/Hamzakhan27/duolect-hinglish-turbo-ct2)
- [Modelo base: openai/whisper-large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo)
- [faster-whisper (SYSTRAN)](https://github.com/SYSTRAN/faster-whisper)
- [MUCS 2021 (OpenSLR 104)](https://www.openslr.org/104/)
- [IndicVoices (ai4bharat)](https://huggingface.co/datasets/ai4bharat/IndicVoices)
- [HiACC (Zenodo)](https://zenodo.org/records/15551669)
- [Trelis/whisper-hinglish-preview](https://huggingface.co/Trelis/whisper-hinglish-preview)
- [DKube-asr-hinglish-v1-0.8B](https://huggingface.co/dkubeio/DKube-asr-hinglish-v1-0.8B)
- [Srota (Qwen3-ASR 0.6B Hinglish)](https://huggingface.co/moorlee/qwen3-asr-0.6b-hinglish)
