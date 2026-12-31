# DictionLabs/tinyasr-lv-engine-coreml

## Resumen

tinyasr-lv-engine-coreml es una conversión no oficial a Core ML del paquete `lt-lv` de TinyASR, el modelo de reconocimiento automático del habla desarrollado por Telegram. La publicación la firma DictionLabs y su objetivo es ejecutar reconocimiento de voz en letón de forma local en dispositivos Apple (iPhone, iPad y Mac) sin conexión, ocupando solo 81 MB en disco.

El modelo es un sistema de reconocimiento de voz de tipo encoder-predictor-joint (la misma familia que se emplea en modelos CTC/transducer modernos), derivado de los pesos oficiales de Telegram en cuantización de 4 bits, que DictionLabs expandió y convirtió a Core ML. El encoder se almacena en 8 bits con cálculo en 16 bits, mientras que los otros tres submodelos se guardan en coma flotante de 32 bits. No se realizó ningún entrenamiento adicional.

Su relevancia es práctica: permite incorporar dictado y transcripción en letón dentro de aplicaciones nativas de Apple que aprovechan el Neural Engine, con una ventana de 15 segundos por inferencia y una tasa de error por palabra del 7,4-7,5 % en pruebas con habla leída.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-predictor-joint para reconocimiento del habla (derivada de TinyASR de Telegram) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | 15 s de audio por ventana (aprox. 9 s de nuevo audio con solapamiento de 2 s en cada lado en audio más largo) |
| Tipos de cuantizacion | Encoder en 8 bits (cálculo en 16 bits); predictor, joint y features en 32 bits |
| Idiomas soportados | Letón (lv); el paquete incluye también lituano, pero solo el letón fue medido |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc`): Features, Encoder, Prediction y Joint |
| Tamano en disco | 81 MB (repo de 0,1 GB) |
| Vocabulario | 2.079 tokens (token en blanco = 2079) |
| Requisito de sistema | iOS 17 o macOS 14 |

## Arquitectura y entrenamiento

La arquitectura es un transducer de reconocimiento del habla compuesto por cuatro módulos encadenados: `Features.mlmodelc` convierte 15 segundos de audio a 16 kHz en características; `Encoder.mlmodelc` transforma esas características en una fila cada 40 ms y se ejecuta en el Neural Engine; y `Prediction.mlmodelc` junto con `Joint.mlmodelc` producen el siguiente token, su probabilidad y los frames a saltar. El decodificado se hace en modo greedy con una lógica de avance de frames: el token en blanco avanza al menos un frame y se permiten hasta cinco tokens por frame.

Los pesos provienen de TelegramMessenger/TinyASR (commit `0b8ad96c02`, paquete de 4 bits `models/lt-lv.tzf.gz`), expandidos y convertidos a Core ML sin entrenamiento. Según Telegram, los datos de entrenamiento se basan principalmente en YODAS v3 (corpus de audio de YouTube bajo licencias Creative Commons, por ESPnet). No se han documentado en la información disponible detalles sobre composición exacta del dataset, número de tokens de audio, ni procesos de ajuste por refuerzo. Telegram incluye buscado por haces, detección de voz y postprocesado de texto, pero ninguno de estos componentes está presente en esta conversión.

## Capacidades

- Reconocimiento automático del habla en letón a partir de audio de 16 kHz mono.
- Transcripción por ventanas de hasta 15 segundos con encadenamiento de ventanas para grabaciones más largas.
- Inferencia local en dispositivos Apple mediante Core ML y Neural Engine.
- Detección implícita de silencio/ruido: en 86 de 95 clips sin habla no produjo texto.
- Vocabulario de 2.079 tokens con soporte para números escritos como palabras.
- Inclusión de un audio de verificación (`check.wav`, 9,1 s) para comprobar la corrección de la inferencia en el dispositivo.
- Sin soporte de tool calling, agentes ni capacidades multimodales distintas del audio.

## Casos de uso

- Dictado en aplicaciones nativas de Apple: integrar el encoder en una app de iOS o macOS para transcribir habla en letón en tiempo casi real, aprovechando el Neural Engine y el requisito de iOS 17/macOS 14.
- Notas de voz transcritas sin conexión: grabar notas de hasta 15 s por ventana en un iPhone y almacenar el texto junto al audio, sin enviar datos a la nube.
- Subtitulado de grabaciones breves: transcribir clips de audio de hasta 15 s de forma local en un Mac para generar borradores de subtítulos en letón.
- Automatización de accesibilidad: ofrecer respuestas por voz en aplicaciones que requieren entrada por audio para usuarios con dificultades de escritura.
- Aplicaciones de investigación etnográfica o periodismo de campo: transcribir entrevistas grabadas en segmentos de 90 s encadenando ventanas con una tasa de error medida del 6,9 % en habla leída.
- Integración en pipelines de audio locales: procesar lotes de grabaciones en un Mac usando los cuatro `.mlmodelc` directamente desde Swift/Python (coremltools), sin dependencias de red.

## Benchmarks y rendimiento

Resultados medidos en el Neural Engine de un Mac, tasa de palabras erróneas (%) en decodificado greedy:

| Prueba | Esta conversión | Runtime oficial de Telegram (mismo paquete) |
|---|---|---|
| FLEURS test, 100 clips | 7,5 | 7,7 |
| Common Voice 17 test, 100 clips | 7,4 | 7,7 |
| FLEURS, 10 grabaciones de ~90 s (clips encadenados) | 6,9 | 70,1 |

Además, 86 de 95 clips sin habla (silencio, ruido, calle, voces de cafetería, metro) no produjeron texto; los otros 9 generaron unas pocas palabras.

## Requisitos de hardware

- Tamaño en disco: 81 MB, desplegable en iPhone, iPad y Mac.
- Ejecución acelerada en el Neural Engine de Apple (medido en un Mac).
- Requiere iOS 17 o macOS 14.
- No se han publicado cifras de VRAM/RAM, latencia ni throughput.
- No apto para GPUs NVIDIA ni entornos vLLM/llama.cpp/Ollama/TGI: el formato es Core ML exclusivamente.
- Despliegue mediante Xcode/Core ML (`.mlmodelc`) o coremltools.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo probado en un Mac; no se ha verificado en iPhone ni en dictado real.
- Las métricas corresponden a habla leída; la conversación libre tendrá más errores.
- Algunos números se transcriben como palabras en lugar de dígitos.
- Conversión no oficial: Telegram no ha revisado ni respaldado esta versión.
- Solo se midió el letón aunque el paquete original cubre también lituano.
- Ventana máxima de 15 s: para grabaciones largas es necesario implementar el encadenamiento de ventanas con solapamiento y gestión de cortes en silencios; una ventana que empieza a mitad de frase puede no producir texto hasta la siguiente.
- Riesgo de alucinación en clips sin habla: 9 de 95 generaron palabras espurias.
- Sin beam search, VAD ni postprocesado de texto incluidos.
- Licencia Apache-2.0 para los pesos; `check.wav` es CC BY 4.0 y los datos de entrenamiento derivan de YODAS v3 (CC BY 3.0) según Telegram.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/DictionLabs/tinyasr-lv-engine-coreml)
- [Modelo base: TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)
- [Dataset YODAS v3 (ESPnet)](https://huggingface.co/datasets/espnet/yodas3)
- [Dataset FLEURS (Google)](https://huggingface.co/datasets/google/fleurs)
- [Licencia CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)
- [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
