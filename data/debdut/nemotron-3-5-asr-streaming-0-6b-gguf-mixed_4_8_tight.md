# debdut/nemotron-3.5-asr-streaming-0.6b-gguf-mixed_4_8_tight

## Resumen

`debdut/nemotron-3.5-asr-streaming-0.6b-gguf-mixed_4_8_tight` es una cuantizacion en formato GGUF del modelo de reconocimiento automatico del habla (ASR) `nvidia/nemotron-3.5-asr-streaming-0.6b`, publicada por el usuario debdut. El modelo base es un sistema ASR en streaming basado en FastConformer-RNNT (recurrent neural network transducer) con unos 638 millones de parametros, disenado para transcripcion de audio con ventana deslizante y condicionamiento por idioma.

La relevancia de esta publicacion concreta reside en el formato: un GGUF de 515,1 MB (655 tensores) verificado con `gguf.GGUFReader` bajo la arquitectura `nemotron_asr_streaming`, pensado para su uso con `transcribe-cpp`. La cuantizacion es mixta: capas perifericas (edge, attention, prompt, decoder, joint) en `Q8_0` y capas intermedias en `Q4_0`, una estrategia de compresion agresiva que reduce el peso en disco a la mitad aproximadamente respecto a un Q8 puro.

El modelo conserva las capacidades de streaming del original: `sliding_window=57`, opciones de lookahead en `[0, 3, 6, 13]`, modo `--stream` y condicionamiento por prompt de idioma (`--lang`). No hay informacion sobre licencia ni sobre resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT (transducer) en streaming, arquitectura GGUF `nemotron_asr_streaming` |
| Parametros totales | 637.997.088 (~638 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana deslizante de 57 frames en streaming) |
| Tipos de cuantizacion | Mixta: `Q8_0` en edge/attn/prompt/decoder/joint y `Q4_0` en capas intermedias |
| Idiomas soportados | Multilingue: en, hi, ja, zh; idiomas europeos y arabes via `prompt_dictionary`; bn, kn, ml, mr, ta, te, th fuera del vocabulario SentencePiece (OOV) |
| Licencia | no disponible |
| Formato de pesos | GGUF (515,1 MB en disco, 655 tensores) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR de tipo FastConformer-RNNT, una variante de Conformer (convolucion + atencion) optimizada para transcripcion en streaming. La salida se produce mediante un transducer RNNT, que combina un encoder acustico, un predictor de red y una red conjunta (joint), lo que permite decodificacion incremental sin necesidad de ventanas de audio completas.

El soporte de streaming se articula mediante una ventana deslizante de 57 frames y opciones de lookahead configurables en `[0, 3, 6, 13]`, lo que permite ajustar el compromiso entre latencia y precision. El condicionamiento por idioma (`--lang`) permite sesgar la decodificacion hacia un idioma concreto mediante un diccionario de prompts. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo ASR, lo habitual seria entrenamiento supervisado con datos etiquetados de audio-texto, pero este dato no esta confirmado en la informacion proporcionada.

La cuantizacion mixta aplicada por debdut mantiene en `Q8_0` las capas mas sensibles a la precision (edge, attention, prompt, decoder y joint) y degrada a `Q4_0` las capas intermedias del encoder, lo que reduce el tamano en disco a 515,1 MB con 655 tensores verificados.

## Capacidades

- Transcripcion de audio en streaming con ventana deslizante de 57 frames.
- Decodificacion RNNT incremental con lookahead configurable en `[0, 3, 6, 13]`.
- Condicionamiento por idioma mediante `--lang` y `prompt_dictionary`.
- Soporte multilingue para ingles, hindi, japones y chino, con cobertura adicional de idiomas europeos y arabes via diccionario de prompts.
- Idiomas bengali, kannada, malayalam, marati, tamil, telugu y tailandes estan fuera del vocabulario SentencePiece (OOV), por lo que su transcripcion no esta garantizada.
- No se menciona soporte de tool calling, function calling, agentes ni capacidades de vision o audio generativo; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion en tiempo real de reuniones y videollamadas: el modo streaming con ventana deslizante de 57 frames y lookahead ajustable permite alimentar subtitulos en vivo con latencia controlada, eligiendo un lookahead bajo (0 o 3) cuando prima la inmediatez.
- Subtitulado de video y emisiones en directo: el condicionamiento por idioma (`--lang`) permite fijar el idioma esperado de la emision y reducir errores de deteccion automatica en contenido monoingue.
- Atencion al cliente con transcripcion de llamadas: el modelo puede procesar audio de centros de contacto en ingles, hindi, japones o chino y volcar transcripciones para analitica posterior, con un peso en disco de 515 MB que facilita el despliegue en servidores modestos.
- Integracion en aplicaciones de escritorio o edge con `transcribe-cpp`: al ser un GGUF de 0,5 GB, cabe en equipos sin GPU dedicada y puede ejecutarse en CPU, lo que lo hace adecuado para herramientas de dictado o notas de voz locales.
- Pipeline de analitica de audio multilingue: la combinacion de `prompt_dictionary` y `--lang` permite clasificar y transcribir contenido en varios idiomas europeos y arabes dentro de un mismo sistema, aunque con la advertencia de los idiomas OOV.
- Prototipado de sistemas ASR sin infraestructura GPU: el formato GGUF y la cuantizacion mixta permiten validar flujos de transcripcion en portatiles o contenedores ligeros antes de escalar a un despliegue con el modelo base en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye datos de verificacion del fichero GGUF (515,1 MB, 655 tensores, arquitectura `nemotron_asr_streaming` verificada con `gguf.GGUFReader`), sin metricas de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un GGUF de 515,1 MB, el peso en memoria es inferior a 1 GB; con buffers de activacion y decodificacion RNNT, el consumo total previsible se situa en torno a 1-2 GB de RAM/VRAM, aunque no hay datos oficiales publicados.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con 2 GB o mas de VRAM deberia ser suficiente; el modelo base de 638 M de parametros es pequeno para los estandares actuales.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, y tambien en CPU.
- Opciones de despliegue: `transcribe-cpp` (segun los tags del repositorio), y en general cualquier runtime compatible con GGUF que soporte la arquitectura `nemotron_asr_streaming`. No se menciona compatibilidad con vLLM, llama.cpp u Ollama, que estan orientados a modelos de lenguaje y no a ASR.
- Latencia y throughput estimados: no disponible. El lookahead configurable en `[0, 3, 6, 13]` sugiere que la latencia es ajustable, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar este modelo con alternativas concretas en parametros, contexto, rendimiento y licencia. Como referencia estructural, el propio modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b` seria la alternativa directa en precision completa, y otras publicaciones GGUF del mismo modelo base podrian compararse por tamano en disco y estrategia de cuantizacion, pero no se dispone de sus fichas en esta informacion.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b` antes de desplegar en produccion.
- Idiomas OOV: bengali, kannada, malayalam, marati, tamil, telugu y tailandes estan fuera del vocabulario SentencePiece, por lo que su transcripcion no es fiable.
- Cuantizacion mixta: las capas intermedias en `Q4_0` pueden degradar la precision respecto al modelo base en `Q8_0` o en precision completa; no hay benchmarks que cuantifiquen esta perdida.
- Riesgo de alucinacion en ASR: como todo modelo transducer, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados en el entrenamiento.
- Dependencia de runtime: la arquitectura GGUF `nemotron_asr_streaming` requiere un runtime que la soporte explicitamente; no es un GGUF estandar de modelo de lenguaje.
- Repositorio con 0 descargas y 0 likes y creado en 2026-12-18: es una publicacion reciente y sin validacion comunitaria, por lo que conviene verificar el fichero y su procedencia antes de usarlo en produccion.
- Sin informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/nemotron-3.5-asr-streaming-0.6b-gguf-mixed_4_8_tight
- Modelo base: `nvidia/nemotron-3.5-asr-streaming-0.6b` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
