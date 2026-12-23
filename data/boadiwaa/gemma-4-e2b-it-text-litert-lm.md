# Boadiwaa/gemma-4-E2B-it-text-litert-lm

## Resumen

`Boadiwaa/gemma-4-E2B-it-text-litert-lm` es una copia derivada de `google/gemma-4-E2B-it` en formato LiteRT-LM, recortada para uso exclusivamente de texto en dispositivos Android. El autor (Boadiwaa) la creo para Decode My Labs, una aplicacion Android que explica resultados de laboratorio en el propio telefono. El archivo resultante, `gemma-4-E2B-it-text.litertlm`, ocupa 2.211.357.552 bytes frente a los 2.583.085.056 bytes del archivo original de Google, es decir, unos 372 MB menos.

La modificacion no implica reentrenamiento ni recuantizacion: se eliminan el codificador y adaptador de vision, el codificador y adaptador de audio, los marcadores de fin de imagen y fin de audio, y el drafter de prediccion multi-token empleado para decodificacion especulativa. El tokenizador, las tablas de embeddings y el modelo de texto se copian tal cual y el archivo se desempaqueta y reempaqueta con `litert-lm` 0.20.1.

Su relevancia es practica: permite reducir el peso de la aplicacion en Android descartando modalidades no usadas, manteniendo el comportamiento del modelo de texto subyacente. No obstante, la verificacion publicada es limitada (99 prompts sobre explicaciones de analiticas en CPU), por lo que el resto de capacidades del modelo base heredan el comportamiento de Gemma 4 E2B-it sin validacion adicional en este formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de `google/gemma-4-E2B-it`; el autor no detalla la arquitectura interna) |
| Parametros totales | no disponible (el identificador "E2B" sugiere aproximadamente 2.000 millones de parametros efectivos, dato no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no se ha probado con contextos largos) |
| Tipos de cuantizacion | no disponible (los pesos se copian del archivo de LiteRT-LM sin recuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), archivo `gemma-4-E2B-it-text.litertlm` |
| Tamano del archivo | 2.211.357.552 bytes (2,2 GB) |
| SHA-256 | `9eceb390a7360ef1a14d8ea4147e2e07dc94a6a9c7ca84cab5a0c49b0d6629d4` |
| MD5 | `327df4883d928cd009a4deaca72a519f` |
| Modelo base | `google/gemma-4-E2B-it` |
| Origen | `litert-community/gemma-4-E2B-it-litert-lm`, revision `7fa1d78473894f7e736a21d920c3aa80f950c0db` |
| Libreria | litert-lm (0.20.1 para empaquetado) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es una copia modificada del archivo LiteRT-LM publicado por la comunidad para `google/gemma-4-E2B-it`. No hay entrenamiento adicional, ajuste fino ni recuantizacion: el tokenizador, las tablas de embeddings y el modelo de texto se copian literalmente del archivo fuente y se vuelven a empaquetar con `litert-lm` 0.20.1. Las modificaciones son eliminaciones de componentes: el codificador y adaptador de vision, el codificador y adaptador de audio, los marcadores de fin de imagen y fin de audio, y el drafter de prediccion multi-token usado para decodificacion especulativa.

El archivo fuente tenia SHA-256 `ab7838cdfc8f77e54d8ca45eadceb20452d9f01e4bfade03e5dce27911b27e42` y 2.583.085.056 bytes; el archivo resultante tiene SHA-256 `9eceb390a7360ef1a14d8ea4147e2e07dc94a6a9c7ca84cab5a0c49b0d6629d4` y 2.211.357.552 bytes. La arquitectura interna (tipo de transformer, atencion, datos de entrenamiento, uso de RLHF o DPO) no se describe en la informacion proporcionada; se hereda la del modelo base de Google.

## Capacidades

- Generacion de texto en el dispositivo (on-device), orientada a Android mediante LiteRT-LM.
- Explicacion en lenguaje sencillo de resultados de laboratorio, caso de uso para el que fue creado (Decode My Labs).
- Hereda las capacidades de texto de Gemma 4 E2B-it, aunque no se han verificado en esta copia mas alla de 99 prompts de explicacion de analiticas.
- Sin soporte de vision: el codificador y adaptador de imagen fueron eliminados.
- Sin soporte de audio: el codificador y adaptador de audio fueron eliminados.
- Sin decodificacion especulativa: el drafter de prediccion multi-token fue eliminado.
- Tool calling y function calling: no probado en esta copia.
- Razonamiento multi-paso y agentes: no probado en esta copia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Explicacion de analiticas en una app Android: el modelo recibe el texto de un resultado de laboratorio y devuelve una explicacion en lenguaje sencillo, ejecutandose en CPU del telefono con LiteRT-LM. Es el proposito original de la copia (Decode My Labs) y se ha validado con 99 prompts de este tipo.
- Aplicaciones Android solo texto que quieran reducir el tamano del APK o del paquete de modelo: al eliminar vision, audio y el drafter, el archivo baja de 2,58 GB a 2,21 GB, unos 372 MB menos, utiles en descargas moviles.
- Asistentes de texto off-line en el dispositivo: el modelo puede cargarse y responder en LiteRT-LM 0.10.1 y 0.20.1 en CPU, lo que permite escenarios sin conectividad.
- Chat de texto embebido en apps de salud, bienestar o educacion: el modelo hereda el comportamiento de Gemma 4 E2B-it, aunque la app debe implementar sus propias comprobaciones sobre lo que se muestra al usuario.
- Prototipado rapido en Android con LiteRT-LM: util para desarrolladores que quieran integrar un modelo de ~2 GB sin las dependencias de vision y audio.
- Generacion de resumenes o explicaciones de texto corto en el dispositivo: el autor solo ha probado prompts de explicacion de analiticas, pero el modelo de texto subyacente es el mismo que el de Gemma 4 E2B-it.
- Escenarios con requisitos estrictos de privacidad: al ejecutarse en el telefono, los datos de texto no salen del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica verificacion publicada es una prueba de equivalencia: 99 prompts que piden una explicacion en lenguaje sencillo de un resultado de laboratorio, ejecutados en CPU con LiteRT-LM 0.20.1 y tomando siempre el token mas probable, produjeron respuestas identicas a las del archivo de Google. Tambien se comprobo que el archivo carga y responde en LiteRT-LM 0.10.1 en CPU.

No se han probado: GPU, NPU, decodificacion especulativa (eliminada), tool calling, contextos largos ni otros tipos de prompt.

## Requisitos de hardware

- VRAM estimada: no disponible. El archivo pesa 2,2 GB; en ejecucion en CPU no se ha publicado el consumo de memoria ni de VRAM.
- GPU recomendadas: no disponibles. El autor solo ha probado CPU; GPU y NPU no se han probado.
- Cabe en GPU de consumo: no confirmado. El formato LiteRT-LM esta orientado a ejecucion en dispositivo (Android), no a GPUs de escritorio.
- Opciones de despliegue: LiteRT-LM 0.20.1 (probado en CPU) y LiteRT-LM 0.10.1 (probado en CPU). No hay informacion sobre vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| `Boadiwaa/gemma-4-E2B-it-text-litert-lm` | no disponible (base Gemma 4 E2B) | no disponible | solo texto | LiteRT-LM (2,21 GB) | Apache 2.0 | Copia sin vision, audio ni drafter |
| `google/gemma-4-E2B-it` (archivo LiteRT-LM de Google) | no disponible | no disponible | texto, imagen, audio | LiteRT-LM (2,58 GB) | Apache 2.0 | Original; incluye vision, audio y decodificacion especulativa |
| `litert-community/gemma-4-E2B-it-litert-lm` | no disponible | no disponible | texto, imagen, audio | LiteRT-LM | no disponible en la informacion | Fuente de la que se deriva esta copia (revision `7fa1d784...`) |

La unica diferencia documentada entre esta copia y el archivo de Google es la eliminacion de vision, audio y el drafter de decodificacion especulativa, con una reduccion de tamano de unos 372 MB. El comportamiento de texto se mantiene identico en la prueba de 99 prompts publicada.

## Limitaciones y advertencias

- Vision y audio no funcionan con este archivo: los codificadores y adaptadores correspondientes fueron eliminados.
- La decodificacion especulativa no esta disponible: el drafter de prediccion multi-token fue eliminado.
- No es un dispositivo medico y no se ha entrenado con texto medico adicional; una app que lo use para informacion de salud debe implementar sus propias comprobaciones sobre lo que muestra.
- La verificacion publicada es muy limitada: 99 prompts de explicacion de analiticas en CPU; no se han probado GPU, NPU, tool calling, contextos largos ni otros tipos de prompt.
- Hereda los errores y sesgos de Gemma 4 E2B-it, segun el propio autor ("including its mistakes"); no se detallan sesgos concretos.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas para esta copia.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0, la misma que Gemma 4 E2B-it. Gemma es de Google; esta copia no esta hecha ni respaldada por Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-23, por lo que no hay historial de uso ni validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Boadiwaa/gemma-4-E2B-it-text-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Fuente de la copia: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm (revision `7fa1d78473894f7e736a21d920c3aa80f950c0db`)
- Aplicacion asociada: Decode My Labs (app Android; no se proporciona URL en la informacion disponible)
