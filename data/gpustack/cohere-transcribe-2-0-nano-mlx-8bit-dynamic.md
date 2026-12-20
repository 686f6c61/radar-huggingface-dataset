# gpustack/Cohere-Transcribe-2.0-Nano-MLX-8bit-dynamic

## Resumen

Cohere-Transcribe-2.0-Nano-MLX-8bit-dynamic es una cuantización dinámica de 8 bits del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario gpustack. El checkpoint está empaquetado en formato MLX, la librería de Apple para ejecución de modelos en Apple Silicon, y está pensado para ejecutarse con Genie, un motor de reconocimiento de voz en binario único desarrollado por el mismo autor.

La cuantización aplica empaquetado afín estándar de MLX con `group_size = 64` y método RTN (round-to-nearest), manteniendo en BF16 las capas sensibles a la precisión (normalizaciones, preprocesador, encoder de pre-encode, convoluciones depthwise, batch norm, CTC auxiliar, embeddings y el puente del encoder). El resultado ocupa aproximadamente 493,38 MiB en un único shard de safetensors, lo que lo hace viable en equipos Apple Silicon con memoria unificada moderada.

El modelo base pertenece a la familia `cohere_asr_v2` y se distribuye bajo licencia Apache 2.0. Es relevante para desarrolladores que necesitan transcripción de voz local en macOS con latencia baja, timestamps a nivel de palabra y una API compatible con OpenAI, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_asr_v2` (encoder-decoder de reconocimiento automático del habla; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit dinámica (`q8-dynamic`, `Q8G64`, `group_size = 64`, método `rtn`); capas seleccionadas preservadas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 1 shard, ~493,38 MiB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo base `CohereLabs/cohere-transcribe-2.0-nano`, identificado internamente con la arquitectura `cohere_asr_v2`. La model card no detalla la arquitectura interna del modelo original (número de capas, dimensiones, mecanismo de atención ni si emplea encoder-decoder clásico o una variante híbrida), por lo que no se puede describir con precisión.

La innovación técnica de esta publicación es el esquema de cuantización: se aplica cuantización afín de 8 bits con `group_size = 64` y método RTN a las proyecciones del modelo, mientras se preservan en BF16 las capas críticas para la estabilidad numérica y la fidelidad acústica: normalizaciones, `preprocessor.featurizer.*`, `encoder.pre_encode.*`, `depthwise_conv`, `batch_norm`, `aux_ctc.*`, `token_embedding` y `encoder_bridge`. Los tensores cuantizados usan empaquetado afín estándar de MLX en safetensors alineados a cabecera de 64 bytes, sin claves de relleno virtual. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste como RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en modo transcripción.
- Generación de timestamps a nivel de palabra, según la documentación de Genie (`--timestamps word` y `timestamp_granularities[]=word`).
- Endpoint compatible con OpenAI `POST /v1/audio/transcriptions` con `response_format=verbose_json`.
- Endpoint adicional de alineación solo-encoder `POST /v1/audio/alignments` (según la documentación de Genie).
- Ejecución nativa en Apple Silicon mediante kernels Metal / Metal 4 enrutados por hardware.
- Ingesta de audio en Rust puro dentro del motor Genie.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripción local en macOS: ejecutar `genie transcribe` sobre archivos WAV para obtener texto con timestamps por palabra sin enviar audio a la nube, aprovechando el tamaño reducido del checkpoint (~493 MiB) y la ejecución en Metal.
- Servicio HTTP compatible con OpenAI: desplegar `genie serve` y consumir `POST /v1/audio/transcriptions` desde aplicaciones existentes que ya hablan el protocolo de OpenAI, sustituyendo llamadas a APIs externas por inferencia local.
- Subtitulado y alineación de audio: usar `POST /v1/audio/alignments` y los timestamps a nivel de palabra para generar archivos de subtítulos sincronizados en pipelines de postproducción.
- Dictado y entrada por voz en aplicaciones de escritorio: integrar el endpoint local en apps macOS que necesitan transcripción de baja latencia sin conexión.
- Procesamiento por lotes de grabaciones: transcribir reuniones o notas de voz almacenadas en disco mediante el modo one-shot de Genie, con la ventaja de no depender de cuotas ni de conectividad.
- Prototipado de asistentes de voz: combinar la transcripción local con otros componentes (LLM, TTS) en un pipeline de agente conversacional ejecutado íntegramente en Apple Silicon.
- Evaluación de cuantización: usar este checkpoint como referencia para medir la degradación de precisión del esquema `q8-dynamic` frente al modelo base en BF16 en tareas de ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 493,38 MiB de pesos en 8 bits dinámico; el consumo total en ejecución será mayor por el estado de inferencia, buffers de audio y overhead del runtime (no cuantificado en la model card).
- GPU recomendadas: Apple Silicon (Mac con chip M-series); la model card indica compatibilidad con macOS 14.0+ y recomienda macOS 26.0+.
- GPU consumer: no aplica a GPUs NVIDIA/AMD; el checkpoint es MLX y está orientado exclusivamente a Apple Silicon.
- Opciones de despliegue: Genie (`@gpustack/genie`, instalable vía npm o pnpm), con modos `serve`, `start`, `transcribe`, `ps`, `logs` y `stop`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/Cohere-Transcribe-2.0-Nano-MLX-8bit-dynamic | no disponible (~493,38 MiB en 8-bit) | no disponible | no disponible | Apache 2.0 | Hugging Face, formato MLX |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base sin cuantizar, del que este checkpoint deriva. No se han proporcionado datos de benchmarks ni de otros modelos ASR comparables en la información disponible.

## Limitaciones y advertencias

- Restricción de plataforma: el checkpoint es MLX y está pensado para Apple Silicon; no es ejecutable directamente en GPUs NVIDIA, AMD ni en CPU genérica sin conversión previa.
- Dependencia de Genie: el uso recomendado requiere instalar `@gpustack/genie` y Node.js 18+; no se documentan alternativas de runtime.
- Idiomas soportados no disponibles: la model card no especifica la cobertura lingüística del modelo base, por lo que no se puede garantizar el rendimiento en castellano u otros idiomas.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede producir texto plausible en segmentos de audio ruidoso, silencioso o con solapamiento de hablantes; no se documentan métricas de WER.
- Cuantización con pérdida: el esquema 8-bit dinámico introduce degradación respecto al modelo base en BF16; no se han publicado evaluaciones comparativas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y el aviso de cambios respecto al modelo base.
- Caveat de producción: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; se recomienda validar su comportamiento antes de adoptarlo en entornos productivos.
- No se documentan sesgos conocidos, límites de longitud de audio ni restricciones de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Cohere-Transcribe-2.0-Nano-MLX-8bit-dynamic
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de Genie: https://github.com/gpustack/genie
