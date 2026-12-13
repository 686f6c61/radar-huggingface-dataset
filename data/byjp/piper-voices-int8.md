# byjp/piper-voices-int8

## Resumen

Piper voices int8 es una coleccion de voces del motor de sintesis de voz Piper, convertidas a cuantizacion int8 a partir del repositorio original rhasspy/piper-voices en la revision `787e2bde51f316fdd6727dbe37b765f37c766413`. El autor del empaquetado es el usuario byjp, que publica las conversiones generadas por el script `quantise-voices.py` del proyecto context.ist. No se trata de un modelo de lenguaje ni de un modelo generativo de proposito general, sino de un conjunto de pesos ONNX para TTS neuronal.

El objetivo es reducir el peso y el coste de inferencia de las voces Piper originales mediante cuantizacion a 8 bits, manteniendo el formato ONNX para su uso con el runtime de Piper. Piper es un sistema de TTS ligero, pensado para ejecucion en CPU y en dispositivos de bajos recursos, por lo que una version int8 resulta relevante para despliegues en produccion con latencia ajustada y sin GPU.

La informacion publicada es muy escasa: el repositorio figura con 0.0 GB de tamano reportado, sin pipeline declarado, sin idiomas listados y sin resultados de benchmarks. Cada voz conserva la licencia indicada en su propio `MODEL_CARD` original, por lo que la licencia del conjunto es heterogenea y debe verificarse voz a voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (TTS neuronal, pesos en formato ONNX); no se detalla la variante concreta por voz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto de texto) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | no disponible |
| Licencia | other (cada voz conserva la licencia de su MODEL_CARD original) |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna de las voces mas alla de que son conversiones de rhasspy/piper-voices a ONNX int8. Piper es un sistema de sintesis de voz neuronal orientado a inferencia en CPU, pero la model card no detalla el tipo de red, el numero de parametros ni la configuracion de cada voz incluida.

Tampoco hay datos sobre el proceso de entrenamiento original (corpus, horas de audio, idiomas), ni sobre el procedimiento exacto de cuantizacion mas alla de que lo realiza el script `quantise-voices.py` del proyecto context.ist. No se documenta calibracion, perdida de calidad esperada ni metricas de MOS antes y despues de la conversion.

## Capacidades

- Sintesis de voz (texto a voz) mediante el motor Piper, con pesos en formato ONNX int8.
- Inferencia orientada a CPU, sin necesidad de GPU.
- Conversiones derivadas de las voces oficiales de rhasspy/piper-voices, por lo que heredan las capacidades de cada voz original (voces multi-hablante o de un solo hablante segun el caso).
- No dispone de tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- Capacidades multilingues: no disponibles en la informacion publicada; dependen de las voces incluidas.
- No se documentan modos especiales (clonacion de voz, control de emocion, etc.).

## Casos de uso

- Lectura de textos en aplicaciones de accesibilidad: integracion de las voces ONNX int8 en lectores de pantalla o asistentes de lectura, aprovechando el bajo coste de inferencia en CPU.
- Asistentes de voz en dispositivos embebidos: despliegue en Raspberry Pi o hardware similar donde el modelo int8 reduce el uso de memoria y el consumo energetico frente a los pesos originales.
- Generacion de avisos y notificaciones habladas: sintesis de mensajes cortos en sistemas de megafonia, domotica o paneles informativos, con latencia baja al ejecutarse en CPU.
- Audiolibros y contenido hablado por lotes: conversion de grandes volumenes de texto a audio en pipelines offline, donde la cuantizacion int8 reduce los requisitos de computo por hora de audio generado.
- Prototipado de interfaces conversacionales: uso de las voces como capa de salida de voz en demos de asistentes, dado que el formato ONNX es compatible con el runtime de Piper.
- Pruebas comparativas de calidad de TTS: evaluacion del impacto de la cuantizacion int8 frente a los pesos originales en terminos de inteligibilidad y naturalidad, antes de decidir el despliegue en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MOS, inteligibilidad, latencia ni throughput para las conversiones int8, ni comparacion con las voces originales de rhasspy/piper-voices.

## Requisitos de hardware

- VRAM estimada: no aplica; Piper esta disenado para inferencia en CPU. El uso de memoria depende del tamano de cada voz int8, no documentado.
- GPU recomendadas: no disponibles; no es un caso de uso objetivo del modelo.
- Compatibilidad con GPU de consumo: no relevante para el formato ONNX int8 de Piper, pensado para CPU.
- Opciones de despliegue: runtime de Piper (piper-tts) con soporte ONNX; tambien puede ejecutarse mediante ONNX Runtime si se integra manualmente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| byjp/piper-voices-int8 | no disponible | no aplica | ONNX int8 | other (por voz) | Hugging Face |
| rhasspy/piper-voices | no disponible | no aplica | ONNX (original) | por voz (MIT y otras) | Hugging Face |
| Coqui TTS (XTTS) | no disponible | no aplica | varios | MPL 2.0 / otras | GitHub, Hugging Face |
| VITS / Piper upstream | no disponible | no aplica | ONNX | MIT | GitHub |

La comparativa se limita a la existencia de alternativas de TTS neuronal; no hay datos publicados que permitan comparar parametros, rendimiento ni calidad entre ellas en la informacion disponible.

## Limitaciones y advertencias

- La licencia es "other" y cada voz conserva la licencia de su MODEL_CARD original; es imprescindible revisar la licencia de cada voz concreta antes de un uso comercial.
- No se documenta el impacto de la cuantizacion int8 en la calidad de la voz (artefactos, perdida de naturalidad); conviene evaluarlo antes de produccion.
- No hay informacion sobre idiomas, numero de hablantes ni tamano de cada voz incluida en el repositorio.
- El repositorio figura con 0.0 GB y 0 descargas, lo que sugiere que la publicacion es reciente o que los pesos podrian no estar subidos; verificar la integridad de los ficheros antes de usarlo.
- No es un modelo de lenguaje: no admite prompts de texto libre, tool calling ni razonamiento; su unica funcion es la sintesis de voz.
- Posibles sesgos acusticos heredados de los corpus originales de cada voz (acento, genero, registro), no documentados.
- Al ser una conversion no oficial, no hay garantia de mantenimiento ni de actualizacion respecto al repositorio original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/byjp/piper-voices-int8
- Repositorio original de voces: https://huggingface.co/rhasspy/piper-voices
- Revision de origen: `787e2bde51f316fdd6727dbe37b765f37c766413` en rhasspy/piper-voices
- Script de cuantizacion: `scripts/quantise-voices.py` del proyecto context.ist (no se proporciona URL directa)
