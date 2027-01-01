# DictionLabs/tinyasr-nl-engine-coreml

## Resumen

TinyASR Dutch for Core ML es una conversión no oficial del paquete multilingüe `nl-sv-no-da-is-af` de TinyASR (desarrollado por Telegram) al formato Core ML de Apple, publicada por DictionLabs. El modelo realiza reconocimiento automático de voz (ASR) en neerlandés sobre iPhone, iPad y Mac, aprovechando la Neural Engine mediante pesos cuantizados a 8 bits en el encoder. Ocupa 87 MB en disco y procesa audio de 16 kHz en ventanas de hasta 15 segundos.

La relevancia de esta ficha radica en que permite ejecutar ASR local y sin conexión en dispositivos Apple con un modelo de huella mínima, algo útil para aplicaciones de dictado, subtitulado o transcripción offline. La conversión no incluye la búsqueda por haz, la detección de voz ni el postprocesado de texto del runtime original de Telegram, por lo que el comportamiento difiere del paquete oficial. Solo el neerlandés ha sido evaluado en este repositorio, aunque el encoder acepta un identificador de idioma numérico para el resto de lenguas del paquete (sueco, noruego, danés, islandés y afrikáans).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base TelegramMessenger/TinyASR; encoder + predictor + joint, conversión a Core ML) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No aplica (audio de hasta 15 s por ventana; 16 kHz) |
| Tipos de cuantización | Pesos del encoder en 8 bits (cómputo en 16 bits); predictor y joint en float32; pesos originales del paquete en 4 bits expandidos |
| Idiomas soportados | Neerlandés (evaluado); el paquete base incluye sueco, noruego (bokmål y nynorsk), danés, islandés y afrikáans |
| Licencia | Apache-2.0 (el archivo `check.wav` es CC BY 4.0) |
| Formato de pesos | Core ML (`.mlmodelc`), más `vocab.json` y `check.wav` |

## Arquitectura y entrenamiento

El modelo deriva de `TelegramMessenger/TinyASR` en el commit `0b8ad96c02`, concretamente del paquete de 4 bits `models/nl-sv-no-da-is-af.tzf.gz`. La conversión a Core ML expande los pesos de 4 bits, almacena los del encoder en 8 bits con cómputo en 16 bits y mantiene los otros tres modelos en float32. No se realizó ningún entrenamiento adicional. Según Telegram, los datos de entrenamiento provienen principalmente de YODAS v3 (corpus de audio de YouTube con licencias Creative Commons, publicado por ESPnet, bajo CC BY 3.0).

La arquitectura se descompone en cuatro artefactos: `Features.mlmodelc` (extracción de características a partir de 15 s de audio a 16 kHz y su longitud), `Encoder.mlmodelc` (features a una fila por cada 40 ms, con pesos de 8 bits, pensado para la Neural Engine), `Prediction.mlmodelc` y `Joint.mlmodelc` (predicen el siguiente token, su probabilidad y los frames a saltar a partir de los últimos seis tokens y una fila). El vocabulario tiene 3.615 tokens, con el token en blanco en la posición 3615. No se incluyen la búsqueda por haz, la detección de voz ni el acabado de texto del runtime de Telegram.

## Capacidades

- Reconocimiento automático de voz en neerlandés sobre dispositivos Apple.
- Procesamiento de audio de 16 kHz en ventanas de hasta 15 segundos; para grabaciones más largas, ventaneo con ~9 s de solape y 2 s de margen a ambos lados, con corte en puntos silenciosos.
- Selección de idioma mediante el parámetro numérico `language` del encoder (neerlandés = 0); el paquete base abarca neerlandés, sueco, noruego (bokmål y nynorsk), danés, islandés y afrikáans, aunque solo el neerlandés está medido.
- Detección de silencio razonable: no devolvió texto en 92 de 95 clips sin habla (silencio, ruido, calle, voces de café, metro).
- Incluye un clip de verificación (`check.wav`, 7,7 s) con transcripción de referencia para comprobar que el dispositivo ejecuta el modelo correctamente.
- No soporta tool calling, agentes, visión ni audio más allá del ASR descrito.

## Casos de uso

- Dictado offline en iOS y macOS: el encoder de 8 bits destinado a la Neural Engine permite transcribir audio de hasta 15 s por ventana sin red, con un pie de modelo de 87 MB y requisitos de iOS 17 o macOS 14.
- Subtitulado local de grabaciones cortas: el ventaneo con solape de 2 s y corte en silencios permite encadenar transcripciones de audios de varios minutos en el dispositivo, sin enviar datos a servidores.
- Verificación de integridad del despliegue: `check.wav` y su transcripción de referencia permiten a la app confirmar tras el arranque que el dispositivo ejecuta el modelo con resultados correctos.
- Aplicaciones de accesibilidad en neerlandés: dictado de notas o mensajes en iPhone e iPad mediante integración de los `.mlmodelc` en un proyecto Swift/Xcode, aprovechando la Neural Engine.
- Prototipado de ASR multilingüe: aunque solo el neerlandés está medido, el parámetro `language` del encoder permite experimentar con las otras cinco lenguas del paquete base en un pipeline Core ML común.
- Transcripción offline de estudio o campo: para volúmenes moderados de audio en neerlandés en Mac, con 12,7 % de palabras erróneas en FLEURS test (100 clips) en modo greedy.

## Benchmarks y rendimiento

Mediciones proporcionadas por el autor en la Neural Engine de un Mac, porcentaje de palabras erróneas (WER, en %), lectura greedy:

| Conjunto | Esta conversión | Runtime de Telegram (mismo paquete, greedy) |
|---|---|---|
| FLEURS test, 100 clips | 12,7 | 12,7 |
| FLEURS, 10 grabaciones de 90 s o más (clips unidos) | 13,4 | 17,6 |

El runtime de Telegram leyó cada grabación en una sola pieza y sin su detección de voz; esta conversión ventanea las grabaciones largas. Además, el modelo no emitió texto en 92 de 95 clips sin habla (silencio, ruido, calle, voces de café, metro).

## Requisitos de hardware

- Hardware objetivo: dispositivos Apple con Neural Engine; requiere iOS 17 o macOS 14 como mínimo.
- Tamaño de almacenamiento: 87 MB (repositorio de 0,1 GB).
- VRAM: no aplica en el sentido tradicional; el cómputo se ejecuta en la Neural Engine con pesos del encoder en 8 bits y el resto en float32. La memoria exacta en RAM no está especificada en la información disponible.
- Despliegue: integración directa de los archivos Core ML (`Features.mlmodelc`, `Encoder.mlmodelc`, `Prediction.mlmodelc`, `Joint.mlmodelc`) en apps iOS/macOS mediante Xcode/Core ML. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo (RTX 4090 u otras): no aplica, es un modelo Core ML para Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DictionLabs/tinyasr-nl-engine-coreml | No disponible | 15 s por ventana, 16 kHz | Apache-2.0 | Hugging Face (0 descargas, 0 likes) | Conversión no oficial a Core ML, solo neerlandés medido |
| TelegramMessenger/TinyASR (paquete `nl-sv-no-da-is-af`) | No disponible | Ventana completa, runtime propio | Apache-2.0 | Hugging Face | Pesos en 4 bits; incluye búsqueda por haz, detección de voz y acabado de texto |
| Whisper (small/medium) de OpenAI | No disponible en la información | 30 s por ventana, 16 kHz | MIT | Hugging Face, amplio ecosistema | El autor no publica resultados comparativos con Whisper en la model card |

No se han publicado en la información disponible otros benchmarks ni comparativas con modelos alternativos.

## Limitaciones y advertencias

- El autor ha probado la conversión únicamente en un Mac; no está probada en iPhone ni con dictado real.
- Los números de WER son para habla leída; la conversación libre introducirá más errores.
- En 37 grabaciones de más de 11 s se perdieron 2 fragmentos de 8 o más letras consecutivas, principalmente en las uniones entre ventanas de lectura.
- Una ventana que empieza a mitad de frase puede no emitir nada hasta la siguiente, por lo que el empalme de textos debe hacerse con cuidado.
- La detección de voz, la búsqueda por haz y el acabado de texto del runtime de Telegram no están incluidas.
- Es una conversión propia de DictionLabs, no un lanzamiento oficial de Telegram, y Telegram no la ha revisado ni respaldado.
- Requiere iOS 17 o macOS 14.
-Los datos de entrenamiento (YODAS v3) provienen de audio de YouTube con licencias Creative Commons y se rigen por CC BY 3.0; el clip `check.wav` procede de FLEURS (Google, CC BY 4.0).
- No hay información sobre sesgos específicos del modelo en neerlandés, ni sobre el riesgo de alucinación fuera del ASR.

## Enlaces

- [Hugging Face: DictionLabs/tinyasr-nl-engine-coreml](https://huggingface.co/DictionLabs/tinyasr-nl-engine-coreml)
- [Modelo base: TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)
- [Dataset YODAS v3 (ESPnet)](https://huggingface.co/datasets/espnet/yodas3)
- [Dataset FLEURS (Google)](https://huggingface.co/datasets/google/fleurs)
- [Licencia Creative Commons BY 3.0](https://creativecommons.org/licenses/by/3.0/)
- [Licencia Creative Commons BY 4.0](https://creativecommons.org/licenses/by/4.0/)
