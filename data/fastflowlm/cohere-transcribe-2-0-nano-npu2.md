# FastFlowLM/Cohere-Transcribe-2.0-Nano-NPU2

## Resumen

Cohere-Transcribe-2.0-Nano-NPU2 es un paquete de despliegue del modelo de reconocimiento automatico del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, adaptado por FastFlowLM para ejecutarse sobre las NPU AMD Ryzen AI de arquitectura XDNA2. No se trata de un reentrenamiento: los pesos son los BF16 originales de Cohere, sin modificar, y el unico cambio en la configuracion es la adicion de un campo `flm_version`. El modelo resuelve la transcripcion de audio a texto con marcas de tiempo a nivel de palabra en 14 idiomas.

El modelo base es un ASR de aproximadamente 456 millones de parametros con licencia Apache-2.0, lo que lo situa en la gama "nano" de la familia Cohere Transcribe. Su relevancia actual radica en que permite ejecutar transcripcion de voz de forma local sobre hardware de consumo con NPU integrada (portatiles y mini-PC con Ryzen AI), sin depender de GPUs dedicadas ni de servicios en la nube.

La ficha se centra en el paquete NPU2 publicado por FastFlowLM, que requiere la version FLM >= v1.0.16 y expone el modelo mediante el comando `flm pull cohere-transcribe2:nano` y el endpoint compatible con la API de transcripciones (`POST /v1/audio/transcriptions`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) con decodificador greedy y alineamiento CTC a nivel de palabra; front-end log-mel |
| Parametros totales | 456.018.823 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados son BF16 sin modificar) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |
| Tamano del repositorio | 0,9 GB |
| Hardware objetivo | NPU AMD Ryzen AI (XDNA2) |
| Version minima de runtime | FastFlowLM (FLM) >= v1.0.16 |

## Arquitectura y entrenamiento

El modelo base emplea un encoder FastConformer, una variante eficiente del Conformer con atencion subsampleada, seguido de un decodificador greedy y un mecanismo de alineamiento CTC para producir marcas de tiempo por palabra. El front-end de entrada es un extractor de caracteristicas log-mel. En el paquete NPU2, tanto el front-end log-mel como el encoder FastConformer, el decodificador greedy y el alineamiento CTC se ejecutan sobre la NPU.

No se dispone de informacion en la documentacion proporcionada sobre el volumen de datos de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. El paquete de FastFlowLM no altera los pesos: se limita a reempaquetar el modelo BF16 de Cohere (revision `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`) para el runtime FLM.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en 14 idiomas.
- Marcas de tiempo a nivel de palabra (word timestamps) mediante alineamiento CTC.
- Salida en multiples formatos: JSON, texto plano, `verbose_json`, SRT, VTT y streaming.
- Despliegue local sobre NPU AMD Ryzen AI (XDNA2), sin GPU dedicada.
- Servicio mediante API HTTP compatible con `POST /v1/audio/transcriptions`.
- Soporte multilingue: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones en local: el modelo procesa audio y genera texto con marcas de tiempo por palabra, lo que permite construir actas con referencias temporales sin enviar el audio a la nube.
- Subtitulado automatico: la salida directa en SRT y VTT facilita la generacion de subtitulos para video en cualquiera de los 14 idiomas soportados.
- Dictado y notas de voz en portatiles Ryzen AI: al ejecutarse sobre la NPU, libera la CPU y la GPU para otras tareas y reduce el consumo energetico en equipos de consumo.
- Atencion al cliente con transcripcion de llamadas: el endpoint HTTP permite integrar la transcripcion en pipelines de telefonia o VoIP para generar registros textuales y analitica posterior.
- Accesibilidad: conversion de audio a texto en tiempo real (modo streaming) para personas con discapacidad auditiva, ejecutandose de forma local por privacidad.
- Investigacion en procesamiento de habla: al ser Apache-2.0 y de tamano reducido, sirve como base para fine-tuning o para evaluar ASR multilingue en hardware de bajo consumo.
- Archivado y busqueda de contenido audiovisual: transcripcion masiva de grabaciones con marcas de tiempo para indexacion y busqueda por fragmentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU AMD Ryzen AI de arquitectura XDNA2 (procesadores Ryzen AI de portatiles y mini-PC compatibles).
- VRAM estimada: no aplica directamente; el modelo se ejecuta sobre NPU. El repositorio ocupa 0,9 GB en BF16, por lo que se requiere memoria del sistema suficiente para cargar los pesos y el runtime FLM.
- GPU recomendadas: no disponibles; el paquete esta orientado exclusivamente a NPU AMD Ryzen AI.
- Compatibilidad con GPU de consumo: no documentada para este paquete; el modelo base podria ejecutarse en otras plataformas, pero esta ficha cubre la variante NPU2.
- Opciones de despliegue: FastFlowLM (FLM) >= v1.0.16 mediante `flm pull cohere-transcribe2:nano` y `flm serve -a cohere-transcribe2:nano`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Hardware objetivo | Marcas de tiempo |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-Nano-NPU2 | 456 M | 14 | Apache-2.0 | NPU AMD Ryzen AI (XDNA2) | Si (por palabra) |
| CohereLabs/cohere-transcribe-2.0-nano (base) | 456 M | 14 | Apache-2.0 | Generico (GPU/CPU) | Si (por palabra) |
| Whisper large-v3 | no disponible en esta ficha | no disponible en esta ficha | MIT | GPU/CPU | Si (por palabra) |
| Whisper small | no disponible en esta ficha | no disponible en esta ficha | MIT | GPU/CPU | Si (por palabra) |

La comparacion con Whisper se incluye como referencia de categoria ASR multilingue de tamano pequeno-medio; los datos concretos de parametros y rendimiento de esos modelos no se han verificado en la informacion disponible y deben consultarse en sus repositorios oficiales.

## Limitaciones y advertencias

- El paquete esta disenado exclusivamente para NPU AMD Ryzen AI (XDNA2); no funcionara en GPUs NVIDIA, AMD Radeon ni CPU sin el runtime adecuado.
- Requiere FastFlowLM >= v1.0.16; versiones anteriores no cargaran el modelo.
- No se han publicado datos de benchmarks, latencia ni throughput en la informacion disponible, por lo que el rendimiento real en produccion debe validarse empiricamente.
- Al ser una adaptacion de despliegue y no un reentrenamiento, hereda los sesgos y limitaciones del modelo base Cohere Transcribe 2.0 Nano, que no se detallan en la documentacion proporcionada.
- Riesgo de alucinacion y errores de transcripcion inherente a los sistemas ASR, especialmente en audio con ruido, acentos marcados o vocabulario tecnico.
- La cobertura de 14 idiomas no implica calidad uniforme; no se dispone de evaluaciones por idioma.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base en su repositorio oficial.
- No se documentan capacidades de diarizacion de hablantes, traduccion ni puntuacion avanzada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FastFlowLM/Cohere-Transcribe-2.0-Nano-NPU2
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
