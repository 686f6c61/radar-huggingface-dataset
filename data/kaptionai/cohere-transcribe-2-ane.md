# kaptionai/cohere-transcribe-2-ane

## Resumen

Cohere Transcribe 2.0 (2B) para el Apple Neural Engine es una conversión a Core ML del modelo de reconocimiento automático de voz Cohere Transcribe 2.0, desarrollado originalmente por Cohere y Cohere Labs bajo licencia Apache 2.0. Esta ficha concreta es un espejo sin modificaciones del repositorio de FluidVoice-Labs, mantenido por kaptionai para su evaluacion interna de reconocimiento de voz en dispositivo. El modelo resuelve la transcripcion multilingue de audio en hardware Apple, aprovechando la Neural Engine mediante Core ML.

Se trata de un modelo de 2B parametros con pesos cuantizados a 8 bits mediante tablas de busqueda (lookup-table), dividido en cuatro submodelos Core ML: encoder, cross-K/V, decoder de un paso con cache de clave/valor y cabezas de temporizacion. Soporta 14 idiomas, entre ellos espanol, ingles, aleman, frances, italiano, portugues, arabe, japones, coreano, chino, neerlandes, polaco, griego y vietnamita.

La relevancia de este repositorio es acotada: se trata de un alojamiento de investigacion sin descargas asociadas a ningun producto de Kaption, pensado para Macs con 16 GB de memoria o mas. En sus pruebas sobre un M4 Pro, aproximadamente el 79% del paso del decoder se ejecuta en la Neural Engine, y la primera compilacion en un Mac tarda entre 113 y 249 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR, convertido a Core ML (encoder, cross-K/V, decoder de un paso con cache KV, cabezas de temporizacion) |
| Parametros totales | 2B (modelo base Cohere Transcribe 2.0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits con tablas de busqueda (lookup-table), pesos Core ML |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc` con `weight.bin` en cada submodelo) |

## Arquitectura y entrenamiento

El modelo base es Cohere Transcribe 2.0, un transformer de 2B parametros orientado a reconocimiento automatico de voz. La conversion a Core ML descompone el modelo en cuatro componentes: `CohereEncoder` (pesos de 2.017.193.472 bytes), `CohereCrossKV` (18.651.904 bytes), `CohereDecoderStep` (154.434.560 bytes) y `CohereTimingHeads` (84.969.024 bytes). El decoder opera en un solo paso con cache de clave/valor, lo que permite la generacion incremental de tokens sobre la Neural Engine. Los pesos se cuantizan a 8 bits mediante lookup-table.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La model card indica que el modelo es un espejo byte a byte del repositorio de FluidVoice-Labs en la revision `59bc2dd5f886afe08c6554777625effbc7124f9e`, construido a partir de CohereLabs/cohere-transcribe-2.0 en la revision `48365bd792a8542f8a833ee468c261106a9dc80d`. Kaption no ha modificado ningun archivo del modelo; los ficheros `SHA256SUMS` y `NOTICE` son los del upstream.

## Capacidades

- Reconocimiento automatico de voz (ASR) multilingue en 14 idiomas.
- Transcripcion con marcas de temporizacion mediante las cabezas de temporizacion (`CohereTimingHeads`).
- Ejecucion en dispositivo sobre Apple Neural Engine a traves de Core ML.
- Decodificacion de un paso con cache de clave/valor para generacion incremental.
- Vocabulario CTC disponible (`ctc_vocab.json`) y tokenizer propio.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio mas alla del propio ASR.

## Casos de uso

- Transcripcion de reuniones en local en Mac: el modelo procesa audio y devuelve texto con marcas de temporizacion, sin enviar datos a la nube, aprovechando la Neural Engine del chip Apple.
- Subtitulado de video en 14 idiomas: las cabezas de temporizacion permiten alinear el texto transcrito con el audio para generar subtitulos sincronizados.
- Dictado por voz en aplicaciones de escritorio para macOS: la inferencia en dispositivo evita latencia de red y preserva la privacidad del usuario.
- Indexacion y busqueda de archivos de audio: transcripcion por lotes de grabaciones para hacerlas consultables en un sistema de busqueda local.
- Accesibilidad: generacion de transcripciones en tiempo real para personas con discapacidad auditiva en entornos macOS con 16 GB o mas de memoria.
- Evaluacion de ASR en dispositivo: uso como banco de pruebas para medir el rendimiento de la Neural Engine en tareas de reconocimiento de voz, tal como hace Kaption en su investigacion.
- Procesamiento de audio multilingue en aplicaciones de notas: transcripcion de grabaciones en varios idiomas sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta que, en las pruebas de Kaption sobre un M4 Pro, aproximadamente el 79% del paso del decoder se ejecuta en la Neural Engine, y que la primera compilacion en un Mac tarda entre 113 y 249 segundos.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo esta pensado para Macs con 16 GB de memoria o mas.
- GPU recomendadas: Apple Silicon (M-series); las pruebas documentadas se hicieron en un M4 Pro.
- Cabe en consumer GPU: no esta orientado a GPU NVIDIA/AMD; esta disenado para la Neural Engine de Apple.
- Opciones de despliegue: Core ML en macOS; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta el porcentaje de ejecucion en Neural Engine (79% del paso del decoder) y el tiempo de primera compilacion (113-249 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Plataforma |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (este espejo Core ML) | 2B | no disponible | Apache 2.0 | Core ML 8-bit | Apple Neural Engine |
| Cohere Transcribe 2.0 (base) | 2B | no disponible | Apache 2.0 | safetensors (presumiblemente) | GPU/CPU generica |
| FluidVoice-Labs/cohere-transcribe-2.0-coreml-8bit | 2B | no disponible | Apache 2.0 | Core ML 8-bit | Apple Neural Engine |

No se dispone de datos de rendimiento comparado con otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio de investigacion: ninguna version de Kaption descarga estos archivos todavia.
- No esta respaldado por Cohere ni Cohere Labs; todo el credito del modelo pertenece a sus autores.
- Requiere Macs con 16 GB de memoria o mas; no es apto para hardware limitado.
- La primera compilacion en un Mac es lenta (113-249 s).
- Solo cubre 14 idiomas; no se documenta soporte para otros.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o limitaciones de contexto.
- Licencia Apache 2.0 permite uso comercial, pero al ser un espejo sin modificaciones conviene revisar el `NOTICE` y los terminos del modelo base.
- El modelo es un espejo byte a byte; cualquier incidencia debe reportarse al upstream (FluidVoice-Labs o CohereLabs).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaptionai/cohere-transcribe-2-ane
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Revision del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/48365bd792a8542f8a833ee468c261106a9dc80d
- Conversion upstream de FluidVoice: https://huggingface.co/FluidVoice-Labs/cohere-transcribe-2.0-coreml-8bit
- Revision de FluidVoice: https://huggingface.co/FluidVoice-Labs/cohere-transcribe-2.0-coreml-8bit/tree/59bc2dd5f886afe08c6554777625effbc7124f9e
