# BrnCorp/wwt-parakeet-ultra-int8

## Resumen

wwt-parakeet-ultra-int8 es un paquete de reconocimiento automatico del habla (ASR) multilingue derivado de moondream/parakeet-ultra, a su vez un ajuste fino del modelo NVIDIA parakeet-tdt-0.6b-v3. Lo publica BrnCorp.ie como parte de la aplicacion Android "What was that?", orientada a la transcripcion offline de llamadas y reuniones sin que ningun dato salga del telefono. El repositorio contiene un archivo `wwt-parakeet-ultra-int8.zip` de 0,53 GB que la aplicacion descarga y verifica mediante sha256.

Se trata de una conversion del modelo base a formato de inferencia on-device (LiteRT / sherpa-onnx), con pesos almacenados en int8 o fp16, sin entrenamiento adicional. La relevancia practica esta en que permite ejecutar un modelo ASR multilingue de aproximadamente 0,6 mil millones de parametros sobre CPU en telefonos Android arm64 recientes con 5 GB de RAM o mas, con una velocidad declarada de 23-27 veces tiempo real.

El modelo cubre once idiomas (eslovaco, checo, ingles, aleman, polaco, espanol, hungaro, ucraniano, ruso, frances e italiano) bajo licencia CC-BY-4.0, lo que facilita su reutilizacion con atribucion. La informacion disponible no detalla arquitectura interna, contexto ni cuantizaciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de nvidia/parakeet-tdt-0.6b-v3 segun la atribucion del autor) |
| Parametros totales | no disponible de forma explicita; el modelo base referenciado es de 0,6 B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 y fp16 (almacenamiento de pesos segun el autor) |
| Idiomas soportados | sk, cs, en, de, pl, es, hu, uk, ru, fr, it |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT / sherpa-onnx, empaquetados en `wwt-parakeet-ultra-int8.zip` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base moondream/parakeet-ultra. Segun la model card, este paquete es una conversion del modelo base para inferencia on-device mediante LiteRT y sherpa-onnx, con pesos del modelo base en almacenamiento fp16 o int8 y sin entrenamiento adicional por parte de BrnCorp.ie.

Como referencia de linaje, el autor indica que moondream/parakeet-ultra es un ajuste fino de nvidia/parakeet-tdt-0.6b-v3 de NVIDIA, tambien bajo CC-BY-4.0. No se proporcionan datos sobre volumen de entrenamiento, composicion del dataset, tecnicas de optimizacion como RLHF o DPO, ni innovaciones tecnicas adicionales. Si se indica que, cuando el modelo base fue entrenado con texto normalizado, la salida puede aparecer en minusculas y sin puntuacion.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en once idiomas: eslovaco, checo, ingles, aleman, polaco, espanol, hungaro, ucraniano, ruso, frances e italiano.
- Inferencia on-device en CPU sobre Android arm64, sin conexion a red.
- Transcripcion offline de llamadas y reuniones, integrada en la aplicacion "What was that?".
- Funcionamiento en telefonos recientes con 5 GB de RAM o mas.
- Rendimiento declarado de 23-27 veces tiempo real en un telefono OPPO con chip Dimensity.
- No se informa de soporte de tool calling, agentes, vision, audio de entrada adicional ni modo de razonamiento.

## Casos de uso

- Transcripcion de llamadas telefonicas en movilidad: la aplicacion graba la llamada y la transcribe en el propio dispositivo con sherpa-onnx int8, manteniendo el audio y el texto fuera de la nube, lo que encaja con escenarios de confidencialidad.
- Actas de reuniones presenciales: grabacion de una reunion y generacion de transcripcion completa en el telefono; la velocidad de 23-27 veces tiempo real permite procesar una reunion de una hora en pocos minutos sin subir audio a servidores.
- Notas de voz a texto en contextos multilingues: usuarios que dictan o graban en espanol, checo, eslovaco, polaco, hungaro o ucraniano pueden obtener transcripciones en el mismo dispositivo con un unico paquete.
- Periodismo y trabajo de campo en zonas sin cobertura: entrevistas grabadas en local y transcritas posteriormente sin conexion, con la verificacion sha256 del paquete como garantia de integridad de la descarga.
- Subtitulado diferido de grabaciones personales: conversion de audios almacenados a texto en el terminal, con cuantizacion int8 y reduccion de huella de memoria para telefonos de gama media.
- Aplicaciones Android de terceros: cualquier desarrollador que necesite ASR offline puede integrar el zip en un pipeline sherpa-onnx y respetar la licencia CC-BY-4.0 con atribucion a moondream y NVIDIA.
- Atencion al cliente en aplicaciones moviles con grabacion de llamadas: transcripcion local para resumenes o busqueda, evitando enviar datos sensibles de voz a servicios externos.

## Benchmarks y rendimiento

Resultados declarados por el autor en FLEURS, con 20 clips por idioma, medidos en un telefono OPPO con chip Dimensity:

| Idioma | WER limpio | WER banda telefonica |
|---|---|---|
| Eslovaco (sk) | 8,6 % | 9,2 % |
| Ingles (en) | 4,5 % | 5,0 % |
| Resto de idiomas (cs, de, pl, es, hu, uk, ru, fr, it) | no publicado | no publicado |

Velocidad: 23-27 veces tiempo real en el equipo citado. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el autor indica funcionamiento en cualquier telefono Android arm64 reciente con 5 GB de RAM o mas, usando sherpa-onnx int8.
- Tamano del paquete: 0,53 GB en disco (`wwt-parakeet-ultra-int8.zip`); el repositorio completo ocupa 0,5 GB.
- GPU: no disponible; no se especifican GPUs de escritorio ni aceleracion por GPU.
- Opciones de despliegue: sherpa-onnx (CPU, int8) y LiteRT, segun la model card.
- Latencia y throughput: 23-27 veces tiempo real en un OPPO con Dimensity (20 clips por idioma en FLEURS); no se informa de latencia por segmento ni de throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wwt-parakeet-ultra-int8 | aprox. 0,6 B (heredado del base referenciado) | no disponible | FLEURS: sk 8,6 % / 9,2 % WER; en 4,5 % / 5,0 % WER | CC-BY-4.0 | Hugging Face, paquete LiteRT/sherpa-onnx para Android |
| moondream/parakeet-ultra | no disponible | no disponible | no disponible | CC-BY-4.0 (segun la model card del paquete) | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B (segun nombre del modelo) | no disponible | no disponible | CC-BY-4.0 | Hugging Face |

No se dispone de datos adicionales de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de puntuacion y mayusculas en algunos casos: el autor advierte de que la salida puede aparecer en minusculas y sin puntuacion cuando el modelo base fue entrenado con texto normalizado.
- Cobertura de benchmarks limitada: solo se publican WER para eslovaco e ingles en FLEURS; el resto de idiomas carece de cifras.
- Arquitectura y contexto no documentados en el repositorio, lo que dificulta predecir el comportamiento en segmentos largos o entornos ruidosos no medidos.
- Requisito de hardware no trivial para uso movil: 5 GB de RAM como minimo segun el autor; no se detalla el comportamiento en dispositivos con menos memoria.
- Licencia CC-BY-4.0: permite uso comercial con atribucion obligatoria a moondream/parakeet-ultra y a NVIDIA (parakeet-tdt-0.6b-v3) por su parte.
- Modelo derivado sin entrenamiento adicional: cualquier limite del modelo base se hereda sin correccion.
- Repositorio con 0 descargas y 0 likes en el momento del registro; su soporte y mantenimiento no estan verificados por la comunidad.
- No se informa de sesgos especificos, pero al ser un modelo ASR multilingue es esperable una precision desigual entre idiomas; no hay datos publicados para confirmarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BrnCorp/wwt-parakeet-ultra-int8
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Autor: BrnCorp.ie (aplicacion Android "What was that?")
