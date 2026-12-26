# litert-community/granite-4.2-3b

## Resumen

Granite 4.2 3B en formato LiteRT-LM es una conversión cuantizada del modelo base `ibm-granite/granite-4.2-3b` de IBM, publicada por la comunidad `litert-community` para su ejecución en dispositivos (*on-device*) mediante el runtime LiteRT-LM de Google. El repositorio ofrece varios ficheros `.litertlm` empaquetados en int4 e int8, con variantes específicas para GPU de Mac, GPU de móvil/PC y CPU, lo que permite desplegar un modelo de 3.000 millones de parámetros en teléfonos, portátiles y equipos de escritorio sin depender de la nube.

El modelo está orientado a generación de texto con capacidades de razonamiento (canal de pensamiento y etiquetas think en el chat template) y se distribuye bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales. Su relevancia actual radica en que demuestra que un LLM de 3B con razonamiento puede ejecutarse a velocidades interactivas (hasta 85,5 tok/s de decodificación en un Mac Studio M4 Max) en hardware de consumo, con huellas de memoria de entre 2,19 GB y 3,76 GB según la cuantización.

La información disponible no detalla la arquitectura interna, la longitud de contexto máxima del modelo base ni los idiomas soportados; los datos técnicos proceden principalmente de las mediciones de rendimiento publicadas en la model card y de los metadatos del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `ibm-granite/granite-4.2-3b`; formato de despliegue LiteRT-LM) |
| Parámetros totales | 3B (según el nombre del modelo; cifra exacta no disponible) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible como límite oficial; las pruebas se realizaron con contextos de 2.048, 4.096 y prompts de hasta ~3.600 tokens |
| Tipos de cuantización | int4 e int8 (ficheros `.litertlm`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); variantes para GPU de Mac, GPU composite (móvil/PC) y CPU |
| Tamaño de ficheros | int4: 2,19–2,20 GB; int8: 3,67–3,76 GB |
| Runtime requerido | LiteRT-LM 0.16–0.21 (los ficheros `v0200` requieren 0.20.0 o superior) |
| Tamaño del repositorio | 25,9 GB |
| Librería | `litert-lm` |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base `ibm-granite/granite-4.2-3b` (tipo de transformer, número de capas, dimensiones de atención o datos de entrenamiento) en la información proporcionada. La model card de esta conversión se centra en el empaquetado LiteRT-LM y en las mediciones de rendimiento por dispositivo, no en la arquitectura del modelo original.

Lo que sí se documenta es el proceso de conversión: los pesos del modelo base se cuantizan a int4 e int8 y se compilan en grafos LiteRT-LM optimizados por plataforma. La variante `mac_gpu_v0200` emplea un grafo con menos pasos por token que la variante `gpu_composite_v0200`, lo que se traduce en una velocidad de generación 1,10 veces mayor en un Apple M5 Max (LiteRT-LM 0.21.0, contexto de 4.096 tokens). El chat template incluye un canal de pensamiento (etiquetas think) que permite activar o desactivar el modo razonamiento. No se indica si el modelo base recibió RLHF, DPO u otro tipo de ajuste por preferencias.

## Capacidades

- Generación de texto en modo conversacional con chat template propio.
- Razonamiento explícito mediante canal de pensamiento (etiquetas think), activable o desactivable.
- Razonamiento matemático: puntuación de 80/100 en GSM8K con cuantización int4 y 90/100 con int8 (medido en CPU con LiteRT-LM 0.16.1).
- Copia fiable de cadenas numéricas largas en prompts de 2.300 a 3.600 tokens con los ficheros `v0200` en GPU (Mac M4 Max y PC con RTX 5080 Laptop).
- Ejecución en dispositivo (*on-device*) en Android (GPU y CPU), iOS, macOS, Windows y Linux.
- Soporte de tool calling, function calling, agentes y capacidades multimodales: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistentes locales en teléfonos Android: con el fichero `granite-4.2-3b_int4.litertlm` (2,19 GB) el modelo se ejecuta en la GPU de un Galaxy S26 a 15,6 tok/s de decodificación y 940 ms de TTFT, lo que permite asistentes conversacionales sin conexión con privacidad total.
- Aplicaciones de escritorio en macOS: el fichero `granite-4.2-3b_int4_mac_gpu_v0200.litertlm` alcanza 85,5 tok/s en un Mac Studio M4 Max (LiteRT-LM 0.16.0), adecuado para autocompletado, resúmenes y edición de texto integrados en apps nativas.
- Razonamiento matemático en dispositivos con más memoria: la variante int8 (3,76 GB) eleva GSM8K de 80 a 90 puntos, útil para tutores de matemáticas o calculadoras con explicación paso a paso en equipos con al menos 4 GB libres.
- Procesamiento de documentos largos en PC: los ficheros `v0200` copian correctamente números largos en prompts de 2.300 a 3.600 tokens, lo que habilita extracción de datos de facturas, informes o contratos en local.
- Inferencia en CPU sin GPU: en un Ryzen 7 5800X (4 hilos) el fichero GPU composite alcanza 16,4 tok/s con prompts de 128 tokens y 12,8 tok/s con prompts de 3.000, suficiente para clasificación, extracción y generación asistida en servidores modestos.
- Chat con modo razonamiento en PC con GPU de consumo: en un portátil con GeForce RTX 5080 Laptop el fichero `gpu_composite_v0200` funciona con LiteRT-LM 0.20.0 o superior, permitiendo asistentes técnicos con trazas de razonamiento visibles.
- Prototipado de agentes edge: el soporte del canal de pensamiento y de un chat template estándar permite construir pipelines de razonamiento multi-paso en entornos sin conectividad, como dispositivos industriales o vehículos.

## Benchmarks y rendimiento

La model card solo publica resultados de GSM8K y mediciones de velocidad por dispositivo; no hay datos de MMLU, HumanEval ni otros benchmarks.

| Benchmark | int4 (CPU, LiteRT-LM 0.16.1) | int8 (CPU, LiteRT-LM 0.16.1) |
|---|---|---|
| GSM8K | 80/100 | 90/100 |
| GSM8K (sin respuestas leídas del razonamiento) | hasta 55/100 | hasta 82/100 |

Mediciones de velocidad publicadas (edge-compat, 2026-08-31):

| Dispositivo | Backend | Decode | Prefill | TTFT |
|---|---|---|---|---|
| Galaxy S26 (SM8850) | GPU, int4 | 15,6 tok/s | 235 tok/s | 940 ms |
| Galaxy S26 (SM8850) | CPU, int4 | 9,8 tok/s | 22 tok/s | 9,28 s |
| Mac Studio M4 Max | GPU, int4 | 85,5 tok/s | 1.240 tok/s | 237 ms |
| Galaxy S26 (SM8850) | GPU, int8 | 9,2 tok/s | 241 tok/s | 960 ms |
| Mac Studio M4 Max | GPU, int8 | 70,7 tok/s | 1.208 tok/s | no disponible |

Otras mediciones de la model card: en un Ryzen 7 5800X (4 hilos, CPU) el fichero `int4_gpu_composite_v0200` alcanza 16,4 tok/s con prompt de 128 tokens y 12,8 tok/s con 3.000 tokens; el fichero `int4` alcanza 10,9 y 10,4 tok/s respectivamente. En un Apple M5 Max, el fichero `mac_gpu_v0200` es 1,10 veces más rápido que el `gpu_composite_v0200` (LiteRT-LM 0.21.0, contexto 4.096); el `int8_mac_gpu_v0200` es 1,22 veces más rápido que el `int8` en generación y 1,32 veces en prefill de 1.024 tokens, aunque el `mac_gpu_v0200` int4 es 1,6 veces más rápido que el int8 de Mac.

## Requisitos de hardware

- VRAM/RAM estimada: 2,19 GB para int4 (teléfono o PC), 2,20 GB para int4 GPU composite, 3,67 GB para int8 en Mac GPU y 3,76 GB para int8.
- GPU de móvil verificadas: Galaxy S26 (Snapdragon SM8850), Pixel 9 Pro (LiteRT-LM 0.21.0, contextos de 2.048 y 4.096) e iPhone 18 Pro (iOS 27.2).
- GPU de PC verificadas: GeForce RTX 5080 Laptop GPU con LiteRT-LM 0.20.0 o superior.
- GPU de Mac verificadas: Apple M4 Max y Apple M5 Max (Mac Studio M4 Max para las mediciones de velocidad).
- CPU: funciona en CPU de móvil, PC y Mac; en Ryzen 7 5800X con 4 hilos rinde entre 10,4 y 16,4 tok/s según el fichero.
- Memoria en CPU: añadir `--cache no` (o `cache_dir=":nocache"` en Python) dispara el uso de memoria de ~3 GB a ~15 GB; no se recomienda.
- Despliegue: exclusivamente mediante LiteRT-LM (versiones 0.16 a 0.21; los ficheros `v0200` exigen 0.20.0 o superior). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: ver tabla de benchmarks; la decodificación va de 9,2 tok/s (int8 en Galaxy S26 GPU) a 85,5 tok/s (int4 en Mac Studio M4 Max GPU).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de la misma categoría (3B en formato LiteRT-LM u otros modelos on-device). Las únicas comparaciones internas son entre las propias variantes de cuantización (int4 frente a int8, Mac GPU frente a GPU composite).

## Limitaciones y advertencias

- Precisión de copia numérica: con LiteRT-LM 0.20.0 o superior, los ficheros int4 e int8 copian números largos de forma menos fiable en prompts de más de 2.048 tokens; para esos casos hay que usar los ficheros `v0200`.
- GSM8K: parte de la puntuación int8 (90/100) y int4 (80/100) proviene de respuestas leídas del razonamiento sin respuesta final; sin ellas, las cifras bajan a 82 y 55 respectivamente.
- Errores en tiempo de ejecución: el fichero GPU composite imprime unas 1.100 líneas `ERROR:` al arrancar en CPU (la mayoría indican `allow_blockwise was not true`), aunque funciona.
- Compatibilidad: los ficheros `v0200` requieren LiteRT-LM 0.20.0 o superior; los nombres indican la versión mínima y mezclar versiones puede degradar el rendimiento. En Android no se recomiendan LiteRT-LM 0.18.0 ni 0.18.1 en GPU.
- Versiones futuras: en Mac con versiones posteriores de LiteRT-LM (0.22 o superior) se recomienda cronometrar ambos ficheros Mac antes de elegir.
- Memoria: no usar `--cache no` ni `cache_dir=":nocache"` en CPU; el consumo pasa de ~3 GB a ~15 GB.
- Idiomas, sesgos y alucinaciones: sin datos en la información proporcionada; al ser un modelo de 3B cuantizado es esperable una tasa de alucinación superior a la de modelos mayores, aunque no se cuantifica.
- Licencia: Apache 2.0, permisiva para uso comercial; no se documentan restricciones adicionales.
- El repositorio pesa 25,9 GB, aunque solo se necesita descargar el fichero `.litertlm` correspondiente al dispositivo (2,19–3,76 GB).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/granite-4.2-3b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Fichero Mac GPU int4: https://huggingface.co/litert-community/granite-4.2-3b/blob/main/granite-4.2-3b_int4_mac_gpu_v0200.litertlm
- Fichero GPU composite int4: https://huggingface.co/litert-community/granite-4.2-3b/blob/main/granite-4.2-3b_int4_gpu_composite_v0200.litertlm
- Registro de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/granite-4.2-3b-int4/CARD.md
- LiteRT-LM (runtime): no se incluye enlace en la información proporcionada.
