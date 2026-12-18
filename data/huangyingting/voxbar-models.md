# huangyingting/voxbar-models

## Resumen

VoxBar Models es un repositorio de distribucion de modelos de voz para la aplicacion de escritorio VoxBar, mantenido por el usuario huangyingting. No se trata de un modelo unico entrenado desde cero, sino de un paquete que agrupa varios modelos de reconocimiento de voz (ASR), diarizacion de hablantes, deteccion de actividad de voz (VAD) y procesamiento de audio, en formatos ONNX y GGUF, listos para ejecucion local en CPU.

El repositorio actua como host de descarga con integridad verificada (SHA-256 por fichero) y fija un commit concreto de cada modelo upstream. Los modelos proceden de terceros como FunAudioLLM (SenseVoice), CohereLabs (Cohere Transcribe 2.0), salute-developers (GigaAM v3), snakers4 (Silero VAD), wenet-e2e (WeSpeaker), NVIDIA (Sortformer, Nemotron 3 Diarization), mago-ai (Ultra Sortformer) y Ceva-IP (DPDFNet). Ademas, el autor publica algunas variantes cuantizadas a INT8 con un script propio.

Su relevancia radica en que ofrece un conjunto coherente de modelos de voz de codigo abierto y licencias permisivas (MIT, Apache-2.0, NVIDIA Open Model License, OpenMDW-1.1, FunASR Model License 1.1), empaquetados para inferencia en dispositivo sin GPU. El total de parametros de los pesos del repositorio, segun los metadatos del Hub, es de 456.018.823, y el tamano del repositorio es de 4,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos heterogeneos: ASR (SenseVoice, Cohere Transcribe 2.0, GigaAM v3 CTC), diarizacion (Sortformer, Ultra Sortformer, Nemotron 3 Diarization, WeSpeaker ResNet34-LM), VAD (Silero VAD), procesamiento de audio (DPDFNet) |
| Parametros totales | 456.018.823 (metadatos del Hub, agregado del repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (per-channel, rango de 7 bits, MatMul), Q5_K GGUF |
| Idiomas soportados | No disponible en metadatos; segun los modelos upstream: SenseVoice cubre zh/en/ja/ko/yue, GigaAM v3 es ruso, Cohere Transcribe 2.0 multilingue |
| Licencia | Mixta por fichero (mixed-per-file): FunASR Model License 1.1, Apache-2.0, MIT, NVIDIA Open Model License, OpenMDW-1.1 |
| Formato de pesos | ONNX (FP32 e INT8), GGUF (Q5_K) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo; cada fichero es una copia byte a byte del modelo upstream correspondiente, salvo los ficheros INT8 bajo la seccion "Quantized by VoxBar". Las arquitecturas son las de los modelos originales: SenseVoice Small (ASR no autorregresivo de FunAudioLLM), Cohere Transcribe 2.0 y 2.0 Nano (ASR), GigaAM v3 CTC con puntuacion (ASR en ruso), Silero VAD (red ligera de deteccion de voz), WeSpeaker ResNet34-LM (embeddings de hablante sobre VoxCeleb), Sortformer 4-speaker v2.1 y Ultra Sortformer 8-speaker v1 (diarizacion en streaming derivados de NVIDIA), Nemotron 3 Diarization y DPDFNet (procesamiento de audio).

La innovacion tecnica del repositorio es de empaquetado y despliegue: exportaciones a ONNX para sherpa-onnx (SenseVoice, GigaAM), GGUF Q5_K para Cohere Transcribe 2.0, y cuantizacion INT8 propia de los pesos MatMul (rango de 7 bits, por canal, con onnxruntime 1.32.0) mediante `tools/quantize_int8.py`. El autor afirma que las versiones INT8 son mas pequenas y consumen menos CPU con la misma precision en sus pruebas. No se dispone de datos sobre tokens de entrenamiento, composicion de datasets ni tecnicas de alineacion como RLHF o DPO, ya que el repositorio solo distribuye pesos ya entrenados por terceros.

## Capacidades

- Reconocimiento automatico de voz (ASR) en multiples idiomas segun el modelo elegido: SenseVoice (zh, en, ja, ko, yue), GigaAM v3 (ruso, con puntuacion), Cohere Transcribe 2.0 (multilingue).
- Deteccion de actividad de voz (VAD) con Silero VAD, pipeline declarado en el Hub como `voice-activity-detection`.
- Diarizacion de hablantes en streaming: hasta 4 hablantes con Sortformer 4-speaker v2.1, hasta 8 hablantes con Ultra Sortformer 8-speaker v1, y Nemotron 3 Diarization en INT8 ONNX.
- Extraccion de embeddings de hablante con WeSpeaker ResNet34-LM (VoxCeleb).
- Procesamiento de audio con DPDFNet baseline.
- Inferencia en dispositivo en CPU mediante ONNX Runtime y llama.cpp/GGUF, sin requerir GPU.
- Verificacion de integridad de ficheros mediante SHA-256 (`SHA256SUMS.txt`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matemeticas, vision, tool calling ni agentes, al tratarse de un paquete de modelos de audio.

## Casos de uso

- Transcripcion local de reuniones y notas de voz: combinando Silero VAD para segmentar audio y SenseVoice Small o Cohere Transcribe 2.0 para transcribir, la aplicacion puede procesar grabaciones en CPU sin enviar datos a la nube.
- Diarizacion de reuniones multihablante: Sortformer 4-speaker v2.1 o Ultra Sortformer 8-speaker v1 permiten etiquetar quien habla en cada segmento en streaming, util para actas automaticas y analisis de conversaciones.
- Subtitulado y transcripcion en tiempo real en escritorio: los modelos ONNX INT8 reducen el consumo de CPU y la latencia, adecuados para aplicaciones de dictado o subtitulos en directo.
- Identificacion y verificacion de hablante: WeSpeaker ResNet34-LM genera embeddings de voz que permiten agrupar segmentos por voz o verificar identidad en flujos de autenticacion local.
- Transcripcion de audio en ruso con puntuacion: GigaAM v3 CTC con puntuacion cubre el caso de uso especifico de idioma ruso con formato legible.
- Preprocesado de audio para pipelines de ASR: DPDFNet baseline actua como etapa de mejora o separacion de audio antes de la transcripcion.
- Integracion en aplicaciones de escritorio con distribucion verificada: el esquema de descarga por commit fijado y comprobacion SHA-256 facilita empaquetar modelos en instaladores con integridad garantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; los modelos ONNX INT8 y GGUF Q5_K estan disenados para ejecucion en CPU. No se proporcionan cifras de memoria por modelo.
- GPU recomendadas: no disponible; el repositorio no documenta requisitos de GPU.
- Cabe en GPU consumer: no disponible; el enfoque declarado es inferencia en dispositivo en CPU.
- Opciones de despliegue: ONNX Runtime (incluido sherpa-onnx para SenseVoice y GigaAM), llama.cpp para los ficheros GGUF Q5_K de Cohere Transcribe 2.0, y la propia aplicacion VoxBar como cliente.
- Latencia y throughput: no disponible; el autor solo indica que las variantes INT8 son mas pequenas y usan menos CPU con la misma precision en sus pruebas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxBar Models (este repo) | Paquete de ASR, diarizacion, VAD y audio | 456.018.823 (agregado) | No disponible | Mixta por fichero | Hugging Face, ONNX y GGUF |
| Whisper (OpenAI) | ASR | No disponible en esta ficha | No disponible | MIT | Hugging Face, multiples formatos |
| Silero VAD (upstream) | VAD | No disponible en esta ficha | No disponible | MIT | GitHub y Hugging Face |
| NVIDIA Sortformer (upstream) | Diarizacion | No disponible en esta ficha | No disponible | NVIDIA Open Model License | Hugging Face |

La comparativa se limita a los modelos upstream citados en la model card; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo unico: es un repositorio de distribucion con modelos de terceros y licencias distintas por fichero; el uso comercial debe revisarse modelo a modelo (FunASR Model License 1.1, NVIDIA Open Model License, OpenMDW-1.1, Apache-2.0, MIT).
- Los modelos upstream no se han reentrenado; cualquier sesgo o limitacion de cada modelo original se hereda.
- La cobertura de idiomas depende del modelo seleccionado: SenseVoice cubre zh/en/ja/ko/yue, GigaAM v3 es solo ruso, y Cohere Transcribe 2.0 es multilingue; no hay una lista consolidada de idiomas en los metadatos del Hub.
- No se publican benchmarks ni cifras de latencia o precision en la informacion disponible.
- Las variantes INT8 son cuantizaciones propias del autor; la afirmacion de "misma precision" procede de sus pruebas y no de una evaluacion independiente publicada.
- La longitud de contexto y los requisitos de memoria por modelo no estan documentados.
- El repositorio tiene 123 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- Riesgo de alucinacion en ASR: como en cualquier sistema de reconocimiento de voz, puede producir transcripciones incorrectas en audio ruidoso o con acentos no cubiertos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/huangyingting/voxbar-models
- Aplicacion VoxBar: https://github.com/huangyingting/voxbar
- SenseVoice (FunAudioLLM): https://github.com/FunAudioLLM/SenseVoice
- Exportacion SenseVoice sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- Cohere Transcribe 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Cohere Transcribe 2.0 GGUF (cstr): https://huggingface.co/cstr/cohere-transcribe-2.0-GGUF
- GigaAM: https://github.com/salute-developers/GigaAM
- Exportacion GigaAM sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-ctc-punct-giga-am-v3-russian-2025-12-16
- Silero VAD: https://github.com/snakers4/silero-vad
- WeSpeaker: https://github.com/wenet-e2e/wespeaker
- NVIDIA Sortformer 4-speaker v2.1: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1
- Ultra Sortformer 8-speaker v1: https://huggingface.co/mago-ai/ultra_diar_streaming_sortformer_8spk_v1
- Nemotron 3 Diarization: https://huggingface.co/nvidia/Nemotron-3-Diarization
- DPDFNet: https://huggingface.co/Ceva-IP/DPDFNet
