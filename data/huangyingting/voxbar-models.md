# huangyingting/voxbar-models

## Resumen

VoxBar Models es un repositorio de distribución que agrupa los modelos de voz para inferencia en dispositivo (on-device) de la aplicación VoxBar, mantenida por el usuario huangyingting. No es un modelo entrenado por el autor: cada archivo es una copia byte a byte de modelos upstream de terceros, empaquetados en formatos ONNX y GGUF y verificados mediante SHA-256. El repositorio cubre tres tareas de procesamiento de audio: reconocimiento automático del habla (ASR), diarización de hablantes y detección de actividad de voz (VAD).

El pipeline declarado en el Hub es voice-activity-detection, aunque el repositorio contiene modelos de las tres categorías. Los metadatos del Hub indican un total de 456.018.823 parámetros de pesos y un tamaño de repositorio de 3,4 GB. La licencia es mixta por archivo (mixed-per-file): cada subcarpeta se rige por la licencia de su modelo upstream correspondiente (FunASR Model License 1.1, Apache-2.0, MIT, NVIDIA Open Model License y OpenMDW-1.1).

Su relevancia radica en que simplifica el despliegue de una cadena completa de voz en local (transcripción, segmentación por hablante y detección de voz) sin depender de servicios en la nube, con formatos cuantizados INT8 y Q5_K pensados para CPU y dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio agregado de modelos heterogéneos: ASR, diarización, VAD, separación de hablante) |
| Parametros totales | 456.018.823 (metadatos del Hub, suma de pesos del repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX) y Q5_K (GGUF) |
| Idiomas soportados | No disponibles (los modelos upstream cubren chino, inglés, japonés, coreano, cantonés y ruso según el modelo) |
| Licencia | Mixta por archivo (FunASR Model License 1.1, Apache-2.0, MIT, NVIDIA Open Model License, OpenMDW-1.1) |
| Formato de pesos | ONNX y GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica ningún modelo: actúa como host de descarga para la aplicación VoxBar, que descarga los archivos desde un commit fijado y verifica su SHA-256 contra `SHA256SUMS.txt`. Las arquitecturas son las de los modelos upstream, que no se detallan en la model card.

La composición del repositorio es la siguiente:

- `sensevoice-small-int8/`: SenseVoice Small en ONNX INT8 (exportación sherpa-onnx), para ASR multilingüe.
- `cohere-transcribe-2-nano/` y `cohere-transcribe-2/`: Cohere Transcribe 2.0 Nano y 2.0 en GGUF Q5_K, para ASR.
- `gigaam-v3/`: GigaAM v3 CTC con puntuación, ONNX INT8 (exportación sherpa-onnx), ASR en ruso.
- `silero-vad/`: Silero VAD, detección de actividad de voz.
- `wespeaker-voxceleb-resnet34-LM/`: WeSpeaker ResNet34-LM entrenado en VoxCeleb, para embeddings de hablante.
- `sortformer-4spk/`: Streaming Sortformer 4-speaker v2.1 en ONNX, diarización hasta 4 hablantes.
- `ultra-sortformer-8spk/`: Ultra Sortformer 8-speaker v1 en ONNX, diarización hasta 8 hablantes.
- `nemotron3-diarization/`: Nemotron 3 Diarization en ONNX INT8.
- `dpdfnet/`: DPDFNet baseline en ONNX, modelo de procesamiento de señal de voz.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de ajuste (RLHF/DPO) de los modelos upstream.

## Capacidades

- Reconocimiento automático del habla con SenseVoice Small, Cohere Transcribe 2.0 y GigaAM v3.
- Detección de actividad de voz con Silero VAD.
- Diarización de hablantes con Streaming Sortformer (hasta 4 y hasta 8 hablantes) y Nemotron 3 Diarization.
- Extracción de embeddings de hablante con WeSpeaker ResNet34-LM.
- Procesamiento de señal de voz con DPDFNet.
- Ejecución en dispositivo mediante formatos ONNX y GGUF cuantizados.
- Verificación de integridad de archivos por SHA-256.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a modelos de voz).

## Casos de uso

- Transcripción local de reuniones: combinar Silero VAD para segmentar voz, un modelo ASR (SenseVoice Small o Cohere Transcribe 2.0) para transcribir y Sortformer para asignar cada segmento a un hablante, todo en CPU sin enviar audio a la nube.
- Subtitulado de vídeo offline: usar GigaAM v3 para contenido en ruso o SenseVoice Small para contenido en chino, inglés, japonés, coreano o cantonés, generando transcripciones con puntuación.
- Asistentes de voz en aplicaciones de escritorio: Silero VAD detecta el inicio y fin de la locución para activar el ASR solo cuando hay voz, reduciendo consumo de CPU.
- Análisis de llamadas de atención al cliente: la diarización con Ultra Sortformer 8-speaker permite separar hasta 8 interlocutores en grabaciones de conferencias o llamadas grupales.
- Indexación y búsqueda de archivos de audio: transcribir con un modelo ASR y almacenar el texto junto con marcas temporales para búsqueda posterior.
- Verificación biométrica básica de hablante: WeSpeaker ResNet34-LM genera embeddings de voz para comparar identidades en un flujo de autenticación local.
- Puntuación de calidad de audio: DPDFNet como baseline de procesamiento de señal para evaluar o limpiar grabaciones antes de la transcripción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 3,4 GB en disco y los modelos están cuantizados (INT8 en ONNX, Q5_K en GGUF), lo que reduce el consumo frente a pesos en punto flotante.
- GPU recomendadas: no disponibles; los formatos ONNX y GGUF están orientados a ejecución en CPU y dispositivos de recursos limitados.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el diseño on-device sugiere que los modelos caben en hardware modesto, pero no se especifican requisitos concretos.
- Opciones de despliegue: ejecución mediante ONNX Runtime y llama.cpp (por los formatos ONNX y GGUF); la aplicación VoxBar gestiona la descarga y verificación de archivos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio agrega modelos de tareas distintas (ASR, diarización, VAD) y no se proporcionan datos de rendimiento que permitan comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Licencia mixta por archivo: cada subcarpeta se rige por la licencia de su modelo upstream; es obligatorio revisar cada licencia antes de uso comercial (especialmente FunASR Model License 1.1 y NVIDIA Open Model License).
- El repositorio no entrena ni modifica modelos: cualquier limitación de los modelos upstream aplica íntegramente.
- No se documentan idiomas soportados de forma centralizada; la cobertura depende de cada modelo (SenseVoice: chino, inglés, japonés, coreano, cantonés; GigaAM: ruso).
- No hay datos de benchmarks, latencia ni requisitos de hardware verificados.
- Riesgo de errores de transcripción y de asignación incorrecta de hablantes inherente a los modelos de voz, sin métricas publicadas que lo cuantifiquen.
- La fecha de creación del repositorio (2026-12-15) y su escaso historial (0 descargas, 0 likes) indican que es un proyecto reciente y sin validación comunitaria amplia.
- La integridad depende de que la aplicación verifique los SHA-256; no se garantiza el mantenimiento a largo plazo del commit fijado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/huangyingting/voxbar-models
- Aplicación VoxBar: https://github.com/huangyingting/voxbar
- SenseVoice: https://github.com/FunAudioLLM/SenseVoice
- Exportación sherpa-onnx de SenseVoice: https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- Cohere Transcribe 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- GGUF de Cohere Transcribe 2.0: https://huggingface.co/cstr/cohere-transcribe-2.0-GGUF
- GigaAM: https://github.com/salute-developers/GigaAM
- Exportación sherpa-onnx de GigaAM v3: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-ctc-punct-giga-am-v3-russian-2025-12-16
- Silero VAD: https://github.com/snakers4/silero-vad
- WeSpeaker: https://github.com/wenet-e2e/wespeaker
- NVIDIA Streaming Sortformer 4-speaker v2.1: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1
- Ultra Sortformer 8-speaker v1: https://huggingface.co/mago-ai/ultra_diar_streaming_sortformer_8spk_v1
- Nemotron 3 Diarization: https://huggingface.co/nvidia/Nemotron-3-Diarization
- DPDFNet: https://huggingface.co/Ceva-IP/DPDFNet
