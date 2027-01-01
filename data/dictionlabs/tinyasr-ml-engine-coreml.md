# DictionLabs/tinyasr-ml-engine-coreml

## Resumen

TinyASR Malayalam para Core ML es una conversión no oficial del paquete `ta-te-kn-ml` de TinyASR, el sistema de reconocimiento automático del habla desarrollado por Telegram, realizada por DictionLabs. El modelo original cubre cuatro idiomas del sur de la India (tamil, telugu, kannada y malayo), y esta conversión expone únicamente la ruta de malayo en formato Core ML para su ejecución en iPhone, iPad y Mac mediante el Neural Engine de Apple.

El paquete ocupa unos 89 MB (0,1 GB en el repositorio) y se compone de cinco artefactos: `Features.mlmodelc`, `Encoder.mlmodelc`, `Prediction.mlmodelc`, `Joint.mlmodelc` y `vocab.json` con 4.127 tokens (el token en blanco es 4127). La arquitectura subyacente es la de TinyASR de Telegram, un modelo de reconocimiento de voz del tipo transducer (encoder, predictor y joint) adaptado aquí para procesarse en ventanas de hasta 15 segundos de audio a 16 kHz.

La relevancia de esta ficha reside en que permite ejecutar reconocimiento de voz en malayo en hardware Apple sin depender de infraestructura en la nube, si bien la propia model card advierte de que solo se ha probado en un Mac y de que no incluye las etapas de beam search, detección de voz y postprocesado de texto del runtime original de Telegram.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transducer speech recognition (encoder, predictor y joint) de TinyASR, convertido a Core ML |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; ventana de audio de hasta 15 s por inferencia |
| Tipos de cuantización | Pesos originales de 4 bits expandidos; encoder almacenado en 8 bits con cómputo en 16 bits; los otros tres modelos en float de 32 bits |
| Idiomas soportados | Malayo (`ml`); el paquete original soporta tamil, telugu, kannada y malayo, pero solo malayo se ha medido en este repositorio |
| Licencia | Apache-2.0 (los pesos); `check.wav` únicamente CC BY 4.0 |
| Formato de pesos | Core ML (`Features.mlmodelc`, `Encoder.mlmodelc`, `Prediction.mlmodelc`, `Joint.mlmodelc`) |

## Arquitectura y entrenamiento

El modelo es una conversión del paquete de 4 bits `models/ta-te-kn-ml.tzf.gz` de `TelegramMessenger/TinyASR` (commit `0b8ad96c02`). No hubo entrenamiento adicional: los pesos de 4 bits se expandieron y se convirtieron a Core ML. El encoder se almacena con pesos de 8 bits y cómputo en 16 bits para ejecutarse en el Neural Engine, mientras que `Features`, `Prediction` y `Joint` operan en float de 32 bits sobre el procesador.

El pipeline aprovecha la arquitectura transducer de TinyASR: el encoder convierte características mel a una fila por cada 40 ms de audio; el predictor toma los últimos seis tokens y una fila para producir el siguiente token; el joint combina ambos y devuelve la probabilidad y el número de frames a saltar. Los datos de entrenamiento declarados por Telegram son principalmente YODAS v3 (ESPnet), un corpus de audio de YouTube con licencias Creative Commons. No se documentan en la información disponible detalles de RLHF, DPO ni recuento total de tokens de entrenamiento.

## Capacidades

- Reconocimiento automático del habla en malayo sobre audio mono de 16 kHz.
- Inferencia en ventanas de hasta 15 s; para grabaciones más largas se especifica un solapamiento de 2 s por lado y cortes en puntos de silencio.
- Selección de idioma mediante un parámetro numérico `language` (malayo = 3); el paquete original cubre tamil, telugu, kannada y malayo.
- Decodificación greedy con bucle de lectura: cada token en blanco avanza al menos un frame, se permiten hasta cinco tokens por frame y se admite un último token que se prolongue más allá del final.
- Vocabulario de 4.127 tokens (token en blanco 4127).
- Incluye un clip de verificación `check.wav` (9,2 s) con transcripción conocida para comprobar que el dispositivo calcula correctamente el modelo.
- No incluye beam search, detección de voz ni finalización de texto del runtime de Telegram.
- No dispone de tool calling, capacidades de agente ni visión.

## Casos de uso

- Dictado offline en aplicaciones iOS y macOS: integrar los cuatro modelos Core ML en una app nativa para transcribir en malayo sin conexión, con latencia baja al ejecutar el encoder en el Neural Engine.
- Transcripción de notas de voz breves: las notas típicas de mensajería suelen mantenerse por debajo de los 15 s, por lo que encajan en una única ventana sin necesidad de segmentación ni solapamiento.
- Subtitulado y búsqueda en grabaciones de entrevistas o clases: con un segmentador que corte en silencios cada ~9 s y añada 2 s de solapamiento, se pueden transcribir audios de minutos u horas y después indexar el texto resultante.
- Procesamiento de contenidos en malayo para archivo y accesibilidad: generar transcripciones de audio procedente de YouTube o de contenido periodístico en malayo, aprovechando el conocimiento del dominio YODAS del modelo original.
- Verificación de despliegue en dispositivo: usar `check.wav` y su transcripción de referencia en un test de integración para validar que la conversión Core ML se ejecuta correctamente en cada dispositivo o versión de sistema operativo.
- Aplicaciones de accesibilidad y asistencia para hablantes de malayo: capturar entradas de voz por micrófono en una app de Mac o iPad y mostrarlas como texto en tiempo casi real.
- Filtrado y clasificación de audio no verbal: la model card reporta que 90 de 95 clips sin habla no producen texto, por lo que el modelo puede actuar como pre-filtro para descartar silencio, ruido o ambiente de calle antes de etapas más costosas.

## Benchmarks y rendimiento

Métricas de palabras erróneas en porcentaje, decodificación greedy, medidas en el Neural Engine de un Mac:

| Dataset / prueba | Esta conversión Core ML | Runtime de Telegram (mismo paquete, greedy) |
|---|---|---|
| FLEURS test, 100 clips | 20,3 % | 19,9 % |
| FLEURS, 10 grabaciones de 90 s o más, uniendo clips | 19,5 % | 22,4 % |

El runtime de Telegram leyó cada grabación de una pieza y sin detección de voz; esta conversión procesa las grabaciones largas por ventanas. En 95 clips sin habla (silencio, ruido, calle, voces de café, metro), 90 clips no devolvieron texto y 5 produjeron unas pocas palabras. En 93 grabaciones de más de 11 s se perdieron 6 fragmentos de 8 o más letras consecutivas, mayoritariamente en las juntas entre ventanas.

## Requisitos de hardware

- Ejecución en hardware Apple exclusivamente: Neural Engine para `Encoder.mlmodelc` y procesador para `Features`, `Prediction` y `Joint`.
- Requiere iOS 17 o macOS 14 como mínimo.
- Tamaño del paquete: 89 MB (repositorio de 0,1 GB); no requiere GPU con VRAM dedicada ni memoria de modelo tradicional.
- Cabe en cualquier iPhone, iPad o Mac que cumpla el requisito de sistema operativo; no está pensado para CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: no se publican cifras de latencia ni de tiempo real, solo la tasa de error anterior; la documentación no indica throughput.
- Estado de pruebas: únicamente validado en un Mac; no se ha probado en iPhone ni con dictado real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictionLabs/tinyasr-ml-engine-coreml | no disponible | 15 s de audio por ventana | 20,3 % WER en FLEURS test (100 clips), malayo, Mac | Apache-2.0 (pesos), CC BY 4.0 (`check.wav`) | Hugging Face, formato Core ML |
| TelegramMessenger/TinyASR (`ta-te-kn-ml`) | no disponible | no disponible | 19,9 % WER con el mismo paquete y decodificación greedy en el test anterior | Apache-2.0 | Hugging Face, runtime propio de Telegram |
| Whisper (variantes pequeñas de OpenAI) | rango de decenas de millones a 1.550 millones según variante | 30 s de audio | no disponibles en la información proporcionada | MIT | Amplia, múltiples formatos y runtimes |

No se han encontrado en la información proporcionada otros modelos comparables específicos para malayo en Core ML.

## Limitaciones y advertencias

- Conversión no oficial: Telegram no ha revisado ni respalda esta conversión.
- Solo se ha probado en un Mac; no hay validación en iPhone, iPad ni en condiciones reales de dictado.
- Los números de error corresponden a habla leída; la conversación espontánea producirá más errores.
- Solo se ha medido la ruta de malayo; las rutas de tamil, telugu y kannada están presentes en el paquete pero no verificadas aquí.
- En grabaciones de más de 11 s se pierden fragmentos de 8 o más letras en las uniones de ventanas; una ventana que empieza a mitad de frase puede no emitir nada hasta la siguiente, por lo que la unión de transcripciones requiere lógica específica.
- No se incluyen beam search, detección de voz ni postprocesado de texto: el usuario debe implementarlos si los necesita.
- Auditoría de licencias: los pesos del modelo están bajo Apache-2.0, pero los datos de entrenamiento declarados (YODAS v3) tienen atribución CC BY 3.0 por fuente, y `check.wav` es CC BY 4.0; conviene revisar las obligaciones de atribución antes de uso comercial.
- Requiere iOS 17 o macOS 14, lo que excluye dispositivos Apple más antiguos.
- Riesgo de alucinación en audio sin habla: aunque 90 de 95 clips no generaron texto, 5 sí produjeron palabras, por lo que no es un detector de voz fiable por sí solo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-ml-engine-coreml
- Modelo base TinyASR de Telegram: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset YODAS v3 (ESPnet): https://huggingface.co/datasets/espnet/yodas3
- Dataset FLEURS (Google): https://huggingface.co/datasets/google/fleurs
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
