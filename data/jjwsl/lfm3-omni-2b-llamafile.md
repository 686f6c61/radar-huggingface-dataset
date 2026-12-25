# jjwsl/lfm3-omni-2b-llamafile

## Resumen

LFM3-Omni-2B es un modelo multimodal de tipo any-to-any desarrollado por Liquid AI, disenado para aceptar y procesar texto, imagenes y audio como entrada, y generar texto como salida. Con 2.000 millones de parametros y una ventana de contexto de 32K tokens, el modelo esta orientado a tareas que requieren comprension combinada de modalidades, como descripcion de imagenes, transcripcion de audio o interacciones conversacionales con soporte visual y auditivo.

Esta ficha corresponde al bundle no oficial `jjwsl/lfm3-omni-2b-llamafile`, una reempaquetacion en formato llamafile Q8_0 generada por el usuario jjwsl a partir de los pesos GGUF de Liquid AI y del runtime llamafile 0.10.7 de Mozilla. El paquete incluye el modelo, el proyector vision/audio y las bibliotecas GPU para Windows y Linux en un unico archivo ejecutable de aproximadamente 2,7 GB. El modelo base es `LiquidAI/LFM3-Omni-2B` y se distribuye bajo la licencia LFM Open License 1.0.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 2B en local con un solo archivo, sin necesidad de infraestructura compleja, aunque el autor advierte de limitaciones experimentales en la generacion de audio y en la entrada de video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo omni multimodal de Liquid AI; detalles de arquitectura interna no especificados en la model card) |
| Parametros totales | 2B (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (entrada + salida); valor por defecto del bundle: 8.192 tokens |
| Tipos de cuantizacion | Q8_0 (formato GGUF empaquetado en llamafile) |
| Idiomas soportados | no disponibles |
| Licencia | LFM Open License 1.0 (other) |
| Formato de pesos | llamafile (ejecutable con GGUF embebido) |

## Arquitectura y entrenamiento

La model card del bundle no detalla la arquitectura interna del modelo, limitandose a indicar que se trata de un modelo multimodal de tipo any-to-any capaz de procesar texto, imagenes y audio. El bundle incluye un proyector vision/audio que permite alimentar entradas de imagen y sonido al modelo. El runtime utilizado es llamafile 0.10.7 de Mozilla, que soporta offload de capas a GPU via CUDA y Vulkan en Windows y Linux x86-64.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card remite al Informe Tecnico de LFM3 (arxiv:2612.00514v1) para obtener los detalles de entrenamiento y evaluacion del modelo de referencia. El autor indica que las puntuaciones de benchmarks publicadas corresponden a los modelos de referencia de Liquid AI y no han sido reejecutadas sobre los bundles Q8_0.

## Capacidades

- Generacion de texto a partir de entradas de texto, imagen y audio (pipeline any-to-any).
- Procesamiento de imagenes en formato PNG para tareas de descripcion y comprension visual.
- Procesamiento de audio en formato WAV para tareas de transcripcion (ASR) y comprension de voz.
- Generacion de texto como salida; la generacion de audio es experimental y poco fiable segun las pruebas del autor.
- Soporte de modo servidor local con API compatible con OpenAI (`/v1/chat/completions`).
- Soporte de inferencia en CPU y GPU (CUDA y Vulkan) mediante offload de capas configurable.
- No se ha verificado soporte de entrada de video (fallo en la CLI de Windows).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible en la informacion del bundle (los benchmarks de BFCL v4 corresponden al modelo de referencia, no al bundle).

## Casos de uso

- Descripcion automatizada de imagenes: el modelo acepta una imagen PNG junto con una instruccion de texto y genera una descripcion, adecuado para clasificacion o indexacion de capturas y fotografias en local.
- Transcripcion de audio (ASR): con entrada WAV y un prompt de sistema como "Perform ASR in English", el modelo puede transcribir grabaciones de voz directamente en el equipo, sin depender de servicios en la nube.
- Asistente local multimodal: el bundle permite levantar un servidor compatible con la API de OpenAI en loopback, integrable en aplicaciones de escritorio que necesiten texto, imagen o audio como entrada.
- Despliegue en equipos sin GPU dedicada: al soportar inferencia en CPU con `--gpu disable`, es adecuado para entornos portatiles o servidores sin aceleracion, con la latencia que ello implica.
- Prototipado rapido de pipelines multimodales: el formato llamafile unico simplifica la distribucion y prueba de aplicaciones que combinen imagen, audio y texto en fase de investigacion.
- Procesamiento de documentos con imagenes: capturas de pantalla o escaneos pueden pasarse al modelo para extraer informacion textual descriptiva, util en tareas de accesibilidad o archivado.
- Integracion en flujos de trabajo de linea de comandos: la CLI permite automatizar tareas de descripcion o transcripcion dentro de scripts en Windows PowerShell o Linux.

## Benchmarks y rendimiento

Los datos disponibles corresponden a los modelos de referencia de Liquid AI (no reejecutados sobre el bundle Q8_0), segun la Tabla 50 del Informe Tecnico de LFM3:

| Benchmark | Que mide | LFM3-1.7B | LFM3-Omni-2B |
|---|---|---:|---:|
| IFEval | Seguimiento de instrucciones | 96.7 | 82.1 |
| GSM8K | Problemas matematicos | 93.9 | 78.5 |
| MMLU-Pro | Conocimiento y razonamiento | 67.3 | 41.9 |
| BFCL v4 | Function calling | 71.4 | 40.2 |
| RULER | Tareas de contexto largo | 65.6 a 128K | 75.1 a 32K |

El autor advierte que las ejecuciones de RULER usaron longitudes de contexto distintas, por lo que no permiten establecer que modelo rinde mejor a la misma longitud. Segun estos datos, LFM3-1.7B obtiene mejores resultados en tareas de texto puro (instrucciones, matematicas, conocimiento y function calling), mientras que LFM3-Omni-2B esta orientado a entradas multimodales.

## Requisitos de hardware

- VRAM estimada: el bundle Q8_0 ocupa aproximadamente 2,7 GB en disco; con offload completo de capas (`-ngl 999`) se requiere memoria GPU del orden de los 3-4 GB, aunque no se especifica una cifra exacta.
- GPU probadas por el autor: AMD Radeon 8060S (Windows 11, driver 32.0.32031.5009), con 25/25 capas descargadas a GPU via Vulkan.
- Backends GPU soportados: NVIDIA CUDA (`--gpu nvidia`), Vulkan (`--gpu vulkan`, para AMD, Intel u otras GPU compatibles) y CPU (`--gpu disable`).
- Offload automatico: `--gpu auto -ngl 999` solicita offload completo con fallback a CPU.
- Opciones de despliegue: ejecutable llamafile con modo CLI (`--cli`) y modo servidor (`--server --host 127.0.0.1 --port 49182 --parallel 1`), con API compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requiere drivers compatibles; si la memoria es limitada, el autor recomienda reducir `-ngl` o el tamano de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B (bundle llamafile) | 2B | 32K | Multimodal texto/imagen/audio | LFM Open License 1.0 | Bundle Q8_0 llamafile no oficial |
| LFM3-1.7B | 1,7B | 128K (segun benchmarks) | Texto, instrucciones, math, tools | no disponible | Modelo de referencia Liquid AI |
| Otras alternativas multimodales de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card recomienda LFM3-1.7B para trabajo solo de texto (mejor en IFEval, GSM8K, MMLU-Pro y BFCL v4) y LFM3-Omni-2B cuando la entrada incluye imagenes o voz. No se dispone de comparativas con modelos de terceros.

## Limitaciones y advertencias

- Bundle no oficial: empaquetado por un tercero (jjwsl), independiente de Liquid AI y Mozilla; no cuenta con soporte oficial.
- Generacion de audio experimental e inestable segun las pruebas del autor; entrada de video falla en la CLI de Windows.
- El servidor local no establece clave de API y el runtime indica que el sandboxing esta desactivado en modo GPU; debe mantenerse en loopback.
- Las puntuaciones de benchmarks publicadas corresponden a los modelos de referencia y no se han verificado sobre el Q8_0.
- El modelo Omni-2B presenta resultados notablemente inferiores al LFM3-1.7B en tareas de texto puro (por ejemplo, MMLU-Pro 41.9 frente a 67.3; BFCL v4 40.2 frente a 71.4), por lo que no es la mejor opcion para razonamiento o function calling.
- Licencia LFM Open License 1.0: es necesario revisar sus terminos antes de uso comercial; la model card la clasifica como "other".
- Idiomas soportados no documentados; riesgo de comportamiento irregular en idiomas distintos del ingles.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Contexto por defecto del bundle limitado a 8.192 tokens, muy inferior al maximo de 32K, hasta que se configure explicitamente.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/jjwsl/lfm3-omni-2b-llamafile
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- GGUF de Liquid AI: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF/tree/d508b88f08a5b4286f2d2805a6a8d69a0ff44c72
- Licencia: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF/blob/d508b88f08a5b4286f2d2805a6a8d69a0ff44c72/LICENSE
- Llamafile 0.10.7 (Mozilla): https://github.com/mozilla-ai/llamafile/releases/tag/0.10.7
- Librerias llamafile 0.10 (Mozilla): https://huggingface.co/mozilla-ai/llamafile_0.10/tree/63665790973b3c12a799a450b1b9570be72f1eba
- Informe tecnico LFM3: https://arxiv.org/html/2612.00514v1
