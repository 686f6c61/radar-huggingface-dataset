# gpustack/Cohere-Transcribe-2.0-Nano-MLX-5bit-dynamic

## Resumen

`gpustack/Cohere-Transcribe-2.0-Nano-MLX-5bit-dynamic` es una cuantizacion dinamica de precision mixta en 5 bits del modelo de reconocimiento automatico del habla `CohereLabs/cohere-transcribe-2.0-nano` (arquitectura `cohere_asr_v2`), publicada por gpustack en formato MLX nativo para Apple Silicon. El checkpoint ocupa aproximadamente 402,26 MiB en un unico shard, lo que lo hace especialmente adecuado para ejecucion local en Macs con memoria unificada.

La relevancia practica del modelo reside en su empaquetado: combina capas en 5 bits, 8 bits y BF16 dentro del mismo grafo segun su sensibilidad, manteniendo las normas, el preprocesador, las convoluciones depthwise y los modulos auxiliares CTC en BF16 para preservar la calidad de transcripcion. Se distribuye con licencia Apache 2.0 y esta pensado para servirse con Genie, un motor de reconocimiento de voz en binario unico para Apple Silicon que expone una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_asr_v2` (modelo de reconocimiento automatico del habla) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine, `group_size = 64`, metodo `rtn`; esquema dinamico de precision mixta (5 bits base, 8 bits en modulos sensibles, BF16 preservado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, alineado a cabecera de 64 bytes, 1 shard, ~402,26 MiB) |

## Arquitectura y entrenamiento

El modelo base es `CohereLabs/cohere-transcribe-2.0-nano`, identificado en la model card con el tipo de arquitectura `cohere_asr_v2`. La informacion disponible no detalla el numero de parametros del modelo original, los datos de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se documenta la longitud maxima de audio o de contexto que admite el encoder.

La innovacion del checkpoint publicado por gpustack es la cuantizacion dinamica de precision mixta: todas las tensiones cuantizadas usan empaquetado `affine` de MLX con `group_size = 64` y metodo `rtn`, pero se aplican sobrescrituras de precision por modulo en `config.json`. Concretamente, 188 modulos (entre ellos `pointwise_conv1`, `pointwise_conv2`, `linear_k`, `linear_out`, `linear_q`, `linear_v` y otros tipos) se mantienen en 8 bits (`Q8G64`); el resto de proyecciones cuantizadas quedan en 5 bits (`Q5G64`); y se preservan en BF16 las normas, `preprocessor.featurizer.*`, `encoder.pre_encode.*`, `depthwise_conv`, `batch_norm`, `aux_ctc.*`, `token_embedding` y `encoder_bridge`. El resultado son pesos de ~402,26 MiB sin claves de relleno virtual.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante el pipeline `automatic-speech-recognition`.
- Generacion de marcas de tiempo a nivel de palabra, segun la documentacion de Genie (`--timestamps word` y `timestamp_granularities[]=word`).
- Endpoint `POST /v1/audio/transcriptions` compatible con OpenAI, con soporte de `response_format=verbose_json`.
- Endpoint adicional `POST /v1/audio/alignments` en modo solo encoder, orientado a alineamiento de audio.
- Ejecucion nativa en Apple Silicon mediante MLX y kernels Metal / Metal 4 enrutados por hardware a traves de Genie.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible (no es un modelo de proposito general, es un modelo ASR).

## Casos de uso

- Transcripcion local en Mac: ejecutar `genie transcribe` sobre ficheros WAV para obtener texto con marcas de tiempo por palabra sin enviar audio a la nube, aprovechando los ~402 MiB del checkpoint en memoria unificada.
- Servicio interno compatible con OpenAI: desplegar `genie serve` y sustituir llamadas a la API de transcripciones de OpenAI por `http://127.0.0.1:8000/v1/audio/transcriptions`, lo que permite reutilizar clientes existentes sin cambios de codigo.
- Subtitulado y postproduccion de video: usar las marcas de tiempo a nivel de palabra para generar subtitulos sincronizados y segmentar transcripciones largas en bloques temporales.
- Alineamiento de audio con texto: emplear el endpoint `/v1/audio/alignments` (solo encoder) para localizar en el audio fragmentos correspondientes a un texto dado, util en verificacion de locuciones o control de calidad de doblaje.
- Dictado y notas de reuniones en escritorio: integrar el endpoint local en aplicaciones macOS que graban y transcriben en tiempo real, con la ventaja de no requerir conexion a internet.
- Pipeline de analisis de llamadas o entrevistas: procesar lotes de grabaciones en un Mac con Genie para extraer transcripciones estructuradas en JSON con marcas de tiempo, que despues alimentan indices de busqueda o resumenes.
- Prototipado de aplicaciones de voz: usar el modelo como pieza de ASR en demos locales de asistentes o agentes, combinando la salida con marcas de tiempo para disparar acciones en funcion del momento de la locucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el checkpoint pesa aproximadamente 402,26 MiB en disco (1 shard), por lo que la huella de pesos en memoria es del mismo orden; la memoria adicional para activaciones y buffers de audio no esta documentada.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). La model card indica compatibilidad con macOS 14.0+ y recomienda macOS 26.0+; no se especifican modelos de chip concretos (M1, M2, M3, M4).
- GPU consumer NVIDIA: no aplica; el formato MLX no se ejecuta en CUDA.
- Opciones de despliegue: Genie (`@gpustack/genie`, instalable con npm o pnpm, requiere Node.js 18+), con modos `serve`, `start`, `transcribe`, `ps`, `logs` y `stop`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gpustack/Cohere-Transcribe-2.0-Nano-MLX-5bit-dynamic | ASR cuantizado (5 bits dinamico) | ~402,26 MiB | safetensors MLX | apache-2.0 | Solo Apple Silicon, via Genie |
| CohereLabs/cohere-transcribe-2.0-nano | ASR original sin cuantizar | no disponible | no disponible | apache-2.0 | Modelo base del anterior |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- El checkpoint esta ligado a MLX y a Apple Silicon; no es portable a GPUs NVIDIA ni a entornos Linux con CUDA sin reconvertir los pesos.
- La cuantizacion a 5 bits en la mayoria de proyecciones puede degradar la precision de transcripcion respecto al modelo base; no se han publicado metricas comparativas (WER) que cuantifiquen esa perdida.
- No se especifican los idiomas soportados ni la duracion maxima de audio admitida.
- No se documentan sesgos, tasas de alucinacion ni comportamiento con audio ruidoso o con acentos.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse tambien la licencia y condiciones del modelo base `CohereLabs/cohere-transcribe-2.0-nano` (declarada como apache-2.0 en la model card).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo dia (19 de diciembre de 2026), por lo que no existe validacion comunitaria ni historial de uso en produccion.
- Requiere Node.js 18+ para instalar Genie y macOS 14.0+ (recomendado 26.0+), lo que restringe el entorno de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Cohere-Transcribe-2.0-Nano-MLX-5bit-dynamic
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de Genie: https://github.com/gpustack/genie
