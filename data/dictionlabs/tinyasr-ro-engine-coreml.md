# DictionLabs/tinyasr-ro-engine-coreml

## Resumen

TinyASR Romanian for Core ML es una conversión a Core ML del paquete `ro-sq` de TinyASR, el modelo de reconocimiento automático de voz de Telegram. Lo publica DictionLabs como un artefacto listo para ejecutarse en el Neural Engine de dispositivos Apple (iPhone, iPad y Mac) con un tamaño de repositorio de unos 0,1 GB (el paquete original son 81 MB). No es una versión oficial de Telegram ni está respaldada por la compañía: se trata de una conversión propia con pesos de 4 bits expandidos y reempaquetados. Es relevante porque permite desplegar ASR en local, sin red, en hardware de consumo Apple con requisitos mínimos: el modelo acepta hasta 15 segundos de audio de 16 kHz por ventana y tiene un vocabulario de 2.079 tokens (más el token en blanco 2079). El paquete contiene rumano y albanés; solo se ha medido el rendimiento en rumano. Incluye además un clip de verificación (`check.wav`, 7,0 s, extraído de FLEURS) para comprobar que el dispositivo calcula correctamente tras la carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR híbrido tipo CTC-transducer (encoder + predictor + joint) convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 15 s de audio de 16 kHz por ventana; audio más largo troceado en ventanas con solapamiento de 2 s a cada lado y ~9 s de audio nuevo por corte |
| Tipos de cuantizacion | Encoder con pesos a 8 bits (cómputo en 16 bits); demás componentes en float32; el origen era un pack de 4 bits |
| Idiomas soportados | Rumano (código de idioma 0 en el encoder) y albanés (presentes en el pack); solo rumano medido. ISO: `ro` |
| Licencia | Apache-2.0 (los ficheros del modelo); `check.wav` bajo CC BY 4.0 |
| Formato de pesos | Core ML (`Features.mlmodelc`, `Encoder.mlmodelc`, `Prediction.mlmodelc`, `Joint.mlmodelc`) y `vocab.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `TelegramMessenger/TinyASR` (commit `0b8ad96c02`), un sistema ASR empaquetado originalmente en un fichero `models/ro-sq.tzf.gz` de 4 bits. DictionLabs lo ha convertido a Core ML sin entrenamiento adicional: expande los pesos de 4 bits y almacena el encoder en 8 bits con cómputo en 16 bits (destinado al Neural Engine), mientras que los otros tres submódulos (`Features`, `Prediction`, `Joint`) quedan en float32. `Features.mlmodelc` transforma hasta 15 s de audio de 16 kHz y su longitud en características; `Encoder.mlmodelc` produce una fila por cada 40 ms de audio; `Prediction` y `Joint` reciben los últimos seis tokens y una fila y devuelven el siguiente token, su probabilidad y el número de frames a saltar. No se incluyen la búsqueda por haz (beam search), la detección de voz ni el acabado de texto del runtime de Telegram.

Los datos de entrenamiento, según declara Telegram, provienen principalmente de YODAS v3 de ESPnet (corpus de audio de YouTube bajo licencias Creative Commons, CC BY 3.0 en la atribución citada). No consta en la información disponible qué técnica de optimización (RLHF, DPO u otra) se aplicó durante el entrenamiento original. El bucle de lectura de la conversión es GREEDY con reglas propias: un token en blanco avanza al menos un frame; como máximo cinco tokens pueden permanecer en un frame antes de avanzar uno; un último token que pasa del final cuenta.

## Capacidades

- Reconocimiento automático de voz offline para rumano (y presencia de albanés en el vocabulario del pack).
- Transcripción de clips de hasta 15 s en una sola ventana; grabaciones más largas se transcripcionan por ventanas de ~9 s con solapamiento de 2 s.
- Detección de segmentos sin voz de forma implícita: el modelo produjo texto vacío en 92 de 95 clips sin habla.
- Ejecución en el Neural Engine de Apple (macOS 14 / iOS 17 como mínimo) y en CPU/GPU según el runtime Core ML.
- Incluye `check.wav` (7,0 s) para autoverificación del dispositivo tras cargar el modelo.
- No incluye (frente al paquete original) búsqueda por haz, detección de voz ni acabado de texto.
- Sin tool calling, sin modo de pensamiento ni capacidades multimodales más allá del audio.

## Casos de uso

- Dictado offline en apps de notas para iPhone, iPad y Mac: el modelo se ejecuta en el Neural Engine con 81 MB de pesos y ~15 s por ventana, suficiente para dictado por frases en rumano.
- Transcripción de reuniones en local: se trocea el audio en ventanas de ~9 s con solapamiento de 2 s y se ensambla el texto; evita subir audio a la nube.
- Subtitulado de vídeos cortos en rumano: procesar clips de menos de 15 s directamente y unir el texto entre ventanas para grabaciones más largas.
- Aplicaciones de accesibilidad: dictado y control por voz en dispositivo, sin dependencia de red ni de APIs externas.
- Anotación de datasets de voz en rumano: preetiquetado masivo de audios con FLEURS o similares, con revisión humana posterior; el modelo base proviene de YODAS v3.
- Verificación de despliegue en dispositivos Apple: usar `check.wav` como prueba de integración tras cargar los submodelos en una app nativa.
- Transcripción de entrevistas y notas de campo en zonas con conectividad limitada.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre el Neural Engine de un Mac, en porcentaje de palabras erróneas (WER) con lectura greedy:

| Conjunto | Esta conversión | Runtime de Telegram (mismo pack, greedy) |
|---|---|---|
| FLEURS test, 100 clips | 12,5 % | 12,1 % |
| FLEURS, 10 grabaciones de 90 s o más, clips unidos | 13,0 % | 16,7 % |

El runtime de Telegram leía cada grabación en una sola pieza sin detección de voz; esta conversión aplica ventanas. En 95 clips sin habla (silencio, ruido, calle, voces de cafetería, metro), 92 dieron texto vacío y 3 devolvieron unas pocas palabras. En 61 grabaciones de más de 11 s se detectaron 7 fragmentos de 8 o más letras seguidos perdidos, mayoritariamente en las juntas entre ventanas.

## Requisitos de hardware

- VRAM/memoria: repositorio de 0,1 GB; el paquete original de 81 MB; el encoder en 8 bits requiere muy poca memoria (estimación no disponible).
- GPU/dispositivos recomendados: Neural Engine de Mac (medido en el autor), iPhone e iPad con iOS 17 o superior y macOS 14 o superior.
- Cabe en hardware de consumo: sí, en dispositivos Apple con Neural Engine; también en CPU/GPU mediante el runtime Core ML.
- Despliegue: Core ML nativo (`.mlmodelc`) en apps Swift/Objective-C; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: no disponibles en la información proporcionada; se sugiere probar `check.wav` (7,0 s) como referencia tras cargar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TinyASR Romanian for Core ML (este) | no disponible (paquete 81 MB) | 15 s por ventana, audio largo por tramos | Apache-2.0 (check.wav CC BY 4.0) | Hugging Face, Core ML | WER 12,5 % en FLEURS test (100 clips); solo rumano medido |
| TelegramMessenger/TinyASR (origen) | no disponible | no disponible | Apache-2.0 | Hugging Face | Pack `ro-sq` de 4 bits; WER 12,1 % en FLEURS test con su runtime |
| Whisper (otros tamaños) | 39 M a 1,5 G | 30 s | MIT (según versión) | Múltiples formatos | Multilingüe; WER en rumano no disponible en esta información |
| Otros modelos ASR en rumano | no disponible | no disponible | no disponible | no disponible | Sin datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Solo probado en un Mac; no se ha probado en iPhone ni con dictado real.
- Los números son para habla leída; la conversación libre producirá más errores.
- Pérdida de fragmentos entre ventanas: 7 fragmentos de 8 o más letras en 61 grabaciones de más de 11 s.
- Ventana máxima de 15 s; para audios más largos hay que trocear y unir manualmente con cuidado (una ventana que empieza en mitad de una frase puede no escribir nada hasta la siguiente).
- El paquete contiene rumano y albanés, pero solo se midió rumano (código de idioma 0).
- Requiere iOS 17 o macOS 14; no hay soporte documentado para otros sistemas.
- Es una conversión no oficial: Telegram no ha revisado ni respaldado el modelo.
- Riesgo de alucinación: 3 de 95 clips sin habla devolvieron algunas palabras.
- No incluye búsqueda por haz ni detección de voz del runtime original; esto puede degradar la calidad en producción frente al paquete original.
- Licencia Apache-2.0 para los pesos; el clip `check.wav` es CC BY 4.0 y los datos de entrenamiento (YODAS v3) imponen atribución CC BY 3.0 según el autor.
- Sesgos: no se documentan sesgos específicos en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-ro-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
