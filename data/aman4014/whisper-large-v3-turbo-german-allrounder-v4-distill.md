# aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill

## Resumen

Whisper large-v3-turbo german-allrounder v4-distill es un ajuste fino del modelo de reconocimiento de voz `openai/whisper-large-v3-turbo`, publicado por el usuario aman4014 en Hugging Face. El modelo resuelve cuatro tareas sobre audio en aleman e ingles: transcripcion automatica (ASR) en ambos idiomas y traduccion de voz aleman-ingles y ingles-aleman. Su interes principal reside en que combina las cuatro tareas en un unico checkpoint de aproximadamente 809 millones de parametros, manteniendo la arquitectura turbo de Whisper (32 capas de encoder y 4 de decoder, con `d_model=1280`), lo que reduce el coste de inferencia frente a las variantes large completas.

El entrenamiento emplea destilacion de conocimiento a nivel de secuencia desde un profesor de mayor tamano (Voxtral-Small-24B-2507), cuyas etiquetas cubren el 93,5% del dataset de destilacion. El autor anade un token personalizado, `en_to_de` (id 51866), para habilitar la traduccion ingles-aleman dentro del esquema multitarea de Whisper, algo que el modelo base no soporta de forma nativa.

Es relevante para desarrolladores que necesitan un unico modelo compacto para pipelines de voz bilingues aleman-ingles con licencia MIT, especialmente en despliegues con recursos limitados donde no es viable un modelo de traduccion de voz de 24B parametros. La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), variante large-v3-turbo: 32 capas de encoder, 4 capas de decoder, `d_model=1280` |
| Parametros totales | 808.879.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por llamada; `max_length=448` tokens de decodificacion |
| Tipos de cuantizacion | Pesos publicados en `float32`; el autor referencia una version CTranslate2 (CT2) para cuantizacion e inferencia optimizada; no se detallan otros formatos |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (Transformers); repo de 3,2 GB; existe contraparte CTranslate2 |
| Vocabulario | 51.867 tokens + token personalizado `en_to_de` (id 51866) |
| Precisión de entrenamiento | `bf16` |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con 32 capas de encoder y solo 4 de decoder, dimension `d_model=1280`. Sobre esta base se aplica un ajuste fino multitarea con destilacion de conocimiento a nivel de secuencia: las etiquetas objetivo provienen de un profesor Voxtral-Small-24B-2507, que cubre el 93,5% de las etiquetas sobre 1.099 shards del dataset `aman4014/translated-german-english-asr-distill`.

El entrenamiento sigue un esquema de dos fases: una primera fase de 15.000 pasos con learning rate 5e-5 y encoder congelado, seguida de una segunda fase de 80.000 pasos con learning rate 1e-5, seleccionando el checkpoint-65000 como mejor modelo. Se emplea AdamW, `effective_batch=32`, `label_smoothing=0.1`, SpecAugment activado y precision `bf16`. La innovacion tecnica destacable es la incorporacion del token personalizado `en_to_de` (id 51866) que permite invocar la traduccion ingles-aleman mediante un prompt explicito en `decoder_input_ids`, ampliando las capacidades nativas del modelo base.

## Capacidades

- Transcripcion automatica de voz (ASR) en aleman e ingles.
- Traduccion de voz aleman a texto en ingles (tarea `translate` nativa de Whisper).
- Traduccion de voz ingles a texto en aleman mediante el token personalizado `en_to_de` (id 51866).
- Formato multitarea controlado por tokens de prompt: `startoftranscript`, idioma, tarea y `notimestamps`.
- Decodificacion con beam search (`num_beams=5`) y `max_length=448`.
- Procesamiento de audio de hasta 30 segundos por llamada.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado bilingue aleman-ingles: el modelo transcribe audio aleman e ingles y puede traducir entre ambos idiomas, lo que permite generar subtitulos en el idioma de destino en una sola pasada con prompts distintos.
- Atencion al cliente en centros de contacto DACH: transcripcion de llamadas en aleman para analitica y control de calidad, con opcion de traduccion al ingles para equipos internacionales.
- Generacion de actas y notas de reunion: conversion de grabaciones de hasta 30 s por segmento en texto aleman, encadenando segmentos para reuniones completas.
- Localizacion de contenido audiovisual: traduccion de voz alemana a texto ingles para doblaje o subtitulado de videos dirigidos a mercados angloparlantes.
- Analisis de encuestas de voz y entrevistas: transcripcion de respuestas en aleman o ingles para su posterior procesamiento de NLP, con WER de 7,02% en aleman y 9,23% en ingles sobre FLEURS.
- Prototipado rapido en aplicaciones de voz: al tener licencia MIT y un tamano de 809 M parametros, es adecuado para integrarse en demos y productos internos con requisitos moderados de precision.
- Investigacion en destilacion de ASR: sirve como referencia de ajuste fino multitarea con destilacion desde un profesor de 24B y token de tarea personalizado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `google/fleurs` test (`de_de` y `en_us`, 347 IDs de frase compartidos, 3.006 decodificaciones, `beam_size=5`, `max_length=448`, `without_timestamps=True`). WER/CER con `BasicTextNormalizer` de Whisper y `jiwer`; BLEU/chrF con `sacrebleu` (13a); COMET con `Unbabel/wmt22-comet-da` en escala 0-100. Los valores no estan verificados de forma independiente (`verified: false`).

| Tarea | Clips | WER ↓ | CER ↓ | BLEU ↑ | chrF ↑ | COMET ↑ |
|---|---:|---:|---:|---:|---:|---:|
| ASR aleman (de → de) | 862 | 7,02% | 3,64% | — | — | — |
| ASR ingles (en → en) | 641 | 9,23% | 5,82% | — | — | — |
| Traduccion aleman → ingles (de → en) | 862 | — | — | 30,89 | 59,77 | 83,52 |
| Traduccion ingles → aleman (en → de) | 641 | — | — | 27,24 | 58,33 | 78,53 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en `float32` ocupan aproximadamente 3,2 GB; en `float16` se reduce a unos 1,6 GB, mas overhead de activaciones y cache de decodificacion. Una GPU con 4-6 GB de VRAM es suficiente en la practica.
- GPU recomendadas: cualquier GPU moderna con al menos 6 GB de VRAM; A100, H100, L4, L40S, RTX 4090, RTX 3090, RTX 4070 o superiores funcionan sin problema. Tambien es viable en GPUs de gama media como RTX 3060 (12 GB).
- Cabe en GPU de consumo: si, en la mayoria de GPUs consumer con 6 GB o mas.
- Opciones de despliegue: Transformers (`WhisperForConditionalGeneration`), CTranslate2 mediante la contraparte `aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill-ct2`, y por extension herramientas compatibles con Whisper como faster-whisper. No se documentan integraciones especificas con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-german-allrounder-v4-distill | 808,9 M | 30 s por llamada | de, en | MIT | Cuatro tareas con token `en_to_de` personalizado; destilado desde Voxtral-Small-24B |
| openai/whisper-large-v3-turbo (base) | 809 M | 30 s por llamada | Multilingue | MIT | No incluye traduccion en→de nativa ni ajuste especifico aleman-ingles |
| openai/whisper-large-v3 | 1.550 M | 30 s por llamada | Multilingue | MIT | Mayor tamano y coste; mayor precision general, sin token `en_to_de` |
| Voxtral-Small-24B-2507 (profesor) | 24 B | No disponible | Multilingue | No disponible en la informacion | Profesor de destilacion; mucho mayor coste de inferencia |

La comparativa se limita a los datos disponibles; no se dispone de resultados de benchmarks de los modelos alternativos en las mismas condiciones para comparar WER, BLEU o COMET de forma directa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Whisper y de etiquetas de un profesor, puede heredar sesgos de esos modelos en vocabulario, acentos y dominios.
- Riesgo de alucinacion: Whisper es propenso a generar texto plausible en segmentos con silencio, ruido o audio de baja calidad; no se documenta mitigacion especifica.
- Limitaciones de contexto: ventana de 30 s por llamada; audios mas largos requieren segmentacion manual o encadenamiento.
- Limitaciones de idioma: solo aleman e ingles; no se garantiza comportamiento en otros idiomas aunque el vocabulario base sea multilingue.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; conviene revisar las condiciones del modelo base y del dataset de destilacion.
- Caveat de produccion: los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`); el uso del token `en_to_de` requiere pasar el prompt explicitamente como `decoder_input_ids`, ya que los kwargs `language=` y `task=` de Hugging Face no lo mapean de forma nativa.
- El modelo tiene solo 50 descargas y 0 likes en el momento de la ficha, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill
- Contraparte CTranslate2: https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill-ct2
- Dataset de destilacion: https://huggingface.co/datasets/aman4014/translated-german-english-asr-distill
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de evaluacion FLEURS: https://huggingface.co/datasets/google/fleurs
