# AlexeyNe/kitten-tts-2-mini-coreml

## Resumen

Kitten TTS 2 Mini — Core ML es una conversión no oficial del modelo de síntesis de voz KittenML/kitten-tts-2-mini al formato Core ML, empaquetada por AlexeyNe para su ejecución en iOS 18 y posteriores. El modelo original, desarrollado por KittenML bajo licencia Apache 2.0, emplea la arquitectura de Kokoro-82M: un codificador de texto PL-BERT, un predictor de duración y prosodia (F0 y energía) y un generador iSTFTNet que produce la forma de onda final. Esta conversión traduce esos grafos a `.mlmodelc` ejecutables en la unidad de cómputo CPU de Apple, lo que permite síntesis de voz en segundo plano dentro de aplicaciones iOS.

El paquete incluye cuatro artefactos principales: el módulo de duración, el de prosodia, un generador iSTFTNet con funciones por buckets de longitud (de `b240` a `b2400` frames F0 a 80 por segundo) y una capa lineal de fuente armónica cuyos pesos se guardan en JSON y se computan en el host. Además, incorpora el vocabulario de fonemas, tablas de estilo por voz (510 × 256 float32) y los datos de eSpeak NG 1.52 para la fonemización de los idiomas soportados, salvo el japonés.

La relevancia de esta ficha radica en que ofrece una vía práctica para llevar un TTS ligero a dispositivos Apple sin depender de servicios en la nube, con validación frente a la implementación PyTorch original: duraciones idénticas y correlación del generador igual o superior a 0,995 en fp16. Es, sin embargo, una conversión no avalada por KittenML y con una peculiaridad de licencia importante: la carpeta `espeak-ng-data/` está bajo GPL-3.0-or-later, no Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M: PL-BERT (texto) + predictor de duracion/prosodia + generador iSTFTNet con fuente armonica hn-NSF |
| Parametros totales | no disponible (el modelo base se denomina Kokoro-82M, pero no se detalla el recuento exacto en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 256 tokens de texto de entrada (modulo de duracion); generador con buckets de 240 a 2400 frames F0 (80 fps) |
| Tipos de cuantizacion | fp16 en la validacion del generador; el resto de precisiones no disponibles |
| Idiomas soportados | no disponible (los datos de eSpeak NG 1.52 cubren los idiomas del modelo excepto japones; la lista concreta no se detalla) |
| Licencia | Apache 2.0 (modelo y conversion), salvo `espeak-ng-data/` que es GPL-3.0-or-later |
| Formato de pesos | Core ML `.mlmodelc` (multifuncion por buckets), `hnsf_weights.json`, `tokenizer.json`, `voices/<lang>_<name>.bin` (float32) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Kokoro-82M, un sistema TTS neuronal ligero. El pipeline se divide en tres etapas: un codificador de texto PL-BERT que convierte la secuencia de fonemas en representaciones; un predictor de duracion y prosodia que estima la duracion de cada fonema y las trayectorias de F0 y energía; y un generador iSTFTNet que sintetiza la forma de onda a partir de esas representaciones y de una excitación de fuente armonica hn-NSF calculada en el host mediante una capa lineal cuyos pesos residen en `hnsf_weights.json`.

La conversión a Core ML introduce una innovación de despliegue relevante: el generador se empaqueta como un modelo multifuncion con funciones por buckets de longitud (`b240` a `b2400` frames F0, a 80 frames por segundo). Cada frase se coloca al inicio del bucket y la entrada `valid` (int32) indica su longitud real, de modo que la normalizacion de instancia y todas las convoluciones solo ven los frames validos. Esto evita el re-planificado y la reasignacion de memoria que un generador de longitud flexible provocaria en la CPU de iOS, manteniendo la equivalencia con la ejecucion a longitud exacta. Los grafos de duracion y prosodia sí admiten longitud flexible hasta 256 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original; la model card de esta conversion no los detalla.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con fonemizacion mediante eSpeak NG 1.52.
- Control de duracion por fonema y modelado de prosodia (F0 y energía) para una entonacion natural.
- Generacion de forma de onda mediante iSTFTNet con excitacion armonica hn-NSF.
- Ejecucion en la unidad de CPU de Core ML, lo que permite sintesis en segundo plano en iOS.
- Soporte de multiples voces mediante tablas de estilo (`voices/<lang>_<name>.bin`).
- Longitud de entrada flexible hasta 256 tokens en los modulos de duracion y prosodia.
- Generador con longitudes predefinidas por buckets (240 a 2400 frames F0), equivalente a la ejecucion a longitud exacta.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Lectura por voz de articulos y notificaciones en segundo plano: al ejecutarse en la CPU de Core ML, la sintesis puede continuar mientras la app esta en background, idoneo para apps de lectura o podcasts generados en el dispositivo.
- Asistentes de accesibilidad: conversion de texto a voz para usuarios con discapacidad visual, con prosodia controlada y multiples voces, sin depender de conectividad.
- Audiolibros y contenido largo por fragmentos: el generador por buckets permite sintetizar frases de distinta longitud sin recompilar grafos, encadenando segmentos de hasta 2400 frames F0 (unos 30 segundos a 80 fps).
- Aprendizaje de idiomas: reproduccion de frases con fonemizacion eSpeak NG para los idiomas cubiertos, util en apps de practica de pronunciacion.
- Integracion en apps de navegacion o conduccion: avisos de voz generados localmente con baja dependencia de red y control de duracion por fonema.
- Prototipado de interfaces conversacionales en iOS: uso del paquete `.mlmodelc` dentro de Xcode para validar el pipeline TTS antes de invertir en infraestructura de servidor.

## Benchmarks y rendimiento

La model card solo reporta una validacion de equivalencia frente a la implementacion PyTorch de KittenML: duraciones identicas y correlacion del generador igual o superior a 0,995 en fp16. No se han publicado resultados de benchmarks estandar (MOS, WER, latencia, throughput) en la informacion disponible.

## Requisitos de hardware

- Entorno objetivo: iOS 18 o posterior, ejecucion en la unidad de CPU de Core ML; no se indica uso de GPU o Neural Engine.
- VRAM: no disponible; el tamano del repositorio es de 0,2 GB, lo que da una idea del peso en disco del paquete.
- GPU recomendadas: no aplica para el despliegue previsto (dispositivos Apple); no se documentan requisitos para macOS con GPU discreta.
- Cabe en dispositivos consumer Apple (iPhone/iPad con iOS 18), segun el diseno de la conversion.
- Opciones de despliegue: Core ML en Xcode; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / longitud | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kitten TTS 2 Mini — Core ML (esta ficha) | no disponible (base Kokoro-82M) | 256 tokens; generador 240-2400 frames F0 | Apache 2.0 (excepto eSpeak NG GPL-3.0-or-later) | Hugging Face, Core ML | Conversion no oficial para iOS |
| KittenML/kitten-tts-2-mini | no disponible (base Kokoro-82M) | no disponible | Apache 2.0 | Hugging Face | Modelo original en PyTorch |
| Kokoro-82M | 82M (segun denominacion) | no disponible | no disponible | no disponible | Arquitectura de referencia del modelo base |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no esta hecha ni avalada por KittenML; la validacion se limita a duraciones identicas y correlacion del generador igual o superior a 0,995 en fp16.
- Licencia mixta: la carpeta `espeak-ng-data/` es GPL-3.0-or-later, lo que puede afectar a la distribucion comercial del paquete completo si se incluye; el resto es Apache 2.0.
- Idioma japones no cubierto por los datos de eSpeak NG incluidos.
- Longitud de entrada limitada a 256 tokens en los modulos de duracion y prosodia; frases mas largas deben fragmentarse.
- Generador restringido a buckets de 240 a 2400 frames F0; no admite longitudes arbitrarias sin recompilar.
- Ejecucion en CPU: el rendimiento puede ser inferior al de GPU o Neural Engine, aunque prioriza la continuidad en segundo plano.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de calidad perceptual (MOS) en la informacion disponible.
- Ausencia de soporte documentado para tool calling, agentes o multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/AlexeyNe/kitten-tts-2-mini-coreml
- Modelo base: https://huggingface.co/KittenML/kitten-tts-2-mini
- Repositorio de scripts de exportacion: incluido en `scripts/` del propio repositorio (`network.py`, `kitten_graphs.py`, `masked_generator.py`, `generator_buckets.py`, `kitten_pack.py`)
- eSpeak NG: no se proporciona URL en la informacion disponible
- Paper o blog de KittenML: no disponible
