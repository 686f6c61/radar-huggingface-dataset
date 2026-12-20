# gpustack/Cohere-Transcribe-2.0-Nano-MLX-4bit-dynamic

## Resumen

`gpustack/Cohere-Transcribe-2.0-Nano-MLX-4bit-dynamic` es una cuantización dinámica de 4 bits en formato MLX del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano` (arquitectura `cohere_asr_v2`), publicada por gpustack para su ejecución nativa en Apple Silicon. El checkpoint está pensado para usarse con Genie, un motor de reconocimiento de voz de binario único con kernels Metal/Metal 4, timestamps a nivel de palabra y endpoints compatibles con la API de OpenAI.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de Cohere en hardware de consumo Apple (Mac con chip de la serie M) con un peso de aproximadamente 362,18 MiB en un único shard, aplicando cuantización mixta por módulo (8/6/5/4 bits) en lugar de un 4 bits uniforme, lo que preserva mayor precisión en proyecciones sensibles.

No se dispone de información sobre el número de parámetros del modelo base, la longitud de contexto de audio ni los idiomas soportados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_asr_v2` (modelo de reconocimiento automático del habla; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine con `group_size = 64`, método `rtn`, cuantización dinámica mixta: 8-bit (`Q8G64`), 6-bit (`Q6G64`), 5-bit (`Q5G64`), 4-bit (`Q4G64`) y BF16 preservado en módulos sensibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 1 shard, cabeceras alineadas a 64 bytes), ~362,18 MiB |

## Arquitectura y entrenamiento

El modelo base es `CohereLabs/cohere-transcribe-2.0-nano`, identificado en la model card con la arquitectura `cohere_asr_v2` y la tarea `automatic-speech-recognition`. No se proporcionan detalles sobre el número de capas, dimensión de los estados ocultos, mecanismo de atención, datos de entrenamiento, número de tokens de audio procesados ni si hubo etapas de ajuste supervisado o preferencias.

La innovación destacable de este checkpoint concreto es el esquema de cuantización dinámica mixta por módulo, con sobrescrituras de precisión declaradas en `config.json`:

| Precisión | Módulos | Número de sobrescrituras |
|---|---|---:|
| 8-bit (`Q8G64`) | `k_proj`, `o_proj`, `q_proj`, `v_proj`, `down_proj`, `gate_proj` y un tipo de módulo adicional | 44 |
| 6-bit (`Q6G64`) | `pointwise_conv1`, `pointwise_conv2`, `linear_k`, `linear_out`, `linear_q`, `linear_v` y tres tipos de módulo adicionales | 150 |
| 5-bit (`Q5G64`) | `down_proj`, `gate_proj`, `up_proj` | 54 |
| 4-bit (`Q4G64`) | Resto de proyecciones cuantizadas | base |
| BF16 (preservado) | norms, `preprocessor.featurizer.*`, `encoder.pre_encode.*`, `depthwise_conv`, `batch_norm`, `aux_ctc.*`, `token_embedding`, `encoder_bridge` | preservado |

El empaquetado usa `affine` estándar de MLX con `group_size = 64`, sin claves de relleno virtual, lo que facilita la carga directa en el runtime de MLX y en Genie.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Timestamps a nivel de palabra mediante el endpoint `POST /v1/audio/transcriptions` con `timestamp_granularities[]=word` y mediante el modo `--timestamps word` de Genie.
- Endpoint encoder-only `POST /v1/audio/alignments` para alineamiento de audio.
- Compatibilidad con la API de OpenAI para transcripciones (`response_format=verbose_json`).
- Ejecución nativa en Apple Silicon con kernels Metal y Metal 4 enrutados por hardware.
- Ingesta de audio en Rust puro dentro de Genie.
- No se documentan capacidades de visión, audio generativo, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones en local en un Mac: el modelo se sirve con `genie serve` y se consumen transcripciones con timestamps por palabra, sin enviar audio a servicios externos, gracias a que el checkpoint ocupa ~362 MiB y se ejecuta en Metal.
- Subtitulado y generación de actas: usar `response_format=verbose_json` con `timestamp_granularities[]=word` para obtener marcas temporales por palabra que alimenten la generación de subtítulos SRT/VTT.
- Integración en pipelines existentes compatibles con OpenAI: sustituir la URL base por `http://127.0.0.1:8000/v1/audio/transcriptions` en aplicaciones que ya usan el formato de la API de OpenAI para transcripción.
- Procesamiento por lotes de notas de voz: `genie transcribe --model-hf ... sample.wav --timestamps word` permite automatizar la transcripción de ficheros WAV en scripts locales.
- Alineamiento forzado de transcripciones existentes: el endpoint `POST /v1/audio/alignments` (encoder-only) permite obtener alineamientos de audio sin decodificación completa.
- Prototipado y evaluación de ASR en desarrollo: al ser un checkpoint cuantizado de 4 bits con licencia Apache 2.0, es adecuado para pruebas de integración y comparativas de calidad en entornos de desarrollo sobre Apple Silicon.
- Despliegue en estaciones de trabajo de investigación: al no requerir GPU dedicada, permite ejecutar ASR en Macs de sobremesa o portátiles para experimentos con datos sensibles que no deben salir del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/VRAM unificada estimada: el checkpoint pesa ~362,18 MiB en disco (1 shard); la memoria en ejecución será superior por los buffers de activación y el audio de entrada, pero no se proporcionan cifras exactas.
- GPU recomendadas: Apple Silicon (Mac con chip de la serie M). Genie requiere macOS 14.0 o superior (se recomienda macOS 26.0+) y Node.js 18+ para la instalación.
- Compatibilidad con GPU de consumo: sí, en Macs con Apple Silicon; no se indica soporte para GPU NVIDIA/AMD ni para CUDA.
- Opciones de despliegue: Genie (`genie serve`, `genie start`, `genie transcribe`), con endpoints HTTP compatibles con OpenAI; el checkpoint es MLX, por lo que no es directamente cargable en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el propio modelo base `CohereLabs/cohere-transcribe-2.0-nano` es la alternativa directa (sin cuantizar, mismo autor y licencia Apache 2.0), pero no se han aportado datos de parámetros, contexto ni rendimiento para establecer una comparativa cuantitativa.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `gpustack/Cohere-Transcribe-2.0-Nano-MLX-4bit-dynamic` | no disponible | no disponible | apache-2.0 | MLX safetensors (~362,18 MiB) | Hugging Face, 0 descargas, 0 likes |
| `CohereLabs/cohere-transcribe-2.0-nano` | no disponible | no disponible | apache-2.0 | no disponible | Hugging Face (modelo base) |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni del checkpoint cuantizado.
- Riesgo de alucinación en transcripción: no se aportan métricas de WER/CER que permitan acotarlo.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe.
- Longitud máxima de audio y contexto: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al modelo base `CohereLabs/cohere-transcribe-2.0-nano`.
- La cuantización mixta de 4 bits introduce pérdida de precisión respecto al modelo base; no se han publicado evaluaciones comparativas de calidad.
- Dependencia de plataforma: el checkpoint es MLX y está orientado a Apple Silicon; no es portable a entornos CUDA sin reconversión.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir de él.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Genie es una herramienta de terceros (gpustack); su disponibilidad y mantenimiento condicionan el uso recomendado del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Cohere-Transcribe-2.0-Nano-MLX-4bit-dynamic
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Genie (repositorio): https://github.com/gpustack/genie
