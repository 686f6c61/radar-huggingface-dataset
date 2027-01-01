# DictionLabs/tinyasr-ka-engine-coreml

## Resumen

TinyASR Georgian for Core ML es una conversión no oficial del paquete `ka-hy` de TinyASR, un modelo de reconocimiento automático del habla (ASR) desarrollado por Telegram, a formato Core ML para su ejecución en iPhone, iPad y Mac. La conversión, realizada por DictionLabs, empaqueta el modelo en 81 MB e incluye un clip de verificación (`check.wav`) de 7,4 s para comprobar que el dispositivo calcula correctamente el modelo tras la carga.

El modelo está orientado a la transcripción de voz en georgiano sobre el Neural Engine de Apple, con la opción de seleccionar el idioma mediante un parámetro numérico (georgiano = 0). El pack original contiene georgiano y armenio, aunque en este repositorio solo se han medido resultados para georgiano. Los pesos originales de 4 bits se expandieron y redistribuyeron: el codificador se almacena en 8 bits con computación de 16 bits, y los otros tres modelos en flotantes de 32 bits.

Es relevante ahora como ejemplo de despliegue on-device de un ASR multilingüe pequeño en el ecosistema Apple, útil para desarrolladores que necesitan transcripción local sin conexión en apps de iOS y macOS, aunque con resultados medidos únicamente en un Mac y sin pruebas en iPhone ni con dictado real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR en formato Core ML; codificador con pesos en 8 bits (computación a 16 bits) y tres modelos restantes en flotantes de 32 bits, derivados de TinyASR de Telegram |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana de audio de hasta 15 s de 16 kHz; para grabaciones largas, ventanas de unos 9 s de audio nuevo con 2 s adicionales a cada lado |
| Tipos de cuantizacion | Original en 4 bits; codificador almacenado en 8 bits con computación en 16 bits; resto en 32 bits |
| Idiomas soportados | Georgiano (`ka`, medido); el pack admite georgiano y armenio |
| Licencia | Apache-2.0 (modelo); `check.wav` bajo CC BY 4.0 |
| Formato de pesos | Core ML (`.mlmodelc`: Features, Encoder, Prediction, Joint) y `vocab.json` |

## Arquitectura y entrenamiento

El modelo convierte features acústicas en representaciones a una fila por cada 40 ms (`Encoder.mlmodelc`), y usa dos modelos conjuntos (`Prediction.mlmodelc` y `Joint.mlmodelc`) para predecir el siguiente token, su probabilidad y los frames a saltar, a partir de los últimos seis tokens y una fila de entrada. El vocabulario contiene 2.079 tokens, con el token blank en la posición 2079. La inferencia en modo greedy avanza al menos un frame por blank y permite hasta cinco tokens en un mismo frame.

No hubo entrenamiento durante la conversión: los pesos de 4 bits se expandieron, se convirtieron a Core ML y se redistribuyeron en precisión. Según Telegram, los datos de entrenamiento proceden principalmente de YODAS v3 (ESPnet), un corpus de audio de YouTube con licencias Creative Commons (CC BY 3.0). La búsqueda por haz (beam search), la detección de voz y el acabado de texto de Telegram no están incluidos en esta conversión.

## Capacidades

- Reconocimiento automático del habla en georgiano, con un vocabulario de 2.079 tokens.
- Procesamiento de audio de 16 kHz hasta 15 s por ventana; grabaciones largas se dividen en ventanas de unos 9 s de audio nuevo con 2 s de solape, cortando en puntos silenciosos.
- Decodificación greedy mediante los modelos Prediction y Joint, con reglas de avance por frames.
- Selección de idioma mediante el parámetro `language` del codificador (georgiano = 0).
- Verificación del dispositivo mediante el clip `check.wav` tras la carga del modelo.
- Detección funcional de silencio: sin texto en 86 de 95 clips sin habla (silencio, ruido, calle, voces de cafetería, metro); los 9 restantes produjeron algunas palabras.
- No incluye detección de voz, beam search ni acabado de texto de Telegram.
- No tiene capacidades de visión, audio generativo ni tool calling.

## Casos de uso

- Transcripción local en apps de iOS y macOS: el modelo se integra en el pipeline de audio de la app y transcribe dictado o notas de voz en georgiano sin enviar audio a la nube, con ventanas de hasta 15 s y hasta 9 s de audio nuevo por ventana para grabaciones largas.
- Dictado de notas cortas: para mensajes de voz de hasta 15 s, el modelo procesa el audio en una sola ventana y usar el decodificador greedy desde el procesador del dispositivo.
- Transcripción de grabaciones largas por bloques: para archivos de voz de más de 15 s, se trocea el audio en ventanas de unos 9 s con 2 s de solape y se une el texto conservando lo que la ventana anterior oyó tras el corte.
- Verificación de integridad en despliegue: tras cargar los modelos, la app reproduce `check.wav` y compara la salida con el texto esperado para detectar dispositivos que computen incorrectamente el modelo.
- Transcripción en escenarios con ruido moderado: la evaluación sin habla indica que el modelo evita generar texto en silencio y ruido en la mayoría de casos (86/95 clips), lo que permite filtrar falsos positivos en apps de dictado.
- Aplicaciones offline en dispositivos Apple: el modelo se ejecuta en el Neural Engine con pesos en 8 bits y 81 MB, adecuado para apps que necesitan transcripción en georgiano sin conectividad, en iPhone, iPad y Mac con iOS 17 o macOS 14.

## Benchmarks y rendimiento

Resultados medidos en el Neural Engine de un Mac, con porcentaje de palabras erróneas en decodificación greedy:

| Prueba | Esta conversión | Tiempo de ejecución de Telegram (mismo pack, greedy) |
|---|---|---|
| FLEURS test, 100 clips | 14,1 % | 13,7 % |
| FLEURS, 10 grabaciones de 90 s o más, clips unidos | 15,3 % | 25,4 % |

Telegram leía cada grabación en una sola pieza y sin detección de voz; esta conversión procesa las grabaciones largas por ventanas. En 54 grabaciones de más de 11 s, 7 fragmentos de 8 o más letras seguidas faltan, principalmente donde se unen dos ventanas de lectura. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,1 GB; el modelo ocupa 81 MB.
- Ejecución en Neural Engine de Apple; no se especifican requisitos de VRAM (relevante para GPU en el Mac).
- Requisitos de sistema: iOS 17 o macOS 14.
- Solo probado en Mac; no probado en iPhone ni con dictado real.
- Opciones de despliegue: Core ML (`.mlmodelc`) en apps de Apple; no se ofrecen pesos en GGUF, safetensors ni otros formatos, por lo que no aplican llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad | Resultado FLEURS (palabras erróneas) |
|---|---|---|---|---|---|
| TinyASR Georgian for Core ML (DictionLabs) | no disponible (81 MB en disco) | Georgiano (medido), armenio en el pack | Apache-2.0 | Core ML | 14,1 % (100 clips), 15,3 % (largas por ventanas) |
| TinyASR (TelegramMessenger, runtime original) | no disponible | Georgiano, armenio | Apache-2.0 | Runtime de Telegram | 13,7 % (100 clips), 25,4 % (largas en una pieza) |
| Otros ASR georgianos | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes para comparar con otros modelos ASR de georgiano en la información proporcionada.

## Limitaciones y advertencias

- Solo probado en Mac; no se ha probado en iPhone ni con dictado real.
- Los resultados medidos corresponden a habla leída; en conversación espontánea el error será mayor.
- En 54 grabaciones de más de 11 s faltan 7 fragmentos de 8 o más letras seguidas, sobre todo en las uniones entre ventanas de lectura.
- Las ventanas que empiezan dentro de una frase pueden no escribir nada hasta la siguiente, por lo que el solapamiento debe gestionarse con cuidado.
- Riesgo de texto incorrecto en clips sin habla: 9 de 95 clips sin habla produjeron algunas palabras.
- No es una publicación oficial de Telegram y no ha sido revisado ni respaldado por Telegram.
- Requiere iOS 17 o macOS 14.
- La licencia Apache-2.0 cubre los pesos; `check.wav` está bajo CC BY 4.0 y los datos de entrenamiento de YODAS v3 bajo CC BY 3.0, con atribución por fuente.
- No incluye detección de voz, beam search ni acabado de texto de Telegram; el rendimiento puede diferir del runtime original.
- Solo se ha medido el georgiano; el comportamiento en armenio no está verificado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/DictionLabs/tinyasr-ka-engine-coreml
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
