# AUXOUT-TEAM/parakeet-ultra-gguf

## Resumen

AUXOUT-TEAM/parakeet-ultra-gguf es un espejo (mirror) del fichero `parakeet-ultra-q8_0.gguf` publicado originalmente por cstr en el repositorio cstr/parakeet-ultra-GGUF, que a su vez es una conversion a formato GGUF con cuantizacion q8_0 del modelo original moondream/parakeet-ultra. No se trata, por tanto, de un modelo entrenado por AUXOUT-TEAM, sino de una redistribucion byte a byte de un artefacto ya convertido, sin modificaciones, destinada a que la aplicacion Biny pueda descargar un fichero fijo y verificado y ejecutarlo con CrispASR.

El modelo subyacente es un sistema de reconocimiento automatico del habla (ASR) basado en arquitectura TDT (Token-and-Duration Transducer), una variante de los transductores RNN que predice de forma conjunta tokens y duraciones para acelerar la decodificacion. Con 627.115.158 parametros (aproximadamente 627 millones), se situa en la gama media de los modelos ASR y esta pensado para transcripcion de audio en entornos donde el despliegue local y el formato GGUF son prioritarios.

Su relevancia es practica: ofrece un artefacto ASR cuantizado, con hash SHA-256 publicado para verificacion de integridad, que puede ejecutarse mediante CrispASR sin depender de frameworks de inferencia pesados. La licencia CC BY 4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), segun etiquetas del modelo |
| Parametros totales | 627.115.158 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (q8_0); modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transductor TDT, segun la etiqueta `tdt` de la model card. Los transductores TDT combinan un encoder acustico con un predictor y una cabeza conjunta que emite simultaneamente el token siguiente y su duracion, lo que permite saltos de emision no uniformes y reduce el coste de decodificacion frente a transductores clasicos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

El artefacto de este repositorio no incorpora entrenamiento adicional: es una conversion GGUF q8_0 realizada por cstr (CrispASR) a partir de moondream/parakeet-ultra, redistribuida sin cambios por AUXOUT-TEAM. El unico dato tecnico verificable aportado es el SHA-256 del fichero (`ebf1186c3dc7e77f71877a5380a73e39d5c0aaf5cb55e65e56b077b1b2aacef1`), que garantiza la integridad de la descarga.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto), segun el pipeline `automatic-speech-recognition`.
- Decodificacion TDT con emision conjunta de tokens y duraciones.
- Ejecucion local mediante CrispASR sobre el fichero GGUF.
- Verificacion de integridad mediante SHA-256 publicado.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio mas alla de ASR): no disponible.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo ASR puede convertir audio a texto sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de video en pipelines automatizados: al ejecutarse sobre GGUF con CrispASR, puede integrarse en scripts de postproduccion que generen subtitulos a partir de pistas de audio.
- Dictado en aplicaciones de escritorio: la aplicacion Biny ya lo utiliza como fichero fijo verificado, lo que demuestra su idoneidad para dictado integrado en cliente.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de grabaciones para construir indices de texto consultables.
- Accesibilidad: generacion de transcripciones para contenido audiovisual destinado a personas con discapacidad auditiva.
- Analisis de llamadas de atencion al cliente: conversion de grabaciones a texto para su posterior procesamiento de calidad o cumplimiento.
- Prototipado de asistentes de voz: uso como componente ASR en una cadena de voz a texto previa a un LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero q8_0 ocupa aproximadamente 0,7 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo; no se dispone de cifras oficiales de VRAM adicional para buffers.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre es suficiente en la practica; no se han publicado recomendaciones oficiales.
- Cabe en GPU de consumo: si, dado el tamano del fichero (0,7 GB) y los 627 millones de parametros.
- Opciones de despliegue: CrispASR (soporte declarado); otros runners GGUF no estan confirmados para esta arquitectura TDT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AUXOUT-TEAM/parakeet-ultra-gguf | 627 M | no disponible | GGUF q8_0 | CC BY 4.0 | Espejo de cstr/parakeet-ultra-GGUF |
| moondream/parakeet-ultra | no disponible | no disponible | safetensors | CC BY 4.0 | Modelo original del que deriva |
| cstr/parakeet-ultra-GGUF | no disponible | no disponible | GGUF | CC BY 4.0 | Conversion original q8_0 |

No se dispone de datos de rendimiento comparativo con otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo original: es una redistribucion sin cambios de un fichero GGUF de terceros; cualquier problema de calidad debe atribuirse al modelo base o a la conversion original.
- No se declaran idiomas soportados, por lo que no puede asumirse cobertura multilingue.
- No hay informacion sobre sesgos, tasas de alucinacion ni robustez ante ruido o acentos.
- La licencia CC BY 4.0 exige atribucion al autor original (moondream) y al conversor (cstr) en usos derivados, incluido el comercial.
- Solo se publica una cuantizacion (q8_0); no hay variantes mas ligeras para entornos muy restringidos.
- El soporte de ejecucion esta ligado a CrispASR; la compatibilidad con otras herramientas GGUF no esta confirmada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AUXOUT-TEAM/parakeet-ultra-gguf
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Conversion GGUF original: https://huggingface.co/cstr/parakeet-ultra-GGUF
- CrispASR (repositorio): https://github.com/CrispStrobe/CrispASR
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
