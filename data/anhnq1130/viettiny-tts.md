# anhnq1130/VietTiny-TTS

## Resumen

VietTiny-TTS es un modelo de sintesis de voz (text-to-speech) en vietnamita desarrollado por anhnq1130, publicado en Hugging Face bajo el identificador `anhnq1130/VietTiny-TTS`. Se trata de un modelo extremadamente compacto: 792.000 parametros y una huella de 0,99 MB en su cuantizacion int8 minima. Su objetivo es ofrecer TTS en vietnamita de baja latencia que funcione completamente offline sobre CPU, con soporte de streaming y 8 voces que cubren las tres regiones dialectales del pais (norte, centro y sur).

El modelo es un fine-tune de KingNish/Chotu-TTS-v0.3 sobre habla generada por VieNeu-TTS v3 Turbo, y se distribuye en formato ONNX (ademas de pesos PyTorch para reentrenamiento). Segun las mediciones del autor sobre un Intel i5-14400F, alcanza aproximadamente 140 veces el tiempo real en CPU, con una tasa de error de lectura del 3,2 % en un conjunto de 65 frases vietnamitas. La version publicada es la v0.1, marcada explicitamente como experimental: prioriza inteligibilidad y velocidad sobre naturalidad.

Su relevancia actual radica en el nicho de despliegue en el borde (edge): modelos de TTS de menos de 1 MB que caben en cualquier dispositivo, no requieren GPU ni conexion de red y ofrecen latencia de milisegundos en la generacion del primer audio. El autor indica que el primer audio se obtiene en unos 3-4 ms sin contar la carga del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (TTS neuronal; pesos ONNX y PyTorch, sin detalle arquitectonico en la model card) |
| Parametros totales | 792.000 (792K) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (minima y estandar), fp32, PyTorch fp32 |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`viettiny_int8_min.onnx`, `viettiny_int8.onnx`, `viettiny_fp32.onnx`) y PyTorch (`viettiny.pt`) |

Detalles adicionales de los ficheros publicados:

| Fichero | Tamano | Uso recomendado |
|---|---|---|
| `viettiny_int8_min.onnx` | 0,99 MB | Por defecto, el mas pequeno |
| `viettiny_int8.onnx` | 1,25 MB | Compresion menos agresiva |
| `viettiny_fp32.onnx` | 3,69 MB | Sin compresion |
| `viettiny.pt` | 3,63 MB | PyTorch, para reentrenamiento |
| `voices/*.bin`, `vocab.json` | No disponible | Necesarios para cualquier fichero ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo: no se especifica si emplea un backbone tipo transformer, un codificador-decoder estilo Tacotron o un modelo de difusion compacto. Lo que si se documenta es que VietTiny-TTS es un fine-tune (relacion `finetune`) de KingNish/Chotu-TTS-v0.3, entrenado sobre habla sintetizada generada por VieNeu-TTS v3 Turbo. Es decir, el pipeline de datos es esencialmente sintetico, lo que explica el reducido tamano del modelo y su velocidad.

El entrenamiento incorporo filtrado de datos mediante Whisper large-v3-turbo, que se uso para descartar muestras con discrepancias entre la transcripcion y el audio. El autor advierte explicitamente que este uso compartido de Whisper tanto en el filtrado como en la evaluacion confiere a VietTiny-TTS una ventaja parcial en la metrica de tasa de error de lectura. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion por preferencias. La innovacion tecnica principal es la extrema compresion: el modelo cabe en menos de 1 MB en int8 con componentes auxiliares (`voices/*.bin`, `vocab.json`).

## Capacidades

- Sintesis de voz en vietnamita a partir de texto, con salida de audio en streaming.
- Ocho voces en la misma compilacion: Minh Quan (hombre, norte), Truc Ly (mujer, norte), Ngoc Huyen (mujer, norte), Hai Dang (hombre, norte), Quang Son (hombre, centro), Ngoc Tran (mujer, centro), Thai Son (hombre, sur) y Thuc Doan (mujer, sur).
- Ejecucion completamente offline sobre CPU, sin necesidad de GPU ni conexion de red.
- Inferencia en ONNX Runtime (ficheros `.onnx`) y dispensacion de pesos PyTorch para reentrenar.
- Baja latencia: el primer fragmento de audio se genera en 3-4 ms (sin contar la carga del modelo).
- Rendimiento estimado por el autor: aproximadamente 140x el tiempo real en un Intel i5-14400F.
- No soporta tool calling, razonamiento multi-paso ni capacidades de vision o audio de entrada; es un modelo estrictamente de TTS.

## Casos de uso

- Asistentes de voz embebidos en dispositivos sin conexion: gracias a sus 0,99 MB en int8, el modelo cabe en firmware o apps moviles y puede sintetizar respuestas en vietnamita en el dispositivo, sin enviar texto a servidores externos.
- Locucion de audiolibros y contenidos formativos en vietnamita: las ocho voces cubren los tres dialectos regionales, lo que permite asignar voces masculinas o femeninas segun la region del publico objetivo.
- Avisos y senalizacion en transporte o comercios: la latencia de milisegundos en CPU permite reproducir mensajes cortos (paradas, anuncios, alertas de seguridad) en kioscos o paneles de bajo coste con hardware tipo Raspberry Pi o mini-PC.
- Lectura de notificaciones en aplicaciones moviles en vietnamita: el soporte de streaming permite emitir audio a medida que se genera, reduciendo la percepcion de espera en notificaciones cortas.
- Accesibilidad para personas con discapacidad visual: integracion en lectores de pantalla sin conexion para dar salida de voz a interfaces y documentos en vietnamita.
- Prototipado rapido y experimentacion en TTS: como base muy ligera y con pesos PyTorch disponibles, sirve para fine-tuning adicional sobre corpus propios sin requerir grandes recursos de entrenamiento.
- Sistemas IoT y domotica con comunicacion por voz: el coste de inferencia en CPU es lo suficientemente bajo para compartir recursos con otras tareas del dispositivo.
- Generacion de audio de prueba en pipelines de datos sinteticos: el modelo puede producir muestras rapidas en vietnamita para entrenar o evaluar otros sistemas.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos sobre un Intel i5-14400F con el modelo Minh Quan. La metrica de "lectura incorrecta" es el porcentaje de silabas que Whisper large-v3-turbo transcribe de forma distinta a la frase original; el conjunto abarca 65 frases vietnamitas y 24 frases conversacionales con numeros y nombres propios.

| Modelo | Tamano | Error lectura (vi) | Error lectura (convers.) | UTMOS | Velocidad (x tiempo real) |
|---|---:|---:|---:|---:|---:|
| VietTiny-TTS (Minh Quan) | 0,99 MB | 3,2 % | 5,1 % | 2,37 | ~140, CPU |
| sanoTTS vi-nano | ~0,2 MB | 9,4 % | 9,4 % | 1,96 | 149, CPU |
| Piper vietnamita | 63 MB | 6,1 % | 9,1 % | 2,19 | 38, CPU |
| VieNeu-TTS Nano | 282 MB | 4,4 % | 4,0 % | 2,57 | 5-6, CPU |
| VieNeu-TTS v3 Turbo (voz de entrenamiento) | 336 MB | 4,8 % | 6,3 % | 3,31 | no medido en igualdad de condiciones |
| Supertonic 3 (F1 femenina) | 398 MB | 10,5 % | 6,3 % | 3,78 | 3,4, CPU |
| Supertonic 3 (M1 masculina) | 398 MB | 19,3 % | 9,4 % | 3,60 | 3,4, CPU |
| MMS-TTS vietnamita (Meta) | 145 MB | 12,4 % | 23,4 % | 2,82 | 3,7, CPU |
| edge-tts (Hoai My), requiere red | Servidor Microsoft | 3,5 % | 5,7 % | 2,58 | Depende de la red |
| VoxCPM2 (imitacion de voz Minh Quan) | 5 GB | 6,0 % | 4,6 % | 2,90 | 0,94, GPU |

Notas del autor: los tamanos no incluyen las bibliotecas auxiliares; UTMOS es una metrica de naturalidad poco fiable para vietnamita y solo debe tomarse como referencia; VieNeu Turbo y Supertonic 3 obtienen puntuaciones de naturalidad claramente superiores; VietTiny-TTS destaca en tamano, velocidad e inteligibilidad.

## Requisitos de hardware

- VRAM: no requiere GPU. El modelo esta disenado para ejecucion en CPU y la model card no reporta requisitos de memoria en GPU.
- GPU recomendadas: no aplica. Cualquier CPU moderna es suficiente; el autor midio con un Intel i5-14400F.
- GPU de consumo: no es necesario. El modelo cabe holgadamente en memoria en cualquier dispositivo; en int8 el conjunto pesa 0,99 MB mas los ficheros `voices/*.bin` y `vocab.json`.
- Opciones de despliegue: ONNX Runtime (ficheros `.onnx`), PyTorch (`viettiny.pt`), y la herramienta CLI del repositorio `say.py` (`python data/vi/say.py "texto" salida.wav voz [precision]`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, lo cual es esperable en un modelo de TTS.
- Latencia y rendimiento: primeros 3-4 ms de audio tras la carga del modelo; velocidad aproximada de 140x tiempo real en un Intel i5-14400F. El modelo debe cargarse junto con `voices/*.bin` y `vocab.json`.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VietTiny-TTS | 0,99 MB (int8 min) | Vietnamita | No aplica (TTS) | ~140x tiempo real en CPU, error de lectura 3,2 % | Apache 2.0 | Hugging Face + GitHub |
| sanoTTS vi-nano | ~0,2 MB | Vietnamita | No aplica (TTS) | 149x tiempo real en CPU, error de lectura 9,4 % | No disponible | No disponible en la informacion |
| Piper vietnamita | 63 MB | Vietnamita | No aplica (TTS) | 38x tiempo real en CPU, error 6,1 % | No disponible | No disponible en la informacion |
| VieNeu-TTS Nano | 282 MB | Vietnamita | No aplica (TTS) | 5-6x tiempo real en CPU, error 4,4 %, UTMOS 2,57 | No disponible | No disponible en la informacion |
| Supertonic 3 (F1) | 398 MB | Vietnamita | No aplica (TTS) | 3,4x tiempo real en CPU, UTMOS 3,78 | No disponible | No disponible en la informacion |
| MMS-TTS vietnamita | 145 MB | Vietnamita | No aplica (TTS) | 3,7x tiempo real en CPU, error 12,4 % | No disponible | No disponible en la informacion |

Frente a sus competidores, VietTiny-TTS destaca por su tamano minimo y su velocidad en CPU, con una tasa de error de lectura inferior a todos los modelos comparados. En cambio, su naturalidad (UTMOS 2,37) queda por debajo de VieNeu-TTS Nano (2,57) y, especialmente, de Supertonic 3 (3,78) y VieNeu-TTS v3 Turbo (3,31).

## Limitaciones y advertencias

- Version experimental (v0.1): el autor indica que el audio es claro y rapido pero aun no tan suave ni natural como el de modelos mas grandes.
- La evaluación automatica mediante Whisper large-v3-turbo se uso tambien para filtrar los datos de entrenamiento, lo que introduce un sesgo favorable en la metrica de error de lectura.
- UTMOS no es una metrica fiable para vietnamita; las cifras de naturalidad son orientativas.
- Solo soporta vietnamita; no hay capacidades multilingues.
- No hay informacion sobre sesgos de genero, dialecto o de otro tipo, ni sobre comportamiento ante texto no estandar (emojis, abreviaturas, mezcla con ingles).
- No se han documentado protocolos de uso responsable, filtros de contenido ni evaluacion humana detallada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia de los modelos base (KingNish/Chotu-TTS-v0.3) y del dataset sintetico (generado con VieNeu-TTS v3 Turbo) antes de desplegar en produccion.
- El autor advierte de que las diferencias de latencia y calidad pueden variar segun el hardware; las cifras de 140x corresponden a un Intel i5-14400F concreto.
- Los ficheros auxiliares (`voices/*.bin`, `vocab.json`) son obligatorios para cualquier fichero ONNX, por lo que el despliegue no puede limitarse al fichero `.onnx` de 0,99 MB.
- El repositorio de Hugging Face tiene 0 descargas y 0 me gusta en el momento de la consulta; el modelo no cuenta aun con validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/anhnq1130/VietTiny-TTS
- Repositorio GitHub: https://github.com/quzanh1130/VietTiny-TTS
- Ejemplos de audio (carpeta `samples/`): https://huggingface.co/anhnq1130/VietTiny-TTS/tree/main/samples
- Modelo base: https://huggingface.co/KingNish/Chotu-TTS-v0.3
