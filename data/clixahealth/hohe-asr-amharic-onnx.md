# clixahealth/hohe-asr-amharic-onnx

## Resumen

Hohe ASR Amharic int8 ONNX es una exportación a formato ONNX del modelo de reconocimiento automático de voz `snapwre/hohe-asr-amharic`, cuantizada a int8 mediante cuantización dinámica de los pesos de las operaciones MatMul y Gemm. El modelo original y sus pesos son obra de los autores de `snapwre/hohe-asr-amharic`; este repositorio, publicado por clixahealth, únicamente cambia el formato de fichero y la precisión numérica. Está pensado para ejecutarse en CPU con ONNX Runtime y constituye el motor de voz amárico offline de la aplicación de escritorio Hakim Click.

Se trata de un modelo CTC (Connectionist Temporal Classification) para amárico (`am`), con decodificación greedy y sin modelo de lenguaje n-gram incluido. La entrada son características idénticas a las de `SeamlessM4TFeatureExtractor`: audio mono a 16 kHz, filtro log-mel Kaldi de 80 bins (ventana de 25 ms, salto de 10 ms), normalizado por bin y con cada dos tramas apiladas en 160 valores.

Su relevancia radica en que ofrece una alternativa ligera y ejecutable en CPU para transcripción de amárico sin depender de GPU ni de servicios en la nube, con una pérdida de precisión de aproximadamente un punto de WER respecto al modelo original según la model card. El repositorio ocupa 0,9 GB y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (reconocimiento automatico de voz), exportada a ONNX (opset 17) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de voz; entrada por tramas de audio) |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de pesos MatMul y Gemm) |
| Idiomas soportados | am (amharico) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (`model.int8.onnx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo original `snapwre/hohe-asr-amharic`, del cual esta ficha no dispone de detalles de entrenamiento en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF/DPO, etc.). Lo que si se conoce es el proceso de transformacion: se exporto el checkpoint de Transformers a ONNX con opset 17 y se cuantizaron los pesos a int8 con `onnxruntime.quantization.quantize_dynamic`, afectando a las operaciones MatMul y Gemm.

La innovacion practica de esta version es la eliminacion del modelo de lenguaje n-gram presente en el original: la decodificacion se realiza con CTC greedy. Esto reduce el tamano y las dependencias, a costa de renunciar al rescoring linguistico. La entrada mantiene el preprocesado de `SeamlessM4TFeatureExtractor` (log-mel de 80 bins, apilado de dos tramas en 160 valores), y la red expone `input_features` [batch, frames, 160] y una salida `logits`.

## Capacidades

- Reconocimiento automatico de voz (transcripcion) en amharico.
- Decodificacion CTC greedy, sin modelo de lenguaje externo.
- Ejecucion en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Procesamiento offline (motor de la app de escritorio Hakim Click).
- Entrada de audio mono a 16 kHz con preprocesado log-mel Kaldi.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje generativo).
- No dispone de capacidades de vision ni audio mas alla de la transcripcion.
- Capacidad multilingue limitada al amharico.

## Casos de uso

- Transcripcion offline en aplicaciones de escritorio: el modelo se integra en la app Hakim Click como motor de voz local, sin conexion a internet, aprovechando su ejecucion en CPU con ONNX Runtime.
- Dictado de notas en amharico: un usuario puede convertir voz a texto en un editor o bloc de notas sin enviar audio a la nube, lo que resulta adecuado por su caracter offline y su tamano contenido (0,9 GB).
- Subtitulado de grabaciones en amharico: procesamiento por lotes de ficheros de audio a 16 kHz para generar transcripciones, usando la API de ONNX Runtime en un pipeline de CPU.
- Accesibilidad para hablantes de amharico: conversion de voz a texto para personas con movilidad reducida o como apoyo a la lectura, ejecutandose en equipos sin GPU.
- Investigacion en ASR de bajos recursos: sirve como referencia cuantizada para comparar el impacto de int8 frente al modelo original en tareas de amharico.
- Despliegue en entornos con recursos limitados: al no requerir GPU ni modelo de lenguaje, puede ejecutarse en portatiles y estaciones de trabajo modestas para transcripcion puntual.
- Preprocesado de corpus de voz: generacion de transcripciones preliminares que luego se revisan manualmente, aprovechando la decodificacion greedy como primera pasada.

## Benchmarks y rendimiento

La model card indica que, sobre 30 clips de prueba publicos en amharico, el fichero int8 obtiene un WER dentro de aproximadamente un punto respecto al modelo original con decodificacion greedy. No se proporcionan cifras absolutas de WER ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K no aplican a un modelo ASR).

| Metrica | Resultado |
|---|---|
| WER en 30 clips publicos de amharico | dentro de ~1 punto del modelo original (greedy) |
| Valores absolutos de WER | no disponible |
| Benchmarks estandar de ASR (p. ej. Common Voice) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para CPU con ONNX Runtime.
- GPU recomendadas: no necesarias; no se documenta uso de GPU.
- Cabe en GPU de consumo: irrelevante para el caso de uso previsto (CPU); el repositorio ocupa 0,9 GB.
- Opciones de despliegue: ONNX Runtime (CPU), con entrada `input_features` [batch, frames, 160] y salida `logits`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clixahealth/hohe-asr-amharic-onnx | no disponible | no aplica (ASR) | WER ~1 punto peor que el original (greedy) | cc-by-4.0 | Hugging Face (ONNX int8) |
| snapwre/hohe-asr-amharic | no disponible | no aplica (ASR) | referencia original con modelo n-gram | cc-by-4.0 | Hugging Face (Transformers) |
| Alternativas ASR para amharico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta amharico (`am`); no es multilingue.
- Al eliminar el modelo de lenguaje n-gram, la decodificacion es greedy CTC, lo que puede aumentar errores en palabras ambiguas o poco frecuentes.
- La evaluacion de precision se basa en solo 30 clips publicos; es una muestra reducida y no representa necesariamente el rendimiento en dominios diversos.
- Riesgo de alucinacion o transcripciones incorrectas inherente a los modelos ASR, especialmente con ruido de fondo o acentos no representados en el entrenamiento.
- No se documentan sesgos especificos en la model card; se desconoce la composicion del dataset original.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es obligatorio citar y acreditar el modelo original `snapwre/hohe-asr-amharic`.
- No incluye modelo de lenguaje, por lo que no debe esperarse correccion ortografica o linguistica posterior.
- El SHA-256 del fichero `model.int8.onnx` es `abb4bea425e34ee676f866eb9a50490a9e97801c064a70d55b11fe598c629cdb`; conviene verificarlo tras la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clixahealth/hohe-asr-amharic-onnx
- Modelo base original: https://huggingface.co/snapwre/hohe-asr-amharic
- Repositorio de cuantizacion ONNX Runtime: no disponible en la informacion proporcionada
- Paper o blog del modelo original: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
