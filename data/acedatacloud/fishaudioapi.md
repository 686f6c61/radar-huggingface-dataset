# acedatacloud/FishAudioAPI

## Resumen

`acedatacloud/FishAudioAPI` no es un modelo de pesos abiertos, sino un repositorio de integracion publicado en Hugging Face que documenta el acceso a un servicio de sintesis de voz (text-to-speech) alojado por Ace Data Cloud. El repositorio no contiene pesos, artefactos de entrenamiento ni arquitectura publicada; unicamente ejemplos de llamada a una API HTTP que expone el servicio Fish Audio bajo el identificador de modelo `s2-pro`.

El caso de uso que plantea el autor es la lectura de una linea de dialogo en voz alta para comparar ritmo y entonacion antes de grabar una narracion mas larga. La inferencia se ejecuta en `api.acedata.cloud`, de modo que el rendimiento real depende del servicio remoto y no de un despliegue local.

Es relevante ahora como ejemplo de patron de distribucion "modelo como API" en Hugging Face: el Hub se emplea como escaparate y documentacion de integracion, mientras el modelo subyacente permanece cerrado. Para desarrolladores que evaluan TTS comercial resulta util como referencia de interfaz, pero no permite inspeccionar arquitectura, datos de entrenamiento ni cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio remoto propietario; el repositorio no publica arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos; salida de audio en MP3 o WAV) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente. El repositorio se limita a describir la interfaz de invocacion remota y no incluye model card tecnica con detalles de red neuronal, mecanismo de atencion, tokenizador de audio ni codec vocacional.

Tampoco hay datos sobre volumen de entrenamiento, composicion del corpus, horas de audio, uso de RLHF/DPO ni innovaciones tecnicas. El unico parametro funcional documentado es el identificador de modelo `s2-pro`, que se envia en la cabecera HTTP `model`, y la posibilidad de reutilizar una voz guardada mediante `reference_id` o realizar una clonacion one-shot autorizada aportando una URL HTTPS de audio junto con su transcripcion exacta en el campo `references`.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto plano, con salida en MP3 o WAV.
- Seleccion de formato de audio mediante el campo `format` (`mp3` para reproduccion en navegador, `wav` para fichero sin comprimir).
- Reutilizacion de voces previamente guardadas mediante `reference_id`.
- Clonacion de voz one-shot autorizada mediante una URL HTTPS de audio y su transcripcion exacta en `references`.
- Invocacion via API HTTP REST con autenticacion por token Bearer.
- No se documenta soporte de tool calling, razonamiento multi-paso, vision, audio de entrada ni modo thinking.

## Casos de uso

- Prueba de ritmo antes de narracion larga: el autor propone leer una linea de dialogo y comparar el pacing antes de grabar una narracion extensa, usando la salida MP3 para escuchar rapidamente el resultado.
- Generacion de locuciones para prototipos de aplicaciones: integracion de la llamada `POST /fish/tts` en un backend para producir audio bajo demanda sin gestionar infraestructura de GPU.
- Doblaje o voice-over de contenido corto: uso de `reference_id` para mantener una voz consistente entre fragmentos de un mismo proyecto.
- Pruebas de accesibilidad: conversion de textos de interfaz o articulos en audio para lectores con discapacidad visual, siempre que el servicio remoto cumpla los requisitos de privacidad del caso.
- Evaluacion comparativa de proveedores TTS: al ser una API estandarizada, permite medir latencia y calidad frente a otros servicios antes de comprometerse con un proveedor.
- Clonacion de voz autorizada para demos: uso de `references` con una muestra de audio y su transcripcion para generar una voz personalizada en entornos controlados y con consentimiento explicito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere hardware local: la inferencia se ejecuta en `api.acedata.cloud`.
- No aplica VRAM ni GPU recomendada por parte del usuario; el coste se traslada al servicio remoto.
- No cabe plantear despliegue en GPU de consumo porque no se distribuyen pesos.
- Opciones de despliegue: unicamente llamada HTTP a la API de Ace Data Cloud; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del servicio remoto y de la carga del mismo.
- Requisito de red: conexion HTTPS saliente hacia `api.acedata.cloud` y un token valido en la variable de entorno `ACEDATACLOUD_API_TOKEN`.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos abiertos | Licencia | Contexto | Despliegue local |
|---|---|---|---|---|---|
| acedatacloud/FishAudioAPI | TTS como servicio (API) | No | no disponible | no disponible | No |
| Fish Speech / Fish Audio (modelos abiertos del ecosistema) | TTS | Si, en el repositorio oficial del proyecto | no disponible en esta ficha | no disponible | Si |
| Otros servicios TTS comerciales por API | TTS como servicio | No | contractual | no disponible | No |

La comparacion con modelos abiertos del ecosistema Fish no puede completarse con datos verificados en la informacion disponible; se indica como referencia cualitativa y no como comparacion numerica.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni artefactos de entrenamiento: no es posible auditar el modelo, reproducir resultados ni desplegarlo localmente.
- La licencia no esta declarada, lo que impide determinar si el uso comercial esta permitido; debe consultarse el contrato del servicio con Ace Data Cloud.
- Dependencia total de un proveedor externo: caidas, cambios de precio o deprecacion del endpoint `s2-pro` afectan directamente a la aplicacion.
- La clonacion de voz conlleva riesgos de suplantacion y requiere consentimiento explicito del hablante; el propio autor exige que la referencia sea autorizada.
- No hay informacion sobre sesgos, cobertura linguistica ni calidad por idioma; el README esta redactado en ingles con seccion parcial en chino, pero no confirma idiomas soportados por el TTS.
- Riesgo de alucinacion acustica (pronunciacion incorrecta, omision o invencion de palabras) no cuantificado por el autor.
- El envio de texto a un servicio remoto puede tener implicaciones de privacidad y cumplimiento (RGPD) si el contenido es sensible.
- Las tarifas y limites de uso no estan incluidos en el repositorio; deben consultarse en la pagina de precios del proveedor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/acedatacloud/FishAudioAPI
- Ejemplo de audio de referencia: https://cdn.acedata.cloud/assets/examples/fish/e2ffcc06-18da-4a8c-b9aa-9337d0f9ec1d-230825dfc559.mp3
- Guia de integracion de la API: https://platform.acedata.cloud/documents/fish-tts-integration
- Consola de aplicaciones y claves API: https://platform.acedata.cloud/console/applications
- Tarifas del servicio Fish Audio: https://platform.acedata.cloud/services/caf99abc-ddcf-4714-b2a5-862d9b469509?tab=pricing
- Flujos adicionales (repositorio GitHub): https://github.com/AceDataCloud/Skills/blob/main/skills/fish-audio/SKILL.md
