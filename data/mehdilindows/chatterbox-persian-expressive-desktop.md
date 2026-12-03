# mehdilindows/Chatterbox-Persian-Expressive-Desktop

## Resumen

Chatterbox Persian Expressive Desktop es una distribucion empaquetada de un modelo de sintesis de voz (TTS) para persa, basado en el modelo Chatterbox de Resemble AI y adaptado al persa por Ramin Mahmoodi. El paquete, mantenido por mehdilindows, no entrena pesos nuevos: anade una interfaz de escritorio en persa con direccion RTL, correcciones en tiempo de ejecucion y un entorno portable para Windows x64 con Python, librerias y modelos incluidos.

El modelo resuelve la generacion de voz en persa con clonacion de voz zero-shot: el usuario aporta una grabacion de referencia y el sistema sintetiza texto con ese timbre, permitiendo control de tono, velocidad y pausas. El paquete incluye un diccionario de pronunciacion persistente en el navegador y salida en WAV y MP3 a 24 kHz.

Es relevante porque elimina la friccion de instalacion (no requiere Python, pip ni CUDA Toolkit) y ofrece inferencia totalmente local sin conexion tras la extraccion, aunque con requisitos estrictos de hardware NVIDIA y una licencia mixta por componentes que exige revision antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS base Chatterbox; detalles de arquitectura no especificados en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | persa (fa) |
| Licencia | mixta por componentes (mixed-component-licenses), con documento LICENSING.md propio |
| Formato de pesos | no disponible (distribucion como ZIP portable de Windows; tamano del repo 5.9 GB, extraido ~8.5 GB) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo de voz. Se sabe que el modelo base es Chatterbox, desarrollado por Resemble AI, y que la adaptacion al persa (Persian Expressive) la realizo Ramin Mahmoodi. El autor del paquete de escritorio, mehdilindows, declara explicitamente que no ha entrenado el modelo y que los pesos de sintesis no se han modificado.

Las mejoras aportadas por esta edicion son de ingenieria de despliegue: correcciones en tiempo de ejecucion para reducir artefactos sonoros, validacion de tokens y de la salida generada, generacion de un unico candidato, persistencia del modelo en memoria tras la primera generacion y optimizacion de la ruta de atencion mediante SDPA para evitar trabajo redundante. El autor no reclama ninguna mejora numerica de velocidad. No se especifican en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en persa con salida a 24 kHz.
- Clonacion de voz zero-shot: carga de un fichero de audio de referencia o grabacion directa dentro de la aplicacion.
- Control de tono y de velocidad de lectura.
- Diccionario de pronunciacion personal con persistencia en el navegador.
- Division del texto en fragmentos y configuracion de pausas.
- Detencion segura y reanudacion del procesamiento.
- Reproductor integrado y exportacion en WAV y MP3.
- Interfaz en persa con direccion RTL, adaptada a escritorio y movil.
- Inferencia local sin conexion a internet tras la extraccion.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio de entrada distinto de la referencia de voz.

## Casos de uso

- Doblaje y locucion de contenido en persa: el modelo permite generar narraciones con una voz de referencia concreta, util para videos, audiolibros y podcasts donde se necesita consistencia de timbre entre fragmentos.
- Accesibilidad para hablantes de persa: conversion de articulos, documentos o avisos a audio con control de velocidad, adecuado para usuarios con dificultades de lectura.
- Prototipado de asistentes de voz en persa: el paquete portable permite validar la calidad de la sintesis en local antes de integrar el modelo en un producto mayor.
- Aprendizaje de pronunciacion: el diccionario personal y el control de velocidad permiten generar ejemplos auditivos ajustados a la variante de pronunciacion del usuario.
- Generacion de audios para interfaces y sistemas de megafonia: exportacion directa a WAV o MP3 a 24 kHz para su insercion en entornos de reproduccion.
- Evaluacion de modelos TTS open source: al ser una distribucion autocontenida, sirve para comparar la calidad de la adaptacion persa de Chatterbox frente a otras alternativas sin montar un entorno Python.
- Creacion de contenido localizado: generacion de voces en persa para trailers, demos o material formativo con un flujo de trabajo que no requiere conexion externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una validacion funcional de la version 1.0.1 en el sistema anfitrion, con la funcion de kasra automatica activada y desactivada, y produccion correcta de WAV a 24 kHz; tambien indica que se han probado la interfaz de escritorio y movil, la grabacion y carga de voz, la exportacion MP3, el cambio de velocidad y el traslado de carpeta.

## Requisitos de hardware

- Sistema operativo: Windows 10/11 x64 exclusivamente; no se soportan macOS, CPU ni GPU AMD en este paquete.
- GPU: NVIDIA con driver compatible con CUDA 12.4.
- VRAM: minimo 7 GiB libres para cargar el modelo; se recomienda una GPU de 12 GB.
- Espacio en disco: aproximadamente 8.5 GB extraidos, mas al menos 12 GB libres adicionales para la extraccion y las salidas.
- Despliegue: paquete portable autocontenido (Python, librerias y modelos incluidos); se lanza con Start.cmd y sirve la interfaz en 127.0.0.1. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor no aporta cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Distribucion | Requisitos |
|---|---|---|---|---|---|
| Chatterbox Persian Expressive Desktop | TTS con clonacion de voz | Persa | Mixta por componentes | ZIP portable Windows x64 | GPU NVIDIA, 7 GiB VRAM minimo |
| Chatterbox (Resemble AI) | TTS con clonacion de voz | No disponible en la informacion | No disponible en la informacion | Pesos en repositorio | No disponible en la informacion |
| Chatterbox Persian Expressive (Ramin Mahmoodi) | TTS con clonacion de voz | Persa | No disponible en la informacion | Pesos en repositorio | No disponible en la informacion |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- La calidad del audio depende del texto de entrada y de la grabacion de referencia; el autor lo indica explicitamente.
- Solo se soporta persa como idioma de sintesis; no hay capacidades multilingues documentadas.
- Requiere Windows x64 y GPU NVIDIA; no funciona en CPU, AMD ni macOS.
- La licencia es mixta por componentes y remite a un documento LICENSING.md; es obligatorio revisarlo antes de cualquier uso comercial, ya que las condiciones pueden variar segun el componente (modelo base, adaptacion persa, empaquetado).
- Solo se deben cargar voces de referencia sobre las que se tenga permiso de uso; el riesgo de suplantacion de voz es inherente a la clonacion zero-shot.
- El modelo puede producir artefactos sonoros pese a las correcciones de tiempo de ejecucion; no se garantiza una calidad uniforme.
- Los ajustes y el diccionario de pronunciacion se guardan en el navegador y dependen del origen y del puerto local, por lo que cambiar de puerto puede hacer que se pierdan las preferencias guardadas.
- El paquete no ha sido entrenado por el autor de la distribucion; los pesos son los del modelo base adaptado, sin modificaciones declaradas.
- No se han publicado benchmarks, por lo que no es posible estimar su calidad objetiva frente a otras alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mehdilindows/Chatterbox-Persian-Expressive-Desktop
- Descarga del paquete 1.0.1 para Windows x64: https://huggingface.co/mehdilindows/Chatterbox-Persian-Expressive-Desktop/resolve/main/ChatterboxPersianDesktop-1.0.1-Windows-x64.zip?download=true
- Documento de licencias: https://huggingface.co/mehdilindows/Chatterbox-Persian-Expressive-Desktop/blob/main/LICENSING.md
- Modelo base de la adaptacion persa: https://huggingface.co/ramin-mahmoodi/Chatterbox-Persian-Expressive
