# milliwattlabs/leokani-tts-500K

## Resumen

Leokani-tts 500K es un modelo de síntesis de voz (text-to-speech) ultraligero desarrollado por Milliwatt Labs, un laboratorio centrado en modelos de IA que funcionan en dispositivos de bajísimo consumo. Con tan solo 521.898 parámetros y un peso de 2,1 MB en fp32 (1,1 MB en fp16 o int8), es la variante más pequeña de la familia Leokani-tts, que también incluye versiones de 1M, 4,5M y 7M de parámetros. Su objetivo es claro: llevar la síntesis de voz a microcontroladores como el ESP32-S3 y el ESP32-P4, así como a CPUs lentas de un solo núcleo, sin necesidad de GPU ni de centro de datos.

El modelo genera voz femenina en inglés americano (la voz se llama Dala) y fue entrenado sobre habla sintética producida con Kokoro-82M. Está pensado como una alternativa de bolsillo a modelos TTS mucho más grandes: sacrifica naturalidad y precisión en la pronunciación de nombres poco comunes a cambio de un consumo mínimo y una latencia muy baja (30-62 ms hasta el primer audio en hardware embebido). Se distribuye en formato PyTorch y ONNX, con soporte para cuantización fp16 e int8.

La relevancia actual del modelo reside en su nicho: aplicaciones de voz embebidas, domótica, dispositivos portátiles y sistemas de interacción por voz donde el coste energético y el espacio de almacenamiento son críticos. No compite con modelos TTS de gran escala en calidad, sino en viabilidad de despliegue en hardware restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS tipo Kokoro, detalles de capas no especificados) |
| Parametros totales | 521.898 (0,52M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32, fp16, int8 |
| Idiomas soportados | Inglés (en) |
| Licencia | milliwatt-labs-model-license (other) |
| Formato de pesos | safetensors, ONNX (leokani-tts.onnx, leokani-tts-fp16.onnx, leokani-tts-int8.onnx) |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Tamano del repo | 0,0 GB (2,1 MB fp32 / 1,1 MB fp16) |
| Voz | Femenina, inglés americano (Dala) |
| Fonemizador | espeak-ng (por defecto) o Leokani G2P (incluido) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Por la nomenclatura y el pipeline (text-to-speech, tag "kokoro"), se trata de un modelo TTS de la familia Kokoro, que habitualmente emplea una arquitectura basada en StyleTTS2 con decodificador de audio ligero. El modelo card no especifica el número de capas, dimensiones ocultas ni el mecanismo de atención.

El entrenamiento se realizó sobre habla sintética generada con Kokoro-82M, lo que explica que herede la voz Dala. No se indica el número de tokens de audio, la composición exacta del dataset ni si hubo etapas de ajuste fino con RLHF o DPO (poco habituales en TTS). La innovación principal es la compresión extrema: mantener inteligibilidad (WER del 0,55 %) con solo 0,52M de parámetros, lo que permite inferencia en un núcleo ARM a 2,8 GHz a 67× velocidad en tiempo real y en un ESP32-P4 a 3,6×.

## Capacidades

- Síntesis de voz en inglés americano con una única voz femenina (Dala).
- Generación de audio a 24 kHz mono en formato WAV.
- Control de velocidad de habla mediante el parámetro `--speed` (por ejemplo, 0,85 para ralentizar).
- Fonemización con espeak-ng o con Leokani G2P propio (compatible con espeak-ng, incluido en el repo).
- Soporte de fonemas estilo Kokoro mediante `--phonemes`.
- Inferencia en PyTorch y ONNX Runtime, con variantes fp32, fp16 e int8.
- Ejecución en CPU de un solo hilo y en microcontroladores (ESP32-S3, ESP32-P4).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es exclusivamente TTS.
- Manejo razonable de fechas, unidades y nombres comunes (según los samples), aunque con más errores en nombres poco frecuentes.

## Casos de uso

- **Domótica y asistentes de voz embebidos**: el modelo cabe en un ESP32-P4 y produce voz a 3,6× tiempo real, lo que permite integrarlo en dispositivos de hogar conectado (Home Assistant, sensores) sin depender de la nube.
- **Wearables y dispositivos portátiles**: con 1,1 MB en int8 y 30-58 ms hasta el primer audio, es adecuado para relojes, pulseras o audífonos que necesiten respuestas habladas con consumo mínimo.
- **Sistemas de accesibilidad de bajo coste**: lectores de pantalla o dispositivos de comunicación aumentativa que funcionen con una CPU ARM básica o una Raspberry Pi, sin GPU.
- **Notificaciones y alertas por voz en tiempo real**: anuncios de vuelos, recordatorios o avisos industriales donde la latencia baja (62 ms en un núcleo ARM) es prioritaria.
- **Prototipado rápido de interfaces de voz**: al incluir scripts de PyTorch y ONNX y un fonemizador propio, permite validar ideas de TTS en local sin infraestructura.
- **Sistemas embebidos con restricciones de memoria y energía**: aplicaciones de milivatios (como indica el nombre del laboratorio) donde modelos de 7M o 82M no caben o consumen demasiado.
- **Generación de voz para pruebas automatizadas**: creación de audio sintético en pipelines de test de sistemas de reconocimiento de voz, gracias a su velocidad (67× en un núcleo ARM).

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en un hilo, PyTorch salvo indicación):

| Modelo | Params | Tamano | Velocidad, Mac | Velocidad, 1 nucleo ARM | Primer audio, Mac | Primer audio, 1 nucleo ARM | WER | UTMOS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Leokani-tts 500K** | 0,52M | 2,1 MB | — | 67× | — | 62 ms | 0,55 % | 1,88 |
| Leokani-tts 4.5M | 4,3M | 17 MB | — | 38× | — | 128 ms | 0,07 % | 3,56 |
| Leokani-tts 7M | 7,0M | 28 MB | 90× | 27× | 50 ms | 181 ms | 0,07 % | 3,61 |
| KittenTTS nano 0.8 | 14,0M | 60 MB | 26× | 3,6× | 240 ms | 1,7 s | 0,41 % | 2,18 |
| Piper (en_US lessac medium) | 15,7M | 63 MB | 49× | 5,6× | 86 ms | 710 ms | 0,90 % | 3,77 |
| Kokoro-82M | 82M | 328 MB | 7,6× | 0,48× | 670 ms | 11 s | 0,35 % | 3,76 |

Rendimiento en plataformas embebidas:

| Plataforma | Dispositivo | Velocidad | Primer audio |
|---|---|---:|---:|
| Linux | 1 núcleo ARM (Cortex-A725, 2,8 GHz) | 67× | 62 ms |
| ESP32-P4 | ESP32-P4, 360 MHz, Arduino | 3,6× | 30 ms |
| ESP32-S3 | ESP32-S3, 240 MHz, Arduino | 1,93× | 58 ms |

Velocidad = segundos de habla por segundo de cómputo. Primer audio = tiempo hasta el primer audio de una línea con la voz ya cargada. En ESP32 se usan ambos núcleos. Para comparar, Leokani-tts 7M en el mismo ESP32-P4 rinde 0,85×.

## Requisitos de hardware

- **VRAM**: no requiere GPU; está diseñado para CPU. En fp32 ocupa 2,1 MB de pesos; en fp16 o int8, 1,1 MB, por lo que cabe en cualquier memoria disponible.
- **GPU recomendadas**: no aplica; no se ha optimizado para GPU. Puede ejecutarse en cualquier GPU, pero no es su objetivo.
- **Consumer GPU**: no es necesario; funciona en CPU de un solo hilo e incluso en microcontroladores.
- **Plataformas verificadas**: Linux con núcleo ARM Cortex-A725 a 2,8 GHz, ESP32-P4 a 360 MHz y ESP32-S3 a 240 MHz (Arduino). También se mencionan Mac, iPhone, Android, Raspberry Pi, Home Assistant y navegador para la variante de 7M, no confirmados para esta de 500K.
- **Opciones de despliegue**: PyTorch (`leokani.py`), ONNX Runtime (`leokani_onnx.py`), con soporte int8 y fp16. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- **Latencia y throughput**: 62 ms hasta el primer audio y 67× tiempo real en un núcleo ARM; 30 ms y 3,6× en ESP32-P4; 58 ms y 1,93× en ESP32-S3. La versión ONNX es ligeramente más rápida en el mismo núcleo ARM.
- **Dependencias**: torch y safetensors para PyTorch; onnxruntime para ONNX; espeak-ng (GPL-3.0, no incluido) o Leokani G2P incluido en `g2p/`.

## Comparativa con modelos similares

| Modelo | Params | Tamano | Licencia | Contexto/idioma | WER | UTMOS | Disponibilidad |
|---|---:|---:|---|---:|---:|---:|---|
| **Leokani-tts 500K** | 0,52M | 2,1 MB | milliwatt-labs-model-license | Inglés | 0,55 % | 1,88 | Hugging Face |
| Leokani-tts 7M | 7,0M | 28 MB | milliwatt-labs-model-license | Inglés | 0,07 % | 3,61 | Hugging Face |
| KittenTTS nano 0.8 | 14,0M | 60 MB | No disponible | Inglés | 0,41 % | 2,18 | Hugging Face |
| Piper (en_US lessac medium) | 15,7M | 63 MB | No disponible | Inglés | 0,90 % | 3,77 | Repositorio Piper |
| Kokoro-82M | 82M | 328 MB | Apache 2.0 (según su model card) | Inglés | 0,35 % | 3,76 | Hugging Face |

La comparativa muestra que Leokani-tts 500K es el modelo con menor huella y mayor velocidad de la tabla, pero también el de menor calidad subjetiva (UTMOS 1,88 frente a 3,6-3,8 de los modelos mayores). Su WER es competitivo (0,55 %), aunque superior al de sus hermanos de 4,5M y 7M (0,07 %). La licencia propia de Milliwatt Labs difiere de la Apache 2.0 de Kokoro-82M, lo que conviene revisar antes de un uso comercial.

## Limitaciones y advertencias

- **Calidad de voz limitada**: UTMOS de 1,88, muy por debajo de modelos de mayor tamaño; la voz es "más plana" según el propio autor.
- **Errores en nombres poco comunes**: el modelo card advierte que lee mal nombres infrecuentes con más frecuencia que las variantes mayores.
- **Solo inglés americano y una única voz**: no soporta otros idiomas ni cambio de hablante.
- **Sesgos**: al entrenarse con habla sintética de Kokoro-82M, hereda los sesgos y limitaciones de ese modelo y de su voz Dala; no se documentan sesgos específicos.
- **Riesgo de alucinación**: en TTS se traduce en pronunciaciones incorrectas o entonación extraña, no en contenido inventado; el WER de 0,55 % indica que la mayoría del texto se pronuncia bien, pero no es perfecto.
- **Licencia restrictiva**: `milliwatt-labs-model-license` (other), distinta de licencias permisivas; es necesario revisar el archivo LICENSE-MILLIWATT-LABS.md para conocer las restricciones de uso comercial.
- **Dependencia de espeak-ng**: la ruta por defecto usa espeak-ng, que es GPL-3.0 y no se incluye; para evitarlo hay que usar Leokani G2P o pasar fonemas manualmente.
- **Contexto**: no se especifica longitud máxima de texto por inferencia; el ejemplo más largo del model card es una frase de unas 30 palabras.
- **Madurez**: modelo con 59 descargas y 0 likes en el momento de la consulta; ecosistema y documentación limitados.

## Enlaces

- Hugging Face: https://huggingface.co/milliwattlabs/leokani-tts-500K
- Modelo mayor (7M): https://huggingface.co/milliwattlabs/leokani-tts-7M
- Variante 4.5M: https://huggingface.co/milliwattlabs/leokani-tts-4.5M
- Variante 1M: https://huggingface.co/milliwattlabs/leokani-tts-1M
- Fonemizador Leokani G2P: https://huggingface.co/milliwattlabs/leokani-g2p
- Kokoro-82M (modelo base del habla sintética): https://huggingface.co/hexgrad/Kokoro-82M
- Licencia: https://huggingface.co/milliwattlabs/leokani-tts-500K/blob/main/LICENSE-MILLIWATT-LABS.md
- Sitio del laboratorio: https://milliwattlabs.com
- Samples de audio: https://huggingface.co/milliwattlabs/leokani-tts-500K/resolve/main/samples/hello.wav (y resto de archivos en `samples/`)
