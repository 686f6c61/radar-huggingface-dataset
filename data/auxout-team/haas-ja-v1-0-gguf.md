# AUXOUT-TEAM/haas-ja-v1.0-gguf

## Resumen

AUXOUT-TEAM/haas-ja-v1.0-gguf es un espejo (mirror) sin modificaciones del fichero `haas-ja-v1.0-q8_0.gguf`, que a su vez es una conversion a formato GGUF (cuantizacion q8_0) del modelo original third-intelligence/Haas-ja-v1.0. No se trata de un modelo nuevo ni de un reentrenamiento: el autor declara explicitamente que el contenido del fichero no ha sido alterado y que se publica para que la aplicacion Biny pueda descargar un fichero fijo y verificado, ejecutable con el motor CrispASR.

El modelo subyacente es un sistema de reconocimiento automatico del habla (ASR) especializado en japones, basado en arquitectura TDT (Token-and-Duration Transducer), una variante de los transductores RNN-T que predice de forma conjunta tokens y duraciones para acelerar la decodificacion. Con 615.896.096 parametros (unos 616 millones), se situa en la gama media de los modelos ASR y esta pensado para transcripcion de audio en japones en entornos donde se prefiere inferencia local y ligera.

Su relevancia practica es doble: por un lado, ofrece una ruta de despliegue en CPU y GPU de consumo mediante GGUF y CrispASR; por otro, la licencia Apache 2.0 facilita su integracion en productos comerciales. El repo ocupa aproximadamente 0,7 GB, coherente con un unico fichero q8_0 de unos 616 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), variante de transductor RNN-T para ASR |
| Parametros totales | 615.896.096 (unos 616 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo ASR; la ventana depende del audio de entrada y del motor) |
| Tipos de cuantizacion | q8_0 (unico fichero publicado en este repo) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `haas-ja-v1.0-q8_0.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es TDT (Token-and-Duration Transducer), una evolucion del transductor RNN-T en la que el modelo predice simultaneamente el token de salida y su duracion, lo que reduce el numero de pasos de decodificacion y mejora la eficiencia frente a los transductores clasicos. Es una arquitectura de tipo encoder-decoder con alineamiento monotono, adecuada para transcripcion de voz en streaming y en lote. El modelo original procede de third-intelligence/Haas-ja-v1.0 y esta especializado en japones.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el uso de RLHF/DPO ni innovaciones adicionales mas alla de la propia arquitectura TDT. El fichero publicado en este repositorio es una conversion q8_0 realizada por cstr (CrispASR) a partir del modelo original, sin cambios posteriores por parte de AUXOUT-TEAM.

## Capacidades

- Reconocimiento automatico del habla (ASR) en japones: transcripcion de audio a texto.
- Decodificacion eficiente gracias a la prediccion conjunta de token y duracion propia de TDT.
- Ejecucion local mediante el motor CrispASR sobre pesos GGUF q8_0.
- Integracion en aplicaciones de escritorio o moviles que descarguen un fichero fijo y verificado (caso de la app Biny).
- No se documentan capacidades de tool calling, agentes, vision, audio generation ni modo de razonamiento explicito.
- Capacidad multilingue limitada al japones segun los metadatos del modelo.

## Casos de uso

- Transcripcion de reuniones en japones: el modelo convierte grabaciones de voz en texto para actas y resumenes, con inferencia local que evita enviar audio a servicios externos.
- Subtitulado de contenido audiovisual japones: generacion de subtitulos a partir de la pista de audio, aprovechando la decodificacion TDT para procesar lotes de forma eficiente.
- Asistentes de voz embebidos: integracion en aplicaciones de escritorio o moviles que necesiten dictado en japones sin conexion, usando el fichero GGUF con CrispASR.
- Atencion al cliente con transcripcion: conversion de llamadas o mensajes de voz japoneses a texto para su analisis posterior en sistemas CRM.
- Investigacion en ASR: modelo de referencia ligero (616 M de parametros) para experimentos de transcripcion en japones y comparacion de tecnicas TDT frente a RNN-T clasico.
- Pipelines de accesibilidad: generacion de transcripciones en tiempo real para personas con discapacidad auditiva en entornos de habla japonesa.
- Archivado y busqueda de audio: indexacion de grabaciones historicas en japones mediante transcripcion previa a la busqueda por texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero q8_0 ocupa aproximadamente 0,7 GB; en inferencia se necesita espacio adicional para el encoder, el decodificador y buffers de audio, por lo que se recomienda al menos 1-2 GB de memoria libre.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; tarjetas de consumo como GTX 1650, RTX 3050, RTX 4060 o superiores son suficientes. Para lotes grandes, A100 o H100 aportan margen pero no son necesarias.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna e incluso CPU sola.
- Opciones de despliegue: CrispASR (motor indicado por el autor); no se documentan otras rutas como vLLM, llama.cpp o TGI para este modelo ASR.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (ASR japones con arquitectura TDT) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en japones; no se garantiza su funcionamiento en otros idiomas.
- Al ser un espejo de un fichero GGUF, cualquier limitacion del modelo original (calidad de transcripcion, sesgos del corpus de entrenamiento) se hereda sin cambios.
- Riesgo de errores de transcripcion en audio con ruido, acentos marcados o vocabulario tecnico no cubierto por el entrenamiento; no se dispone de datos sobre tasas de error (WER/CER).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar los avisos de atribucion al modelo original (third-intelligence) y a la conversion (cstr/CrispASR).
- No se documentan limitaciones de contexto ni de duracion maxima de audio; conviene validar el comportamiento con ficheros largos antes de usarlo en produccion.
- El repositorio es un mirror sin cambios; si el modelo original se actualiza, este fichero no lo refleja automaticamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AUXOUT-TEAM/haas-ja-v1.0-gguf
- Modelo original: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Conversion GGUF original: https://huggingface.co/cstr/Haas-ja-v1.0-GGUF
- Motor CrispASR: https://github.com/CrispStrobe/CrispASR
