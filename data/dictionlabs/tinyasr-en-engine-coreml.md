# DictionLabs/tinyasr-en-engine-coreml

## Resumen

TinyASR English for Core ML es una conversión a Core ML del componente en inglés del paquete `en-ru-uk` de TinyASR, el modelo de reconocimiento automático del habla de Telegram. La conversión la ha realizado DictionLabs, que ha expandido los pesos de 4 bits, ha eliminado los tokens de otros idiomas y ha empaquetado el resultado en cinco ficheros `.mlmodelc` con un tamaño total de 79 MB (0,1 GB de repositorio), pensados para ejecutarse en el Neural Engine de iPhone, iPad y Mac.

El modelo resuelve el problema de la transcripción de voz en inglés en dispositivos Apple con muy poca huella de disco: 79 MB frente a los aproximadamente 150 MB de Whisper Base o los 630 MB de Parakeet Ultra. La arquitectura subyacente combina un encoder que produce una fila de features cada 40 ms con un decodificador de tipo transducer (Prediction y Joint, este último con una LSTM de memoria) sobre un vocabulario de 1.055 tokens. El contexto de audio procesable por ventana es de 15 s.

Es relevante ahora porque demuestra que un modelo de reconocimiento del habla de tamaño reducido puede competir con alternativas mucho más pesadas en hardware de consumo Apple: en FLEURS test con 100 clips obtiene un 8,5 % de palabras erróneas, frente al 13,3 % de Whisper Base y muy cerca del 8,7 % del runtime original de Telegram, aunque sigue lejos del 4,9 % de Parakeet Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Core ML (features -> una fila cada 40 ms) + decodificador transducer con Prediction, Joint y LSTM; pesos de encoder en 8 bits con computo de 16 bits, resto en 32 bits |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 15 s de audio por ventana a 16 kHz; procesamiento en ventanas de ~9 s de audio nuevo con 2 s de solape a ambos lados |
| Tipos de cuantizacion | Pesos originales de 4 bits expandidos; encoder almacenado en 8 bits; otros tres modelos en 32-bit floats |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc`), vocabulario en `vocab.json` (1.055 tokens, blank = 1055) |

## Arquitectura y entrenamiento

El modelo es una conversión de inferencia, no un reentrenamiento. DictionLabs parte del paquete de 4 bits `models/en-ru-uk.tzf.gz` de TelegramMessenger/TinyASR (leído desde la copia DictionLabs/TinyASR en la revisión `1595502246`), expande los pesos de 4 bits, integra solo el inglés y elimina los tokens de los demás idiomas, y convierte todos los módulos a Core ML. El encoder queda almacenado en 8 bits con cómputo en 16 bits; las otras tres redes (`Features`, `Prediction`, `Joint`) se dejan en 32-bit floats. No hay entrenamiento posterior.

La arquitectura es un transducer RNN-T clásico: `Features.mlmodelc` transforma 15 s de audio a 16 kHz con su longitud en features; `Encoder.mlmodelc` produce una fila por cada 40 ms de audio; `Prediction.mlmodelc` y `Joint.mlmodelc` reciben los dos últimos tokens, la memoria de una LSTM y una fila del encoder, y emiten el siguiente token, su probabilidad y los frames a saltar. Telegram no incluye en la conversión su búsqueda por haz, su detección de voz ni su acabado de texto. Los datos de entrenamiento declarados por Telegram son principalmente YODAS v3 de ESPnet, corpus de audio de YouTube con licencias Creative Commons (CC BY 3.0).

## Capacidades

- Reconocimiento automático del habla en inglés sobre audio de 16 kHz mono.
- Streaming por ventanas: hasta 15 s por ventana y unos 9 s de audio nuevo en cada paso para grabaciones largas, cortando en un punto silencioso y con 2 s de solape a ambos lados.
- Detección implícita de silencio: el modelo emite blanco cuando no hay voz (93 de 95 clips sin habla generaron texto vacío).
- Salida con probabilidades de token (campo de probabilidad en `Joint.mlmodelc`) y mecanismo de salto de frames.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de ASR puro.
- Solo inglés: no hay capacidades multilingües pese a proceder del paquete `en-ru-uk`.
- Capacidad especial de verificación en dispositivo mediante el clip `check.wav` incluido.

## Casos de uso

- Dictado en aplicaciones de notas para iPhone, iPad y Mac: el modelo pesa 79 MB y cabe en un bundle de app, por lo que puede ofrecerse transcripción en local sin depender de la red. Se usa cargando `Features.mlmodelc`, `Encoder.mlmodelc`, `Prediction.mlmodelc` y `Joint.mlmodelc` y ejecutando el bucle de decodificación descrito en la model card.
- Transcripción de reuniones de corta duración en macOS: el modelo encadena ventanas de ~9 s con 2 s de solape y una vuelta de decodificación que gestiona los cortes a mitad de frase, lo que permite transcribir grabaciones de varios minutos en local.
- Subtitulado de vídeo en directo o bajo demanda en el propio dispositivo: la emisión de una fila cada 40 ms permite a una app construir subtítulos síncronos sin salida a servidor.
- Aplicaciones de accesibilidad (transcripción de conversaciones cara a cara) en dispositivos Apple: al ejecutarse en el Neural Engine del procesador y no en la GPU, deja margen para otras tareas de la app y funciona sin conexión.
- Verificación de la ejecución en el dispositivo tras el despliegue: el clip `check.wav` (6,8 s, FLEURS, frase 1890) y su texto esperado permiten a la app comprobar al arrancar que el cómputo del dispositivo coincide con el de referencia.
- Pruebas de concepto de ASR embebido en entornos sin GPU NVIDIA: la conversión Core ML se integra en Xcode y se ejecuta en Neural Engine con requisitos de SO iOS 17 o macOS 14.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en el Neural Engine de un Mac, con porcentaje de palabras incorrectas y lectura greedy:

| Conjunto | Este build | Runtime de Telegram (mismo paquete, greedy) | Parakeet Ultra (~630 MB) | Whisper Base (~150 MB) |
|---|---|---|---|---|
| FLEURS test, 100 clips | 8,5 | 8,7 | 4,9 | 13,3 |
| FLEURS, 10 grabaciones de ~90 s con clips unidos | 8,7 | 15,2 | 5,1 | 28,0 |

Además, no se generó texto en 93 de 95 clips sin habla (silencio, ruido, calle, voces de cafetería, metro); los otros 2 produjeron unas pocas palabras.

## Requisitos de hardware

- Tamaño de descarga y modelo: 79 MB, repositorio de 0,1 GB.
- Ejecución en Neural Engine de Apple Silicon (probado en un Mac); requiere iOS 17 o macOS 14.
- Al ser un modelo Core ML, la inferencia no utiliza GPU NVIDIA: no se ofrecen tablas de VRAM en GB ni equiparaciones con A100, H100 o RTX 4090 en la información disponible.
- Cabe holgadamente en cualquier dispositivo Apple compatible con iOS 17 o macOS 14, incluidos iPhone e iPad, aunque el autor solo ha probado el build en un Mac.
- Opciones de despliegue: Core ML en Xcode; no hay versiones GGUF, Ollama, llama.cpp ni vLLM publicadas.
- Latencia y throughput: no disponibles explícitamente; el encoder emite una fila cada 40 ms de audio, dato que fija la tasa de refresco del stream de features.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Licencia | WER FLEURS (100 clips) | Disponibilidad |
|---|---|---|---|---|---|
| DictionLabs/tinyasr-en-engine-coreml | 79 MB | en | Apache-2.0 | 8,5 % | Core ML, HF |
| TelegramMessenger/TinyASR (paquete en-ru-uk) | paquete de 4 bits, tamaño no disponible | en, ru, uk | Apache-2.0 | 8,7 % (greedy, runtime de Telegram) | HF, runtime propio |
| Parakeet Ultra | ~630 MB | no disponible | no disponible | 4,9 % | no disponible |
| Whisper Base | ~150 MB | multilingüe | no disponible en la información | 13,3 % | no disponible |

## Limitaciones y advertencias

- **Solo probado en un Mac**: no se ha probado en iPhone ni con dictado real; los números publicados corresponden a habla leída, y la conversación libre dará más errores.
- **Conversión no oficial**: no es un lanzamiento de Telegram y Telegram no ha revisado ni avalado el modelo.
- **Funciones ausentes**: el runtime de Telegram incluye búsqueda por haz, detección de voz y acabado de texto; esta conversión no las incluye, por lo que la app debe implementar su propia búsqueda y gestión de silencio (el modelo emite blanco, pero no hay VAD).
- **Ventanas de 15 s**: el audio más largo debe trocearse cada ~9 s con 2 s de solape; una ventana que empieza a mitad de frase puede no escribir nada hasta la siguiente, y la app debe conservar lo que la ventana anterior oyó después del corte.
- **Idioma único**: solo inglés, sin capacidad multilingüe.
- **Riesgo de alucinación**: en 2 de 95 clips sin habla el modelo produjo unas pocas palabras; en audio con ruido de fondo (cafetería, metro) debe validarse antes de usarlo en producción.
- **Licencias**: los ficheros del modelo son Apache-2.0; el clip `check.wav` es CC BY 4.0 (FLEURS, Google); los datos de entrenamiento declarados por Telegram (YODAS v3, ESPnet/YouTube) están bajo CC BY 3.0 y su atribución por fuente debe respetarse.
- **Dependencia de plataforma**: requiere iOS 17 o macOS 14; no hay alternativa para otras plataformas en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-en-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Copia usada del base: https://huggingface.co/DictionLabs/TinyASR
- Dataset de entrenamiento (YODAS v3, ESPnet): https://huggingface.co/datasets/espnet/yodas3
- Dataset de `check.wav` (FLEURS, Google): https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
