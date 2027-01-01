# DictionLabs/tinyasr-si-engine-coreml

## Resumen

TinyASR Sinhala for Core ML es una conversión no oficial del paquete multilingüe `gu-bn-pa-si-or-as` de TinyASR (TelegramMessenger/TinyASR) al formato Core ML, publicada por DictionLabs y orientada a la transcripción de voz en sinhala sobre dispositivos Apple (iPhone, iPad y Mac). El modelo cubre un problema concreto: disponer de reconocimiento automático de voz (ASR) en local, sin conexión, con un tamaño reducido (87 MB) y aceleración por Neural Engine.

El paquete original de Telegram incluye gujarati, bengalí, punyabí, sinhala, odia y asamés, y la conversión expone el idioma como parámetro numérico (sinhala = 3). La conversión no incluye búsqueda por haz (beam search), detección de voz ni finalización de texto del runtime original; el autor indica que solo se ha medido el rendimiento en sinhala y únicamente en un Mac.

Es relevante ahora por su enfoque de despliegue: un ASR compacto en Core ML con pesos cuantizados a 8 bits en el encoder y un clip de verificación (`check.wav`) para validar la inferencia en el dispositivo tras la carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyASR (conversión a Core ML de un paquete 4-bit de TelegramMessenger/TinyASR; componentes Features, Encoder, Prediction y Joint) |
| Parametros totales | no disponible (tamaño del repositorio: 0,1 GB; modelo publicado: 87 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana de audio de 15 s por inferencia; ventanas sucesivas de unos 9 s con 2 s de solape en grabaciones largas |
| Tipos de cuantizacion | Pesos 4-bit expandidos en origen; encoder almacenado en 8 bits con cálculo en 16 bits; los otros tres modelos en float32 |
| Idiomas soportados | Sinhala (`si`, valor de idioma 3); el paquete original incluye gujarati, bengalí, punyabí, sinhala, odia y asamés, pero solo se ha medido sinhala |
| Licencia | Apache-2.0 (el clip `check.wav` es CC BY-SA 4.0) |
| Formato de pesos | Core ML (`.mlmodelc`); vocabulario en `vocab.json` (3.615 tokens, blank = 3615) |

## Arquitectura y entrenamiento

La conversión parte del paquete de 4 bits `models/gu-bn-pa-si-or-as.tzf.gz` de TelegramMessenger/TinyASR, revisión `0b8ad96c02`. El pipeline en Core ML se divide en cuatro modelos: `Features.mlmodelc` convierte 15 s de audio a 16 kHz y su longitud en características; `Encoder.mlmodelc` produce una fila cada 40 ms y se ejecuta en Neural Engine con pesos de 8 bits; `Prediction.mlmodelc` y `Joint.mlmodelc` reciben los últimos seis tokens y una fila para predecir el siguiente token, su probabilidad y los frames a saltar.

El autor no ha realizado entrenamiento: solo expandió los pesos de 4 bits, convirtió a Core ML y almacenó el encoder en 8 bits (cálculo en 16 bits), manteniendo los otros tres modelos en float32. En cuanto a datos de entrenamiento, Telegram declara como fuente principal YODAS v3 (corpus de audio de YouTube con licencias Creative Commons, CC BY 3.0). No se mencionan etapas de RLHF o DPO.

El bucle de lectura greedy descrito en la model card avanza al menos un frame por blanco, permite hasta cinco tokens en un mismo frame y contabiliza un último token que se prolonga más allá del final. En grabaciones largas, el autor trocea la señal en ventanas de unos 9 s de audio nuevo, cortando en puntos silenciosos y añadiendo 2 s de contexto a cada lado.

## Capacidades

- Reconocimiento automático de voz (ASR) en sinhala, en ventanas de hasta 15 s.
- Procesamiento en local en dispositivos Apple con Core ML: ejecución del encoder en Neural Engine y del resto en CPU/GPU según el runtime.
- Segmentación automática de grabaciones largas mediante ventanas con solape y unión de transcripciones.
- Verificación de la inferencia en dispositivo mediante `check.wav` (6,0 s) y su transcripción de referencia en sinhala.
- Soporte de entrada de audio a 16 kHz mono, en formato WAV de 16 bits en el clip de verificación.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de ASR.

## Casos de uso

- Dictado en local en iPhone, iPad o Mac: el modelo transcribe voz a texto sin enviar audio a la nube, con una ventana de hasta 15 s por inferencia; requiere iOS 17 o macOS 14.
- Transcripción de notas de voz cortas: grabaciones de menos de 15 s se procesan en una sola ventana, sin necesidad de lógica de troceado ni de coste de red.
- Subtitulado offline de grabaciones en sinhala: para audios largos se aplica el esquema de ventanas de unos 9 s con 2 s de solape y unión controlada de resultados.
- Verificación de despliegue en aplicaciones: el clip `check.wav` y su transcripción permiten comprobar tras la carga que el dispositivo ejecuta el modelo correctamente antes de aceptar audio del usuario.
- Prototipado de aplicaciones de accesibilidad en sinhala: el modelo puede integrarse como componente de entrada de voz en apps nativas de Apple con tamaño reducido (87 MB).
- Investigación comparativa de ASR en dispositivos: sirve como referencia para medir el error de transcripción en sinhala frente al runtime original de Telegram en el mismo paquete de 4 bits (27,4 % frente a 31,9 % en clips largos unidos).

## Benchmarks y rendimiento

Mediciones publicadas por el autor ejecutando en Neural Engine de un Mac, con lectura greedy y porcentaje de palabras erróneas:

| Conjunto | Esta conversión | Runtime de Telegram (mismo paquete, greedy) |
|---|---|---|
| SLR30 (voz de estudio), 100 clips | 26,9 % | 27,0 % |
| SLR30, 10 grabaciones de 45 s o más, clips unidos | 27,4 % | 31,9 % |

El autor indica que el runtime de Telegram leía cada grabación en una sola pieza y sin detección de voz, mientras que esta conversión trocea las grabaciones largas en ventanas. Adicionalmente, sobre 95 clips sin habla (silencio, ruido, calle, voces de cafetería, metro) el modelo no generó texto en 89 y en los 6 restantes produjo unas pocas palabras.

## Requisitos de hardware

- Tamaño del modelo publicado: 87 MB (repositorio de 0,1 GB); el encoder con pesos de 8 bits está pensado para el Neural Engine de Apple.
- Despliegue previsto en iPhone, iPad y Mac con iOS 17 o macOS 14 como mínimo.
- Solo se ha probado en un Mac; con esta conversión no se han publicado mediciones en iPhone.
- VRAM no aplicable como tal: al ser Core ML, el consumo depende de la memoria unificada del dispositivo Apple; no hay cifras publicadas de memoria.
- Opciones de despliegue: paquetes `.mlmodelc` integrados en aplicaciones Apple mediante Core ML (no se indica soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato ASR).
- Latencia y throughput: no disponibles; las mediciones publicadas son de tasa de error, no de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | Disponibilidad / rendimiento |
|---|---|---|---|---|---|
| DictionLabs/tinyasr-si-engine-coreml | no disponible (87 MB) | 15 s por ventana | Sinhala (paquete original con 6 idiomas) | Apache-2.0 | Conversión propia a Core ML; 26,9 % de palabras erróneas en SLR30 |
| TelegramMessenger/TinyASR (`gu-bn-pa-si-or-as`) | no disponible | no disponible | Gujarati, bengalí, punyabí, sinhala, odia y asamés | Apache-2.0 | Paquete original; 27,0 % en SLR30 con runtime de Telegram |
| Otros modelos ASR en sinhala | no disponible | no disponible | Sinhala | no disponible | No se dispone de datos suficientes en la información proporcionada |

## Limitaciones y advertencias

- Conversión no oficial: Telegram no ha revisado ni respaldado este modelo; no debe presentarse como una versión oficial de TinyASR.
- Solo probado en un Mac; no se ha evaluado en iPhone ni con dictado real.
- Los resultados son sobre habla leída; en conversación libre el error aumentará, según el autor.
- En 13 grabaciones de más de 11 s faltaron 2 fragmentos de 8 o más letras seguidas, mayoritariamente en la unión entre ventanas; la unión de transcripciones requiere cuidado.
- Sin detección de voz, beam search ni finalización de texto: solo greedy y, ocasionalmente, el modelo produce algunas palabras en clips sin habla (6 de 95).
- Solo se ha medido sinhala aunque el paquete incluye seis idiomas; el comportamiento en los otros idiomas no está verificado.
- Riesgo de errores de transcripción alto en términos absolutos (en torno al 27 % de palabras erróneas en voz de estudio) y de omisiones en grabaciones largas.
- Requiere iOS 17 o macOS 14; la licencia del modelo es Apache-2.0, pero el clip `check.wav` está bajo CC BY-SA 4.0 y los datos de entrenamiento proceden de YODAS v3 con licencias Creative Commons, lo que puede exigir atribución adicional.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución derivadas del conjunto de datos YODAS v3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-si-engine-coreml
- Modelo base (TelegramMessenger/TinyASR): https://huggingface.co/TelegramMessenger/TinyASR
- Conjunto de datos YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- SLR30 (OpenSLR): https://www.openslr.org/30/
- Licencia Creative Commons BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia Creative Commons BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
