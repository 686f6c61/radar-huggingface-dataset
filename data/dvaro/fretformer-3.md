# Dvaro/fretformer-3

## Resumen

Fretformer 3 es un conjunto de tres modelos de audio desarrollados por Dvaro que generan automaticamente charts (pistas) de guitarra, bajo y bateria para los videojuegos musicales Clone Hero y YARG. El sistema se integra en Autochart, una herramienta que automatiza la creacion de charts a partir de una pista de audio, ejecutando la inferencia de forma local en el ordenador del usuario. El repositorio incluye tres submodelos independientes: `f3-guitar-1`, `f3-bass-1` y `f3-drums-1`, donde el de guitarra anade ademas secciones, solos y star power.

El modelo se distribuye en formato ONNX, con un tamano de repositorio de 1,1 GB, lo que sugiere un modelo compacto orientado a inferencia en hardware de consumo. No se especifica la arquitectura interna, el numero de parametros ni la longitud de contexto en la informacion disponible. La relevancia actual reside en su enfoque practico: automatizar una tarea tradicionalmente manual (el charting de juegos ritmicos) manteniendo la inferencia en local y sin dependencia de servicios en la nube.

La licencia es propietaria (Fretformer 3 Model License 1.0), de uso exclusivamente no comercial, y exige atribucion visible ("Built with Autochart") en cualquier producto que utilice los modelos. Los charts generados se describen explicitamente como borradores que requieren revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se distribuye como ONNX; sin detalle en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX; sin detalle de precisiones) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Fretformer 3 Model License 1.0 (solo uso no comercial) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la documentacion proporcionada. El nombre "Fretformer" sugiere una arquitectura basada en transformer aplicada a audio, pero este dato no se confirma en la model card. El repositorio contiene tres submodelos especializados por instrumento (guitarra, bajo y bateria pro), lo que indica un diseno modular donde cada parte se predice con un modelo dedicado.

Respecto al entrenamiento, no se detallan el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que cada parte requiere ademas el analisis de audio compartido del repositorio `autochart-audio`, lo que implica una etapa previa de procesamiento de audio (posiblemente deteccion de beats) sobre la que operan los modelos. Tampoco se describe ninguna innovacion tecnica concreta en la informacion disponible.

## Capacidades

- Generacion de charts de guitarra: notas, secciones, solos y star power a partir de audio.
- Generacion de charts de bajo.
- Generacion de charts de bateria pro.
- Inferencia local en el ordenador del usuario, sin dependencia de API externa.
- Integracion con Clone Hero y YARG como formatos de destino.
- Salida en formato de borrador susceptible de revision y edicion humana.
- Dependencia del analisis de audio compartido del repositorio `autochart-audio` para el timing de beats.

## Casos de uso

- Creacion de charts para Clone Hero: el usuario aporta una pista de audio y el modelo genera una propuesta de chart de guitarra con notas, secciones y solos, que despues se revisa y ajusta manualmente antes de jugar.
- Charting de bateria pro para YARG: el submodelo `f3-drums-1` produce una pista de bateria pro que sirve como base para jugadores que quieren charts de canciones no disponibles oficialmente.
- Prototipado rapido de contenido para comunidades de juegos ritmicos: creadores de charts pueden generar un primer borrador en minutos y dedicar el tiempo a pulir detalles en lugar de transcribir desde cero.
- Archivado y preservacion de canciones: conversion de grabaciones propias o de dominio publico en charts jugables para uso personal.
- Educacion musical y practica: generar charts de referencia para estudiar la estructura ritmica de una cancion con guitarra, bajo o bateria.
- Investigacion en transcripcion musical automatica: el modelo sirve como referencia practica de un pipeline de transcripcion por instrumento con salida estructurada para juegos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,1 GB en total para los tres submodelos, lo que sugiere requisitos moderados.
- GPU recomendadas: no disponible en la documentacion.
- Compatibilidad con GPU de consumo: probable dado el tamano del repositorio y el uso de ONNX, pero no confirmado por el autor.
- Opciones de despliegue: ONNX Runtime es la via natural al distribuirse en formato ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de generacion de charts para Clone Hero o YARG.

## Limitaciones y advertencias

- Los charts generados son borradores y requieren revision humana antes de su uso.
- Licencia estrictamente no comercial: prohibido el uso en productos comerciales.
- Obligacion de atribucion visible ("Built with Autochart" con enlace a https://github.com/dvar0/autochart) en cualquier producto que use los modelos.
- Los modelos derivados deben conservar "Fretformer 3" en el nombre y aplicar la misma licencia.
- Autochart no reclama derechos sobre los charts generados, salvo la salvedad relativa a `md_beat_this` del repositorio `autochart-audio` cuando se use su timing de beats.
- Dependencia de un repositorio adicional (`autochart-audio`) para el analisis de audio; los modelos no funcionan de forma aislada.
- Sin informacion publica sobre sesgos, tasas de alucinacion o limitaciones de idioma (no aplica al ser un modelo de audio).
- Sin datos de benchmarks que permitan evaluar su calidad objetiva frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dvaro/fretformer-3
- Licencia del modelo: https://huggingface.co/Dvaro/fretformer-3/blob/main/LICENSE-MODELS.md
- Repositorio Autochart: https://github.com/dvar0/autochart
