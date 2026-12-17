# FunAudioLLM/Fun-ASR-Nano-2512-hf

## Resumen

Fun-ASR-Nano-2512-hf es la version compatible con Hugging Face Transformers del modelo de reconocimiento automatico del habla (ASR) Fun-ASR-Nano-2512, desarrollado por FunAudioLLM (vinculado al proyecto QwenAudio). Se trata de un modelo end-to-end de tipo speech-seq2seq que transcribe audio a texto en chino, ingles y japones, con cobertura en chino de 7 grupos dialectales y 26 acentos regionales.

El checkpoint cuenta con aproximadamente 829,8 millones de parametros y un tamano de repositorio de 10,6 GB, y ha sido entrenado sobre decenas de millones de horas de habla real. Su relevancia actual radica en que ofrece una ruta de uso nativa con `transformers` (5.17.0) sin necesidad de clonar el repositorio ni de `trust_remote_code=True`, ademas de soportar prompts contextuales y hotwords para transcripcion de dominio especifico.

Se distribuye bajo licencia Apache 2.0, lo que facilita su adopcion comercial, y dispone de un checkpoint hermano (Fun-ASR-MLT-Nano-2512) para reconocimiento en 31 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speech-seq2seq end-to-end (AutoModelForSpeechSeq2Seq) |
| Parametros totales | 829.791.840 (~829,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo oficial usa float32 en CPU; se mencionan artefactos vLLM/GGUF como formatos distintos) |
| Idiomas soportados | zh (chino, con 7 grupos dialectales y 26 acentos regionales), en (ingles), ja (japones), yue (cantonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de speech-seq2seq end-to-end, cargable mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor` en Transformers. El extractor de caracteristicas nativo utiliza `torchaudio.compliance.kaldi.fbank`, lo que exige versiones emparejadas de `torch` y `torchaudio` (el entorno verificado emplea torch 2.10.0 y torchaudio 2.10.0). La entrada de audio se procesa a 16 kHz y el modelo genera tokens de texto a partir de la peticion de transcripcion construida por la plantilla de chat del checkpoint.

El entrenamiento se realizo sobre decenas de millones de horas de habla real, segun indica la model card. No se detallan en la informacion disponible la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Como innovacion practica, el modelo admite informacion contextual mediante el campo `prompt` y sugerencias lexicas mediante `keywords` (hotwords), que la plantilla de chat integra en la instruccion completa; la propia model card advierte que los hotwords son sugerencias y no imponen un vocabulario obligatorio.

## Capacidades

- Transcripcion de voz a texto end-to-end en chino, ingles, japones y cantonés.
- Cobertura amplia del chino: 7 grupos dialectales y 26 acentos regionales.
- Seleccion de idioma mediante codigos ISO, nombres completos en ingles o nombres en chino (`中文`, `英文`, `日文`).
- Transcripcion contextualizada mediante `prompt` (informacion de dominio) y `keywords` (hotwords).
- Procesamiento por lotes con entradas de distinta longitud (padding configurable en `text_kwargs`).
- Carga de audio desde URL con remuestreo automatico a 16 kHz.
- Ejecucion en CPU sin `trust_remote_code`, con soporte GPU sujeto a validacion propia.
- No se documentan capacidades de vision, audio generativo ni tool calling en la informacion disponible.

## Casos de uso

- Subtitulado y transcripcion de contenido audiovisual en chino, ingles y japones: el modelo genera transcripciones directas desde audio a 16 kHz, adecuado para pipelines de postproduccion donde se necesita cubrir varios idiomas con un unico checkpoint.
- Atencion al cliente con grabaciones telefonicas: la cobertura de 26 acentos regionales y 7 grupos dialectales del chino permite transcribir llamadas de usuarios de distintas regiones sin modelos especificos por acento.
- Actas y notas de reuniones multilingues: el soporte de zh, en y ja con seleccion explicita de idioma facilita la generacion de actas en equipos internacionales.
- Transcripcion de dominio especifico con prompts contextuales: en ambitos como legal, medico o tecnico, se puede pasar contexto con `prompt` y terminos con `keywords` para orientar la transcripcion, evaluando su efecto sobre grabaciones representativas.
- Procesamiento por lotes de archivos de audio: la API de processor admite lotes con padding, util para transcribir volumenes grandes de grabaciones en servidores CPU o GPU.
- Integracion en aplicaciones de accesibilidad: conversion de voz a texto en tiempo casi real para subtitulado en directo, con despliegue en CPU para entornos sin GPU.
- Analisis de contenido en cantonés: el soporte de `yue` permite transcribir material en cantonés, un idioma con menos cobertura en modelos ASR genericos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 829,8 M de parametros en float32, los pesos ocupan aproximadamente 3,3 GB; en float16 o bfloat16, en torno a 1,7 GB (estimacion a partir del numero de parametros, no confirmada en la model card).
- GPU recomendadas: no disponible en la informacion proporcionada; la model card indica que la colocacion en GPU, los backends de atencion y la precision mixta requieren validacion propia.
- GPU de consumo: por tamano, el modelo cabe en GPUs de consumo de 8 GB o superiores en float16, aunque este dato no esta verificado oficialmente.
- Despliegue: ruta oficial con `transformers==5.17.0` y `AutoModelForSpeechSeq2Seq` en CPU (entorno verificado: Linux x86-64, Python 3.12, torch 2.10.0+cpu, torchaudio 2.10.0+cpu). La model card menciona artefactos vLLM y GGUF como formatos distintos no intercambiables; no se detallan instrucciones de despliegue para ellos.
- Latencia y throughput: no disponible. El ejemplo oficial usa `torch.set_num_threads(4)` y `max_new_tokens=128` para un clip corto, sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fun-ASR-Nano-2512-hf | ~829,8 M | zh (7 dialectos, 26 acentos), en, ja, yue | Apache 2.0 | Hugging Face, transformers |
| Fun-ASR-MLT-Nano-2512 | no disponible | 31 idiomas | no disponible | Hugging Face |
| Fun-ASR-Nano-2512 (original) | no disponible | zh, en, ja | no disponible | Hugging Face (formato toolkit) |

La comparativa se limita a los checkpoints de la misma familia mencionados en la model card; no se dispone de datos de benchmarks ni de especificaciones de modelos ASR de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Los hotwords (`keywords`) son sugerencias y no fuerzan el vocabulario: la model card documenta un caso en chino donde la palabra clave candidata no aparecio en la salida. Hay que evaluar nombres y terminos de dominio sobre grabaciones representativas.
- El ejemplo generico de `automatic-speech-recognition` de la seccion "Use this model" puede fallar; se recomienda seguir el ejemplo `any-to-any` con mensajes estructurados de audio e idioma.
- El limite de `max_new_tokens=128` del ejemplo oficial puede truncar transcripciones largas.
- Para arrays locales hay que remuestrear explicitamente a 16 kHz y definir una politica de canal mono antes de etiquetar la frecuencia de muestreo.
- Se requiere emparejar versiones de `torch` y `torchaudio` (entorno verificado: 2.10.0); no se recomienda actualizar in situ un entorno FunASR o vLLM existente.
- Los lotes vacios (`audio=[]`) provocaron un `IndexError` en un entorno historico (`fc501`); hay que rechazar lotes vacios antes de llamar al processor.
- La colocacion en GPU, los backends de atencion y la precision mixta no estan validados oficialmente.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni limites de contexto.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-hf
- Checkpoint original: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Checkpoint multilingue (31 idiomas): https://huggingface.co/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- Repositorio GitHub: https://github.com/QwenAudio/Fun-ASR
- Guia para CPU (ingles): https://www.funasr.com/en/docs/native-transformers.html
- Guia en chino: https://www.funasr.com/docs/native-transformers.html
- Ejemplo con `pipeline()`: https://github.com/QwenAudio/Fun-ASR/tree/927dfe04b2afe1f8ae22a966e4d94cbeb645395f/examples/transformers#use-the-transformers-pipeline-api
- Organizacion FunAudioLLM: https://github.com/FunAudioLLM
- Paper (arXiv): https://arxiv.org/abs/2509.12508
