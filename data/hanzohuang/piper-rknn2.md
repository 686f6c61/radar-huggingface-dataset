# HanzoHuang/Piper-RKNN2

## Resumen

Piper-RKNN2 es un repositorio de paquetes de voces Piper portados a Rockchip RK3576 mediante RKNN. Lo publica el usuario HanzoHuang y agrupa 34 voces de sintesis de voz (text-to-speech) procedentes del ecosistema Piper, cada una con un encoder ONNX, un decoder RKNN compilado para el NPU del RK3576, ficheros de configuracion y la model card original de la voz.

El objetivo es ejecutar TTS neuronal de forma local en placas con el SoC Rockchip RK3576, delegando la parte pesada del decoder al NPU y manteniendo el encoder en ONNX. El repositorio cubre ingles (en_GB y en_US), espanol (es_ES y es_MX), frances (fr_FR) y chino (zh_CN), con calidades low, medium y high segun la voz.

Es relevante para desarrolladores de sistemas embebidos y asistentes de voz offline que necesitan sintesis de voz multilingue sin depender de la nube. Solo dos voces (amy y huayan) han superado las pruebas en placa RK3576; el resto esta pendiente de validacion individual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (VITS, text-to-speech); encoder en ONNX y decoder compilado a RKNN para NPU RK3576 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; la entrada es texto fonemizado) |
| Tipos de cuantizacion | no disponible (los ficheros son ONNX y RKNN, con cuantizacion propia del compilador RKNN) |
| Idiomas soportados | en (en_GB, en_US), es (es_ES, es_MX), fr (fr_FR), zh (zh_CN) |
| Licencia | no disponible a nivel de repositorio; cada voz incluye su licencia especifica (por ejemplo, Jenny (Dioco) y Aru) |
| Formato de pesos | ONNX (encoder) y RKNN (decoder para RK3576) |
| Tamano del repositorio | 1.8 GB |
| Pipeline | text-to-speech |
| Voces incluidas | 34 (calidades low, medium y high) |
| Voces validadas en RK3576 | amy (en_US, medium) y huayan (zh_CN, medium) |

## Arquitectura y entrenamiento

Cada voz es un modelo Piper, familia basada en VITS (arquitectura generativa de texto a voz con encoder de texto, decoder y vocoder integrados). En este port se separa el encoder, que se distribuye en ONNX, del decoder, que se compila a RKNN para ejecutarse en el NPU del Rockchip RK3576. El repositorio no entrena modelos nuevos: reempaqueta voces Piper existentes junto con su model card original y su licencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion de los datasets ni si hubo ajuste por refuerzo o preferencia, porque cada voz proviene de su proyecto Piper original y esos detalles residen en las model cards individuales incluidas en cada directorio. La innovacion tecnica del repositorio es la portabilidad a NPU: permitir inferencia TTS local en hardware Rockchip de gama baja sin GPU.

## Capacidades

- Sintesis de voz (text-to-speech) offline a partir de texto, con 34 voces en cuatro idiomas: ingles britanico y estadounidense, espanol de Espana y Mexico, frances y chino mandarin.
- Tres niveles de calidad por voz segun el bundle: low, medium y high (por ejemplo, lessac y ljspeech en high, medium y low; cori en high y medium).
- Ejecucion acelerada en NPU RK3576 mediante el decoder RKNN, con el encoder en ONNX para portabilidad.
- Integracion con RK Speech, proyecto del autor con guia de despliegue en Docker.
- Soporte multilingue a nivel de inventario de voces (no traduccion: cada voz sintetiza en su locale).
- No se documentan capacidades de clonacion de voz, control de emocion, streaming explicito ni tool calling.

## Casos de uso

- Asistentes de voz embebidos en placas RK3576: el modelo permite generar respuestas habladas localmente en dispositivos IoT o industriales sin conexion a la nube, usando las voces validadas amy (ingles) o huayan (chino) para produccion y el resto tras validacion.
- Sistemas de megafonia y avisos en espanol: las voces davefx y sharvard (es_ES) y ald (es_MX) permiten locuciones automaticas de avisos, senales o mensajes de estado en entornos como transporte, comercio o industria.
- Interfaces de accesibilidad: conversion de texto a voz para personas con discapacidad visual en dispositivos de bajo coste, aprovechando que el NPU del RK3576 libera a la CPU del trabajo del decoder.
- Contenido educativo y kioscos interactivos: generacion de narraciones multilingues (en, es, fr, zh) en pantallas tactiles o terminales de informacion con hardware Rockchip.
- Integracion en pipelines de RK Speech con Docker: despliegue reproducible de un servicio TTS dentro de contenedores, seleccionando la voz tras su validacion en placa y registro en el proyecto.
- Prototipado de productos de voz en frances: las voces mls, siwis y upmc (fr_FR) cubren sintesis en frances para demos y validacion de mercados francoparlantes antes de pasar a produccion.
- Automatizacion de locuciones para domotica: anuncios de eventos del hogar (alarmas, recordatorios, estados) generados en local con baja dependencia de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que las voces amy y huayan superaron las pruebas de sintesis en placa RK3576; el resto figura como pendiente.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3576 con NPU, que ejecuta el decoder RKNN; el encoder ONNX se ejecuta en CPU.
- VRAM: no disponible; al tratarse de inferencia en NPU/CPU de placa embebida, no aplica el concepto de VRAM de GPU.
- GPU recomendadas: no aplica; el diseno esta orientado al NPU del RK3576, no a GPU de escritorio.
- Cabe en hardware consumer: si, en placas con RK3576; no se documenta soporte para GPU consumer ni para otros SoC Rockchip.
- Opciones de despliegue: RK Speech con guia Docker del autor (https://github.com/Hanzo-Huang/rk-speech#build-and-publish); no se documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Hardware objetivo | Licencia | Estado |
|---|---|---|---|---|---|
| Piper-RKNN2 (este) | TTS Piper portado a RKNN | en, es, fr, zh | NPU Rockchip RK3576 | no disponible (por voz) | Publicado, 2 voces validadas en placa |
| Piper original (rhasspy/piper) | TTS VITS en ONNX | Multiples | CPU/GPU generica | MIT (proyecto Piper) | Estandar de referencia |
| Kokoro TTS | TTS neuronal ligero | Principalmente ingles | CPU/GPU | Apache 2.0 | Popular en 2024-2025 |
| Coqui XTTS v2 | TTS con clonacion de voz | Multiples | GPU recomendada | Coqui Public Model License (no comercial) | Referencia en clonacion |

La comparativa se basa en conocimiento general de la categoria; la model card no incluye comparaciones con otros modelos. Piper-RKNN2 se diferencia por su portabilidad a NPU Rockchip y su inventario multilingue, no por calidad o tamano de modelo.

## Limitaciones y advertencias

- Solo amy y huayan han pasado las pruebas en placa RK3576; las otras 32 voces estan pendientes de validacion y pueden fallar o degradarse en el hardware real.
- La licencia del repositorio no esta declarada; cada voz incluye su propia licencia y hay que revisarla antes de redistribuir o usar comercialmente. La voz Jenny (Dioco) exige atribucion concreta en interfaces que generen audio.
- No hay datos de benchmarks, latencia ni calidad subjetiva (MOS) en la informacion disponible.
- Es un port de inferencia, no un modelo entrenado por el autor; la calidad depende de las voces Piper originales.
- Dependencia fuerte del ecosistema Rockchip RK3576 y de RK Speech; no se documenta soporte para otras plataformas.
- El repositorio ocupa 1.8 GB por incluir 34 voces; en despliegues reales conviene descargar solo los bundles necesarios.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si puede haber errores de pronunciacion o prosodia propios del TTS, especialmente en textos fuera del dominio de entrenamiento de cada voz.
- No se documentan mecanismos de control de emocion, velocidad o estilo mas alla de la configuracion estandar de Piper.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HanzoHuang/Piper-RKNN2
- Guia de despliegue RK Speech (Docker): https://github.com/Hanzo-Huang/rk-speech#build-and-publish
- Licencia de la voz Jenny (Dioco): https://huggingface.co/HanzoHuang/Piper-RKNN2/blob/main/en/en_GB/jenny_dioco/medium/LICENSE
- Directorio de la voz amy (validada): https://huggingface.co/HanzoHuang/Piper-RKNN2/tree/main/en/en_US/amy/medium
- Directorio de la voz huayan (validada): https://huggingface.co/HanzoHuang/Piper-RKNN2/tree/main/zh/zh_CN/huayan/medium
