# cguldogan/cohere-transcribe-2.0-MLX-6bit

## Resumen

Cohere Transcribe 2.0 MLX 6bit es una conversion cuantizada del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0, desarrollado por Cohere y Cohere Labs. La conversion la firma cguldogan y adapta los pesos al runtime mlx-audio para ejecucion en hardware Apple Silicon. El modelo original resuelve la transcripcion multilingue de audio a texto con marcas de tiempo a nivel de palabra, e incluye deteccion automatica de idioma y dos modos de transcripcion (literal y limpia).

Arquitectonicamente es un modelo de 2.147.268.983 parametros (unos 2,15 mil millones) con encoder Conformer y decoder Transformer. Cubre 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino. La cuantizacion es afina de 6 bits (tamano de grupo 64) aplicada a las capas del encoder y del decoder, mientras que las dos cabeceras de temporizacion de palabras se mantienen en float32.

La relevancia de esta version concreta es practica: reduce el modelo a 2,10 GB en disco y 2,3 GB de memoria pico, con una velocidad de 52x tiempo real en un Apple M4 Pro, lo que permite transcripcion local en portatiles sin GPU dedicada. La licencia Apache 2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer + decoder Transformer |
| Parametros totales | 2.147.268.983 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el audio superior a 35 s se segmenta en puntos de silencio) |
| Tipos de cuantizacion | 6 bits afina, tamano de grupo 64 (encoder y decoder); cabeceras de temporizacion en float32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base emplea un encoder Conformer, que combina convoluciones y autoatencion para capturar dependencias locales y globales en la senal acustica, seguido de un decoder Transformer autorregresivo que genera la transcripcion. Sobre el encoder se anaden dos cabeceras pequenas dedicadas a la temporizacion de palabras, que en esta conversion se conservan en float32 para no degradar la precision temporal.

Esta version es exclusivamente una conversion de pesos: no se ha reentrenado ni ajustado el modelo. La cuantizacion de 6 bits se aplico con `mlx_audio.convert` sobre la revision `48365bd` del repositorio original, usando mlx-audio en el commit `41fef3e`. Se excluye el fichero `fp8_scales.safetensors` del origen, que contiene datos de calibracion para vLLM y otros runtimes de GPU y que mlx-audio no utiliza. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La validacion de la conversion se hizo sobre 28 clips FLEURS (2 por idioma) con sus 56 transcripciones de referencia generadas en float32 con transformers. El modelo convertido coincide en 48/56 transcripciones (51/56 el checkpoint bf16 sin convertir en mlx-audio) y presenta un CER medio del 0,28 % frente a la referencia. La diferencia temporal media por palabra es de 1,2 ms.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas con un unico modelo.
- Deteccion automatica del idioma de entrada mediante `language="auto"`.
- Dos modos de transcripcion: literal (conserva muletillas y repeticiones) y limpia.
- Marcas de tiempo a nivel de palabra mediante dos cabeceras dedicadas en el encoder.
- Segmentacion automatica de audio largo (mas de 35 s) en puntos de silencio, con tiempos relativos a la grabacion completa.
- Salida estructurada por segmentos y palabras, exportable a JSON desde la CLI.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo especializado en ASR.

## Casos de uso

- Subtitulado automatico de video: el modelo genera marcas de tiempo por palabra, lo que permite construir ficheros de subtitulos con sincronizacion precisa sin necesidad de un alineador forzado externo.
- Transcripcion de reuniones en local: con 2,3 GB de memoria pico y 52x tiempo real en M4 Pro, se puede procesar una hora de audio en algo mas de un minuto en un portatil Apple Silicon, sin enviar datos a la nube.
- Generacion de actas y notas: el modo limpio elimina muletillas y repeticiones, adecuado para documentos de trabajo; el modo literal sirve para analisis linguistico o forense del habla.
- Investigacion en linguistica computacional: la salida literal con tiempos por palabra facilita el estudio de pausas, vacilaciones y patrones de habla en corpus multilingues.
- Atencion al cliente y analitica de llamadas: transcripcion por lotes de grabaciones en varios idiomas con deteccion automatica, integrable en pipelines de procesamiento de audio.
- Accesibilidad: generacion de transcripciones y subtitulos para contenido audiovisual en 14 idiomas, incluidos arabe, griego, coreano y vietnamita, que a menudo tienen menos cobertura en herramientas ASR.
- Archivado y busqueda de audio: indexacion de grabaciones historicas con marcas temporales que permiten saltar al punto exacto de una palabra en la reproduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (WER sobre FLEURS, Common Voice, etc.) en la informacion disponible; la model card remite a la del modelo original. Los unicos datos de validacion publicados son los de fidelidad de la conversion:

| Metrica | Este modelo (6 bits) | Checkpoint bf16 sin convertir en mlx-audio |
|---|---|---|
| Transcripciones identicas a la referencia transformers | 48/56 | 51/56 |
| CER medio frente a la referencia | 0,28 % | 0,27 % |
| Diferencia media de tiempo por palabra | 1,2 ms | 1,2 ms |

Datos de eficiencia declarados por el autor:

| Metrica | Valor |
|---|---|
| Tamano en disco | 2,10 GB |
| Memoria pico | 2,3 GB |
| Velocidad (M4 Pro, con marcas de tiempo activadas) | 52x tiempo real |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,3 GB de memoria pico segun el autor, lo que incluye pesos y estado de inferencia.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante el framework MLX; el dato de velocidad corresponde a un M4 Pro.
- GPU NVIDIA: no aplicable a esta conversion, que usa el backend MLX y no CUDA. Para GPU NVIDIA conviene usar el checkpoint original con transformers o vLLM.
- Cabe holgadamente en cualquier Mac con Apple Silicon; no requiere GPU dedicada.
- Despliegue: mlx-audio desde GitHub (la compatibilidad se fusiono en el PR #1281 el 7 de diciembre de 2026 y aun no esta en una release de PyPI). API Python (`mlx_audio.stt.load`) y CLI (`python -m mlx_audio.stt.generate`).
- Latencia y throughput: 52x tiempo real en M4 Pro con marcas de tiempo activadas; sin dato para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Marcas de tiempo por palabra | Licencia | Runtime |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 MLX 6bit (esta ficha) | 2,15 B | 14 | Si | Apache 2.0 | MLX (Apple Silicon) |
| CohereLabs/cohere-transcribe-2.0 (original) | 2,15 B | 14 | Si | Apache 2.0 | transformers, vLLM y otros |
| Whisper large-v3 | no disponible en la informacion | no disponible en la informacion | No nativo | no disponible en la informacion | multiple |
| Whisper large-v3-turbo | no disponible en la informacion | no disponible en la informacion | No nativo | no disponible en la informacion | multiple |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada, por lo que no es posible establecer una comparacion de calidad objetiva frente a alternativas. La comparacion con Whisper se incluye solo como referencia de categoria y debe contrastarse con las fichas oficiales de cada modelo.

## Limitaciones y advertencias

- Es una conversion de pesos, no un modelo nuevo: hereda todos los sesgos y limitaciones del modelo original de Cohere.
- Riesgo de alucinacion y errores en audio con ruido, acentos marcados o vocabulario muy especializado; el CER del 0,28 % se midio sobre clips FLEURS limpios y no es representativo de condiciones reales.
- El decoder es greedy y secuencial: no hay beam search, batching ni API de alineacion forzada independiente, lo que limita el throughput en procesamiento por lotes.
- `language="auto"` no informa del idioma detectado; si se necesita esa informacion hay que fijar el idioma manualmente o consultar el modelo original.
- Para clips de menos de 4 segundos se recomienda pasar el idioma explicitamente para evitar errores de deteccion.
- El audio superior a 35 segundos se segmenta en puntos de silencio; la segmentacion puede fallar en audio sin pausas claras.
- Requiere instalar mlx-audio desde GitHub porque la compatibilidad no esta en PyPI; esto implica dependencia de un commit concreto y riesgo de cambios en la API.
- Solo funciona en Apple Silicon; no es portable a GPU NVIDIA ni a CPU convencional sin recurrir al modelo original.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo original por si hubiera terminos adicionales de uso aceptable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cguldogan/cohere-transcribe-2.0-MLX-6bit
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- PR de soporte de Cohere Transcribe 2 en mlx-audio: https://github.com/Blaizzy/mlx-audio/pull/1281
- Commit de mlx-audio usado en la conversion: https://github.com/Blaizzy/mlx-audio/commit/41fef3e98702bf59c75f2994a6227afdffefa62d
