# darkem0/whisper-large-v3-turbo-turkish

## Resumen

Whisper Large-v3 Turbo Turkish FP es un ajuste fino (fine-tune) en turco del modelo de reconocimiento automatico del habla Whisper Large-v3 Turbo de OpenAI, publicado por el desarrollador independiente darkem0 (Emre Aslan). El modelo parte de la arquitectura Turbo original, con 32 capas de encoder y un decoder reducido de cuatro capas, y esta especializado en transcripcion de audio en turco sobre hardware local.

El objetivo es ofrecer transcripcion turca rapida y precisa sin depender de servicios en la nube: el autor reporta velocidades de 323,3x tiempo real en una RTX 5070 Ti y 257,8x en una RTX 4070 SUPER, con un WER del 11,11% en su benchmark interno Turkish μ-Bench y del 4,44% en FLEURS Turkish. El checkpoint descargable es la version V41.

El modelo es relevante para desarrolladores que necesitan dictado, subtitulado o transcripcion por lotes en turco con latencia baja y despliegue local. Se distribuye con licencia Apache 2.0, pesos en safetensors (6,5 GB de repositorio) y conversiones a CT2, GGML y MLX, ademas de un kit de integracion para clientes locales y APIs compatibles con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large-v3 Turbo: 32 capas de encoder, 4 capas de decoder) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto textual; procesa audio en fragmentos de 30 segundos |
| Tipos de cuantizacion | FP16, CT2 FP16, GGML, MLX FP16 (segun formatos publicados) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, CT2, GGML, MLX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper Large-v3 Turbo de OpenAI: un encoder de 32 capas y un decoder de 4 capas que procesa audio en ventanas de 30 segundos. Esta reduccion del decoder respecto a Large-v3 (32 capas) es la clave del rendimiento del Turbo, que mantiene calidad cercana al modelo grande con mucho menor coste de decodificacion. El fine-tune se ha realizado sobre el checkpoint `openai/whisper-large-v3-turbo` para especializarlo en turco.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion reportada usa el normalizador Balbal sobre 846 clips del Turkish μ-Bench y 743 clips de FLEURS Turkish, con mediciones de velocidad en Transformers FP16/SDPA, batch 12, beam 1 y fragmentos de 30 segundos, incluyendo decodificacion con FFmpeg y mediana de tres ejecuciones en caliente.

## Capacidades

- Transcripcion de voz a texto en turco con marcas de tiempo opcionales (flag `--timestamps` en el quickstart).
- Reconocimiento de habla continua en fragmentos de 30 segundos con procesamiento por lotes.
- Integracion con herramientas de dictado y subtitulado: Handy, OpenWhispr y OBS LocalVocal.
- Flujos de voz en tiempo real mediante Pipecat, LiveKit, WhisperX, Open WebUI, Home Assistant y MCP.
- API local compatible con OpenAI para su uso desde clientes Node.js y .NET.
- Conversion a formatos de ejecucion ONNX Runtime, OpenVINO, MLX y WhisperKit.
- Despliegue en CPU mediante los formatos CT2 FP16 y GGML verificados en Linux.
- No se documentan capacidades de vision, audio generativo ni tool calling mas alla de la API de transcripcion.

## Casos de uso

- Dictado por voz en local: el modelo transcribe audio de microfono en tiempo real en una GPU de consumo, adecuado para herramientas de escritura asistida con Handy u OpenWhispr y sin enviar audio a la nube.
- Generacion de subtitulos para video: con marcas de tiempo y velocidades superiores a 250x tiempo real en GPUs consumer, permite subtitular grabaciones largas en minutos y en lote.
- Transcripcion por lotes de archivos de audio: el procesamiento con batch 12 y fragmentos de 30 segundos hace viable convertir archivos de entrevistas o reuniones en texto de forma masiva.
- Asistentes de voz integrados: la API local compatible con OpenAI y las recetas para Pipecat y LiveKit permiten montar pipelines de voz conversacionales en turco sobre infraestructura propia.
- Automatizacion del hogar: la integracion con Home Assistant permite comandos de voz en turco procesados localmente, con baja latencia y sin dependencia de servicios externos.
- Analisis de llamadas y atencion al cliente: la transcripcion rapida de grabaciones permite alimentar sistemas de analitica de conversaciones en turco con WER en torno al 11% en el benchmark interno.
- Investigacion en ASR: el checkpoint y sus formatos de conversion sirven como base para experimentos de ajuste fino o evaluacion comparativa en turco.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| Turkish μ-Bench | 11,11% WER / 5,02% CER | 846 clips, normalizador Balbal |
| FLEURS Turkish | 4,44% WER / 1,44% CER | 743 clips, normalizador Balbal |
| Throughput RTX 5070 Ti | 323,3x tiempo real | FP16/SDPA, batch 12, beam 1, audio de 540 s |
| Throughput RTX 4070 SUPER | 257,8x tiempo real | FP16/SDPA, batch 12, beam 1, audio de 540 s |

El autor compara con un checkpoint separado V43 de Large-v3, que obtiene 10,99% WER / 4,91% CER en Turkish μ-Bench y 4,15% / 1,46% en FLEURS Turkish. No se han publicado resultados en la informacion disponible para benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 808,9 M de parametros, la inferencia en FP16 requiere aproximadamente 1,6 GB para los pesos, mas memoria para activaciones y lotes.
- GPU recomendadas: RTX 5070 Ti y RTX 4070 SUPER son las validadas por el autor con las cifras de throughput publicadas; cualquier GPU con suficiente VRAM para FP16 deberia funcionar.
- GPU de consumo: si, cabe en GPUs consumer modernas; tambien hay formatos CT2 FP16 y GGML verificados en CPU Linux.
- Opciones de despliegue: Transformers, faster-whisper (CT2), llama.cpp/GGML, MLX, ONNX Runtime, OpenVINO, WhisperKit, Docker Compose para la API local y servidores compatibles con OpenAI.
- Latencia y throughput: 323,3x tiempo real en RTX 5070 Ti y 257,8x en RTX 4070 SUPER con batch 12, beam 1 y fragmentos de 30 segundos, incluyendo decodificacion FFmpeg.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-turkish (este) | 808,9 M | fragmentos de 30 s | Turco | Apache 2.0 | Fine-tune ASR turco |
| openai/whisper-large-v3-turbo | no disponible en la informacion | fragmentos de 30 s | Multilingue | Apache 2.0 | Modelo base multilingue |
| whisper-large-v3 (V43 citado) | no disponible en la informacion | fragmentos de 30 s | Multilingue | Apache 2.0 | Checkpoint Large-v3 comparado por el autor |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se aportan datos de otros sistemas ASR especializados en turco.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en turco; no se garantiza su comportamiento en otros idiomas.
- El WER del 11,11% en Turkish μ-Bench indica un margen de error apreciable en audio dificil (ruido, acentos, dominio especializado).
- Riesgo de alucinacion en segmentos de silencio o audio de baja calidad, comun en modelos Whisper.
- No se documentan sesgos especificos ni la composicion del dataset de entrenamiento, lo que limita la evaluacion de riesgos.
- Las cifras de velocidad y precision fueron medidas por el autor en condiciones concretas (FP16, batch 12, beam 1) y pueden no reproducirse en otros entornos.
- La validacion en Apple Metal del formato MLX esta pendiente segun la model card.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales no detalladas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; se trata de una publicacion reciente con validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darkem0/whisper-large-v3-turbo-turkish
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Comparativa y puntuaciones: https://huggingface.co/darkem0/whisper-large-v3-turbo-turkish/blob/main/evidence/fp-v41-balbal-normalized.json
- Mediciones RTX 5070 Ti: https://huggingface.co/darkem0/whisper-large-v3-turbo-turkish/blob/main/evidence/v41-long-5070-ti.json
- Mediciones RTX 4070 SUPER: https://huggingface.co/darkem0/whisper-large-v3-turbo-turkish/blob/main/evidence/v41-long-4070-super.json
- Guia de integraciones: https://huggingface.co/darkem0/whisper-large-v3-turbo-turkish/tree/main/integration-kit/docs/integrations/README.md
- Recetas de conversion de formatos: https://huggingface.co/darkem0/whisper-large-v3-turbo-turkish/tree/main/integration-kit/formats/README.md
- Despliegue de API local: https://huggingface.co/darkem0/whisper-large-v3-turbo-turkish/tree/main/integration-kit/deploy/README.md
- ZIP de inicio rapido: https://huggingface.co/darkem0/whisper-large-v3-turbo-turkish/resolve/main/downloads/whisper-tr-turbo-one-click.zip
- Formatos CT2 FP16: https://huggingface.co/darkem0/whisper-large-v3-turbo-turkish/tree/main/formats/ct2-fp16
- Formatos GGML: https://huggingface.co/darkem0/whisper-large-v3-turbo-turkish/tree/main/formats/ggml
- Formatos MLX FP16: https://huggingface.co/darkem0/whisper-large-v3-turbo-turkish/tree/main/formats/mlx-fp16
- LinkedIn del autor: https://www.linkedin.com/in/emre-aslan-626584223/
