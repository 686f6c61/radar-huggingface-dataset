# DictionLabs/tinyasr-no-engine-coreml

## Resumen

TinyASR Norwegian para Core ML es una conversión no oficial del paquete multilingüe `nl-sv-no-da-is-af` de TinyASR, desarrollado originalmente por Telegram, realizada por DictionLabs. El modelo realiza reconocimiento automático del habla (ASR) en noruego (bokmål y nynorsk) y está empaquetado como modelos Core ML para su ejecución en iPhone, iPad y Mac aprovechando el Neural Engine y la CPU.

El repositorio ocupa aproximadamente 0,1 GB e incluye el encoder en pesos de 8 bits (cómputo en 16 bits) y los modelos de predicción y joint en flotantes de 32 bits, además de un vocabulario de 3.615 tokens y un clip de verificación (`check.wav`) para comprobar que el dispositivo ejecuta correctamente el modelo. No se ha realizado ningún entrenamiento adicional: es una conversión directa del paquete de 4 bits distribuido por Telegram.

Su relevancia radica en que permite ejecutar ASR de forma local y sin conexión en dispositivos Apple con requisitos moderados (iOS 17 o macOS 14), ofreciendo una alternativa al runtime propio de Telegram con soporte para grabaciones largas mediante ventanas deslizantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyASR (encoder + modelos de predicción y joint, estilo transducer) convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Ventanas de hasta 15 s de audio a 16 kHz; grabaciones largas mediante solapamiento (~9 s de audio nuevo por ventana, 2 s de margen a cada lado) |
| Tipos de cuantizacion | Encoder con pesos de 8 bits (cómputo en 16 bits); predicción y joint en flotantes de 32 bits; origen en 4 bits expandido |
| Idiomas soportados | Noruego (bokmål y nynorsk) medido en este repositorio; el paquete de origen incluye neerlandés, sueco, danés, islandés y afrikáans |
| Licencia | Apache-2.0 (el clip `check.wav` es CC BY 4.0) |
| Formato de pesos | Core ML (`.mlmodelc`); vocabulario en `vocab.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TinyASR de Telegram, compuesta por un encoder que transforma características acústicas (audio de 16 kHz) en una fila por cada 40 ms, y dos módulos de predicción y joint que generan el siguiente token, su probabilidad y los frames a saltar. La conversión a Core ML mantiene el encoder en pesos de 8 bits con cómputo en 16 bits para el Neural Engine, mientras que los modelos de predicción y joint se almacenan en flotantes de 32 bits para ejecutarse en la CPU. No se ha realizado ningún entrenamiento durante la conversión.

Los datos de entrenamiento originales, según Telegram, provienen principalmente de YODAS v3 de ESPnet, un corpus de audio de YouTube con licencias Creative Commons (CC BY 3.0). La conversión no incluye la búsqueda por haz (beam search), la detección de voz ni el acabado de texto del runtime de Telegram. Como innovación práctica, la implementación añade una lectura en ventanas con solapamiento para grabaciones largas, que mejora notablemente los resultados frente a la lectura en una sola pieza del runtime original.

## Capacidades

- Reconocimiento automático del habla en noruego (bokmål y nynorsk) para audio de hasta 15 s por ventana.
- Procesamiento de grabaciones largas mediante ventanas deslizantes con solapamiento y corte en puntos silenciosos.
- Ejecución local en dispositivos Apple (iPhone, iPad, Mac) con Neural Engine y CPU.
- Detección implícita de ausencia de voz: en 90 de 95 clips sin habla no generó texto.
- Vocabulario de 3.615 tokens con token en blanco en la posición 3615.
- Clip de verificación (`check.wav`) para validar que el dispositivo computa correctamente el modelo.
- Soporte multilingüe del paquete de origen (neerlandés, sueco, noruego, danés, islandés y afrikáans), seleccionable mediante el parámetro `language` del encoder (noruego = 2).
- No incluye detección de voz, beam search ni acabado de texto del runtime de Telegram.

## Casos de uso

- Dictado por voz en aplicaciones iOS y macOS: el modelo procesa audio de hasta 15 s por ventana en el Neural Engine, permitiendo transcripción local sin conexión y con baja latencia en iPhone, iPad y Mac (requiere iOS 17 o macOS 14).
- Transcripción de notas de voz largas: la lectura en ventanas con solapamiento permite transcribir grabaciones de 90 s o más con una tasa de error de palabras del 11,1 %, muy inferior al 38,5 % del runtime de Telegram sin detección de voz.
- Accesibilidad y subtitulado en tiempo real: al ejecutarse íntegramente en el dispositivo, puede integrarse en apps de accesibilidad para generar subtítulos de conversaciones en noruego sin enviar audio a la nube.
- Procesamiento de audio en entornos sin conectividad: útil en aplicaciones de campo, periodismo o investigación donde el audio no puede salir del dispositivo por requisitos de privacidad.
- Verificación de integración en pipelines de desarrollo: el clip `check.wav` (8,8 s) permite comprobar automáticamente tras la carga que el dispositivo computa el modelo correctamente antes de exponerlo al usuario.
- Aplicaciones multilingües nórdicas: aunque solo el noruego está medido, el encoder acepta el idioma como parámetro, lo que permite cubrir neerlandés, sueco, danés, islandés y afrikáans con el mismo paquete.
- Prototipado de asistentes de voz locales: al no requerir servidor ni conexión, es adecuado para prototipos de asistentes de voz en macOS que necesiten transcripción con requisitos de memoria reducidos (repo de ~0,1 GB).

## Benchmarks y rendimiento

Medido en el Neural Engine de un Mac, con tasa de palabras erróneas en % y lectura greedy:

| Conjunto de prueba | Esta build | Runtime de Telegram (mismo paquete, greedy) |
|---|---|---|
| FLEURS test, 100 clips | 11,4 | 9,9 |
| FLEURS, 10 grabaciones de 90 s o más, clips unidos | 11,1 | 38,5 |

Resultados adicionales:
- En 95 clips sin habla (silencio, ruido, calle, voces de cafetería, metro), no generó texto en 90 casos; en los otros 5 produjo unas pocas palabras.
- En 74 grabaciones de más de 11 s, faltaron 5 fragmentos de 8 o más letras consecutivas, principalmente en las uniones entre ventanas.
- Escribió el marcador `<|nocaptions|>` en 4 clips sin habla (se recomienda cortar el texto a partir de `<|`).

## Requisitos de hardware

- Tamaño del repositorio: ~0,1 GB; el paquete original de Telegram ocupa 87 MB.
- Ejecución en el Neural Engine del dispositivo (iPhone, iPad, Mac) con encoder en pesos de 8 bits y cómputo en 16 bits; predicción y joint en CPU con flotantes de 32 bits.
- Requiere iOS 17 o macOS 14 como mínimo.
- No se han probado en iPhone ni con dictado real: las mediciones son exclusivamente en un Mac.
- No se dispone de datos de latencia ni throughput en la información proporcionada.
- No aplica despliegue con vLLM, llama.cpp, Ollama o TGI: el formato es Core ML (`.mlmodelc`).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La única referencia directa es el runtime original de Telegram ejecutando el mismo paquete `nl-sv-no-da-is-af`:

| Aspecto | Esta build (Core ML) | Runtime de Telegram (mismo paquete) |
|---|---|---|
| Plataforma | Dispositivos Apple (iOS 17 / macOS 14) | Runtime propio de Telegram |
| Cuantización | Encoder 8 bits, predicción/joint 32 bits | Paquete original de 4 bits |
| FLEURS test, 100 clips (WER %) | 11,4 | 9,9 |
| Grabaciones largas (WER %) | 11,1 | 38,5 |
| Búsqueda por haz, detección de voz y acabado de texto | No incluidos | Incluidos |
| Licencia | Apache-2.0 | Apache-2.0 |

## Limitaciones y advertencias

- Solo probado en un Mac: no se ha probado en iPhone ni con dictado real.
- Los resultados corresponden a habla leída; la conversación libre producirá más errores.
- En 74 grabaciones de más de 11 s faltaron 5 fragmentos de 8 o más letras consecutivas, principalmente en las uniones entre ventanas.
- Escribió el marcador `<|nocaptions|>` en 4 clips sin habla; se recomienda cortar el texto a partir de `<|`.
- Solo se ha medido el noruego; el resto de idiomas del paquete (neerlandés, sueco, danés, islandés y afrikáans) no están evaluados en este repositorio.
- Las ventanas que empiezan a mitad de frase pueden no escribir nada hasta la siguiente, por lo que hay que unir el texto con cuidado.
- Es una conversión propia de DictionLabs, no una publicación oficial de Telegram, y Telegram no la ha revisado ni respaldado.
- Requiere iOS 17 o macOS 14.
- Licencia Apache-2.0 para los archivos del modelo, pero `check.wav` es CC BY 4.0 y los datos de entrenamiento originales provienen de YODAS v3 con CC BY 3.0 (consultar atribuciones por fuente).
- No se incluyen la búsqueda por haz, la detección de voz ni el acabado de texto del runtime de Telegram.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-no-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento (YODAS v3): https://huggingface.co/datasets/espnet/yodas3
- Dataset de evaluación (FLEURS): https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
