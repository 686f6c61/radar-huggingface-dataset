# luokelabs/Qwen3-ASR-0.6B-CoreAI-ANE

## Resumen

Qwen3-ASR-0.6B-CoreAI-ANE es una version cuantizada y empaquetada del modelo de reconocimiento automatico de voz Qwen3-ASR-0.6B de Alibaba Cloud, publicada por Luoke Labs como lanzamiento de investigacion. Su proposito es ejecutar el pipeline completo de audio a texto (codificador de audio mas decodificador de texto) de forma integra en la Apple Neural Engine (ANE) bajo macOS 27 e iOS 27, sin utilizar la GPU, en un paquete de 643 MB.

El modelo combina un codificador de audio de 18 capas con ventana de 8 segundos y 104 tokens con mascara de clave, y un decodificador de texto dividido en cuatro bloques de 7 capas con KV de 512 tokens, ambos compilados con el framework Core AI de Apple. La cuantizacion es mixta: GPTQ de 4 y 6 bits en el codificador, GPTQ de 4 bits con proyecciones de salida en 8 bits en el decodificador, y una tabla de embeddings mapeada en memoria de 151.936 x 1.024 en formato uint8 con escalas bf16.

Es relevante porque demuestra que un modelo ASR de 0,6B parametros puede ejecutarse con latencia de 218 ms por clip en un iPhone 17 Pro Max con 609 MiB de memoria pico, manteniendo una precision casi identica a la version de referencia de 1,1 GB (92,51 % frente a 92,60 % en chino). Se trata de un lanzamiento de investigacion sin garantias de soporte ni actualizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio (18 capas, ventana de 8 s, 104 tokens) + decodificador de texto (4 bloques de 7 capas, KV 512), compilados en Core AI |
| Parametros totales | 0,6B (heredados de Qwen/Qwen3-ASR-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de historial KV (una locucion de aproximadamente 25-30 s) |
| Tipos de cuantizacion | GPTQ 4-bit y 6-bit (codificador); GPTQ 4-bit con down_proj 6-bit y k_proj INT8 (decodificador); embeddings uint8 con escalas bf16; proyecciones de salida 8-bit |
| Idiomas soportados | zh, en, ja, ko, fr, de, es, it |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-ASR-0.6B, Copyright 2026 Alibaba Cloud) |
| Formato de pesos | Paquetes Core AI (`x6.aimodel`, `cai_d6k8n`), tabla de embeddings `embed.q8` mapeada en memoria, tokenizer en JSON |
| Tamano del repositorio | 0,6 GB (643 MB el modelo completo) |
| Hardware objetivo | Apple Neural Engine (macOS 27, iOS 27) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura es un sistema encoder-decoder de reconocimiento de voz. El codificador de audio (`x6.aimodel`) tiene 18 capas, procesa ventanas de 8 segundos y produce 104 tokens con una mascara de clave; usa tablas de busqueda GPTQ en 4 bits para las capas 0-5 y 6 bits para las capas 6-17, con proyecciones de salida en 8 bits. El decodificador de texto (`cai_d6k8n`) se divide en cuatro chunks (`chunk0` a `chunk3`) de 7 capas cada uno, con una entrada de 64 filas (`p64`) y KV de 512; emplea GPTQ 4-bit, `down_proj` en 6 bits y `k_proj` en INT8. La tabla de embeddings (`embed.q8`) almacena 151.936 x 1.024 valores como codigos uint8 seguidos de escalas bf16 y sesgos bf16 (uno por cada 64 valores), expandiendose exactamente a la tabla fp16 y disenada para `mmap`.

El empaquetado usa el framework Core AI de Apple y etiquetas de decodificacion especulativa. Las normas se escriben con `amax + 1e-3` para permitir la compilacion anticipada con `xcrun coreai-build` para la ANE, aunque esos ficheros precompilados no se han probado en telefono. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada; el modelo es una cuantizacion del base Qwen/Qwen3-ASR-0.6B, por lo que su entrenamiento corresponde al modelo original.

## Capacidades

- Reconocimiento automatico de voz (speech-to-text) en ocho idiomas: chino, ingles, japones, coreano, frances, aleman, espanol e italiano.
- Deteccion automatica de idioma (`--language auto`) y soporte de cambio de codigo (code-switching) chino-ingles.
- Ejecucion completa en la Apple Neural Engine sin uso de GPU (uso de GPU: 0).
- Baja huella de memoria: 609 MiB pico en iPhone 17 Pro Max (479 MiB en ANE).
- Carga rapida tras la primera compilacion: 0,06 s en cargas posteriores frente a unos 60 s en la primera.
- Integracion en aplicaciones de transcripcion en vivo junto a un modelo de hablante (probado en iPhone 15 Plus con una grabacion de 17 minutos).
- Decodificacion especulativa (etiqueta `speculative-decoding`).
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion en vivo en aplicaciones iOS: el modelo puede integrarse en una app de transcripcion en tiempo real; en un iPhone 15 Plus se midio una mediana de 86 ms por frase finalizada junto a un modelo de hablante, con un crecimiento de memoria de unos 10 MB durante 17 minutos de grabacion.
- Notas de voz y dictado en macOS: con 609 MiB de memoria pico y 218 ms por clip en un iPhone 17 Pro Max, es adecuado para transcripcion local de grabaciones cortas (hasta 25-30 s por locucion) sin conexion a red ni GPU.
- Procesamiento en el dispositivo por privacidad: al ejecutarse integramente en la ANE sin GPU ni servicios externos, encaja en escenarios donde el audio no puede salir del dispositivo, como aplicaciones medicas o corporativas.
- Subtitulado de contenido multilingue: los ocho idiomas soportados y la deteccion automatica de idioma permiten generar subtitulos para videos en chino, ingles, japones, coreano, frances, aleman, espanol e italiano, segmentando el audio en pausas para respetar la ventana de 512 tokens.
- Investigacion sobre inferencia en ANE: el repositorio de scripts (`luokelabs/qwen3-asr-0.6b-ane`) y las cifras de precision y latencia sirven como referencia para estudiar cuantizacion mixta y despliegue de modelos ASR en hardware Apple.
- Integracion en pipelines de accesibilidad: transcripcion de conversaciones para personas con discapacidad auditiva en tiempo real, aprovechando la baja latencia y el bajo consumo de memoria del paquete de 643 MB.

## Benchmarks y rendimiento

Precision del modelo, comparado con la referencia (mismo modelo con decodificador INT8 y codificador de 8 bits, 1,1 GB), en grabaciones completas sobre la ANE de un M3 Pro:

| Prueba | Referencia | Esta version |
|---|---:|---:|
| Chino, 1.500 clips de Common Voice | 92,60 % | 92,51 % |
| Chino + code-switching, 300 clips (AISHELL, Common Voice, ASCEND) | 94,91 % | 94,63 % |
| 7 idiomas extranjeros, 525 clips de FLEURS | 92,76 % | 92,19 % |

Rendimiento en iPhone 17 Pro Max (iOS 27, 300 clips):

| Metrica | Valor |
|---|---:|
| Memoria pico de la app | 609 MiB (ANE 479) |
| Uso de GPU | 0 |
| Primera carga (compila para ANE) | unos 60 s |
| Cargas posteriores | 0,06 s |
| Clip completo, mediana | 218 ms (telefono ligeramente caliente) |

En iPhone 15 Plus (A16), en una app de transcripcion en vivo junto a un modelo de hablante con una grabacion de 17 minutos: sin crecimiento mas alla de unos 10 MB, mediana de 86 ms por frase finalizada, 577 MB de memoria ANE para ambos modelos y primera carga de 67 s. No se midieron consumo de bateria, grabaciones con microfono en salas ruidosas ni idiomas distintos de los ocho indicados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: Apple Neural Engine bajo macOS 27 en Apple silicon o iOS 27, con el framework Core AI de Apple.
- Memoria: 609 MiB pico de app en iPhone 17 Pro Max (479 MiB en ANE); 577 MB de ANE para el modelo ASR y un modelo de hablante en iPhone 15 Plus.
- Almacenamiento: mantener 15 GB libres para evitar `nilError` por purga del programa compilado en cache.
- No cabe en GPU consumer NVIDIA ni en otros aceleradores: el paquete esta compilado especificamente para la ANE y no usa GPU.
- Despliegue: scripts de `luokelabs/qwen3-asr-0.6b-ane` (`scripts/setup.sh`, `scripts/download.sh`) y `transcribe.py` con Python; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia: mediana de 218 ms por clip en iPhone 17 Pro Max; 86 ms por frase finalizada en transcripcion en vivo en iPhone 15 Plus. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (chino Common Voice) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-CoreAI-ANE | 0,6B | 512 tokens KV (25-30 s) | 92,51 % | Apache 2.0 | Hugging Face (Luoke Labs) |
| Qwen3-ASR-0.6B (base) | 0,6B | No disponible | No disponible | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-ASR-1.7B-CoreAI-ANE | 1,7B | No disponible | No disponible | Apache 2.0 (heredada) | Hugging Face (Luoke Labs) |
| Referencia INT8 (mismo modelo) | 0,6B | 512 tokens KV | 92,60 % | Apache 2.0 | No publicada como repo independiente |

El modelo base Qwen3-ASR-0.6B es el origen de los pesos; esta version anade el empaquetado para ANE y la cuantizacion mixta. El hermano mayor Qwen3-ASR-1.7B-CoreAI-ANE ofrece mas capacidad pero mayor huella; en la model card se menciona que el 1.7B podia confundir voz con silencio y responder idioma "None" con palabras calientes y deteccion automatica de idioma, algo que no ocurrio en 903 clips con esta version.

## Limitaciones y advertencias

- Longitud: el historial KV de 512 tokens solo cubre una locucion de unos 25-30 s; el audio mas largo debe cortarse en pausas.
- Chino: el modelo a veces escribe caracteres tradicionales; una aplicacion deberia convertir la salida a simplificado.
- Repeticion descontrolada: no se observo en las pruebas, pero se recomienda limitar la longitud de salida en aplicaciones.
- `nilError` al cargar: suele deberse a que el sistema purgo el programa compilado con poco espacio en disco; hay que borrar esa entrada de la cache de Core AI y recargar, manteniendo 15 GB libres.
- Ficheros precompilados con `xcrun coreai-build` no probados en telefono.
- No medido: consumo de bateria, grabaciones con microfono en salas ruidosas, idiomas fuera de los ocho soportados.
- Lanzamiento de investigacion sin garantias de soporte ni actualizaciones.
- Licencia Apache 2.0: al redistribuir los pesos o derivados deben conservarse `LICENSE` y `NOTICE` y marcar los cambios propios.
- Riesgo de alucinacion en ASR no cuantificado en la informacion disponible; la precision en idiomas extranjeros (92,19 %) es inferior a la de chino (92,51 %) y la referencia (92,76 %).
- Dependencia estricta de macOS 27 o iOS 27 y del framework Core AI; no es portable a otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/luokelabs/Qwen3-ASR-0.6B-CoreAI-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo hermano 1.7B: https://huggingface.co/luokelabs/Qwen3-ASR-1.7B-CoreAI-ANE
- Repositorio de scripts de compilacion: https://github.com/luokelabs/qwen3-asr-0.6b-ane
