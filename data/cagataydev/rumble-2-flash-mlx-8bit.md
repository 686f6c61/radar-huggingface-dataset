# cagataydev/rumble-2-flash-mlx-8bit

## Resumen

Rumble 2 Flash es un modelo de reconocimiento automatico del habla (ASR, speech-to-text) desarrollado por Reson8. Esta ficha concreta, `cagataydev/rumble-2-flash-mlx-8bit`, es una conversion a formato MLX de Apple con cuantizacion de 8 bits del modelo original `Reson8/Rumble-2-Flash`, publicada por el usuario cagataydev. El objetivo de esta version es permitir la inferencia local eficiente en hardware Apple Silicon (Macs y dispositivos iOS), reduciendo el peso del modelo a unos 715 MB.

El modelo resuelve la transcripcion de audio a texto en 48 idiomas, entre ellos espanol, ingles, turco, arabe, chino, hindi y una amplia lista de lenguas europeas y asiaticas. Se distribuye con licencia Apache 2.0, lo que facilita su uso comercial, y se integra en el ecosistema `mlx-audio` mediante una API de Python sencilla y tambien mediante `mlx-audio-swift` para aplicaciones nativas de Apple.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada y ligera para desplegar ASR multilingue en local, sin depender de servicios en la nube, manteniendo una precision muy cercana a la del modelo original segun los datos aportados por el autor de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como `qwen3_asr`) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta version); existe variante de 4 bits (554 MB) |
| Idiomas soportados | 48 idiomas: af, ar, bn, bs, ca, ceb, cs, da, de, el, en, es, eu, fa, fi, fil, fr, hi, hr, hu, id, is, it, ja, ko, lt, lv, mk, ms, mt, nb, nl, pl, pt, ro, ru, sq, sr, sv, th, tr, uk, vi, yue, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `Reson8/Rumble-2-Flash` en la informacion proporcionada. La etiqueta `qwen3_asr` sugiere que el modelo base esta construido sobre la familia Qwen3 orientada a reconocimiento automatico del habla, pero no se confirma en la model card. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta ficha es la conversion a MLX con cuantizacion de 8 bits, que reduce el peso a 715 MB y permite ejecucion en hardware Apple. El autor indica que el modelo fue entrenado con un `system_prompt` especifico (`<digits><nofiller><verbatim>`): numeros en digitos, sin muletillas y conservando palabras repetidas. Ademas, advierte de una particularidad de implementacion: este modelo numera `<|im_end|>` y `<|endoftext|>` de forma distinta a Qwen3 ASR, por lo que en Swift deben leerse desde el tokenizer para evitar que la generacion no se detenga.

## Capacidades

- Transcripcion de audio a texto (ASR) en 48 idiomas, incluyendo espanol, ingles, turco, arabe, chino, hindi, japones, coreano y una amplia lista de lenguas europeas.
- Deteccion automatica del idioma del audio (segun la metodologia de evaluacion del autor).
- Control del formato de salida mediante `system_prompt`: numeros como digitos, eliminacion de muletillas y conservacion de palabras repetidas.
- Integracion con `mlx-audio` en Python y con `mlx-audio-swift` en aplicaciones nativas de Apple.
- Ejecucion local en hardware Apple Silicon (Mac y dispositivos iOS).
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso; se trata de un modelo especializado en speech-to-text.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo convierte audio a texto en el propio Mac o dispositivo iOS, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado y generacion de transcripciones multilingues: con 48 idiomas soportados y deteccion automatica de idioma, puede usarse para generar subtitulos de contenido audiovisual en distintas lenguas.
- Aplicaciones iOS de dictado: gracias a `mlx-audio-swift` y al peso reducido (715 MB en 8 bits), puede integrarse en apps nativas de Apple para dictado por voz.
- Procesamiento por lotes de archivos de audio: mediante `mlx_audio.stt.load` en Python se pueden transcribir grandes volumenes de grabaciones en un Mac con Apple Silicon.
- Investigacion en ASR multilingue: sirve como base cuantizada para experimentar con reconocimiento del habla en 48 idiomas sin necesidad de GPUs dedicadas.
- Prototipado rapido de asistentes de voz: la API de Python permite integrar la transcripcion en pipelines de agentes o asistentes conversacionales que necesiten convertir voz a texto antes de procesar la consulta.
- Archivado y busqueda de contenido hablado: transcribir grabaciones para indexarlas y permitir busquedas textuales sobre el audio.

## Benchmarks y rendimiento

El autor proporciona una metrica de precision: porcentaje de palabras erroneas (menor es mejor), medida con `mlx-audio` 0.6.10 sobre los primeros 100 clips de cada conjunto de test FLEURS, con idioma detectado por el modelo, ignorando mayusculas y puntuacion.

| Version | Turco | Ingles |
|---|---|---|
| Original sin cuantizar | 7,0 % | 4,1 % |
| 8 bits (esta version) | 7,2 % | 4,2 % |
| 4 bits | 9,8 % | 4,0 % |

El autor advierte que, con 100 clips, las diferencias de aproximadamente un punto pueden deberse al azar. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER en otros conjuntos) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 0,7 GB; la version de 8 bits pesa 715 MB y la de 4 bits 554 MB. La memoria necesaria para inferencia sera algo superior al peso de los pesos, pero no se dispone de una cifra exacta en la informacion proporcionada.
- Hardware recomendado: Apple Silicon (Macs con chip M-series y dispositivos iOS), ya que el formato es MLX.
- No esta pensado para GPUs NVIDIA ni para despliegue con CUDA; el formato MLX es especifico del ecosistema Apple.
- Opciones de despliegue: `mlx-audio` (Python) y `mlx-audio-swift` (Swift/iOS).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Rumble 2 Flash MLX 8-bit (esta ficha) | no disponible | no disponible | 48 | Apache 2.0 | MLX safetensors |
| Rumble 2 Flash MLX 4-bit | no disponible | no disponible | 48 | Apache 2.0 | MLX safetensors |
| Reson8/Rumble-2-Flash (original) | no disponible | no disponible | 48 | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ASR (como Whisper) en la informacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento fiable.

## Limitaciones y advertencias

- La evaluacion de precision se realizo sobre solo 100 clips por idioma de FLEURS (frases leidas, audio limpio); el rendimiento en audio real con ruido, acentos o habla espontanea puede diferir.
- Las diferencias de precision entre la version de 8 bits y el original son pequenas y podrian deberse al azar segun el propio autor.
- La version de 4 bits muestra un deterioro notable en turco (9,8 % frente a 7,0 % del original), por lo que la cuantizacion agresiva puede afectar a algunos idiomas.
- El modelo esta disenado para MLX; no es directamente utilizable en GPUs NVIDIA ni en frameworks como vLLM o llama.cpp.
- En Swift, `mlx-audio-swift` puede requerir un ajuste para leer correctamente los tokens `<|im_end|>` y `<|endoftext|>`; de lo contrario, la generacion no se detiene.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos, pero al ser un modelo ASR, los errores de transcripcion pueden introducir texto incorrecto.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base original.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano del modelo a partir de el.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/cagataydev/rumble-2-flash-mlx-8bit
- Variante de 4 bits: https://huggingface.co/cagataydev/rumble-2-flash-mlx-4bit
- Modelo base original: https://huggingface.co/Reson8/Rumble-2-Flash
- Repositorio mlx-audio-swift: https://github.com/Blaizzy/mlx-audio-swift
