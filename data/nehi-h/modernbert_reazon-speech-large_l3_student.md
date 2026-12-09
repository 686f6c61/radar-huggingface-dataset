# nehi-h/modernbert_reazon-speech-large_L3_student

## Resumen

`nehi-h/modernbert_reazon-speech-large_L3_student` es un modelo de grafema-a-fonema (G2P) para japones disenado especificamente para inferencia en streaming sobre CPU. Lo desarrolla el usuario nehi-h y se deriva por destilacion del modelo profesor `nehi-h/modernbert_reazon-speech-large_L10_teacher`, que a su vez parte de `sbintuitions/modernbert-ja-30m`. Su proposito no es generar texto, sino decidir en tiempo real cuando un fragmento de texto japones ya puede convertirse en fonemas de forma estable, habilitando sintesis de voz (TTS) de baja latencia.

La arquitectura es un encoder ModernBERT reducido a 3 capas con una cabeza de decision de retencion (`needs_hold`) y una cabeza auxiliar de lenguaje que se elimina en la exportacion a ONNX. El resultado es un unico fichero ONNX de 28,52 MB cuantizado a INT8 dinamico, pensado para ejecutarse en un solo hilo de CPU. Es relevante porque demuestra que tareas de G2P con look-ahead adaptativo pueden resolverse con modelos de decenas de megabytes en lugar de depender de analizadores morfologicos pesados o de modelos grandes en GPU.

El modelo se integra en la libreria `stream_jpg2p` (Streaming Japanese G2P with Adaptive Look-ahead Optimization) y esta entrenado sobre el corpus ReazonSpeech large. Su licencia MIT y su formato ONNX lo hacen directamente desplegable en entornos de produccion con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT de 3 capas + cabeza de decision de retencion G2P (`aux_only`); cabeza LM eliminada en inferencia |
| Parametros totales | no disponible (derivado de `sbintuitions/modernbert-ja-30m`, tamano exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (operacion por caracter con `max_prefix_tokens=10` y `num_mask_tokens=3`) |
| Tipos de cuantizacion | INT8 dinamico (MatMul + Embedding INT8 por fila) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8_dynamic.onnx`, 28,52 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo ModernBERT de 3 capas, obtenido por destilacion desde un profesor de 10 capas. Sobre el encoder se anaden dos cabezas: una cabeza de clasificacion de retencion (`needs_hold`) que decide si el prefijo actual es suficiente para emitir fonemas, y una cabeza auxiliar de lenguaje con vocabulario podado de 32.768 tokens que actua como perdida auxiliar de pseudo look-ahead durante el entrenamiento. En la exportacion a ONNX se descarta la cabeza LM (`aux_only`), de modo que en inferencia solo quedan el encoder de 3 capas y las cabezas de clasificacion, cuantizadas a INT8 dinamico.

El entrenamiento se realizo sobre las transcripciones de ReazonSpeech large (2.186.110 enunciados) con muestreo aleatorio en fronteras de caracter, lo que ensena al modelo a decidir con prefijos parciales de texto. Se combinan la perdida de destilacion, la perdida auxiliar de lenguaje y la perdida `needs_hold`. La innovacion principal es el mecanismo de look-ahead adaptativo: en lugar de esperar a una frase completa, el modelo estima en cada caracter si la conversion a fonemas ya es estable, reduciendo la latencia efectiva del pipeline de TTS.

## Capacidades

- Conversion grafema-a-fonema (G2P) para japones en modo streaming, caracter a caracter.
- Decision adaptativa de retencion (`needs_hold`): determina si el prefijo acumulado es suficiente para emitir fonemas o si conviene esperar mas contexto.
- Prediccion de prosodia (etiquetas de acento y limites), evaluada con F1 de prosodia.
- Inferencia en CPU con un solo hilo, sin necesidad de GPU.
- Integracion con `pyopenjtalk-plus` para la generacion de fonemas finales.
- Ejecucion via ONNX Runtime con cuantizacion INT8 dinamica.
- No soporta tool calling, agentes, vision ni audio de entrada; su alcance es exclusivamente G2P.

## Casos de uso

- Sintesis de voz en streaming de baja latencia: el modelo decide en cada caracter si ya puede emitir fonemas, permitiendo que un sistema TTS japones empiece a hablar antes de recibir la frase completa, con un lag efectivo de 0,92 caracteres.
- Lectores de pantalla y accesibilidad: conversion en tiempo real de texto japones a fonemas para narracion, ejecutable en CPU de dispositivos modestos gracias a sus 28,52 MB en INT8.
- Asistentes de voz embebidos: integracion en dispositivos sin GPU (Raspberry Pi, moviles, electrodomesticos) donde un modelo ONNX de un solo hilo es viable.
- Subtitulado y doblaje automatizado: alineacion de fonemas con texto parcial para generar audio sincronizado mientras se recibe la transcripcion.
- Kioscos y sistemas de atencion al cliente por voz: respuesta hablada inmediata en japones sin esperar a la segmentacion morfologica completa de la frase.
- Investigacion en G2P y destilacion: modelo pequeno y reproducible para experimentar con look-ahead adaptativo, cuantizacion INT8 y destilacion de encoders ModernBERT.
- Pipelines de TTS en produccion con restricciones de coste: su licencia MIT y su formato ONNX permiten desplegarlo en contenedores ligeros sin dependencias de frameworks de deep learning pesados.

## Benchmarks y rendimiento

Evaluacion sobre JSUT `basic5000` (4.800 frases, 1 hilo de CPU, `pyopenjtalk-plus` 0.4.1.post10, ONNX Runtime en Apple Silicon M5, `internal_threshold=0.25`):

| Metrica | Valor |
|---|---:|
| Lag efectivo [caracteres] (p95) | 0,92 (3,05) |
| PER [%] (Phoneme Exact [%]) | 1,58 (75,17) |
| F1 de prosodia [%] | 84,23 |
| Tiempo por paso [ms/caracter] | 0,338 |
| Tiempo por paso p95 [ms] | 0,651 |

No se han publicado comparaciones con otros modelos G2P en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para CPU.
- Memoria RAM: el fichero ONNX ocupa 28,52 MB, por lo que el consumo de memoria es minimo (del orden de decenas de MB incluyendo el runtime).
- GPU recomendadas: no aplica; el benchmark se realizo en CPU Apple Silicon M5 con 1 hilo.
- Cabe en cualquier CPU consumer, incluidas arquitecturas ARM y dispositivos embebidos.
- Despliegue mediante ONNX Runtime (libreria `onnxruntime`), a traves de la libreria `stream_jpg2p`.
- Latencia medida: 0,338 ms por caracter de media y 0,651 ms en p95 con un solo hilo, lo que permite procesar mas de 2.900 caracteres por segundo en ese entorno.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| modernbert_reazon-speech-large_L3_student | Encoder ModernBERT 3 capas + cabeza G2P | no disponible | no disponible | MIT | ONNX INT8 |
| modernbert_reazon-speech-large_L10_teacher | Encoder ModernBERT 10 capas + cabeza G2P | no disponible | no disponible | MIT | no disponible |
| sbintuitions/modernbert-ja-30m | Encoder ModernBERT japones (modelo base) | ~30M (segun nombre) | no disponible | MIT | safetensors |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en G2P japones: no genera texto, no responde a instrucciones y no admite otros idiomas.
- Depende de `pyopenjtalk-plus` para la conversion final a fonemas; el modelo solo decide el momento de emision.
- El rendimiento se ha medido con `internal_threshold=0.25`; cambiar este umbral altera el equilibrio entre lag y precision.
- La evaluacion se limita a JSUT `basic5000`; el comportamiento en dominios muy distintos (texto cientifico, nombres propios, jerga) no esta documentado.
- Riesgo de errores en la lectura de kanji ambiguos o compuestos poco frecuentes, inherente a cualquier G2P.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.
- Aunque la licencia del modelo es MIT, el corpus de entrenamiento (ReazonSpeech large) es CDLA-Sharing-1.0 y el de evaluacion (JSUT) es CC-BY-SA-4.0; conviene revisar las obligaciones de atribucion derivadas de los datos.
- El modelo base `sbintuitions/modernbert-ja-30m` es MIT, compatible con uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/nehi-h/modernbert_reazon-speech-large_L3_student
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-30m
- Repositorio de la libreria: https://github.com/i17oonaka-h/stream_jpg2p
- Corpus de evaluacion JSUT: https://huggingface.co/datasets/sarulab-speech/jsut-label
- Modelo profesor: `nehi-h/modernbert_reazon-speech-large_L10_teacher` (referenciado en la model card; URL no proporcionada)
