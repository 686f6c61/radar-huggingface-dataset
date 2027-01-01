# DictionLabs/tinyasr-mk-engine-coreml

## Resumen

TinyASR Macedonian for Core ML es una conversión a Core ML del paquete `bg-sr-hr-bs-sl-mk` de TinyASR, el modelo de reconocimiento automático del habla desarrollado por Telegram. Lo publica DictionLabs como un paquete de 81 MB (0,1 GB en el repositorio) pensado para ejecutar transcripción en iPhone, iPad y Mac mediante el Neural Engine de Apple. No es una versión oficial de Telegram y no ha sido revisada ni avalada por la compañía.

El modelo original es un sistema de ASR de tipo transducer (encoder, prediction network y joint network) entrenado principalmente con YODAS v3, un corpus de audio de YouTube con licencias Creative Commons. Esta conversión expande los pesos originales de 4 bits, almacena el encoder en 8 bits con cómputo en 16 bits y el resto de componentes en coma flotante de 32 bits, sin ningún reentrenamiento. El paquete cubre búlgaro, serbio, croata, bosnio, esloveno y macedonio, aunque en este repositorio solo se ha medido el macedonio (código de idioma 6).

Su relevancia práctica está en que ofrece transcripción local de hasta 15 segundos por ventana en hardware Apple sin conexión, con un 6,8 % de palabras erróneas en FLEURS test (100 clips), un rendimiento equivalente al runtime original de Telegram en clips cortos y ligeramente mejor en grabaciones largas (6,9 % frente a 8,0 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer ASR (encoder + prediction network + joint network), convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta 15 s a 16 kHz; ventanas solapadas de unos 9 s con 2 s de margen a cada lado para grabaciones largas |
| Tipos de cuantizacion | Encoder en 8 bits con computo en 16 bits; prediction y joint en float32; pesos originales expandidos desde 4 bits |
| Idiomas soportados | Macedonio (medido); el paquete admite tambien bulgaro, serbio (dos alfabetos), croata, bosnio y esloveno |
| Licencia | Apache-2.0 (el fichero `check.wav` es CC BY 4.0) |
| Formato de pesos | Core ML (`.mlmodelc`), mas `vocab.json` y `check.wav` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transducer de TinyASR: un encoder que convierte características acústicas en una fila de representación cada 40 ms, una red de predicción que toma los últimos seis tokens y una red conjunta que produce el siguiente token, su probabilidad y los frames a saltar. En esta conversión, `Features.mlmodelc` transforma 15 s de audio a 16 kHz y su longitud en características; `Encoder.mlmodelc` se ejecuta en el Neural Engine; y `Prediction.mlmodelc` y `Joint.mlmodelc` se ejecutan en la CPU. El vocabulario tiene 2.079 tokens, con el token en blanco en la posición 2079.

El entrenamiento original de Telegram se basó principalmente en YODAS v3 (ESPnet), un corpus de audio de YouTube bajo Creative Commons, según indica la model card. Esta versión no añade entrenamiento: solo expande los pesos de 4 bits a mayor precisión y los convierte a Core ML. No se incluyen el beam search, la detección de voz ni el postprocesado de texto del runtime de Telegram. La conversión es propia de DictionLabs y no cuenta con validación oficial de Telegram.

## Capacidades

- Transcripción de voz a texto en macedonio (y en los demás idiomas del paquete si se selecciona el código de idioma correspondiente).
- Reconocimiento de habla leída con ventanas de hasta 15 s; para audio más largo, segmentación en ventanas solapadas.
- Ejecución local en iPhone, iPad y Mac mediante Core ML y el Neural Engine, sin conexión a red.
- Lectura greedy con control de frames en blanco: avance mínimo de un frame por blanco y máximo de cinco tokens por frame.
- Fichero de verificación `check.wav` (9,7 s) para comprobar que el dispositivo calcula correctamente el modelo tras la carga.
- No incluye detección de voz, beam search ni puntuación o formato de texto.

## Casos de uso

- Dictado y notas de voz en iOS/macOS: integrar el modelo en una app que transcriba grabaciones cortas (hasta 15 s) en el dispositivo, sin enviar audio a servidores, aprovechando el Neural Engine para mantener la latencia baja.
- Subtitulado de clips cortos en macedonio: procesar segmentos de audio de hasta 15 s y concatenar resultados, usando la estrategia de ventanas solapadas descrita para evitar cortes en mitad de frase.
- Transcripción de entrevistas o reuniones largas: dividir el audio en ventanas de unos 9 s con 2 s de margen a ambos lados y unir los textos respetando los solapamientos; el modelo obtiene un 6,9 % de palabras erróneas en grabaciones de 90 s o más.
- Aplicaciones de accesibilidad para usuarios de macedonio: transcripción local en tiempo casi real de voz leída, con verificación previa mediante `check.wav` al arrancar la app.
- Archivado y búsqueda de contenido en macedonio: transcribir grabaciones almacenadas y generar índices de texto para búsqueda, siempre con un detector de voz previo para descartar segmentos sin habla.
- Validación de calidad en pipelines de datos: usar el modelo como transcripción de referencia en conjuntos de prueba en macedonio, comparando contra FLEURS u otros corpus con métricas de palabras erróneas.

## Benchmarks y rendimiento

Resultados medidos en el Neural Engine de un Mac, palabras erróneas en %, lectura greedy:

| Prueba | Esta build | Runtime de Telegram (mismo paquete, greedy) |
|---|---|---|
| FLEURS test, 100 clips | 6,8 | 6,8 |
| FLEURS, 10 grabaciones de 90 s o mas, clips unidos | 6,9 | 8,0 |

Además, en 95 clips sin habla (silencio, ruido, calle, voces de café, metro), el modelo no generó texto en 76 de ellos; en los otros 19 produjo unas pocas palabras. En 64 grabaciones de más de 11 s se perdió una pieza de 8 o más letras seguidas, principalmente en las uniones entre ventanas.

## Requisitos de hardware

- Ejecución en Neural Engine de Apple; requiere iOS 17 o macOS 14.
- Tamaño del paquete: 81 MB (repositorio de 0,1 GB), lo que permite su inclusión en apps de iPhone, iPad y Mac.
- Encoder en 8 bits con cómputo en 16 bits; prediction y joint en float32.
- No se proporcionan cifras de VRAM ni de memoria unificada necesaria, ni latencia o throughput medidos.
- Solo probado en un Mac; no se ha probado en iPhone ni con dictado real.
- No hay información sobre despliegue en GPUs NVIDIA, vLLM, llama.cpp, Ollama o TGI: el formato Core ML está orientado exclusivamente al ecosistema Apple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR Macedonian Core ML (este) | no disponible | 15 s por ventana, solapamiento para audio largo | 6,8 % WER en FLEURS test (macedonio) | Apache-2.0 | Hugging Face, Core ML |
| TelegramMessenger/TinyASR (paquete original) | no disponible | Igual (mismo paquete base) | 6,8 % en clips cortos, 8,0 % en grabaciones largas | Apache-2.0 | Hugging Face |
| Whisper (variantes multilingues) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con otros sistemas de ASR en macedonio.

## Limitaciones y advertencias

- Solo se ha probado en un Mac; no hay validación en iPhone ni con dictado real.
- Los números de error corresponden a habla leída; en conversación libre el número de errores será mayor.
- En 64 grabaciones de más de 11 s se perdió una pieza de 8 o más letras, sobre todo en las uniones entre ventanas de lectura.
- El modelo escribe frases cortas en audio sin habla (19 de 95 clips, a menudo "Благодарам."); es necesario colocar una comprobación de voz delante.
- Las ventanas que empiezan a mitad de frase pueden no producir texto hasta la siguiente; hay que unir los resultados con cuidado conservando lo que la ventana anterior oyó después del corte.
- Solo se ha medido el macedonio; el rendimiento en los otros idiomas del paquete (búlgaro, serbio, croata, bosnio, esloveno) no está verificado en este repositorio.
- No es una versión oficial de Telegram y no ha sido revisada ni avalada por la compañía.
- No incluye beam search, detección de voz ni postprocesado de texto del runtime original.
- El fichero `check.wav` tiene licencia CC BY 4.0, distinta de la Apache-2.0 del resto del modelo.
- Requiere iOS 17 o macOS 14.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-mk-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento (YODAS v3): https://huggingface.co/datasets/espnet/yodas3
- Dataset de evaluación (FLEURS): https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
