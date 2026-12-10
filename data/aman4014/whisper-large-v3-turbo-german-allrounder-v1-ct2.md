# aman4014/whisper-large-v3-turbo-german-allrounder-v1-ct2

## Resumen

Whisper large-v3-turbo German All-Rounder v1 (CT2) es una adaptación del modelo de reconocimiento automático del habla Whisper large-v3-turbo de OpenAI, publicada por el usuario aman4014. Se distribuye ya convertida a CTranslate2 con cuantización `int8_float16`, lo que la hace directamente consumible por faster-whisper y por el runtime de CTranslate2 sin pasos intermedios de conversión. El modelo base se ha afinado en dos fases (15k y 80k pasos) sobre un corpus multitarea alemán-inglés, y añade un token personalizado `<|en_to_de|>` (id 51866) que habilita la traducción de voz inglesa a texto alemán, una dirección que el Whisper original no cubre de forma nativa.

El problema que resuelve es concreto: disponer de un único checkpoint capaz de transcribir alemán e inglés y de traducir entre ambos en las dos direcciones, manteniendo el rendimiento del turbo original. La arquitectura es la de Whisper large-v3-turbo: 32 capas de encoder y 4 de decoder con `d_model=1280`, un total de unos 809 millones de parámetros, y una ventana de audio de 30 segundos por segmento procesada como espectrograma mel de 128 canales.

Es relevante ahora porque los despliegues de ASR en producción priorizan latencia y coste por hora de audio, y esta conversión pesa 814,1 MB en disco con cuantización `int8_float16`, lo que permite servirla en GPUs de gama media o incluso en CPU con un throughput razonable. La licencia MIT del repositorio facilita su integración comercial, aunque conviene revisar las condiciones del modelo base de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), large-v3-turbo: 32 capas encoder / 4 capas decoder, `d_model=1280` |
| Parametros totales | Aproximadamente 809 M (derivados del turbo; no declarado explicitamente en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento; `max_length=448` tokens de decodificacion |
| Tipos de cuantizacion | `int8_float16` (CTranslate2); el repo solo distribuye esta variante |
| Idiomas soportados | Aleman (de) e ingles (en), en transcripcion y traduccion bidireccional |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`, 814,1 MB); no incluye safetensors ni GGUF |
| Vocabulario | 51.867 tokens + token personalizado `<|en_to_de|>` (id 51866) |
| Modelo base | openai/whisper-large-v3-turbo |
| Dataset de entrenamiento | aman4014/translated-german-english-asr |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo Whisper en su variante turbo, que reduce el decoder a 4 capas frente a las 32 del large-v3 original, manteniendo el encoder completo de 32 capas y la dimension de modelo de 1280. La entrada es un espectrograma mel logaritmico de 128 canales calculado sobre ventanas de 30 segundos a 16 kHz. La salida se genera de forma autorregresiva con un vocabulario de 51.867 tokens al que se ha añadido el token de tarea `<|en_to_de|>`, que actua como indicador explicito de traduccion ingles-aleman dentro del prompt de decodificacion.

El afinamiento se realizo en dos fases sobre el dataset `aman4014/translated-german-english-asr`: una primera de 15k pasos y una segunda de 80k pasos, en un esquema multitarea que cubre transcripcion alemana, transcripcion inglesa, traduccion aleman-ingles y traduccion ingles-aleman. La model card no detalla el numero total de horas de audio, la composicion exacta del corpus ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles. La conversion a CTranslate2 con `int8_float16` cuantiza los pesos a enteros de 8 bits manteniendo activaciones en float16, lo que reduce el peso del checkpoint a 814,1 MB.

Una innovacion destacable es la extension del vocabulario con un token de tarea propio y el parche necesario en faster-whisper (`fwt._TASKS`) para que el runtime acepte `task="en_to_de"`. La model card insiste en dos ajustes de decodificacion obligatorios: `without_timestamps=True` y `condition_on_previous_text=False`, salvo que se use el canal de prompt de la version v2.

## Capacidades

- Transcripcion de voz en aleman con normalizacion de texto Whisper (WER 7,49 % en FLEURS `de_de`).
- Transcripcion de voz en ingles (WER 9,51 % en FLEURS `en_us`).
- Traduccion de voz alemana a texto ingles mediante el token de tarea `translate` estandar.
- Traduccion de voz inglesa a texto aleman mediante el token personalizado `<|en_to_de|>` (id 51866).
- Procesamiento de audio en ventanas de 30 segundos con decodificacion por beam search (`beam_size=5` recomendado).
- Soporte de inferencia en GPU y CPU a traves de CTranslate2 y faster-whisper.
- No soporta tool calling, function calling, agentes, vision ni audio generativo; es exclusivamente un modelo de voz a texto.
- Capacidades multilingues limitadas a aleman e ingles; no se declaran otros idiomas.

## Casos de uso

- Subtitulado automatico de contenido audiovisual aleman e ingles: el modelo transcribe en el idioma de origen y puede generar la pista traducida en la otra direccion con el mismo checkpoint, lo que simplifica el pipeline al evitar dos modelos separados.
- Traduccion de reuniones y webinars: con `task="translate"` se obtiene la transcripcion inglesa de una intervencion alemana, y con `task="en_to_de"` la transcripcion alemana de una intervencion inglesa, cubriendo reuniones bilingues en una sola pasada.
- Atencion al cliente en centros de contacto: transcripcion en tiempo casi real de llamadas en aleman o ingles para generar resumenes y analitica, con la ventaja de que la cuantizacion `int8_float16` reduce el coste por hora de audio en GPUs modestas.
- Generacion de actas y notas de voz: conversion de grabaciones de movil o dictafono en texto estructurado, gracias al buen CER (3,65 % en aleman) que reduce errores a nivel de caracter en nombres y terminos tecnicos.
- Localizacion de podcasts y cursos: produccion de transcripciones en el idioma original y traduccion a la otra lengua para publicar versiones duales sin un segundo modelo de traduccion.
- Investigacion en ASR multilingue: el checkpoint sirve como linea base reproducible para experimentos de adaptacion de Whisper a pares de idiomas, ya que el token `<|en_to_de|>` demuestra una extension del vocabulario sin reentrenar desde cero.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de un archivo historico aleman-ingles para habilitar busqueda por texto completo, con throughput adecuado en una sola GPU A30 segun los datos de la model card.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de `google/fleurs` (`de_de` y `en_us`, 347 IDs de frase compartidos, 3.006 decodificaciones, `beam_size=5`, `max_length=448`, `without_timestamps=True`). WER/CER con `BasicTextNormalizer` de Whisper y `jiwer`; BLEU/chrF con `sacrebleu` (13a); COMET con `Unbabel/wmt22-comet-da` en escala 0-100. Ninguno de los valores esta verificado por un tercero.

| Tarea | Clips | WER | CER | BLEU | chrF | COMET |
|---|---:|---:|---:|---:|---:|---:|
| ASR aleman (`de` → `de`) | 862 | 7,49 % | 3,65 % | — | — | — |
| ASR ingles (`en` → `en`) | 641 | 9,51 % | 5,77 % | — | — | — |
| Aleman → ingles (`de` → `en`) | 862 | — | — | 28,52 | 58,76 | 81,57 |
| Ingles → aleman (`en` → `de`) | 641 | — | — | 25,11 | 56,81 | 75,02 |

La model card menciona mediciones de throughput en 1× NVIDIA A30 con `int8_float16`, pero el dato numerico aparece truncado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 1-2 GB para los pesos en `int8_float16` (814,1 MB de checkpoint) mas el overhead de activaciones y buffers de decodificacion; en la practica cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: NVIDIA A30 (medida por el autor), A100, H100 para alto throughput; RTX 4090, RTX 3090, RTX 4070 y similares para despliegues de baja latencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM; tambien es viable en CPU con CTranslate2, a costa de mayor latencia.
- Opciones de despliegue: faster-whisper (recomendado por el autor), CTranslate2 directamente, y cualquier servidor compatible con CTranslate2. No se distribuyen pesos en formato GGUF, por lo que llama.cpp y Ollama no son aplicables sin conversion adicional.
- Latencia y throughput: no disponibles de forma numerica; la model card solo indica que se midio en una A30 con `int8_float16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-german-allrounder-v1-ct2 | ~809 M | 30 s por segmento | de, en | MIT | CTranslate2 `int8_float16` |
| openai/whisper-large-v3-turbo | ~809 M | 30 s por segmento | Multilingue (99 idiomas) | MIT (pesos OpenAI) | safetensors, CTranslate2 |
| openai/whisper-large-v3 | ~1.550 M | 30 s por segmento | Multilingue (99 idiomas) | MIT (pesos OpenAI) | safetensors, CTranslate2 |
| faster-whisper large-v3-turbo (conversion estandar) | ~809 M | 30 s por segmento | Multilingue (99 idiomas) | MIT | CTranslate2 |

Frente al turbo original, este checkpoint sacrifica cobertura linguistica (solo aleman e ingles) a cambio de un token de traduccion inversa ingles-aleman y de un afinamiento especifico en ese par. Frente a large-v3, ofrece menor coste de inferencia por la reduccion de capas del decoder, con la contrapartida de menor precision potencial en idiomas no afinados. No se dispone de datos publicados que comparen directamente estos checkpoints en el mismo benchmark en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre aleman e ingles; cualquier otro idioma queda fuera del alcance declarado y probablemente degrade de forma severa.
- Los resultados de benchmarks son autodeclarados y marcados como no verificados (`verified: false`); no han pasado una evaluacion independiente.
- El uso del token `<|en_to_de|>` requiere parchear `faster_whisper.tokenizer._TASKS` en tiempo de ejecucion, lo que puede romper con actualizaciones de la libreria.
- Es obligatorio usar `without_timestamps=True` y `condition_on_previous_text=False`; ignorar estos ajustes puede producir alucinaciones o repeticiones en la decodificacion.
- El modelo es exclusivamente de voz a texto: no genera audio, no procesa imagenes y no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion en audio con ruido, silencios largos o musica, comportamiento comun en la familia Whisper.
- La licencia del repositorio es MIT, pero los pesos derivan de openai/whisper-large-v3-turbo; conviene verificar las condiciones de uso comercial del modelo base de OpenAI antes de un despliegue en produccion.
- No se distribuyen pesos en safetensors ni GGUF; la integracion esta atada al ecosistema CTranslate2/faster-whisper.
- La model card no documenta sesgos especificos ni la composicion del dataset de entrenamiento, lo que dificulta auditar el comportamiento en acentos o registros poco representados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v1-ct2
- Modelo fuente (no cuantizado): https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v1
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/aman4014/translated-german-english-asr
- Dataset de evaluacion: https://huggingface.co/datasets/google/fleurs
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Metrica COMET: https://huggingface.co/Unbabel/wmt22-comet-da
