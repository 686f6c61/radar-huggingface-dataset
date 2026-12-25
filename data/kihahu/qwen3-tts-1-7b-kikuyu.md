# kihahu/qwen3-tts-1.7b-kikuyu

## Resumen

`kihahu/qwen3-tts-1.7b-kikuyu` es un modelo de texto a voz (TTS) en kikuyu (Gĩkũyũ), la lengua bantú hablada mayoritariamente en Kenia, desarrollado por Samuel Kihahu a partir de `Qwen/Qwen3-TTS-12Hz-1.7B-Base`. Resuelve un problema concreto de infraestructura lingüística: la disponibilidad de síntesis de voz de calidad en una lengua africana de bajos recursos, con capacidad de clonación de voz zero-shot a 24 kHz y licencia Apache-2.0, frente a alternativas como `facebook/mms-tts-kik` (VITS de 36 M, 16 kHz y licencia CC-BY-NC-4.0, no comercial).

El modelo se ha ajustado sobre 72,8 horas de voz kikuyu (48.780 enunciados de 322 hablantes) procedentes de los conjuntos `karanjaxyz/kikuyu-tts-filtered` y `MCAA1-MSU/anv_data_ke`. Cuenta con 1.928.677.440 parámetros en pesos y un repositorio de 4,5 GB en formato safetensors, con la librería `qwen-tts`.

Su relevancia radica en que combina clonación de voz con una licencia permisiva para uso comercial con atribución, además de un conjunto de herramientas complementarias (normalizador determinista de numerales kikuyu y un modelo de traducción inglés-kikuyu asociado) que cubren el flujo completo de localización de contenido hablado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (familia de TTS neuronal de Qwen), derivada de `Qwen/Qwen3-TTS-12Hz-1.7B-Base`; arquitectura interna detallada no disponible |
| Parametros totales | 1.928.677.440 (~1,93 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF documentadas) |
| Idiomas soportados | kikuyu (`ki`) en síntesis; el ASR de evaluación es `facebook/mms-1b-all` con `target_lang="kik"` |
| Licencia | Apache-2.0 (entrenado con voz kikuyu CC-BY-4.0; uso comercial permitido con atribución) |
| Formato de pesos | safetensors |
| Frecuencia de muestreo | 24 kHz |
| Clonacion de voz | zero-shot, incluido modo `x_vector_only` |
| Libreria / pipeline | `qwen-tts` / `text-to-speech` |
| Tamano del repositorio | 4,5 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tune) de `Qwen/Qwen3-TTS-12Hz-1.7B-Base`, la variante base de 1,7 B de parámetros de la familia Qwen3-TTS. La nomenclatura `12Hz` refiere a la tasa de frames del decoder de tokens de audio del modelo base; la síntesis final se entrega a 24 kHz. No se detalla en la información disponible la arquitectura interna de cada módulo (codec, decoder, encoder de referencia de voz), por lo que solo puede afirmarse que pertenece a la familia Qwen3-TTS y que actúa como un TTS autorregresivo con clonación de voz zero-shot.

El entrenamiento se realizó sobre 72,8 horas equivalentes a 48.780 enunciados de 322 hablantes, a partir de `karanjaxyz/kikuyu-tts-filtered` y `MCAA1-MSU/anv_data_ke`. No consta el número de tokens de texto, la composición exacta por dominio ni el uso de RLHF o DPO. El autor documenta un pipeline propio con normalización determinista de numerales kikuyu (`kikuyu_numbers.py`, que convierte, por ejemplo, «2026» en «ngiri igĩrĩ na mĩrongo ĩĩrĩ na ithathatũ»), referencia de voz limpia y eliminación de clics. El checkpoint evaluado es `checkpoint-step-1000`.

## Capacidades

- Síntesis de voz en kikuyu a 24 kHz con calidad de estudio en las muestras publicadas.
- Clonación de voz zero-shot a partir de una referencia de audio, con modo `x_vector_only` para entradas sin transcripción de referencia.
- Pronunciación completa de numerales kikuyu mediante el normalizador determinista incluido en el flujo.
- Manejo de texto conversacional, literario, bíblico, preguntas y nombres propios, según el conjunto de evaluación de 12 prompts del autor.
- Terminación controlada de síntesis: 100 % de finalización (EOS) en los benchmarks declarados, con duración media de 3,85-6,18 s según configuración.
- Soporte de rejilla de referencia con `google/WaxalNLP` (CC-BY-SA-4.0) para prompts limpios de demostración.
- Capacidades de tool calling, agentes, visión o audio de entrada: no disponibles; es un modelo exclusivamente texto a voz.
- Multilingüismo: limitado a kikuyu (`ki`).

## Casos de uso

- Accesibilidad para medios locales en Kenia: locución de noticias, artículos y boletines escritos en kikuyu con voces clonadas de hablantes reales, lo que permite mantener el timbre de un locutor concreto en producción continua.
- Audiolibros y narración literaria: el modelo mantiene coherencia prosódica en textos largos (muestra de «Ngũrũ na Mbũkũ» y del inicio de un relato), adecuado para ficción y literatura oral kikuyu.
- Localización de contenido educativo y religioso: con el normalizador de numerales se pronuncian cifras, años y fechas correctamente, útil en cursos, sermones y materiales de alfabetización.
- Atención telefónica y atención al cliente en kikuyu: la clonación zero-shot permite generar avisos y respuestas con una voz de referencia institucional; el uso comercial está permitido bajo Apache-2.0 con atribución.
- Generación de voces para contenidos infantiles y animación: la calidad de 24 kHz es suficiente para acompañar vídeo y podcast, superando el muestreo de 16 kHz de `facebook/mms-tts-kik`.
- Integración en pipelines de subtitulado y doblaje: combinado con el traductor asociado `kihahu/qwen3-4b-en-kik-mt` (inglés→kikuyu, 20,18 BLEU) y con un ASR como `facebook/mms-1b-all`, permite doblar contenido en inglés al kikuyu de extremo a extremo.
- Investigación en lenguas africanas de bajos recursos: base abierta y reproducible (código y benchmarks en `github.com/kihahu/kikuyu-tts`, preprint en Zenodo) para experimentos de clonación de voz y evaluación de TTS subdocumentado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de evaluación de 12 prompts en kikuyu («Kikuyu 12-Prompt Evaluation Suite»), con comprobación ciega por un único evaluador nativo (`n=1`, 12 prompts, escala 1-5) y ASR de vuelta con `facebook/mms-1b-all`:

| Metrica | Valor | Verificado |
|---|---|---|
| MOS (comprobacion ciega nativa, n=1, 12 prompts, 1-5) | 4,92 | No |
| WER round-trip ASR (MMS-1B, ex-p10) | 28,38 % | No |
| CER round-trip ASR (MMS-1B, ex-p10) | 6,36 % | No |
| CER round-trip ASR (MMS-1B, referencia cruda, ex-p10) | 4,72 % | No |

Comparativa declarada en la model card frente a `facebook/mms-tts-kik` en el conjunto de 12 prompts:

| Modelo | Arquitectura | Muestreo | Licencia | Comprobacion nativa (n=1, 12p) ↑ | WER ex-p10 ↓ | CER ex-p10 ↓ | EOS % ↑ | Duración media | Ritmo (Ch/s) |
|---|---|---|---|---|---|---|---|---|---|
| `facebook/mms-tts-kik` | VITS (36 M) | 16 kHz | CC-BY-NC-4.0 | 3,08 / 5 | 37,47 % | 6,35 % | 100 % | 4,23 s | 12,1 |
| Qwen3-TTS 1.7B Kikuyu (`checkpoint-step-1000`, ref cruda) | Qwen3-TTS 1.7B | 24 kHz | Apache-2.0 | 4,00 / 5 | 30,32 % | 4,72 % | 100 % | 6,18 s | 8,2 |
| Qwen3-TTS 1.7B Kikuyu (`checkpoint-step-1000`, ref limpia + numnorm + click-strip) | Qwen3-TTS 1.7B | 24 kHz | Apache-2.0 | 4,92 / 5 | 28,38 % | 6,36 % | 100 % | 3,85 s | 13,7 |

Benchmark ampliado de hablantes no vistos (`N=200`, 51 hablantes, análisis `x_vector_only`):

| Modelo | WER global ↓ (IC 95 %) | CER global ↓ (IC 95 %) | EOS % ↑ | Similitud de hablante ↑ |
|---|---|---|---|---|
| `Qwen/Qwen3-TTS-12Hz-1.7B-Base` (zero-shot) | 86,82 % [84,3; 89,2] | 28,52 % [27,5; 29,5] | 100,0 % | 0,980 |
| `facebook/mms-tts-kik` (VITS 1 hablante) | 40,62 % [38,2; 43,0] | 8,23 % [7,5; 8,9] | 100,0 % | 0,930 |
| Este modelo (v1, `checkpoint-step-1000`, `x_vector_only`) | 41,05 % [38,2; 44,0] | 8,60 % [7,7; 9,6] | 100,0 % | 0,980 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con ~1,93 mil millones de parámetros en safetensors (repositorio de 4,5 GB), una carga en FP16 ronda los 3,9-4 GB de pesos; en FP8 o cuantizaciones de 8 bits bajaría a unos 2 GB, pero el autor no publica cifras ni variantes cuantizadas.
- GPU recomendadas: no disponibles. Por tamaño de pesos, una GPU consumer de gama alta (RTX 4090, 24 GB) o una profesional A100/H100 serían suficientes para alojar el modelo en memoria; no consta ninguna prueba publicada.
- Cabe en GPU consumer: previsiblemente sí, en GPUs con 8-16 GB de VRAM en FP16, aunque no hay mediciones confirmadas para el pipeline `qwen-tts`.
- Opciones de despliegue: la librería indicada es `qwen-tts`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay GGUF publicado.
- Latencia y throughput: el benchmark declara 100 % de EOS y duraciones medias de 3,85-6,18 s para 12 prompts, pero no se proporcionan tiempos de inferencia ni tokens de audio por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Muestreo | Clonacion de voz | Licencia | Disponibilidad | Rendimiento declarado (ex-p10) |
|---|---|---|---|---|---|---|
| `kihahu/qwen3-tts-1.7b-kikuyu` | ~1,93 B | 24 kHz | Zero-shot, `x_vector_only` | Apache-2.0 | Hugging Face, libreria `qwen-tts` | CER 4,72-6,36 %, WER 28,38-30,32 % |
| `facebook/mms-tts-kik` | 36 M (VITS) | 16 kHz | No documentada | CC-BY-NC-4.0 | Hugging Face | CER 6,35 %, WER 37,47 %, MOS nativo 3,08/5 |
| `Qwen/Qwen3-TTS-12Hz-1.7B-Base` | ~1,7 B | 24 kHz (base 12 Hz) | Zero-shot | Apache-2.0 (no confirmada en la información) | Hugging Face | WER 86,82 %, CER 28,52 % en kikuyu (sin ajuste) |

El modelo base sin ajuste no es competitivo en kikuyu (WER 86,82 %), lo que confirma que el ajuste fino es el que aporta la capacidad lingüística. Frente a `facebook/mms-tts-kik`, este modelo ofrece mayor frecuencia de muestreo (24 kHz frente a 16 kHz), clonación de voz, licencia comercial Apache-2.0 y mejor WER y CER en los benchmarks declarados, a costa de un tamaño de 1,93 B frente a 36 M parámetros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. El sesgo de hablantes, género y registro de las 322 voces del corpus no ha sido analizado en la información proporcionada.
- Riesgo de alucinación y artefactos: el apartado de números del corpus (prompt `p10`) exige normalización determinista; sin `kikuyu_numbers.py`, el modelo falla al pronunciar cifras y años (caso documentado en el baseline MMS).
- Evaluación humana no verificada: el MOS de 4,92 procede de un único evaluador nativo (`n=1`, 12 prompts) sin ancla humana oculta y sin estudio ITU-T P.800 multievaluador, que el autor declara como trabajo futuro.
- Contexto e idioma: únicamente kikuyu (`ki`); no se documenta soporte de otros idiomas, ni longitud de contexto de texto admitida, ni comportamiento en entradas largas.
- Dependencia de referencias limpias: la mejor configuración requiere referencia limpia y eliminación de clics; con referencia cruda el CER sube a 6,36 % frente a 4,72 % y la duración media aumenta de 3,85 s a 6,18 s.
- Licencia y atribución: los pesos son Apache-2.0, pero el corpus es CC-BY-4.0 y las muestras de demostración usan material de `google/WaxalNLP` (CC-BY-SA-4.0); el uso comercial exige cumplir las obligaciones de atribución descritas por el autor.
- Producción: sin datos de latencia, throughput ni cuantizaciones publicadas, la planificación de recursos debe hacerse con mediciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/kihahu/qwen3-tts-1.7b-kikuyu
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Traductor asociado inglés-kikuyu: https://huggingface.co/kihahu/qwen3-4b-en-kik-mt
- Código y benchmarks: https://github.com/kihahu/kikuyu-tts
- Preprint (Zenodo): https://zenodo.org/records/25572146
- Perfil del autor: https://github.com/kihahu
- Conjuntos de datos: https://huggingface.co/datasets/karanjaxyz/kikuyu-tts-filtered y https://huggingface.co/datasets/MCAA1-MSU/anv_data_ke
- Baseline de comparación: https://huggingface.co/facebook/mms-tts-kik
