# DictionLabs/tinyasr-es-engine-coreml

## Resumen

TinyASR en espanol para Core ML es una conversión comunitaria del paquete multilingüe `en-es-it-pt` de TinyASR, desarrollado por Telegram, realizada por DictionLabs. El modelo original es un sistema de reconocimiento automático del habla (ASR) de pequeño tamaño pensado para ejecutarse en dispositivos Apple (iPhone, iPad y Mac), y esta versión conserva únicamente el componente en español junto con el inglés, eliminando los tokens del italiano y del portugués.

El objetivo es ofrecer una alternativa ligera (unos 73 MB) para transcripción en español directamente en el dispositivo, sin depender de servicios en la nube. La conversión expande los pesos de 4 bits del paquete original, mantiene el encoder en pesos de 8 bits con cómputo de 16 bits y almacena el resto de componentes en punto flotante de 32 bits, todo en formato Core ML optimizado para el Neural Engine.

La relevancia actual radica en que permite integrar ASR en español en aplicaciones nativas de Apple con un coste de descarga mínimo y sin conexión, aunque a costa de una precisión inferior a la de modelos más grandes como Parakeet Ultra (unos 630 MB), que reduce la tasa de error de palabras del 5,1 % al 2,8 % en FLEURS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR base TinyASR; encoder + prediction + joint, típicamente tipo transducer) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta 15 s por inferencia; grabaciones largas se procesan en ventanas de ~9 s con 2 s de solapamiento a cada lado |
| Tipos de cuantizacion | Pesos originales de 4 bits expandidos; encoder en 8 bits con cómputo de 16 bits; resto de componentes en float32 |
| Idiomas soportados | Español e inglés (los tokens de italiano y portugués fueron eliminados) |
| Licencia | Apache-2.0 (el fichero `check.wav` es CC BY 4.0) |
| Formato de pesos | Core ML (`Features.mlmodelc`, `Encoder.mlmodelc`, `Prediction.mlmodelc`, `Joint.mlmodelc`) |
| Tamano del repositorio | 0,1 GB (73 MB el modelo) |
| Vocabulario | 2.079 tokens (blank = 2079) |
| Requisitos de sistema | iOS 17 o macOS 14 |

## Arquitectura y entrenamiento

El modelo procede de `TelegramMessenger/TinyASR`, del que se tomó el paquete de 4 bits `models/en-es-it-pt.tzf.gz` (copia en `DictionLabs/TinyASR`, commit `1595502246`). Esta conversión expande los pesos cuantizados a 4 bits, integra el español y elimina los tokens de italiano y portugués, conservando el inglés porque el modelo aún puede escribirlo. Posteriormente se convierte a Core ML: el encoder se almacena en 8 bits con cómputo de 16 bits y los otros tres modelos en float32. No se realizó entrenamiento adicional; tampoco se incluyen la búsqueda por haz (beam search), la detección de voz ni el acabado de texto del runtime original de Telegram.

Los datos de entrenamiento del modelo base, según declara Telegram, provienen principalmente de YODAS v3 de ESPnet, un corpus de audio de YouTube con licencias Creative Commons (atribución por fuente en la tarjeta del dataset). La arquitectura interna se organiza en un pipeline de cuatro componentes: `Features.mlmodelc` (convierte 15 s de audio a 16 kHz en características), `Encoder.mlmodelc` (genera una fila cada 40 ms), y `Prediction.mlmodelc` y `Joint.mlmodelc` (predicen el siguiente token, su probabilidad y los fotogramas a saltar). No hay información disponible sobre si se aplicó RLHF, DPO u otras técnicas de ajuste.

## Capacidades

- Reconocimiento automático del habla en español (y escritura residual en inglés) para audio de 16 kHz mono.
- Procesamiento local en dispositivo sobre Core ML, con el encoder optimizado para el Neural Engine.
- Procesamiento de audio en ventanas de hasta 15 s; grabaciones largas se segmentan en ventanas de ~9 s con 2 s de solapamiento, cortadas en puntos silenciosos.
- Bucle de lectura con avance garantizado: un blank avanza al menos un fotograma y, tras tres tokens en el mismo fotograma, se avanza uno.
- Detección implícita de silencio: no generó texto en 92 de 95 clips sin voz (silencio, ruido, calle, voces de café, metro).
- Clip de verificación (`check.wav`, 7,9 s) para comprobar que el dispositivo computa correctamente: "La superficie de la luna se compone de rocas y polvo y su capa exterior se denomina corteza."

## Casos de uso

- Dictado en aplicaciones nativas de Apple: el modelo cabe en 73 MB y se ejecuta en el Neural Engine, lo que permite transcripción local sin conexión en iPhone, iPad o Mac con requisitos mínimos de almacenamiento.
- Transcripción de notas de voz en español: ventanas de hasta 15 s cubren la mayoría de mensajes cortos; para audios más largos se aplica la segmentación en ventanas con solapamiento.
- Subtitulado o indexación de contenido en español en el dispositivo: la ventana de 40 ms por fila y el procesamiento por ventanas permiten generar transcripciones aproximadas de grabaciones largas con integración nativa en Core ML.
- Aplicaciones educativas de pronunciación o lectura: ASR ligero y offline para comparar lo que lee el usuario con un texto de referencia.
- Accesibilidad en apps iOS: transcripción de instrucciones habladas en español para personas con dificultades de entrada por teclado, con procesamiento local y sin coste de red.
- Automatización de comandos por voz: el vocabulario de 2.079 tokens y el inglés residual permiten reconocer comandos cortos en español y términos en inglés, con latencia reducida al evitar el envío a servidores.
- Verificación de integración (smoke test) con `check.wav`: el modelo incluye un clip con transcripción conocida para comprobar la correctitud de la ejecución en cada dispositivo.

## Benchmarks y rendimiento

Sobre Neural Engine de un Mac, palabras erróneas en %, lectura greedy:

| Conjunto | Este build | Runtime de Telegram (mismo paquete, greedy) | Parakeet Ultra (~630 MB) |
|---|---|---|---|
| FLEURS test, 100 clips | 5,1 | 5,0 | 2,8 |
| FLEURS, 10 grabaciones de ~90 s, clips unidos | 6,2 | 5,8 | 3,5 |

Nota: el runtime de Telegram leyó cada grabación de una sola vez y sin detección de voz; este build lee las grabaciones largas por ventanas. En 95 clips sin habla (silencio, ruido, calle, voces de café, metro), el modelo no emitió texto en 92 e produjo unas pocas palabras en los otros 3.

## Requisitos de hardware

- Tamaño del modelo: 73 MB (repositorio de 0,1 GB); almacenamiento mínimo despreciable.
- Ejecución: Core ML con el encoder en el Neural Engine; el resto de componentes en CPU. Requiere iOS 17 o macOS 14.
- VRAM/unified memory estimada: no disponible con cifras; el modelo es pequeño y cabe con holgura en cualquier dispositivo Apple compatible, incluidos iPhone e iPad recientes.
- GPU/Apple Silicon recomendadas: Neural Engine de chips Apple; probado únicamente en un Mac con Neural Engine.
- GPU consumer NVIDIA: no aplica; el formato es específico de Core ML, sin port disponible a GGUF ni safetensors en esta información.
- Despliegue: exclusivamente Core ML; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; no se han publicado medidas de latencia.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto/ventana | WER FLEURS (es) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictionLabs/tinyasr-es-engine-coreml | ~73 MB | 15 s por ventana | 5,1 % (greedy, Mac) | Apache-2.0 | Hugging Face, Core ML |
| TinyASR en-es-it-pt (Telegram, runtime original) | Paquete 4 bits | Procesa la grabación entera | 5,0 % (greedy) | Apache-2.0 | Hugging Face |
| Parakeet Ultra | ~630 MB | No disponible | 2,8 % | No disponible | Runtime propio |
| Otros ASR en español de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No validado en iPhone ni con dictado real: las magnitudes medidas son únicamente de un Mac.
- Las cifras de error corresponden a habla leída; la conversación libre producirá más errores.
- Tasa de error notablemente superior a modelos más grandes: Parakeet Ultra (~630 MB) reduce el error de 5,1 % a 2,8 % en FLEURS; si hay espacio, conviene un modelo mayor.
- No incluye la búsqueda por haz, la detección de voz ni el acabado de texto del runtime de Telegram.
- Limitación de idioma: los tokens de italiano y portugués se eliminaron; el inglés persiste y puede aparecer en la salida.
- Sesgos: depende de los datos de entrenamiento de YODAS v3 (audio de YouTube con Creative Commons), con posibles sesgos de dominio y acento no documentados.
- Riesgo de alucinación en audio sin voz: en 3 de 95 clips sin habla generó unas pocas palabras.
- Advertencia de ventana: una ventana que empieza en mitad de una frase puede no escribir nada hasta la siguiente; es necesario conservar lo que la ventana previa oyó después del corte.
- No es una publicación oficial de Telegram: la conversión es de DictionLabs y Telegram no la ha revisado ni respaldado.
- Licencia: los ficheros del modelo están bajo Apache-2.0; `check.wav` es CC BY 4.0 y los datos de entrenamiento tienen atribución por fuente (YODAS v3, CC BY 3.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-es-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Copia utilizada del modelo base: https://huggingface.co/DictionLabs/TinyASR
- Dataset YODAS v3 (ESPnet): https://huggingface.co/datasets/espnet/yodas3
- Dataset FLEURS (Google): https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
