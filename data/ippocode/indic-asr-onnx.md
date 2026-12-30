# ippocode/indic-asr-onnx

## Resumen

`ippocode/indic-asr-onnx` es un paquete de modelos de reconocimiento automático del habla (ASR) cuantizados y exportados al formato de sherpa-onnx para su ejecución en dispositivo. Lo publica el usuario `ippocode` y agrupa ocho "packs" independientes: modelos Whisper en INT8 para inglés y lenguas europeas, modelos Whisper ajustados para Tamil, hindi, telugu, kannada y malayalam, y dos variantes de Cohere Transcribe 2 Nano cuantizadas a 4 bits (una multilingüe europea y otra ajustada para Tamil).

Cada pack se descarga por separado en tiempo de ejecución e incluye `encoder.int8.onnx`, `decoder.int8.onnx` y `tokens.txt`. Su relevancia radica en que permite desplegar reconocimiento de voz multilingüe de forma local, sin GPU y con modelos de entre 99 MB y 358 MB, con vocabulario y entrada auxiliar adaptados a cada conjunto de lenguas. Para las lenguas índicas, los packs proceden de ajustes finos específicos que, según el autor, superan ampliamente a Whisper estándar.

El repositorio ocupa 2,1 GB en total y se distribuye bajo licencia Apache 2.0. La versión más reciente se actualizó el 30 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de tipo Whisper (también Cohere Transcribe 2 Nano, exportado a sherpa-onnx) |
| Parámetros totales | No disponible (varía por pack: Whisper tiny, small y Cohere Transcribe 2 Nano) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de hasta 30 segundos por clip (los entrenamientos y el preprocesado están limitados a 30 s) |
| Tipos de cuantización | INT8 (Whisper) y 4 bits (Cohere Transcribe 2 Nano, aunque los ficheros se llamen `*.int8.onnx`) |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl (packs europeos) y ta, hi, te, kn, ml (packs índicos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (sherpa-onnx), con encoder y decoder separados y `tokens.txt` |

## Arquitectura y entrenamiento

Los packs proceden de modelos encoder-decoder de tipo Whisper: un encoder convolucional más transformer que procesa el espectrograma y un decoder autorregresivo de transformer que genera los tokens, más un vocabulario (`tokens.txt`). Los packs `whisper-tiny` y los índicos son exportaciones INT8 de modelos de la familia Whisper (openai/whisper-tiny y ajustes finos de terceros: vasista22/whisper-tamil-small, whisper-hindi-small, whisper-telugu-tiny, whisper-kannada-tiny y kavyamanohar/whisper-small-malayalam). Los packs `nano-eu` y `nano-ta` derivan de CohereLabs/cohere-transcribe-2.0-nano.

El pack `nano-eu` parte de la exportación INT8 de sherpa-onnx de Cohere Transcribe 2 Nano, se cuantiza a 4 bits y se recorta el vocabulario al alfabeto latino, lo que elimina los demás idiomas del modelo base (griego, árabe, chino, japonés, coreano y vietnamita). El pack `nano-ta` es un ajuste fino del autor con el subconjunto tamil de `ai4bharat/IndicVoices`, cuantizado igualmente a 4 bits. No hay información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Transcripción de voz a texto offline (on-device) en inglés, alemán, francés, español, italiano, portugués, neerlandés y polaco con los packs `nano-eu` y `whisper-tiny`.
- Transcripción en tamil, hindi, telugu, kannada y malayalam con los packs índicos específicos.
- Dos modos de salida en `nano-ta` y `nano-eu`: `clean` (elimina muletillas y ordena la ortografía) y `verbatim` (transcribe literalmente, incluidas formas coloquiales).
- Multilingüe dentro de cada pack: `nano-eu` y `whisper-tiny` sirven las ocho lenguas europeas desde una sola descarga; los packs índicos están limitados a su lengua.
- Ejecución sin GPU mediante sherpa-onnx, apto para dispositivos móviles y sistemas embebidos.
- No incluye generación de texto abierto, tool calling, agentes ni capacidades de visión o audio directo más allá de ASR.

## Casos de uso

- Subtitulado local en vídeos o grabaciones en lenguas europeas: con `nano-eu` se transcribe audio de hasta 30 segundos por fragmento en el propio dispositivo, sin enviar datos a la nube y con WER del 1,8 % al 9,6 % en el conjunto de prueba del autor.
- Aplicaciones móviles de dictado y notas de voz: los packs de 99 a 289 MB caben en un teléfono Android de 6 GB de RAM; el autor reporta 0,7 s para 3,5-4 s de audio en un Snapdragon SM4450 con 4 hilos.
- Atención al cliente o transcripción de llamadas en español, francés o alemán: `nano-eu` permite configurar el idioma explícitamente (`es`, `fr`, `de`) y obtener transcripciones en modo `clean` para análisis posteriores.
- Documentación y entrevistas en lenguas índicas: los packs `whisper-small-ta`, `whisper-small-hi`, `whisper-small-ml`, `whisper-tiny-te` y `whisper-tiny-kn` cubren tamil, hindi, malayalam, telugu y kannada, lenguas mal cubiertas por Whisper estándar.
- Línea base de investigación para ASR cuantizado: el repositorio ofrece pares encoder/decoder ONNX cuantizados listos para evaluar en servidores CPU con sherpa-onnx y comparar WER frente a versiones en punto flotante.
- Transcripción de archivos largos en servidor con CPU: dividiendo el audio en fragmentos de 30 segundos por pausas y ejecutando el pack correspondiente en paralelo, se evita la dependencia de GPU y se mantiene la latencia bajo control.

## Benchmarks y rendimiento

El autor publica WER (ignorando mayúsculas y puntuación) sobre 10 grabaciones por lengua del test de FLEURS, en modo `clean`, para `nano-eu` y `whisper-tiny`:

| Idioma | `nano-eu` | `whisper-tiny` |
|---|---|---|
| Inglés | 4,7 % | 15,6 % |
| Español | 3,0 % | 23,0 % |
| Francés | 7,8 % | 59,5 % |
| Alemán | 2,4 % | 37,6 % |
| Italiano | 1,8 % | 68,5 % |
| Portugués | 4,6 % | 44,2 % |
| Neerlandés | 9,6 % | 74,6 % |
| Polaco | 5,1 % | 83,4 % |

El autor advierte de que la muestra es pequeña y que las cifras son aproximadas. Para `nano-ta` no se ha publicado puntuación de benchmark. Tampoco hay datos numéricos de benchmarks para los packs Whisper índicos más allá de la afirmación de que superan a Whisper estándar.

## Requisitos de hardware

- VRAM: no se requiere GPU; los modelos están cuantizados a INT8 o 4 bits y funcionan en CPU.
- Tamaño en disco o memoria: `whisper-tiny` 99 MB, `nano-ta` 279 MB, `nano-eu` 289 MB y los packs `whisper-small-*` 358 MB; el repo completo ocupa 2,1 GB.
- Dispositivos de referencia: el autor probó en un Android de 6 GB (Snapdragon SM4450) con 4 hilos, con pico de memoria de la aplicación de 932 MB para `nano-ta`.
- Latencia reportada: en `nano-eu`, 3,5-4 s de audio tardaron unos 0,7 s; en `nano-ta`, 4-5 s tardaron 0,6-1,0 s y unos 25 s tardaron 3,8-5,8 s.
- Despliegue: sherpa-onnx es el runtime previsto; para `nano-ta` y `nano-eu` se necesita una versión reciente de sherpa-onnx (la release 2.0.4 no ejecuta `nano-ta`; el autor usa el commit `c0ee2dee`).
- GPU recomendadas: no disponible (no se documenta aceleración por GPU para estos packs ONNX).

## Comparativa con modelos similares

| Modelo | Languages | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ippocode/indic-asr-onnx` (paquete) | 8 europeas + 5 índicas | 99-358 MB por pack | 30 s por clip | Apache 2.0 | Hugging Face, sherpa-onnx |
| openai/whisper-tiny | más de 90 idiomas | ~39 M parámetros (99 MB en INT8) | 30 s | MIT | Modelo base; pack INT8 en este repo |
| CohereLabs/cohere-transcribe-2.0-nano | múltiples lenguas (no tamil) | No disponible | No disponible | Apache 2.0 | Modelo base; `nano-eu` derivado |
| vasista22/whisper-tamil-small y kavyamanohar/whisper-small-malayalam | Tamil / Malayalam | ~244 M parámetros (358 MB en INT8) | 30 s | No disponible en esta ficha | Modelos base usados en los packs índicos |

No se dispone de cifras comparativas de benchmarks de los modelos base que permitan confirmar las diferencias más allá de los WER del autor entre `nano-eu` y `whisper-tiny`.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos demográficos o lingüísticos, pero el autor advierte de que la precisión varía según el hablante y la grabación.
- Alucinaciones y errores: nombres y números pueden ser incorrectos; el autor recomienda revisarlos. Las grabaciones con ruido de fondo leve pueden producir texto sin sentido y los clips sin habla deben descartarse.
- Repeticiones: `nano-ta` a veces repite frases completas; conviene comprobar repeticiones largas en la salida.
- Idioma: en los packs `nano-*` hay que fijar `language`; para `nano-ta` se debe indicar `"en"` aunque la salida sea en tamil, y el pack produce texto sin sentido en otras lenguas. En `nano-eu` los idiomas no europeos fueron eliminados del vocabulario.
- `nano-ta` escribe todo en escritura tamil, incluidos los préstamos ingleses.
- Límite de 30 segundos: el audio debe trocearse, preferiblemente en pausas.
- Compatibilidad: los packs `nano-*` requieren sherpa-onnx reciente; la release 2.0.4 no los ejecuta. Los ficheros `*.int8.onnx` de `nano-*` contienen pesos de 4 bits, aunque el nombre induzca a error.
- Licencia: Apache 2.0 permite uso comercial, pero cada pack hereda las condiciones de su modelo base (por ejemplo MIT en Whisper), que conviene verificar.
- Datos de evaluación limitados: los WER de `nano-eu` se basan en 10 grabaciones por idioma y no hay benchmark para `nano-ta` ni para los packs índicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ippocode/indic-asr-onnx
- Modelo base Cohere Transcribe 2 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Exportación INT8 de sherpa-onnx de Cohere Transcribe 2 Nano: https://huggingface.co/csukuangfj/sherpa-onnx-cohere-transcribe-2.0-nano-int8
- Modelo base Whisper tiny: https://huggingface.co/openai/whisper-tiny
- Whisper tamil small: https://huggingface.co/vasista22/whisper-tamil-small
- Whisper hindi small: https://huggingface.co/vasista22/whisper-hindi-small
- Whisper telugu tiny: https://huggingface.co/vasista22/whisper-telugu-tiny
- Whisper kannada tiny: https://huggingface.co/vasista22/whisper-kannada-tiny
- Whisper malayalam small: https://huggingface.co/kavyamanohar/whisper-small-malayalam
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- sherpa-onnx (runtime): https://github.com/k2-fsa/sherpa-onnx
- Commit de sherpa-onnx requerido: https://github.com/k2-fsa/sherpa-onnx/commit/c0ee2dee33d3b7c3dec6098db705e1c933943bac
