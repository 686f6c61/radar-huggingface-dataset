# aswincsekar/tinyasr-multilingual

## Resumen

TinyASR Multilingual es un conjunto de paquetes de pesos cuantizados en INT4 (formato `.tzf`) obtenidos por ajuste fino de TelegramMessenger/TinyASR, un modelo de reconocimiento automático del habla diseñado para inferencia en CPU y en streaming. Lo publica el usuario aswincsekar y su objetivo es mejorar la transcripción de habla conversacional real (entrevistas, pódcasts, programas de YouTube, cambios de idioma y habla rápida con disfluencias) manteniendo la precisión en dominio general medida sobre FLEURS.

La distribución se organiza en tres paquetes: `ta-te-kn-ml` (Zapformer v10, chunk=16, 43,3 MB), `en-es-it-pt` (Zipformer v9a RNN-T, chunk=16, 36,9 MB) y `hi-mr-ur` (Zipformer v9a TDT con LSTM de 512, chunk=32, 42,9 MB). Todos los paquetes son binariamente compatibles con el runtime nativo en Rust `libtinyasr` de Telegram, funcionan con 0 % de GPU y ocupan entre 37 y 43 MB en INT4, lo que los hace aptos para dispositivos con recursos muy limitados.

El modelo cubre 11 idiomas (tamil, telugu, kannada, malayo, hindi, maratí, urdu, inglés, español, italiano y portugués) y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que demuestra que es posible mejorar un ASR multilingüe en dominio conversacional con ajuste fino, destilación de pesos (float soup), cuantización INT4 con entrenamiento consciente de la cuantización (QAT) y WiSE-FT, sin sacrificar el rendimiento en dominio general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer v10 (paquete ta-te-kn-ml) y Zipformer v9a con cabeceras RNN-T y TDT (paquetes en-es-it-pt e hi-mr-ur) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de chunk de 16 frames en ta-te-kn-ml y en-es-it-pt; chunk de 32 en hi-mr-ur) |
| Tipos de cuantizacion | INT4 (QAT en ta-te-kn-ml y en-es-it-pt; PTQ con inicializacion dequantizada en hi-mr-ur) |
| Idiomas soportados | ta, te, kn, ml, hi, mr, ur, en, es, it, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tzf` y `.tzf.gz` (packs nativos de libtinyasr); tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

Los paquetes se derivan de TelegramMessenger/TinyASR y mantienen la compatibilidad binaria con el runtime nativo en Rust `libtinyasr`. El paquete `ta-te-kn-ml` usa Zapformer v10 con chunk=16; los paquetes `en-es-it-pt` y `hi-mr-ur` usan Zipformer v9a con cabecera RNN-T y TDT respectivamente, este ultimo con una LSTM de 512 unidades y chunk=32. La cuantizacion es INT4 en todos los casos, lo que permite tamaños de paquete de entre 36,9 y 43,3 MB.

Las recetas de entrenamiento combinan distintas tecnicas segun el paquete. Para `ta-te-kn-ml` se aplico float soup, seguido de INT4 QAT y WiSE-FT con alfa=0,55 respecto al modelo original. Para `en-es-it-pt` se uso float soup y INT4 QAT. Para `hi-mr-ur` se aplico float soup e INT4 PTQ con inicializacion dequantizada para la cabecera TDT. En todos los casos se empleo replay con FLEURS para mitigar el olvido catastrofico. Segun la model card, los datos de entrenamiento provienen de programas de YouTube conversacionales y se evaluaron con canales estrictamente disjuntos de los de entrenamiento; no se detalla el numero total de tokens ni la composicion completa del dataset.

## Capacidades

- Reconocimiento automático del habla multilingue en 11 idiomas: tamil, telugu, kannada, malayo, hindi, maratí, urdu, inglés, español, italiano y portugués.
- Transcripcion en streaming con chunk de 16 o 32 frames, apta para audio en tiempo real.
- Inferencia completamente en CPU con el runtime nativo `libtinyasr`, sin necesidad de GPU.
- Manejo de habla conversacional real: cambios de idioma (code-switching), habla rapida y con disfluencias, y audio de programas de entrevistas y pódcasts.
- Paquetes binariamente compatibles con el runtime original de Telegram, lo que permite sustitucion directa de los pesos sin cambiar la integracion.
- Integracion con deteccion de actividad de voz (Silero VAD) y particionado lingüistico TinyPar, usados en la evaluacion.
- Incluye parches en Rust para streaming nativo y deteccion acustica de idioma (LID) en el directorio `patches/`.
- No soporta de forma declarada tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo ASR puro).

## Casos de uso

- Transcripcion de pódcasts y entrevistas en dispositivos sin GPU: el paquete correspondiente al idioma del audio puede cargarse en el runtime `libtinyasr` y procesar el audio en streaming con chunk de 16 o 32 frames, manteniendo un uso de memoria inferior a 50 MB.
- Subtitulado en tiempo real en aplicaciones móviles o de escritorio: el modelo funciona en CPU con deteccion de actividad de voz (Silero VAD), lo que permite generar subtitulos en tamil, telugu, hindi o inglés sin depender de servicios en la nube.
- Transcripcion de contenido de YouTube con varios hablantes y cambios de idioma: los paquetes se entrenaron especificamente sobre programas conversacionales con code-switching, lo que reduce errores frente al modelo base en ese dominio.
- Integración en pipelines de accesibilidad para herramientas ofimáticas o de reuniones: el formato `.tzf` es compatible con `libtinyasr`, por lo que puede incrustarse en aplicaciones de escritorio en Rust sin reescritura del backend.
- Preparacion de datos de entrenamiento para otros modelos de lenguaje: transcribir audio masivo en 11 idiomas en CPU para generar corpus etiquetados, con el beneficio de que el modelo ocupa menos de 50 MB y no requiere infraestructura GPU.
- Sistemas de dictado en indicios y lenguas peninsulares: para hindi, maratí y urdu el paquete `hi-mr-ur` mejoro la tasa de error de palabras y caracteres en FLEURS (por ejemplo, hindi de 7,50 % a 5,61 % CER), por lo que es adecuado en entornos con hardware modesto.
- Aplicaciones de transcripcion de llamadas o atencion al cliente en español e inglés: el paquete `en-es-it-pt` reduce el CER en FLEURS de 2,13 % a 1,94 % en español y de 4,57 % a 3,96 % en inglés, manteniendo consistencia en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para tareas de lenguaje general (MMLU, HumanEval, GSM8K, etc.), ya que se trata de un modelo ASR. Los datos disponibles son de reconocimiento de voz. La model card reporta las siguientes tasas de error sobre canales de YouTube conversacionales disjuntos en entrenamiento (evaluacion ciega con Silero VAD y TinyPar):

| Paquete | Idioma | Clips | CER stock | CER FT | Δ relativo CER | WER stock | WER FT | Alucinaciones en silencio |
|---|---|---|---|---|---|---|---|---|
| ta-te-kn-ml | tamil | 177 | 15,94 % | 8,85 % | -44,5 % | 32,60 % | 23,82 % | 0 / 16 |
| ta-te-kn-ml | telugu | 127 | 25,66 % | 16,15 % | -37,1 % | 45,73 % | 34,32 % | 0 / 16 |
| ta-te-kn-ml | kannada | 188 | 25,95 % | 12,54 % | -51,7 % | 46,28 % | 30,64 % | 0 / 16 |
| ta-te-kn-ml | malayo | 196 | 22,11 % | 16,97 % | -23,2 % | 41,32 % | 37,95 % | 0 / 16 |
| en-es-it-pt | inglés | 274 | 7,20 % | 4,98 % | -30,8 % | 10,86 % | 8,02 % | 0 / 16 |
| en-es-it-pt | español | 113 | 7,32 % | 6,27 % | -14,3 % | 11,89 % | 11,31 % | 0 / 16 |
| hi-mr-ur | hindi | 187 | 35,10 % | 30,33 % | -13,6 % | 38,14 % | 36,63 % | 0 / 16 |
| Promedio | 7 idiomas | 1.262 | 19,90 % | 13,73 % | -30,7 % | 32,40 % | 26,10 % | 0 / 48 |

Sobre FLEURS (conjunto de prueba oficial, 100 clips por idioma), el ajuste fino mejoro el CER en 8 de los 11 idiomas. Algunos valores destacados:

| Paquete | Idioma | CER stock | CER FT | Variación | WER stock | WER FT |
|---|---|---|---|---|---|---|
| ta-te-kn-ml | tamil | 7,23 % | 7,26 % | +0,03 pp | 25,12 % | 26,04 % |
| ta-te-kn-ml | telugu | 5,66 % | 5,00 % | -0,66 pp | 22,68 % | 20,63 % |
| ta-te-kn-ml | kannada | 4,51 % | 3,65 % | -0,86 pp | 19,04 % | 17,67 % |
| ta-te-kn-ml | malayo | 3,94 % | 3,64 % | -0,30 pp | 20,16 % | 20,53 % |
| en-es-it-pt | inglés | 4,57 % | 3,96 % | -0,61 pp | 8,99 % | 9,83 % |
| en-es-it-pt | español | 2,13 % | 1,94 % | -0,19 pp | 5,68 % | 5,68 % |
| en-es-it-pt | italiano | 1,73 % | 1,53 % | -0,20 pp | 5,68 % | 5,43 % |
| en-es-it-pt | portugués | 2,93 % | 2,97 % | +0,04 pp | 7,42 % | 8,19 % |
| hi-mr-ur | hindi | 7,50 % | 5,61 % | -1,89 pp | 12,94 % | 12,24 % |
| hi-mr-ur | maratí | 9,61 % | 8,95 % | -0,66 pp | 22,41 % | 22,51 % |
| hi-mr-ur | urdu | 6,50 % | 7,06 % | +0,56 pp | 19,38 % | 19,82 % |

## Requisitos de hardware

- VRAM: 0 GB. La inferencia se ejecuta completamente en CPU mediante `libtinyasr`.
- RAM: no disponible de forma explicita; el tamaño del paquete en INT4 es de 36,9 a 43,3 MB, por lo que el consumo de memoria es bajo (inferior a 100 MB en uso tipico con runtime y VAD).
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. No se reportan requisitos de GPU.
- Cabe en cualquier CPU moderna, incluidos portatiles y dispositivos embebidos.
- Opciones de despliegue: runtime nativo en Rust `libtinyasr` (proporcionado por Telegram y con parches en el repositorio del autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato `.tzf`.
- Latencia y throughput: no disponible de forma numerica; la model card indica streaming en tiempo real en CPU.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos ASR en la informacion disponible. Como referencia, el propio autor compara contra el modelo base sin ajustar (`TelegramMessenger/TinyASR`), cuyos resultados stock aparecen en las tablas de benchmarks anteriores (por ejemplo, CER promedio de 19,90 % frente a 13,73 % en el dominio conversacional de YouTube). No se dispone de datos frente a Whisper, distil-whisper, Moonshine ni otros ASR multilingues en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente ASR; no realiza generacion de texto, razonamiento ni codigo.
- El paquete `fr-de` (frances y aleman) no se publica porque el ajuste fino empeoro el CER en YouTube (11,31 % frente a 10,78 % del modelo stock); el autor recomienda usar el `fr-de.tzf` original de TelegramMessenger/TinyASR.
- El ajuste fino puede degradar ligeramente el rendimiento en dominio general en algunos idiomas (por ejemplo, urdu sube de 6,50 % a 7,06 % CER en FLEURS y portugues de 2,93 % a 2,97 %).
- En el paquete `hi-mr-ur`, las alucinaciones en silencio pasaron de 1 a 3 en las pruebas de YouTube; en los otros paquetes se mantienen en 0 sobre 16.
- El modelo depende del runtime nativo `libtinyasr`; no es directamente compatible con frameworks como transformers, vLLM o llama.cpp sin conversion adicional.
- La model card no detalla el dataset de entrenamiento ni el numero de tokens; la replicabilidad es limitada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (TelegramMessenger/TinyASR) también debe verificarse en cuanto a sus propias condiciones.
- Aunque la model card reporta resultados favorables, no se dispone de evaluaciones independientes que confirmen los numeros.

## Enlaces

- Hugging Face: https://huggingface.co/aswincsekar/tinyasr-multilingual
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio GitHub (codigo, parches Rust, recetas y demo en CPU): https://github.com/aswincsekar/tinyasr-multilingual
- Repositorio de referencia para el runtime `libtinyasr`: no disponible en la informacion proporcionada.
- Paper o blog asociado: no disponible en la informacion proporcionada.
