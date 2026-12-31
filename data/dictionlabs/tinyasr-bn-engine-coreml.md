# DictionLabs/tinyasr-bn-engine-coreml

## Resumen

TinyASR bengalí para Core ML es una conversión no oficial del paquete `bn` de TinyASR, el modelo de reconocimiento automático del habla desarrollado por Telegram, realizada por DictionLabs. El resultado es un conjunto de modelos Core ML de 77 MB que permite ejecutar reconocimiento de voz en bengalí directamente en el Neural Engine de iPhone, iPad y Mac, sin depender de servicios en la nube. El modelo base es TelegramMessenger/TinyASR, del que existe una versión de voz y backend de reconocimiento, y que está bajo licencia Apache-2.0.

La relevancia de esta ficha radica en que es una alternativa empaquetada para inferencia local en dispositivos Apple, con pesos del encoder cuantizados a 8 bits (cómputo en 16 bits) y el resto de componentes en punto flotante de 32 bits. No es un lanzamiento oficial de Telegram ni ha sido verificado por la compañía. El modelo está orientado a reconocimiento de voz en bengalí a partir de audio de 16 kHz en ventanas de hasta 15 segundos, con 1.055 tokens de vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de reconocimiento del habla convertido a Core ML; componentes Features, Encoder, Prediction y Joint) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica; ventana de audio de hasta 15 s por inferencia |
| Tipos de cuantizacion | Encoder con pesos a 8 bits y computo en 16 bits; otros tres modulos en float32; paquete de origen de 4 bits expandido antes de la conversion |
| Idiomas soportados | bengalí (`bn`) |
| Licencia | Apache-2.0 (modelo); `check.wav` bajo CC BY 4.0 |
| Formato de pesos | Core ML (`Features.mlmodelc`, `Encoder.mlmodelc`, `Prediction.mlmodelc`, `Joint.mlmodelc`) y `vocab.json` |

## Arquitectura y entrenamiento

El modelo es una conversión de `models/bn.tzf.gz`, el paquete de 4 bits incluido en la distribución de TelegramMessenger/TinyASR, al formato Core ML. En la conversión se expandieron los pesos de 4 bits; el encoder se almacena con pesos de 8 bits y cómputo en 16 bits, mientras que Features, Prediction y Joint se guardan en float32. No se realizó entrenamiento adicional durante la conversión. La canalización incluye un extractor de características para audio mono de 16 kHz de hasta 15 s, un encoder que produce una fila cada 40 ms y módulos de predicción y joint que generan el siguiente token, su probabilidad y los frames a omitir, con un vocabulario de 1.055 tokens (el token de relleno es el 1055).

Según la información del autor, los datos de entrenamiento del modelo base son principalmente YODAS v3 de ESPnet, un corpus de audio de YouTube con licencias Creative Commons. No se especifica el número de horas de audio, la composición completa del dataset ni si hubo fases de RLHF o DPO. En la conversión no se incluyen la búsqueda por haz, la detección de voz ni el acabado de texto de Telegram; el procedimiento de lectura descrito es voraz (greedy), y para grabaciones largas se sugiere procesar en bloques de unos 9 s de audio nuevo, con corte en un punto silencioso y 2 s de solape a ambos lados.

## Capacidades

- Reconocimiento automático del habla en bengalí para audio mono de 16 kHz en ventanas de hasta 15 s.
- Inferencia local en dispositivos Apple compatibles con Core ML, específicamente con Neural Engine en Mac, y requerimientos de iOS 17 o macOS 14.
- Salida de texto con signos de puntuación en bengalí, incluyendo el punto final bengalí (।).
- Comprensión de varios fragmentos consecutivos mediante un esquema de lectura por bloques con solape y criterios de avance de frames definidos en la model card.
- Clasificación implícita de clips sin voz: en la prueba del autor, 93 de 95 clips sin habla (silencio, ruido, calle, voces de café, metro) no generaron texto.
- Incluye un clip de verificación (`check.wav`, 7,2 s) con transcripción conocida para comprobar que el dispositivo calcula correctamente el modelo tras cargarlo.

## Casos de uso

- Dictado y notas de voz en apps de iOS: la ventana de 15 s del modelo permite transcribir grabaciones cortas en bengalí localmente en un iPhone o iPad con Neural Engine, sin enviar audio a servidores externos.
- Transcripción de mensajes de voz en mensajería: el modelo está pensado para el contexto de Telegram y puede integrarse en clientes que necesiten convertir notas de voz en texto en el propio dispositivo para reducir costes y mejorar la privacidad.
- Subtitulado de contenido corto en macOS: en una app de escritorio para Mac con macOS 14 o superior, el modelo puede procesar clips de hasta 15 s y encadenar bloques mediante el esquema de solape descrito para generar subtítulos en bengalí.
- Reconocimiento de voz sin conexión en aplicaciones de campo: en situaciones sin conectividad, el modelo evita servicios en la nube y ejecuta la transcripción íntegramente en el dispositivo.
- Verificación de tuberías de despliegue en Core ML: el clip `check.wav` con transcripción conocida permite validar en el dispositivo que la conversión se ejecuta correctamente antes de exponer la función al usuario final.
- Investigación y prototipado de ASR de bajo recurso en bengalí: el paquete de 77 MB y la licencia Apache-2.0 facilitan experimentos con un modelo pequeño y fácil de empaquetar en entornos Apple.
- Bases para añadir postprocesamiento lingüístico en bengalí: al no incluir la detección de voz ni el acabado de texto de Telegram, el modelo sirve como componente base para construir esas capas en una aplicación propia.

## Benchmarks y rendimiento

Las métricas publicadas por el autor se miden en el Neural Engine de un Mac, leyendo en modo voraz y expresando el porcentaje de palabras erróneas. Los valores de esta conversión se comparan con el runtime de Telegram usando el mismo paquete y lectura voraz:

| Benchmark | Esta conversión | Runtime de Telegram (mismo paquete, voraz) |
|---|---|---|
| FLEURS test, 100 clips | 13,9 % de palabras erróneas | 14,1 % |
| Common Voice 17 test, 100 clips | 11,7 % de palabras erróneas | 11,6 % |
| FLEURS, 10 grabaciones de unos 90 s, clips unidos | 13,6 % de palabras erróneas | 13,2 % |

En detección de voz, no se generó texto para 93 de 95 clips sin habla (silencio, ruido, calle, voces de café y metro); los otros 2 produjeron unas pocas palabras. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Inferencia local en dispositivos Apple: Neural Engine de Mac, con requisito de iOS 17 o macOS 14. El tamaño del paquete es de 77 MB (el repositorio completo ocupa 0,1 GB).
- No se ha probado en iPhone ni con dictado real; las mediciones publicadas son únicamente en un Mac.
- No se dispone de estimaciones de VRAM, latencia ni throughput más allá de los porcentajes de error publicados. No hay información sobre GPU dedicadas (A100, H100, RTX 4090) ni sobre soporte en ellas.
- El despliegue se realiza mediante Core ML (`.mlmodelc`), no mediante vLLM, llama.cpp, Ollama o TGI, que no son formatos compatibles con estos artefactos.
- La memoria de trabajo estimada no está disponible; el tamaño del repositorio de 0,1 GB es el dato de almacenamiento más relevante.

## Comparativa con modelos similares

| Modelo | Tipo / formato | Parámetros | Contexto | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|---|---|
| TinyASR bengalí Core ML (este) | Core ML, ASR | no disponible | Ventana de audio de 15 s | bengalí | Apache-2.0 | Conversión no oficial de TelegramMessenger/TinyASR; 77 MB; probado solo en Mac |
| TelegramMessenger/TinyASR | Paquete de pesos, ASR | no disponible | Ventana de audio de 15 s | multilingüe, incluye bengalí | Apache-2.0 | Modelo base oficial; runtime propio con búsqueda por haz, detección de voz y acabado de texto |
| Modelos ASR de bengalí en Hugging Face | transformers / otros | no disponible | no disponible | bengalí | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre modelos comparables adicionales en la búsqueda web.

## Limitaciones y advertencias

- El autor solo ha probado esta conversión en un Mac; no se ha validado en iPhone ni con dictado real.
- Los porcentajes de error publicados corresponden a habla leída; en conversación espontánea el error será mayor.
- En grabaciones de más de 11 s puede omitir algunas palabras en las uniones entre ventanas de lectura: se observaron 2 casos de este tipo en 80 grabaciones.
- Algunos números grandes se transcriben incorrectamente; por ejemplo, 330.000 aparece como "trescientos mil treinta". Muchos números se escriben con palabras.
- El modelo no incluye la búsqueda por haz, la detección de voz ni el acabado de texto del runtime de Telegram, por lo que el postprocesado debe añadirse externamente.
- Riesgo de alucinación en pasajes sin habla: aunque 93 de 95 clips sin voz no generaron texto, 2 sí produjeron unas pocas palabras.
- No es un lanzamiento oficial de Telegram y la compañía no lo ha revisado ni respaldado.
- Requiere iOS 17 o macOS 14; no funciona en versiones anteriores.
- La licencia del modelo es Apache-2.0, pero los datos de entrenamiento del modelo base proceden de YODAS v3 con licencias Creative Commons y el clip de verificación está bajo CC BY 4.0, por lo que conviene revisar las obligaciones de atribución si se redistribuye el material.
- No se dispone de datos sobre sesgos lingüísticos o culturales más allá de las limitaciones de transcripción descritas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-bn-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
