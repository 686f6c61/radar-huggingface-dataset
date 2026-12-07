# burong/qwen3-tts-0.6b-q8q4-v1

## Resumen

Qwen3-TTS-0.6B Q8Q4 V1 es una distribucion pre-cuantizada del modelo de sintesis de voz Qwen3-TTS-12Hz-0.6B-Base, desarrollado originalmente por el equipo Qwen de Alibaba Cloud y empaquetado por el usuario independiente burong. El paquete esta pensado para inferencia en dispositivo (on-device) sobre Apple Silicon, tanto en Metal como en CPU, dentro del runtime ShuXia (书匣), un formato propietario de distribucion de modelos cuantizados identificado como `format_version: 1`.

El modelo resuelve el problema de desplegar un sistema TTS de ~915 millones de parametros en hardware de consumo sin renunciar a una calidad razonable. Para ello aplica una cuantizacion mixta: Q8_0 en las proyecciones fusionadas del Talker Transformer y en el embedding de texto, Q4_0 en el CodePredictor, y mantiene en F16 (con normas y sesgos en F32) los embeddings densos, la `lm_head`, el `codec_head`, la `text_projection` y el codificador de hablante ECAPA-TDNN.

La relevancia actual reside en que reduce el paquete de 2,52 GB (checkpoint BF16 original) a aproximadamente 1,25 GB, un 50,5% menos, con una carga en cache caliente inferior a 0,5 segundos y un factor de tiempo real (RTF) de aproximadamente 0,38 sobre Metal en Apple Silicon. Esta licenciado bajo Apache 2.0 y soporta chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer TTS con Talker Transformer, CodePredictor y codec de voz; codificador de hablante ECAPA-TDNN |
| Parametros totales | 914.643.008 (~0,91 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: Q8_0 (Talker qkv, o_proj, gate_up, down_proj, text_embedding), Q4_0 (CodePredictor), F16 (embeddings densos, lm_head, codec_head, text_projection, speaker_encoder), F32 (normas y sesgos 1D) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`qwen3_tts.q8q4.v1.gguf`, ~1.011,9 MB) + safetensors F16 (`speech_tokenizer/decoder.f16.safetensors`, ~228,9 MB) + metadatos `shuxia-package.json` con checksums BLAKE3 |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-0.6B-Base emplea una arquitectura de sintesis de voz en dos etapas: un Talker Transformer que genera tokens semanticos o acusticos a partir del texto, un CodePredictor que refina o predice los tokens del codec, y un decodificador de codec que reconstruye la forma de onda. El paquete incluye ademas un codificador de hablante ECAPA-TDNN, lo que sugiere soporte de clonacion o condicionamiento por voz de referencia. La frecuencia de muestreo implicita en el nombre del modelo es de 12 Hz para los tokens del codec.

El proceso de cuantizacion de burong es selectivo: preserva en F16 las partes mas sensibles del pipeline (embeddings densos, cabezas de salida y codificador de hablante) y comprime agresivamente las proyecciones lineales del Talker (Q8_0) y del CodePredictor (Q4_0). El decodificador del tokenizador de voz se distribuye por separado en safetensors F16, con proteccion contra desbordamiento en pesos de dos o mas dimensiones y normas en F32. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en chino e ingles.
- Generacion de audio con codec a 12 Hz, adecuada para voz conversacional.
- Condicionamiento por hablante mediante el codificador ECAPA-TDNN incluido en el paquete.
- Inferencia en dispositivo sobre Apple Silicon (Metal y CPU) a traves del runtime ShuXia.
- Carga rapida en cache caliente (menos de 0,5 s) y RTF de aproximadamente 0,38 en Metal.
- No se ha documentado soporte de tool calling, agentes, vision ni audio de entrada.
- No se ha documentado modo de razonamiento ni etiquetas think.

## Casos de uso

- Lectura por voz de articulos y documentacion en aplicaciones de escritorio para macOS: el paquete de 1,25 GB y el RTF de 0,38 permiten generar audio mas rapido que el tiempo real en un Mac con chip Apple Silicon, sin depender de la nube.
- Asistentes de voz locales en ingles y chino: el modelo puede integrarse en un runtime on-device para responder con voz sintetizada en aplicaciones de productividad, preservando la privacidad del texto del usuario.
- Accesibilidad para personas con discapacidad visual: conversion de contenido textual a audio en tiempo casi real con una huella de memoria reducida, adecuada para equipos portatiles.
- Prototipado de interfaces conversacionales: el empaquetado GGUF y los checksums BLAKE3 facilitan la distribucion reproducible del modelo entre equipos de desarrollo que prueban variantes de voz.
- Generacion de narraciones para contenido educativo o audiovisual en chino e ingles: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales mas alla de la atribucion.
- Pruebas de clonacion o adaptacion de voz: el codificador de hablante ECAPA-TDNN incluido en F16 permite experimentar con condicionamiento por referencia de voz en entornos de investigacion.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir la degradacion de calidad entre el checkpoint BF16 original y la version Q8_0/Q4_0 en tareas TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de empaquetado y despliegue: tamano del paquete de aproximadamente 1,25 GB (frente a 2,52 GB en BF16, una reduccion del 50,5%), carga en cache caliente inferior a 0,5 s y RTF de aproximadamente 0,38 sobre Apple Silicon Metal.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el paquete completo ocupa aproximadamente 1,25 GB en disco; en memoria, la inferencia requiere espacio para los pesos GGUF (~1,0 GB) mas el decodificador F16 (~229 MB) y los buffers de activacion, por lo que se estima un uso de memoria en el rango de 1,5 a 2,5 GB, aunque no se ha publicado una cifra oficial.
- GPU recomendadas: Apple Silicon con Metal (series M1, M2, M3, M4 y posteriores). El runtime ShuXia esta orientado a Metal y CPU de Apple; no se documenta soporte para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon y memoria unificada de 8 GB o superior, segun el tamano del paquete.
- Opciones de despliegue: runtime ShuXia (书匣) con `format_version: 1`; el formato GGUF podria ser compatible con otras herramientas, pero la model card solo garantiza ShuXia. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de aproximadamente 0,38 en Metal, es decir, genera audio unas 2,6 veces mas rapido que el tiempo real; carga en cache caliente inferior a 0,5 s. No se han publicado cifras para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| burong/qwen3-tts-0.6b-q8q4-v1 | ~0,91 B | no disponible | zh, en | Apache 2.0 | GGUF + safetensors | Cuantizacion mixta Q8_0/Q4_0, orientado a Apple Silicon |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | ~0,91 B | no disponible | zh, en | Apache 2.0 | safetensors BF16 | Checkpoint original, 2,52 GB, sin cuantizar |
| Otros modelos TTS open source de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta chino e ingles; no se ha documentado cobertura de otras lenguas, incluido el castellano.
- La cuantizacion Q4_0 en el CodePredictor puede introducir degradacion de calidad en la prosodia o en la fidelidad de la voz respecto al checkpoint BF16 original; no se han publicado evaluaciones subjetivas (MOS) que lo cuantifiquen.
- El formato ShuXia es propietario y especifico del autor; la portabilidad a otros runtimes no esta garantizada pese al uso de GGUF.
- No se dispone de informacion sobre sesgos de generacion, riesgo de alucinacion en la pronunciacion o limitaciones de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero exige mantener la atribucion al equipo Qwen de Alibaba Cloud y el aviso de licencia.
- El modelo no ha sido disenado para clonacion de voz sin consentimiento; el uso del codificador de hablante con voces de terceros puede infringir derechos de imagen o voz segun la jurisdiccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validacion comunitaria del empaquetado.
- No se han publicado resultados de benchmarks objetivos ni comparativas con otros sistemas TTS en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/burong/qwen3-tts-0.6b-q8q4-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
