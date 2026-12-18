# loootai/canary-180m-flash-onnx

## Resumen

`loootai/canary-180m-flash-onnx` es un espejo (mirror) del modelo de reconocimiento automatico del habla NVIDIA Canary 180M Flash en formato ONNX, publicado por el usuario loootai para garantizar la disponibilidad de los ficheros que descarga la herramienta freefall para transcripcion local. No se trata de un modelo nuevo: los pesos son identicos byte a byte a la conversion ONNX realizada por istupakov a partir del modelo original de NVIDIA.

El modelo subyacente, `nvidia/canary-180m-flash`, es un sistema de speech recognition basado en arquitectura NeMo Conformer con decoder AED (Attention Encoder-Decoder) de aproximadamente 180 millones de parametros, disenado para transcripcion de voz rapida y ligera. Su relevancia practica radica en que, al estar convertido a ONNX y cuantizado en int8 en el decoder, puede ejecutarse en CPU y en equipos modestos sin necesidad de GPU dedicada, lo que lo hace adecuado para aplicaciones de transcripcion en local.

El repositorio ocupa 0,6 GB e incluye el encoder en ONNX (unos 497 MB) y el decoder en ONNX con cuantizacion int8 (unos 85 MB), junto con `config.json` y `vocab.txt`. La licencia es CC-BY-4.0, heredada del modelo original de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer AED (Attention Encoder-Decoder) |
| Parametros totales | Aproximadamente 180 millones (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Decoder en int8 ONNX; encoder en ONNX sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder-model.onnx`, `decoder-model.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo base `nvidia/canary-180m-flash` emplea la arquitectura NeMo Conformer AED, un esquema encoder-decoder donde el encoder es un Conformer (convolucion + atencion) que procesa las caracteristicas acusticas y el decoder es un modelo autorregresivo de atencion que genera los tokens de texto. Esta combinacion es habitual en los modelos Canary de NVIDIA para reconocimiento del habla y permite transcripcion end-to-end sin necesidad de un modulo de lenguaje externo.

La informacion disponible en esta ficha no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del espejo solo documenta la procedencia de los ficheros y sus hashes SHA-256. La conversion a ONNX fue realizada por istupakov en la revision `a5a8427ca53ed2a2f3e7ef61b7bb5fe9c77b50cb`, y el decoder se cuantizo a int8 para reducir el tamano y acelerar la inferencia. No se documentan innovaciones tecnicas adicionales en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en local mediante inferencia ONNX.
- Transcripcion de audio a texto con un modelo ligero de aproximadamente 180 millones de parametros.
- Ejecucion en CPU y en equipos sin GPU dedicada gracias a la cuantizacion int8 del decoder.
- Integracion con la herramienta freefall para transcripcion local de audio.
- No se documentan capacidades de vision, audio generativo, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues en la informacion disponible.

## Casos de uso

- Transcripcion local de reuniones y notas de voz: el modelo puede ejecutarse en CPU con ONNX Runtime y convertir grabaciones en texto sin enviar audio a servicios en la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado automatico de videos: al ser un modelo ligero de 180M, puede procesar audio por lotes en un servidor modesto para generar subtitulos en pipelines de postproduccion.
- Integracion en aplicaciones de escritorio: la herramienta freefall descarga estos ficheros para ofrecer dictado por voz en local, y el formato ONNX facilita el empaquetado multiplataforma.
- Procesamiento de llamadas o atencion al cliente: transcripcion de grabaciones almacenadas para analisis posterior, con coste de inferencia bajo al no requerir GPU.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en aplicaciones web o moviles que ejecutan el modelo en el dispositivo.
- Pipelines de datos para investigacion: generacion de transcripciones de corpus de audio en entornos sin acceso a GPU, usando el decoder int8 para reducir el consumo de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye metricas de WER, latencia ni comparativas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el encoder ONNX ocupa unos 497 MB y el decoder int8 unos 85 MB, por lo que el consumo de memoria en CPU ronda los 600-800 MB en funcion del runtime.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de 180M, puede ejecutarse en CPU y, opcionalmente, en GPUs consumer como RTX 3060 o superiores mediante ONNX Runtime con proveedor CUDA.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, aunque su uso previsto es en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), integracion con la herramienta freefall; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loootai/canary-180m-flash-onnx | ~180M | No disponible | ONNX | CC-BY-4.0 | Hugging Face (espejo) |
| nvidia/canary-180m-flash | ~180M | No disponible | No disponible | CC-BY-4.0 | Hugging Face (original) |
| istupakov/canary-180m-flash-onnx | ~180M | No disponible | ONNX | CC-BY-4.0 | Hugging Face (conversion) |

Los tres modelos referenciados corresponden al mismo modelo base; el espejo de loootai no introduce cambios respecto a la conversion de istupakov. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un espejo de ficheros, no un modelo entrenado por el autor del repositorio; cualquier limitacion del modelo original NVIDIA Canary 180M Flash aplica igualmente.
- No se documentan los idiomas soportados ni el comportamiento fuera del idioma de entrenamiento.
- No se dispone de datos sobre sesgos, tasa de alucinacion ni calidad de transcripcion en condiciones de ruido.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario citar a NVIDIA como autor del modelo original y respetar los terminos de la licencia.
- El decoder esta cuantizado a int8, lo que puede introducir una ligera perdida de precision frente al modelo original en punto flotante.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria documentada.
- La fecha de creacion indicada (2026-12-18) debe tratarse con cautela, ya que puede reflejar metadatos del repositorio y no la fecha real de publicacion.

## Enlaces

- Repositorio del espejo: https://huggingface.co/loootai/canary-180m-flash-onnx
- Modelo original de NVIDIA: https://huggingface.co/nvidia/canary-180m-flash
- Conversion ONNX de istupakov: https://huggingface.co/istupakov/canary-180m-flash-onnx
- Herramienta freefall: https://github.com/walidboulanouar/freefall
