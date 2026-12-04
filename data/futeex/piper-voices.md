# Futeex/piper-voices

## Resumen

Futeex/piper-voices es un repositorio de voces preentrenadas para Piper, el sistema de sintesis de voz (text-to-speech, TTS) de codigo abierto desarrollado originalmente por Rhasspy y mantenido por la comunidad. No se trata de un modelo de lenguaje ni de un transformer generativo de texto, sino de una coleccion de modelos acusticos y ficheros de configuracion empaquetados en formato ONNX que permiten convertir texto en audio en local, sin conexion a servicios en la nube.

El repositorio agrupa voces para 35 idiomas (arabe, catalan, checo, gales, danes, aleman, griego, ingles, espanol, persa, finlandes, frances, hungaro, islandes, italiano, georgiano, kazajo, luxemburgues, leton, nepalí, neerlandes, noruego, polaco, portugues, rumano, ruso, eslovaco, esloveno, serbio, sueco, suajili, turco, ucraniano, vietnamita y chino), con un tamano total de repositorio de 12,8 GB. Cada voz suele incluir un modelo ONNX de sintesis y un fichero JSON con los parametros de inferencia (fonemas, escala de duracion, etc.).

Su relevancia practica reside en que Piper esta disenado para inferencia en tiempo real en CPU, lo que lo hace idoneo para asistentes de voz embebidos, domotica, lectores de pantalla y pipelines de accesibilidad donde no se puede depender de APIs propietarias. Este repositorio concreto actua como espejo o agregacion de voces, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos acusticos TTS para Piper (VITS/ONNX Runtime); no es un LLM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por frase/utterance) |
| Tipos de cuantizacion | no disponible (los modelos ONNX de Piper suelen distribuirse ya optimizados para CPU) |
| Idiomas soportados | 35 idiomas (ar, ca, cs, cy, da, de, el, en, es, fa, fi, fr, hu, is, it, ka, kk, lb, lv, ne, nl, no, pl, pt, ro, ru, sk, sl, sr, sv, sw, tr, uk, vi, zh) |
| Licencia | MIT |
| Formato de pesos | ONNX (con ficheros JSON de configuracion por voz) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna de cada voz ni los datos de entrenamiento empleados. Piper utiliza tipicamente modelos de sintesis neuronal basados en VITS (Variational Inference for Text-to-Speech) exportados a ONNX, con un frontend fonetico (espeak-ng) que convierte el texto en fonemas antes de la sintesis. La inferencia se ejecuta mediante ONNX Runtime, lo que permite despliegue en CPU sin GPU.

La model card remite a los checkpoints de entrenamiento publicados en el dataset rhasspy/piper-checkpoints y a la guia de entrenamiento del repositorio oficial de Piper para quien quiera crear sus propias voces. No se especifican en la informacion disponible el numero de horas de audio, la composicion de los datasets por idioma ni si se aplicaron tecnicas de ajuste fino especificas.

## Capacidades

- Sintesis de voz (text-to-speech) offline en 35 idiomas.
- Generacion de audio a partir de texto con control de velocidad mediante escala de duracion.
- Ejecucion en CPU en tiempo real, adecuada para dispositivos de bajos recursos.
- Integracion con asistentes de voz (por ejemplo, Home Assistant, Rhasspy).
- Soporte de multiples voces por idioma cuando el repositorio incluye variantes.
- No incluye capacidades de reconocimiento de voz, traduccion ni comprension de lenguaje.
- No dispone de tool calling, agentes ni razonamiento multi-paso (no es un LLM).

## Casos de uso

- Asistentes de voz para domotica: integrado en Home Assistant o Rhasspy, el modelo convierte las respuestas del asistente en audio local sin enviar texto a la nube, preservando la privacidad del hogar.
- Lectores de pantalla y accesibilidad: aplicaciones que leen contenido web o documentos en voz alta para personas con discapacidad visual, usando las voces del idioma correspondiente.
- Sistemas de megafonia y avisos automatizados: generacion de anuncios pregrabados o dinamicos en estaciones, aeropuertos o comercios, con sintesis en CPU en hardware de bajo coste.
- Audioguías y contenido educativo: produccion de narraciones multilingues para cursos, museos o aplicaciones de aprendizaje de idiomas.
- Videojuegos y prototipos: generacion rapida de dialogos de personajes no jugadores (NPC) sin depender de servicios TTS externos.
- Automatizacion de pipelines de accesibilidad: conversion masiva de articulos o notificaciones a audio en servidores sin GPU, gracias al bajo coste computacional de ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; los modelos ONNX de Piper estan pensados para ejecutarse en CPU.
- GPU recomendadas: no necesarias; opcionalmente cualquier GPU compatible con ONNX Runtime (CUDA o DirectML) para mayor throughput.
- Cabe en hardware consumer: si, en CPU de escritorio, Raspberry Pi y dispositivos embebidos similares.
- Opciones de despliegue: ONNX Runtime, piper (binario oficial), integraciones con Home Assistant, Rhasspy y Wyoming Protocol.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; Piper esta disenado para sintesis en tiempo real en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Ejecucion |
|---|---|---|---|---|---|
| Futeex/piper-voices | TTS neuronal (Piper) | 35 | ONNX | MIT | CPU / ONNX Runtime |
| Coqui TTS | TTS neuronal | Multiples | PyTorch / varios | MPL 2.0 (segun modelo) | CPU / GPU |
| eSpeak NG | TTS formantico | Muy amplio | Nativo | GPLv3 | CPU |
| Kokoro TTS | TTS neuronal | Limitado (principalmente en) | ONNX / PyTorch | Apache 2.0 | CPU / GPU |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, razona ni responde preguntas; solo sintetiza voz.
- La calidad y naturalidad varia notablemente entre voces e idiomas; algunas voces pueden sonar mas roboticas.
- No se documentan en la informacion disponible los sesgos de genero, acento o procedencia de las voces.
- Riesgo de pronunciacion incorrecta en palabras fuera del lexico o en dominios tecnicos (nombres propios, siglas, terminos extranjeros).
- La licencia MIT del repositorio debe verificarse por voz individual, ya que algunas voces de Piper pueden tener condiciones adicionales derivadas del dataset de origen.
- El repositorio es una agregacion de terceros (Futeex) con 0 descargas y 0 likes; conviene contrastar con el repositorio oficial de voces de Piper antes de usarlo en produccion.
- No apto para clonacion de voz ni para síntesis expresiva con control emocional avanzado, salvo que la voz concreta lo soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Futeex/piper-voices
- Repositorio oficial de Piper: https://github.com/rhasspy/piper
- Guia de entrenamiento de voces: https://github.com/rhasspy/piper/blob/master/TRAINING.md
- Checkpoints de entrenamiento: https://huggingface.co/datasets/rhasspy/piper-checkpoints/tree/main
