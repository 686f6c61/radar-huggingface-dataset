# DictionLabs/tinyasr-gu-engine-coreml

## Resumen

DictionLabs/tinyasr-gu-engine-coreml es una conversión a Core ML del paquete multilingüe `gu-bn-pa-si-or-as` de TinyASR, el modelo de reconocimiento automático del habla de Telegram, especializada en gujarati. El repositorio, de 0,1 GB, despliega un modelo de reconocimiento de voz ligero (87 MB) pensado para ejecutarse en iPhone, iPad y Mac mediante la Neural Engine de Apple, sin necesidad de conexión a internet ni de servidores externos.

No se trata de un lanzamiento oficial de Telegram: la conversión la ha realizado DictionLabs de forma independiente, expandiendo los pesos cuantizados a 4 bits del paquete original, convirtiéndolos a Core ML y almacenando los pesos del encoder en 8 bits con cómputo en 16 bits, mientras que los otros tres submódulos quedan en 32 bits. No se ha realizado ningún tipo de entrenamiento adicional. El modelo resuelve la transcripción de audio en gujarati de hasta 15 segundos por ventana, con un mecanismo de solapamiento para grabaciones más largas.

Es relevante porque demuestra que es viable llevar modelos ASR compactos de código abierto (licencia Apache 2.0) a hardware de consumo de Apple, con un rendimiento de palabras erróneas del 19,3 % en FLEURS test, muy cercano al runtime de referencia de Telegram (19,2 %). Incluye además un clip de verificación (`check.wav`) para validar la ejecución en dispositivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (no se detalla más allá de ser un modelo ASR con submódulos Features, Encoder, Prediction y Joint, típico de arquitecturas transducer) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica (audio de hasta 15 s por ventana) |
| Tipos de cuantización | Pesos del encoder en 8 bits (cómputo en 16 bits); resto de submódulos en 32 bits; el pack original de Telegram estaba en 4 bits |
| Idiomas soportados | Gujarati (medido y validado); el paquete multilingüe original incluye también bengalí, punyabí, cingalés, odia y asamés |
| Licencia | Apache 2.0 (el archivo `check.wav` está bajo CC BY 4.0) |
| Formato de pesos | Core ML (`.mlmodelc`), con `vocab.json` de 3.615 tokens |

## Arquitectura y entrenamiento

El modelo es una conversión directa del paquete `gu-bn-pa-si-or-as.tzf.gz` de TelegramMessenger/TinyASR, identificado con el commit `0b8ad96c02`. La arquitectura se descompone en cuatro submódulos de Core ML: `Features.mlmodelc` (convierte 15 s de audio a 16 kHz en características), `Encoder.mlmodelc` (produce una fila por cada 40 ms de audio, con pesos en 8 bits y cómputo en 16 bits), y `Prediction.mlmodelc` junto con `Joint.mlmodelc` (que reciben los últimos seis tokens y una fila para predecir el siguiente token, su probabilidad y los frames a saltar).

El entrenamiento original de TinyASR no se detalla en la información disponible; se indica que los datos de entrenamiento provinieron principalmente de YODAS v3 de ESPnet (audio de YouTube con licencias Creative Commons, CC BY 3.0). No se especifica el número de tokens de entrenamiento ni si se usaron técnicas de RLHF o DPO. La innovación técnica destacable es la adaptación de un modelo ASR cuantizado a 4 bits a Core ML, con optimización específica para la Neural Engine de Apple, y la implementación de un mecanismo de lectura en ventanas para grabaciones largas con solapamiento de 2 segundos por lado y corte en puntos silenciosos.

## Capacidades

- Reconocimiento automático del habla en gujarati (y potencialmente en los otros cinco idiomas del paquete: bengalí, punyabí, cingalés, odia y asamés, aunque solo gujarati ha sido medido en este repositorio).
- Procesamiento de audio de hasta 15 segundos por ventana, con manejo de grabaciones largas mediante ventanas solapadas de aproximadamente 9 segundos de audio nuevo cada vez.
- Ejecución local en dispositivos Apple (iPhone, iPad, Mac) mediante Core ML y Neural Engine, sin
 necesidad de conexión a internet.
- Incluye un clip de verificación (`check.wav`, 9,8 s) para comprobar que el dispositivo calcula el modelo correctamente tras la carga.
- Vocabulario de 3.615 tokens con token en blanco en la posición 3615.
- No incluye búsqueda por haz (beam search), detección de voz ni postprocesado de texto; estos componentes del runtime de Telegram no se han portado.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades distintas del audio.

## Casos de uso

- **Dictado en aplicaciones nativas de iOS/macOS**: el modelo puede integrarse en apps de notas o productividad para transcribir voz en gujarati en tiempo real, aprovechando que se ejecuta en la Neural Engine con un modelo de 87 MB y sin conexión a internet. Es adecuado por su bajo consumo de recursos y su formato Core ML nativo.
- **Transcripción de grabaciones cortas de voz**: mensajes de voz, notas de voz o clips de hasta 15 segundos pueden transcribirse directamente en el dispositivo, con la posibilidad de encadenar ventanas solapadas para grabaciones más largas.
- **Accesibilidad para hablantes de gujarati**: conversión de voz a texto en aplicaciones de asistencia para personas con discapacidad auditiva o motora, con la ventaja de que el modelo funciona localmente y no expone datos de audio a servidores externos.
- **Procesamiento de audio en el borde (edge computing)**: aplicaciones de campo o entornos con conectividad limitada donde se necesita reconocimiento de voz en gujarati sin depender de servicios en la nube, gracias a la portabilidad de Core ML en dispositivos Apple.
- **Preprocesamiento de audio para pipelines de análisis**: transcripción inicial de clips de audio para su posterior indexación, búsqueda o análisis semántico en aplicaciones de archivado de contenido hablado en gujarati.
- **Prototipado y validación de modelos ASR en dispositivos Apple**: el clip de verificación incluido (`check.wav`) permite a los desarrolladores validar rápidamente que la integración Core ML funciona correctamente en un dispositivo concreto antes de desplegar la aplicación.

## Benchmarks y rendimiento

Se han publicado resultados medidos en la Neural Engine de un Mac, con porcentaje de palabras erróneas y lectura voraz (greedy):

| Prueba | Esta conversión | Runtime de Telegram (mismo paquete, greedy) |
|---|---|---|
| FLEURS test, 100 clips | 19,3 % | 19,2 % |
| FLEURS, 10 grabaciones de 90 s o más, clips unidos | 20,1 % | 24,4 % |

Además, en 95 clips sin voz (silencio, ruido, calle, voces de café, metro), el modelo no generó texto en 66 casos; en los otros 29 produjo algunas palabras. En 50 grabaciones de más de 11 s, faltaron 5 fragmentos de 8 o más letras consecutivas, mayoritariamente en las uniones de ventanas.

## Requisitos de hardware

- **VRAM estimada**: no aplica directamente en dispositivos Apple; el modelo ocupa 87 MB en disco (repo de 0,1 GB). En Mac con Neural Engine, el encoder consume recursos de la Neural Engine y el resto se ejecuta en CPU/GPU según el planificador de Core ML.
- **GPU recomendadas**: dispositivos Apple con Neural Engine (Mac, iPhone, iPad). No se especifican requisitos mínimos de GPU concretos más allá de la compatibilidad con Core ML.
- **Consumer GPU**: está diseñado para hardware de consumo Apple (iPhone, iPad, Mac); no se indica soporte para GPUs NVIDIA o AMD.
- **Opciones de despliegue**: Core ML (`.mlmodelc`); requiere iOS 17 o macOS 14. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada; solo se indica que se ha medido en la Neural Engine de un Mac.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictionLabs/tinyasr-gu-engine-coreml | No disponible (87 MB) | Audio de hasta 15 s por ventana | 19,3 % WER en FLEURS test (gujarati) | Apache 2.0 | Core ML, iOS 17 / macOS 14 |
| TelegramMessenger/TinyASR (pack gu-bn-pa-si-or-as) | No disponible | No disponible | 19,2 % WER en FLEURS test (greedy), 24,4 % en grabaciones largas | Apache 2.0 | Runtime propio de Telegram |
| Otros modelos ASR para gujarati | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha probado en un Mac; no se ha probado en iPhone ni con dictado real.
- Los resultados de los benchmarks corresponden a habla leída; la conversación espontánea producirá más errores.
- En 50 grabaciones de más de 11 s, faltaron 5 fragmentos de 8 o más letras consecutivas, principalmente en las uniones entre ventanas de lectura.
- El modelo puede escribir frases cortas en audio sin voz (29 de 95 clips, a menudo "હા."); se recomienda incluir una comprobación de voz previa.
- Requiere iOS 17 o macOS 14.
- La conversión no es un lanzamiento oficial de Telegram y no ha sido revisada ni respaldada por Telegram.
- No incluye búsqueda por haz, detección de voz ni postprocesado de texto del runtime original.
- Solo se ha medido gujarati; el rendimiento en los otros cinco idiomas del paquete (bengalí, punyabí, cingalés, odia y asamés) no está validado en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el clip de verificación `check.wav` está bajo CC BY 4.0 y requiere atribución.

## Enlaces

- Hugging Face: https://huggingface.co/DictionLabs/tinyasr-gu-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento (YODAS v3): https://huggingface.co/datasets/espnet/yodas3
- Dataset de evaluación (FLEURS): https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
