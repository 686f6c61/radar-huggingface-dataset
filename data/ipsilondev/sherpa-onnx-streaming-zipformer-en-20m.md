# ipsilondev/sherpa-onnx-streaming-zipformer-en-20M

## Resumen

El modelo `ipsilondev/sherpa-onnx-streaming-zipformer-en-20M` es un espejo (mirror) de un modelo de reconocimiento automatico del habla (ASR) en ingles, exportado al formato ONNX para su uso con la libreria sherpa-onnx. Se trata de un transductor Zipformer de aproximadamente 20 millones de parametros, entrenado originalmente con la receta `pruned_transducer_stateless7_streaming` del proyecto icefall sobre datos de LibriSpeech. El autor del espejo, ipsilondev, lo publica para uso en dispositivos Android dentro de sus aplicaciones, sin modificar los ficheros originales.

El modelo resuelve el problema de transcripcion de voz en streaming (reconocimiento incremental, a medida que llega el audio) con un coste computacional muy bajo, lo que lo hace adecuado para inferencia en el propio dispositivo (on-device). La relevancia actual radica en que permite ASR en tiempo real sin conexion a la nube, con un encoder de solo 42,8 MB en cuantizacion int8.

El repositorio contiene unicamente las variantes int8 de encoder, decoder y joiner, mas el fichero `tokens.txt`. No incluye los pesos fp32 originales. La arquitectura es un transductor (encoder-decoder-joiner) con encoder Zipformer, y el modelo base declarado es `csukuangfj/sherpa-onnx-streaming-zipformer-en-20M-2023-02-17`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor Zipformer (encoder-decoder-joiner), entrenado con icefall `pruned_transducer_stateless7_streaming` |
| Parametros totales | Aproximadamente 20M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming; decode-chunk-len 32 en la exportacion) |
| Tipos de cuantizacion | int8 (unica variante incluida en este espejo) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder, decoder y joiner en int8) + `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un transductor Zipformer, una variante de arquitectura transformer con atencion eficiente disenada para ASR. El flujo consta de tres componentes exportados por separado a ONNX: encoder (`encoder-epoch-99-avg-1.int8.onnx`, 42,8 MB), decoder (`decoder-epoch-99-avg-1.int8.onnx`, 539 KB) y joiner (`joiner-epoch-99-avg-1.int8.onnx`, 259 KB). La exportacion se realizo con la receta de icefall `pruned_transducer_stateless7_streaming/export-onnx.py`, en la epoca 99 con media 1 y `decode-chunk-len` de 32.

Los datos de entrenamiento no se describen en la model card del espejo; esta remite al repositorio fuente `desh2608/icefall-asr-librispeech-pruned-transducer-stateless7-streaming-small`, que corresponde a LibriSpeech (audio de audiolibros en ingles, licencia CC BY 4.0, openslr.org/12). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion exacta del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en ASR). La innovacion tecnica principal es el propio diseno Zipformer orientado a streaming con bajo coste computacional.

## Capacidades

- Reconocimiento automatico del habla en ingles en modo streaming (transcripcion incremental).
- Transcripcion de audio de audiolibros y habla leida en ingles (dominio de LibriSpeech).
- Inferencia on-device mediante sherpa-onnx y ONNX Runtime.
- Funcionamiento en Android y otras plataformas soportadas por sherpa-onnx.
- No incluye soporte de tool calling ni function calling (no aplicable a ASR).
- No incluye capacidades de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada exclusivamente al ingles.
- No dispone de vision, audio generativo ni modo de pensamiento.

## Casos de uso

- Dictado por voz en aplicaciones Android: el modelo transcribe en streaming el audio del microfono con un encoder int8 de 42,8 MB, adecuado para ejecucion local sin conexion.
- Subtitulado en tiempo real de audio en ingles: la naturaleza streaming permite mostrar transcripciones parciales mientras se reproduce el audio.
- Asistentes de voz offline: integracion en apps que necesitan reconocimiento de comandos o dictado sin enviar audio a la nube, reduciendo latencia y preservando privacidad.
- Transcripcion de notas de voz: procesado local de grabaciones de audio en ingles con bajo consumo de recursos.
- Accesibilidad: conversion de voz a texto en ingles para personas con discapacidad auditiva en dispositivos moviles.
- Prototipado rapido de pipelines ASR: al estar en ONNX y sherpa-onnx, permite validar flujos de reconocimiento en entornos con recursos limitados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; el encoder int8 ocupa 42,8 MB, el decoder 539 KB y el joiner 259 KB, por lo que la huella de memoria es de decenas de MB.
- GPU recomendadas: no requiere GPU; disenado para CPU y dispositivos moviles. Puede ejecutarse en cualquier CPU moderna.
- Cabe en GPU consumer y en dispositivos moviles (Android) sin problema.
- Opciones de despliegue: sherpa-onnx con ONNX Runtime (Android, iOS, Linux, etc.); no se mencionan otros runtimes en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| ipsilondev/sherpa-onnx-streaming-zipformer-en-20M | ~20M | streaming | en | Apache 2.0 | ONNX (int8) |
| csukuangfj/sherpa-onnx-streaming-zipformer-en-20M-2023-02-17 | ~20M | streaming | en | Apache 2.0 | ONNX (fp32 e int8) |
| desh2608/icefall-asr-librispeech-pruned-transducer-stateless7-streaming-small | ~20M | streaming | en | Apache 2.0 | checkpoint icefall |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no es util para otros idiomas.
- Entrenado sobre LibriSpeech (habla leida de audiolibros); el rendimiento puede degradarse en habla espontanea, acentos marcados o ruido de fondo.
- Riesgo de errores de transcripcion y alucinacion de texto en segmentos de audio ambiguos o de baja calidad.
- El espejo solo incluye variantes int8; no contiene los pesos fp32 originales, lo que limita ajustes finos o comparaciones de precision.
- Licencia Apache 2.0 permite uso comercial, pero el autor del espejo no aporta garantias adicionales; el repositorio upstream no incluye fichero LICENSE o NOTICE propio.
- Los ficheros se publican sin modificaciones; cualquier problema de calidad proviene del modelo upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria documentada.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/ipsilondev/sherpa-onnx-streaming-zipformer-en-20M
- Modelo upstream: https://huggingface.co/csukuangfj/sherpa-onnx-streaming-zipformer-en-20M-2023-02-17
- Repositorio fuente del modelo: https://huggingface.co/desh2608/icefall-asr-librispeech-pruned-transducer-stateless7-streaming-small
- Pull request de icefall: https://github.com/k2-fsa/icefall/pull/903
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- LibriSpeech: https://www.openslr.org/12
