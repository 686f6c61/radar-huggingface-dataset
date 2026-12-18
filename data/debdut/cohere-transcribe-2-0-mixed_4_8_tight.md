# debdut/cohere-transcribe-2.0-mixed_4_8_tight

## Resumen

`debdut/cohere-transcribe-2.0-mixed_4_8_tight` es una conversion cuantizada en formato MLX del modelo de reconocimiento automatico del habla (ASR) `CohereLabs/cohere-transcribe-2.0`, desarrollado originalmente por Cohere Labs. La variante `mixed_4_8_tight` aplica una cuantizacion mixta de 4 y 8 bits sobre los pesos en `bfloat16` del modelo base, reduciendo el peso en disco a 1284,3 MB y permitiendo inferencia local en hardware Apple Silicon mediante el framework MLX.

El modelo resuelve transcripcion de audio multilingue en 14 idiomas mas deteccion automatica de idioma, con dos modos de salida (`verbatim` y `clean`), streaming de tokens, troceado de audio de 35 segundos con solapamiento de 5 segundos y acondicionamiento opcional mediante prompt de contexto. Su relevancia radica en que ofrece un pipeline ASR completo y ligero (363,4 millones de parametros) ejecutable en un Mac con memoria unificada moderada, con un RTFx reportado de 35,5x y un WER global del 4,94% en la evaluacion de 36 muestras y 14 idiomas.

Es importante senalar que se trata de un repositorio de terceros (autor `debdut`) con 0 descargas y 0 likes en el momento de la consulta, sin licencia ni pipeline declarados en los metadatos del Hub, por lo que su uso en produccion exige verificar la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_asr_v2` (modelo ASR de Cohere Labs; detalles internos de capas no disponibles) |
| Parametros totales | 363.379.200 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de audio de 35 s por chunk con 5 s de solapamiento) |
| Tipos de cuantizacion | Mixta 4/8 bits (`mixed_4_8_tight`) sobre pesos `bfloat16` originales, formato MLX |
| Idiomas soportados | 14 + deteccion automatica: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (`unklang`) |
| Licencia | no disponible |
| Formato de pesos | `safetensors` (formato MLX), 1284,3 MB en disco |

## Arquitectura y entrenamiento

La model card identifica el modelo como una conversion cuantizada de `CohereLabs/cohere-transcribe-2.0` con arquitectura `cohere_asr_v2`, un modelo de transcripcion de audio a texto. No se proporcionan detalles sobre el numero de capas, tipo de atencion, encoder de audio ni composicion del dataset de entrenamiento del modelo base. Tampoco se indica si hubo fases de RLHF, DPO o ajuste fino supervisado.

La innovacion tecnica de esta variante concreta es la cuantizacion mixta `mixed_4_8_tight` en MLX, que asigna precision de 4 o 8 bits segun la sensibilidad de cada tensor, logrando un peso de 1284,3 MB con una memoria Metal pico de 1801,7 MB y un tiempo de carga de 0,11 s. El pipeline de inferencia incluye streaming de tokens, chunking de audio de 35 s con 5 s de solapamiento para audios largos, dos modos de transcripcion (`verbatim` conserva muletillas y disfluencias; `clean` las elimina) y acondicionamiento opcional con prompt de contexto.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh).
- Deteccion automatica de idioma (`unklang`) o seleccion explicita mediante `--lang <codigo>`.
- Dos modos de salida: `verbatim` (por defecto, mantiene muletillas y disfluencias) y `clean` (elimina ruido verbal).
- Streaming de tokens durante la transcripcion (`--stream`).
- Procesamiento de audio largo mediante chunking de 35 s con 5 s de solapamiento.
- Acondicionamiento opcional con prompt de contexto (`--context`) para sesgar el vocabulario o el dominio.
- Interfaz CLI (`infer_mlx.py`) y API Python (`CohereAsrV2MLX` con metodo `transcribe`).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas en local: el modelo procesa audio en chunks de 35 s con solapamiento de 5 s, lo que permite transcribir grabaciones largas en un Mac sin enviar datos a la nube y con deteccion automatica de idioma para equipos multilingues.
- Subtitulado y generacion de actas: usando el modo `clean` se obtienen transcripciones sin muletillas listas para publicar, y el streaming de tokens permite alimentar interfaces de subtitulado en tiempo casi real.
- Atencion al cliente con grabaciones: la seleccion explicita de idioma (`--lang es`, `--lang en`, etc.) y el prompt de contexto permiten sesgar el reconocimiento hacia nombres de producto o terminologia del dominio en grabaciones de soporte.
- Investigacion linguistica y evaluacion de ASR: el modelo sirve como linea base reproducible en Apple Silicon para comparar WER/CER por idioma, dado que la model card publica metricas desglosadas por los 14 idiomas.
- Pipeline de accesibilidad: conversion de notas de voz y podcasts a texto en aplicaciones de accesibilidad, aprovechando el bajo peso (1284,3 MB) y el tiempo de carga de 0,11 s para arranques rapidos.
- Prototipado de asistentes de voz en macOS/iOS: la API Python `CohereAsrV2MLX` se integra en aplicaciones locales que necesitan ASR sin dependencia de servicios externos, con un RTFx reportado de 35,5x que permite procesar audio mas rapido que en tiempo real.
- Analisis de contenido audiovisual multilingue: la deteccion automatica de idioma (`unklang`) simplifica el procesado de lotes con audios de idiomas mezclados sin etiquetado previo.

## Benchmarks y rendimiento

Metricas publicadas en la model card sobre una evaluacion de 36 muestras en 14 idiomas:

| Metrica | Valor |
|---|---|
| Peso en disco (`model.safetensors`) | 1284,3 MB |
| Memoria Metal pico | 1801,7 MB |
| Tiempo de carga | 0,11 s |
| RTFx | 35,5x |
| WER global | 4,94% |
| CER global | 1,13% |

WER% / CER% por idioma:

| Idioma | WER% / CER% |
|---|---|
| ar | 5,5 / 1,0 |
| de | 10,6 / 1,5 |
| el | 2,5 / 0,6 |
| en | 2,8 / 0,7 |
| es | 0,0 / 0,0 |
| fr | 5,9 / 1,4 |
| it | 3,1 / 0,5 |
| ja | 71,4 / 3,8 |
| ko | 5,6 / 0,6 |
| nl | 2,3 / 0,3 |
| pl | 6,2 / 0,7 |
| pt | 0,0 / 0,0 |
| vi | 5,9 / 3,7 |
| zh | 100,0 / 14,5 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos ASR en la informacion disponible. Los valores de es y pt (0,0%) y de zh (100,0% WER) sugieren un conjunto de evaluacion muy reducido (36 muestras totales), por lo que estas cifras deben interpretarse con cautela.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1801,7 MB de memoria Metal pico segun la model card, con 1284,3 MB de pesos en disco.
- GPU recomendadas: hardware Apple Silicon con soporte Metal y MLX (serie M); no se documenta soporte para GPU NVIDIA ni ROCm en esta variante.
- Cabe en GPU consumer: si, en equipos Apple Silicon con al menos 2 GB de memoria unificada disponible para el proceso; no aplica a GPU consumer NVIDIA en este formato.
- Opciones de despliegue: MLX mediante `infer_mlx.py` (CLI) y el modulo Python `cohere_mlx_infer` (`CohereAsrV2MLX`); descarga con `hf download` apuntando a un endpoint local (`HF_ENDPOINT`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 35,5x y tiempo de carga de 0,11 s en el entorno de evaluacion del autor; no se detalla el chip concreto empleado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A modo de referencia estructural:

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| debdut/cohere-transcribe-2.0-mixed_4_8_tight | 363,4 M | chunks de 35 s | 14 + auto | no disponible | safetensors (MLX) |
| CohereLabs/cohere-transcribe-2.0 (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas ASR de codigo abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Repositorio de terceros: el autor es `debdut`, no Cohere Labs; conviene validar la fidelidad de la conversion frente al modelo base antes de usarlo en produccion.
- Licencia no disponible en el Hub: es imprescindible consultar la licencia de `CohereLabs/cohere-transcribe-2.0` antes de cualquier uso comercial.
- Evaluacion muy limitada: 36 muestras en 14 idiomas implican aproximadamente 2-3 muestras por idioma; los WER de 0,0% en es/pt y de 100,0% en zh indican que las metricas por idioma no son estadisticamente representativas.
- Rendimiento degradado en ja (71,4% WER) y zh (100,0% WER) en la evaluacion publicada; no se recomienda su uso en produccion para estos idiomas sin una evaluacion propia.
- Dependencia de MLX y Apple Silicon: el formato de pesos es especifico de MLX, lo que limita el despliegue a hardware Apple; no hay versiones GGUF, ONNX ni de otro runtime en la informacion disponible.
- Riesgo de alucinacion y errores de transcripcion: como todo modelo ASR, puede insertar texto no presente en el audio, especialmente con ruido, acentos no vistos o audio fuera de dominio; el prompt de contexto puede mitigar pero tambien sesgar el resultado.
- Sin datos de sesgos: no se documentan sesgos por acento, genero, edad ni variedad dialectal.
- Sin pipeline declarado en el Hub: la integracion automatica con `transformers` u otras librerias no esta garantizada; el uso requiere el codigo de inferencia del repositorio.
- Sin soporte documentado de puntuacion, diarizacion de hablantes ni marcas de tiempo; el chunking con solapamiento puede duplicar texto en las fronteras si no se gestiona en postproceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/cohere-transcribe-2.0-mixed_4_8_tight
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
