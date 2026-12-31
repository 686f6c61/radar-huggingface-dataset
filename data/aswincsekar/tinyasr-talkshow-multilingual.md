# aswincsekar/tinyasr-talkshow-multilingual

## Resumen

TinyASR Talk-Show Multilingual es un conjunto de paquetes de pesos cuantizados en INT4 (formato `.tzf`) fine-tuneados a partir de `TelegramMessenger/TinyASR` para reconocimiento automático del habla (ASR) en escenarios de conversación natural: entrevistas, pódcasts, tertulias de YouTube, code-switching y habla rápida con disfluencias. El modelo lo publica el usuario `aswincsekar` en Hugging Face y se distribuye en tres packs que cubren 11 idiomas: tamil, telugu, kannada y malayalam (`ta-te-kn-ml.tzf`); inglés y español con italiano y portugués preservados (`en-es-it-pt.tzf`); e hindi con maratí y urdu preservados (`hi-mr-ur.tzf`).

La propuesta diferencial es el despliegue en CPU: cada pack ocupa entre 31,8 y 43,3 MB en INT4 (36,9–43,3 MB sin comprimir), prescinde por completo de GPU (0 %) y es binariamente compatible con el runtime nativo en Rust `libtinyasr` de Telegram, con streaming en tiempo real. La arquitectura combina familias Zipformer y Zapformer con cabeceras RNN-T y TDT, y el entrenamiento aplica técnicas de quantización INT4 (QAT y PTQ) más WiSE-FT para evitar el olvido catastrófico en dominios generales.

Es relevante ahora porque demuestra que un modelo ASR multilingüe de menos de 50 MB puede reducir el error de carácter (CER) un 30,7 % de media relativa en audio conversacional real sin degradar el rendimiento en FLEURS (mejora en 8 de 11 idiomas) y con 0 alucinaciones sobre silencio en 48 pruebas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer y Zapformer (encoder tipo conformer/transformer) con cabeceras RNN-T y TDT; decoder LSTM de 512 unidades en el pack `hi-mr-ur` |
| Parámetros totales | No disponible (pesos de 36,9–43,3 MB en INT4 por pack) |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica como ventana de texto; chunk de streaming de 16 frames (`ta-te-kn-ml`, `en-es-it-pt`) y 32 frames (`hi-mr-ur`) |
| Tipos de cuantización | INT4 (QAT y PTQ, formato `.tzf`) |
| Idiomas soportados | ta, te, kn, ml, hi, mr, ur, en, es, it, pt (11 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tzf` (nativo de `libtinyasr`) y `.tzf.gz`; también pesos en coma flotante durante el entrenamiento (no publicados como formato estándar) |
| Tamaño del repositorio | 0,2 GB |
| Modelo base | TelegramMessenger/TinyASR |
| Pipeline | Automatic-speech-recognition (speech-to-text) |

## Arquitectura y entrenamiento

Los tres packs emplean variantes de la familia Zipformer/Zapformer, un encoder de tipo conformer orientado a ASR en streaming, con cabeceras de decodificación RNN-T (packs `ta-te-kn-ml` y `en-es-it-pt`) y TDT con decoder LSTM de 512 unidades (pack `hi-mr-ur`). El pack `ta-te-kn-ml` usa Zapformer v10 (formato `TZF7`, chunk=16), `en-es-it-pt` usa Zipformer v9a RNN-T (`TZF3`, chunk=16) y `hi-mr-ur` usa Zipformer v9a TDT (`TZF6`, chunk=32).

El proceso de entrenamiento parte de la mezcla de modelos ("float soup") y aplica cuantización INT4 mediante QAT (quantization-aware training) en dos packs y PTQ con inicialización dequantizada en TDT para `hi-mr-ur`. El pack `ta-te-kn-ml` añade WiSE-FT con α=0,55 respecto al modelo original para preservar el rendimiento general. El ajuste fino emplea replay de FLEURS para mitigar el olvido catastrófico, y la evaluación se hace sobre canales de YouTube estrictamente disjuntos del conjunto de entrenamiento. El repositorio incluye parches en Rust para el runtime nativo (`patches/`), incluyendo flushing de cola de fin de turno en streaming (`src/session.rs`) y detección acústica de idioma (LID).

## Capacidades

- Reconocimiento automático del habla (speech-to-text) multilingüe en 11 idiomas.
- Streaming en tiempo real sobre CPU mediante `libtinyasr` (Rust/C nativo).
- Funcionamiento sin GPU (0 % GPU), con pesos INT4 de 31,8–43,3 MB por pack.
- Procesamiento de habla conversacional natural: tertulias, pódcasts, entrevistas, code-switching y disfluencias.
- Detección de actividad de voz (Silero VAD) y alineación/puntuación (TinyPar) en el pipeline de evaluación.
- Robustez frente a alucinaciones en silencio: 0/16 en cada pack (0/48 agregado).
- Codificación y decodificación con beam search configurable (beam=1 o beam=4 según pack).
- Detección acústica de idioma (LID) mediante parche Rust incluido.
- No soporta tool calling, function calling, agentes, visión, audio generativo ni razonamiento textual: es un modelo puramente ASR.

## Casos de uso

- Subtitulado automático de pódcasts y tertulias: el modelo está ajustado específicamente sobre conversación natural y logra CER de 4,98 % en inglés y 6,27 % en español en canales ciegos de YouTube, con streaming en CPU que permite generar subtítulos en tiempo real sin servidor GPU.
- Transcripción on-device en dispositivos de consumo: los packs INT4 de 32–43 MB permiten integrar ASR multilingüe en móviles, portátiles o dispositivos embebidos sin acelerador, usando el runtime nativo Rust de Telegram.
- Moderación y análisis de contenido hablado en plataformas: al cubrir 11 idiomas con un único runtime y sin GPU, se puede desplegar en flotas de CPUs para transcribir y clasificar emisiones de audio a escala.
- Atención al cliente por voz en varios idiomas: con packs para español, inglés, hindi y principales lenguas de la India, se puede construir un front-end ASR multilingüe con latencia de streaming y footprint reducido.
- Investigación en ASR de bajos recursos: los paquetes tamil, telugu, kannada y malayalam reducen el CER entre 23,2 % y 51,7 % relativo respecto al modelo base, sirviendo de punto de partida para lenguas índicas con pocos datos.
- Integración en pipelines de transcripción de YouTube/medios: el pack `ta-te-kn-ml` reduce el CER medio de 22,4 % a 13,6 % en los cuatro idiomas índicos evaluados sobre vídeos reales, lo que permite transcripciones utilizables en producción.
- Sistemas de accesibilidad auditiva en CPU: el tamaño reducido y la ausencia de GPU facilitan la integración en aplicaciones de subtitulado en vivo para entornos de recursos limitados.
- Benchmarking y validación de técnicas de cuantización INT4 para ASR: el repositorio incluye logs de benchmark y parches, útil para equipos que estudian QAT frente a PTQ en modelos de reconocimiento de voz.

## Benchmarks y rendimiento

Evaluación ciega sobre tertulias de YouTube (canales disjuntos del entrenamiento), CER y WER:

| Pack | Idioma | Clips | CER stock | CER FT | Δ CER rel. | WER stock | WER FT |
|---|---|---:|---:|---:|---:|---:|---:|
| ta-te-kn-ml | ta | 177 | 15,94 % | 8,85 % | -44,5 % | 32,60 % | 23,82 % |
| ta-te-kn-ml | te | 127 | 25,66 % | 16,15 % | -37,1 % | 45,73 % | 34,32 % |
| ta-te-kn-ml | kn | 188 | 25,95 % | 12,54 % | -51,7 % | 46,28 % | 30,64 % |
| ta-te-kn-ml | ml | 196 | 22,11 % | 16,97 % | -23,2 % | 41,32 % | 37,95 % |
| en-es-it-pt | en | 274 | 7,20 % | 4,98 % | -30,8 % | 10,86 % | 8,02 % |
| en-es-it-pt | es | 113 | 7,32 % | 6,27 % | -14,3 % | 11,89 % | 11,31 % |
| hi-mr-ur | hi | 187 | 35,10 % | 30,33 % | -13,6 % | 38,14 % | 36,63 % |
| **Media (7 idiomas)** | — | **1.262** | **19,90 %** | **13,73 %** | **-30,7 %** | **32,40 %** | **26,10 %** |

Evaluación de olvido cero en FLEURS test (100 clips por idioma):

| Pack | Idioma | CER stock | CER FT | Δ CER | WER stock | WER FT |
|---|---|---:|---:|---:|---:|---:|
| ta-te-kn-ml | ta | 7,23 % | 7,26 % | +0,03 pp | 25,12 % | 26,04 % |
| ta-te-kn-ml | te | 5,66 % | 5,00 % | -0,66 pp | 22,68 % | 20,63 % |
| ta-te-kn-ml | kn | 4,51 % | 3,65 % | -0,86 pp | 19,04 % | 17,67 % |
| ta-te-kn-ml | ml | 3,94 % | 3,64 % | -0,30 pp | 20,16 % | 20,53 % |
| en-es-it-pt | en | 4,57 % | 3,96 % | -0,61 pp | 8,99 % | 9,83 % |
| en-es-it-pt | es | 2,13 % | 1,94 % | -0,19 pp | 5,68 % | 5,68 % |
| en-es-it-pt | it (hermano) | 1,73 % | 1,53 % | -0,20 pp | 5,68 % | 5,43 % |
| en-es-it-pt | pt (hermano) | 2,93 % | 2,97 % | +0,04 pp | 7,42 % | 8,19 % |
| hi-mr-ur | hi | 7,50 % | 5,61 % | -1,89 pp | 12,94 % | 12,24 % |
| hi-mr-ur | mr (hermano) | 9,61 % | 8,95 % | -0,66 pp | 22,41 % | 22,51 % |
| hi-mr-ur | ur (hermano) | 6,50 % | 7,06 % | +0,56 pp | 19,38 % | 19,82 % |

Nota sobre `fr-de`: el autor evaluó también ajuste fino en francés/alemán, con un CER de 11,31 % frente a 10,78 % del modelo stock; por política de no regresión no se publicó ese pack y se recomienda mantener el stock `TelegramMessenger/TinyASR/models/fr-de.tzf`.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está diseñado para ejecución en CPU (0 % GPU).
- Tamaño en disco/memoria: 31,8–43,3 MB por pack en INT4 (`.tzf` o `.tzf.gz`). No se especifica la RAM total necesaria durante la inferencia.
- GPU recomendadas: no aplica, no requiere GPU.
- Cabe en GPU de consumo: irrelevante al no usarse GPU; en CPU cabe en cualquier dispositivo con decenas de MB libres.
- Opciones de despliegue: runtime nativo en Rust `libtinyasr` de Telegram con archivos `.tzf`; la model card no menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card declara streaming en tiempo real en CPU, sin cifras concretas de latencia ni RTF; no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / chunk | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| tinyasr-talkshow-multilingual | No disponible (32–43 MB INT4) | chunk 16–32 | 11 | Apache 2.0 | CPU, runtime Rust `libtinyasr` |
| TelegramMessenger/TinyASR (base) | No disponible | chunk 16–32 | 11 (con `fr-de`) | Apache 2.0 | CPU, runtime Rust `libtinyasr` |
| Whisper small / medium (OpenAI) | 244 M–769 M | 30 s fijo | 99 | MIT | GPU recomendada; CPU viable con menor throughput |
| Conformer/RNN-T multilingüe tipo IndicWav2Vec | 22 M–100 M aprox. | variable | según finetune | variable | CPU/GPU |

Nota: los benchmarks del propio modelo comparan el fine-tune frente al stock `TelegramMessenger/TinyASR` (mejora de 30,7 % CER relativo medio). No hay datos publicados en la información disponible para comparar directamente frente a Whisper u otros modelos de terceros.

## Limitaciones y advertencias

- Riesgo de alucinación: la model card declara 0 alucinaciones en silencio (0/16 por pack), pero existe un incremento de salidas vacías en `hi` (de 1 a 3) y `ml` (de 20 a 7 tras mejora), lo que indica problemas residuales de supresión de habla.
- Algunos idiomas preservados son "hermanos" del fine-tune (mr, ur, it, pt) y no se ajustaron directamente; el urdu presenta una regresión leve (+0,56 pp en CER FLEURS) y el portugués también (+0,04 pp).
- El francés/alemán no están en los packs publicados; para esos idiomas hay que usar el modelo stock.
- Dependencia fuerte del runtime propietario/abierto `libtinyasr` y el formato `.tzf`; no se distribuyen pesos en safetensors ni GGUF, lo que limita la portabilidad a otros frameworks de inferencia.
- Licencia Apache 2.0: uso comercial permitido con atribución y avisos; no hay restricciones adicionales explícitas.
- El modelo es exclusivamente ASR (speech-to-text); no incluye puntuación, diarización, traducción ni corrección de texto avanzada, salvo la alineación TinyPar mencionada.
- La cuantización INT4 puede degradar escenarios muy distintos a los de entrenamiento; se recomienda validar en el dominio objetivo.
- El repositorio está recién creado (0 descargas, 0 likes) y no se han publicado pesos en formatos estándar alternativos.

## Enlaces

- Hugging Face: https://huggingface.co/aswincsekar/tinyasr-talkshow-multilingual
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Benchmark y parches: disponibles en el propio repositorio del modelo (`benchmarks/` y `patches/`)
