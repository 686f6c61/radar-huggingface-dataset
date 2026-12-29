# dio0111/cohere-transcribe-2.0-nano-fp16-onnx

## Resumen

`dio0111/cohere-transcribe-2.0-nano-fp16-onnx` es una redistribucion en ONNX FP16 del modelo de reconocimiento automatico del habla Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere y Cohere Labs. El modelo base es una arquitectura secuencia-a-secuencia (codificador-decoder) de tipo transformer disenada para transcripcion de audio multilingue con marcas de tiempo a nivel de palabra y capacidad de alineamiento forzado (forced alignment). El autor, dio0111, ha convertido a FP16 los grafos ONNX generados por la comunidad onnx-community para su uso con el runtime Heard en inferencia local con ONNX Runtime.

Su relevancia practica radica en que ofrece una version de 0,9 GB lista para ejecutarse en ONNX Runtime con soporte nativo de timestamps por palabra, sin depender de PyTorch. El repositorio cubre 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh) y se publica bajo licencia Apache 2.0, lo que facilita la integracion en productos comerciales.

Los datos detallados de arquitectura interna y de entrenamiento del modelo original no se han incluido en la informacion disponible; esta ficha se limita a lo reproducible a partir de los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador-decoder para ASR (audio a texto) |
| Parametros totales | No disponible (tamano de pesos FP16: ~0,9 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (ONNX); el modelo base puede cuantizarse a otros formatos, no detallado aqui |
| Idiomas soportados | 14: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos FP16 con `.onnx_data` externos) |

Archivos del repositorio:

| Archivo | Tamano (bytes) |
|---|---|
| `encoder_model_fp16.onnx` | 911.541 |
| `encoder_model_fp16.onnx_data` | 743.999.722 |
| `decoder_model_merged_fp16.onnx` | 229.428 |
| `decoder_model_merged_fp16.onnx_data` | 201.353.216 |
| `tokenizer.json` | 1.816.684 |
| `alignment_tokenizer.json` | 1.640.211 |

## Arquitectura y entrenamiento

El modelo sigue un esquema codificador-decoder: el codificador procesa la representacion acustica y el decodificador genera secuencias de texto, con un tokenizador adicional (`alignment_tokenizer.json`) dedicado a la alineamiento forzado y a la produccion de marcas de tiempo a nivel de palabra. Esta compilacion proporciona los grafos en formato ONNX con pesos en FP16 (`encoder_model_fp16` y `decoder_model_merged_fp16`), lo que reduce el uso de memoria y permite ejecucion en ONNX Runtime sin dependencias de PyTorch.

El autor aplica solo la conversion a FP16 sobre la conversion previa de onnx-community (revision `772ddbc4c50b683b944afd58dc48e1bbc9040797`); los tokenizadores se copian sin cambios. No se ha detallado en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni tecnicas de alineamiento (RLHF/DPO) del modelo original; el informe tecnico citado es la referencia para esos detalles.

## Capacidades

- Reconocimiento automatico del habla en 14 idiomas.
- Transcripcion de audio a texto con marcas de tiempo por palabra.
- Alineamiento forzado (forced alignment) entre audio y transcripcion.
- Ejecucion local en ONNX Runtime en FP16.
- Independencia de PyTorch para despliegue embebido (uso con Heard).
- No se ha informado de soporte de vision, audio multimodal, tool calling ni capacidades de agente; limitese a las funciones de ASR y timestamps.

## Casos de uso

- Transcripcion de reuniones: el modelo procesa audio y devuelve texto con timestamps por palabra, lo que permite generar actas con referencias temporales para busqueda y navegacion.
- Subtitulado automatico: los timestamps por palabra permiten construir subtitulos alineados con el habla en aplicaciones de video o streaming.
- Alineamiento forzado en archivacion: dado un audio y su transcripcion existente, `alignment_tokenizer.json` facilita ajustar los tiempos de cada palabra para indexar contenido de archivo.
- Asistentes de voz en movil o escritorio: la version ONNX FP16 de 0,9 GB puede embeberse en aplicaciones locales con ONNX Runtime, evitando enviar audio a la nube.
- Generacion de actas y resumenes multilingues: con 14 idiomas soportados, se puede transcribir contenido en espanol, frances, aleman, arabe, etc., y pasar el texto a un pipeline de resumen.
- Busqueda de contenido audiovisual: los timestamps por palabra habilitan la localizacion de terminos exactos en grabaciones largas, util en archivos de medios, podcasts y formacion.
- Accesibilidad: conversion de audio a texto con sincronizacion para lectores de subtitulos en tiempo real o diferido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~0,9 GB para pesos FP16; anadir el overhead de activaciones y estado del decodificador y del runtime (no cuantificado en la informacion).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no se dispone de recomendaciones concretas verificadas para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, con FP16 en GPUs modernas y en CPU con ONNX Runtime en la mayoria de equipos.
- Opciones de despliegue: ONNX Runtime (objetivo declarado), Heard; no se ha detallado si hay soporte de vLLM, llama.cpp, Ollama o TGI para esta variante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (este repo, ONNX FP16) | No disponible (~0,9 GB FP16) | No disponible | 14 | Apache 2.0 | ONNX FP16 |
| Cohere Transcribe 2.0 Nano (base) | No disponible | No disponible | 14 | Apache 2.0 | PyTorch/safetensors |
| onnx-community/cohere-transcribe-2.0-nano-ONNX | No disponible | No disponible | 14 | Apache 2.0 | ONNX (pre-FP16) |

No se han identificado en la informacion disponible otros modelos ASR comparables para una comparativa cuantitativa; los datos de rendimiento y de contexto no se han publicado.

## Limitaciones y advertencias

- Es una redistribucion comunitaria: no esta respaldada ni afiliada a Cohere, Cohere Labs ni onnx-community.
- El repositorio se creo el 2026-12-29, tiene 0 descargas y 0 likes; no hay evidencia aun de validacion por terceros.
- La informacion sobre arquitectura, datos de entrenamiento y rendimiento del modelo original no esta detallada; hay que remitirse al informe tecnico de Cohere.
- Los timestamps por palabra dependen del tokenizador de alineamiento y del pipeline de ONNX Runtime usado por Heard; un uso incorrecto puede degradar la precision temporal.
- Riesgo de alucinacion en transcripciones con audio de baja calidad, ruido o acentos no representados; no se dispone de tasas medidas.
- Las limitaciones por idioma no estan documentadas para esta variante; la cobertura es de 14 idiomas, y el comportamiento fuera de ellos no esta garantizado.
- La licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y redistribucion; no hay `NOTICE` en los repositorios upstream.
- La precision FP16 puede introducir pequenas diferencias numericas frente a FP32; no se ha cuantificado el impacto en la transcripcion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dio0111/cohere-transcribe-2.0-nano-fp16-onnx
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversion ONNX upstream: https://huggingface.co/onnx-community/cohere-transcribe-2.0-nano-ONNX
- Revision upstream citada: `772ddbc4c50b683b944afd58dc48e1bbc9040797`
- Informe tecnico: https://cohere.com/research/papers/cohere-transcribe-2-0-robust-speech-recognition-with-timestamps-2026-12-07
- Licencia: https://huggingface.co/dio0111/cohere-transcribe-2.0-nano-fp16-onnx/blob/main/LICENSE
