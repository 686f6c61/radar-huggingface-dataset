# DictionLabs/tinyasr-sl-engine-coreml

## Resumen

TinyASR Slovenian for Core ML es una conversión no oficial del paquete multilingüe `bg-sr-hr-bs-sl-mk` de TinyASR (TelegramMessenger/TinyASR) a formato Core ML, publicada por DictionLabs. El objetivo es ejecutar reconocimiento automático de voz (ASR) en esloveno directamente en iPhone, iPad y Mac aprovechando la Neural Engine de Apple, sin depender de servidores externos. El repositorio ocupa 0,1 GB y el paquete pesa 81 MB.

La pieza clave es que el modelo original, entrenado por Telegram sobre todo con el corpus YODAS v3 de ESPnet, se ha convertido sin reentrenamiento: los pesos en 4 bits se expandieron a Core ML, el encoder se almacena en 8 bits (con cómputo en 16 bits) y los otros tres submodelos en coma flotante de 32 bits. El paquete original cubre búlgaro, serbio, croata, bosnio, esloveno y macedonio, pero solo el esloveno (identificador de idioma 5) se ha medido para este repositorio.

Es relevante para desarrolladores que necesiten dictado o transcripción offline en el ecosistema Apple con un modelo de huella mínima, aunque con advertencias importantes: no se ha probado en iPhone, está pensado para habla leída y alucina la palabra "Hvala." en audio sin voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR de tipo encoder-decoder con módulos Prediction y Joint, estilo transducer; detalles del backbone no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 15 s de audio por ventana (ventanas deslizantes de ~9 s con 2 s de solape para grabaciones más largas) |
| Tipos de cuantizacion | Pesos originales en 4 bits; conversión Core ML con encoder en 8 bits (cómputo 16 bits) y resto de submodelos en float32 |
| Idiomas soportados | Esloveno (único medido; el paquete de origen incluye además búlgaro, serbio, croata, bosnio y macedonio) |
| Licencia | Apache-2.0 (el clip `check.wav` es CC BY 4.0) |
| Formato de pesos | Core ML (`Features.mlmodelc`, `Encoder.mlmodelc`, `Prediction.mlmodelc`, `Joint.mlmodelc`) |

## Arquitectura y entrenamiento

El modelo deriva de `TelegramMessenger/TinyASR` en el commit `0b8ad96c02`, concretamente el paquete de 4 bits `models/bg-sr-hr-bs-sl-mk.tzf.gz`. La conversión a Core ML se organiza en cuatro submodelos: `Features.mlmodelc` transforma hasta 15 s de audio a 16 kHz en características; `Encoder.mlmodelc` produce una fila cada 40 ms con pesos en 8 bits y cómputo en 16 bits, orientado a la Neural Engine; `Prediction.mlmodelc` y `Joint.mlmodelc` reciben los últimos seis tokens y una fila para predecir el siguiente token, su probabilidad y los frames a saltar, ejecutándose en el procesador. El vocabulario tiene 2.079 tokens y el token blank es 2079.

No hubo entrenamiento durante la conversión: los pesos en 4 bits se expandieron, el encoder se almacenó en 8 bits y los demás submodelos en float32. No se incluyen el beam search, la detección de voz ni el post-procesado de texto de Telegram. Según Telegram, los datos de entrenamiento provienen principalmente de YODAS v3 (ESPnet), un corpus de audio de YouTube con licencias Creative Commons (CC BY 3.0). El bucle de lectura aplica reglas deterministas: un blank avanza al menos un frame, hasta cinco tokens pueden permanecer en el mismo frame antes de avanzar uno, y un último token que se prolonga más allá del final cuenta.

## Capacidades

- Reconocimiento automático de voz en esloveno con ventanas de hasta 15 s de audio a 16 kHz mono.
- Procesamiento de grabaciones largas mediante ventanas deslizantes de unos 9 s cortadas en puntos silenciosos, con 2 s de solape por lado.
- Selección de idioma mediante el parámetro `language` del encoder (esloveno = 5), aunque solo se ha medido el esloveno.
- Ejecución 100 % local en Apple Silicon vía Core ML, con el encoder en Neural Engine y el resto en CPU.
- Incluye `check.wav` (7,3 s) y su transcripción de referencia («To je pomemben način ločevanja nekaterih glagolov in predmetov.») para autoverificar que el dispositivo calcula correctamente tras la carga.
- Decodificación greedy integrada en la lógica de la aplicación (no se incluye beam search).
- No incluye detección de voz ni post-procesado de texto; estas funciones deben implementarse en la app anfitriona.

## Casos de uso

- Dictado offline en apps de notas para Mac: el paquete de 81 MB cabe en el bundle y la Neural Engine procesa ventanas de 15 s, permitiendo transcripción local sin conexión en esloveno.
- Transcripción de reuniones grabadas en Mac: dividiendo el audio en ventanas de ~9 s con solape y cortes en silencios, se obtienen transcripciones en local sin enviar datos a la nube.
- Subtitulado de vídeos en esloveno: procesar la pista de audio por tramos y ensamblar los segmentos mediante ventanas deslizantes con 2 s de contexto.
- Asistentes de voz en apps para iPad: el modelo puede alimentar un dictado de campo de texto siempre que se añada delante un detector de voz, dado que el modelo escribe «Hvala.» en silencio.
- Verificación de integración en dispositivos Apple: el clip `check.wav` y su transcripción sirven como test de humo en la app tras cargar los `.mlmodelc` para confirmar que el dispositivo computa igual que la referencia.
- Prototipado de ASR en entornos Apple sin GPU dedicada: al ejecutarse en Neural Engine con un encoder de 8 bits, es adecuado para pruebas de concepto en apps iOS/macOS antes de decidir una solución en la nube.

## Benchmarks y rendimiento

Resultados medidos por el autor en Neural Engine de un Mac, con tasa de palabras erróneas (%) y decodificación greedy:

| Conjunto de prueba | Este build | Runtime de Telegram (mismo paquete) |
|---|---|---|
| FLEURS test, 100 clips | 14,0 | 13,6 |
| Common Voice 17 test, 100 clips | 8,6 | 8,8 |
| Common Voice, 12 grabaciones por hablante, ~90 s unidas | 7,5 | 5,0 |
| FLEURS, 10 grabaciones de ~90 s unidas | 13,5 | 17,5 |

## Requisitos de hardware

- Diseñado para Apple Silicon: Neural Engine (encoder) y CPU (Features, Prediction, Joint).
- Requiere iOS 17 o macOS 14 como mínimo.
- Huella del repositorio: 0,1 GB; el paquete de modelo pesa 81 MB.
- No probado en iPhone ni con dictado real; las mediciones son exclusivamente en un Mac.
- Opciones de despliegue: Core ML en apps nativas (`.mlmodelc`). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos en la información disponible. El único punto de referencia es el runtime original de Telegram sobre el mismo paquete, cuyos resultados aparecen en la tabla de benchmarks.

## Limitaciones y advertencias

- Solo se ha probado en un Mac; no se ha verificado en iPhone ni con dictado real.
- Los resultados corresponden a habla leída; la conversación espontánea producirá más errores.
- Alucina la palabra «Hvala.» en audio sin voz, incluso en silencio puro (comportamiento idéntico al runtime de Telegram). Es obligatorio anteponer una comprobación de voz.
- En 7 de 20 grabaciones con una pausa de 12 s interna también generó «Hvala.».
- En grabaciones de más de 11 s omite palabras en la unión de ventanas: 15 casos en 46 grabaciones.
- De 95 clips sin voz (silencio, ruido, calle, café, metro), 5 no produjeron texto y los otros 90 sí.
- Solo el esloveno está medido; los otros idiomas del paquete no se han validado.
- No es una publicación oficial de Telegram y no cuenta con su respaldo.
- No incluye detección de voz, beam search ni post-procesado de texto, lo que traslada responsabilidad al desarrollador.
- Licencia Apache-2.0 para los ficheros del modelo; `check.wav` es CC BY 4.0 y los datos de entrenamiento (YODAS v3) tienen atribución CC BY 3.0 por fuente.

## Enlaces

- Repositorio: https://huggingface.co/DictionLabs/tinyasr-sl-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento (YODAS v3): https://huggingface.co/datasets/espnet/yodas3
- Dataset del clip de verificación (FLEURS): https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
