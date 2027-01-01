# DictionLabs/tinyasr-as-engine-coreml

## Resumen

TinyASR para asamés en Core ML es una conversión no oficial del paquete multilingüe `gu-bn-pa-si-or-as` de TinyASR (TelegramMessenger/TinyASR) al formato Core ML, realizada por DictionLabs. Se trata de un modelo de reconocimiento automático del habla (ASR) de 87 MB empaquetado en un repositorio de 0,1 GB, pensado para ejecutarse en el Neural Engine de iPhone, iPad y Mac. El paquete cubre gujarati, bengalí, panyabí, cingalés, odia y asamés, pero en este repositorio solo se ha medido el asamés, seleccionado mediante el parámetro `language` con valor 5.

El modelo resuelve la transcripción de voz en asamés en dispositivos Apple sin conexión ni servidores externos. La conversión no incluye la búsqueda por haces (beam search), la detección de voz ni el acabado de texto de Telegram, por lo que la aplicación que lo integra debe implementar esos componentes. Frente al runtime original de Telegram, la precisión es equivalente en clips cortos (22,0 % de palabras erróneas frente a 21,7 % en FLEURS test) y ligeramente mejor en grabaciones largas (22,2 % frente a 25,0 %) gracias a la lectura por ventanas.

La relevancia actual radica en que permite llevar ASR en lenguas del sur de Asia a hardware de consumo de Apple con pesos de 4 bits expandidos y un encoder de 8 bits, sin necesidad de entrenamiento adicional ni de GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de TelegramMessenger/TinyASR; el repo solo describe componentes Feature/Encoder/Prediction/Joint) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 15 s de audio por ventana (9 s de nuevo audio en grabaciones largas, 2 s de margen por lado) |
| Tipos de cuantización | pesos de 4 bits expandidos en el origen; encoder en 8 bits (cómputo en 16 bits), resto de modelos en 32 bits |
| Idiomas soportados | asamés (medido); el paquete incluye gujarati, bengalí, panyabí, cingalés y odia, no medidos |
| Licencia | Apache-2.0 (el fichero `check.wav` es CC BY 4.0) |
| Formato de pesos | Core ML (`Features.mlmodelc`, `Encoder.mlmodelc`, `Prediction.mlmodelc`, `Joint.mlmodelc`) y `vocab.json` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. La conversión incluye cuatro módulos Core ML: `Features.mlmodelc`, que transforma 15 s de audio a 16 kHz y su longitud en características; `Encoder.mlmodelc`, que produce una fila por cada 40 ms y almacena pesos en 8 bits para el Neural Engine; y `Prediction.mlmodelc` y `Joint.mlmodelc`, que reciben los últimos seis tokens y una fila para devolver el siguiente token, su probabilidad y los frames a saltar. El vocabulario tiene 3.615 tokens y el token en blanco (blank) es el 3615.

El origen de datos de entrenamiento declarado por Telegram es principalmente YODAS v3, un corpus de audio de YouTube con licencia CC BY 3.0. No se realizó entrenamiento adicional durante la conversión. La decodificación es greedy, con la regla de que un token en blanco avanza al menos un frame y hasta cinco tokens pueden permanecer en el mismo frame. Telegram no revisó ni avaló esta conversión.

## Capacidades

- Reconocimiento automático del habla en asamés, con salida de tokens y probabilidades.
- Soporte para el paquete multilingüe gujarati, bengalí, panyabí, cingalés, odia y asamés mediante el parámetro `language` (solo asamés medido).
- Procesamiento de audio por ventanas de hasta 15 s, con segmentación automática en silencios para grabaciones largas (avance aproximado de 9 s de audio nuevo por ventana).
- Ejecución en el Neural Engine de dispositivos Apple (iOS 17 / macOS 14).
- Clips de verificación integrado (`check.wav`, 9,5 s) para comprobar la corrección del cómputo en dispositivo.
- No incluye búsqueda por haces, detección de voz ni acabado de texto; la aplicación debe aportarlos.

## Casos de uso

- Transcripción de voz en asamés en aplicaciones iOS y macOS sin conexión: el modelo se ejecuta en el Neural Engine, de modo que la transcripción previa de la nota de voz se completa sin enviar audio a servidores, con un tamaño total de 87 MB.
- Dictado en campos de texto cortos: con ventanas de hasta 15 s, es adecuado para frases breves; la aplicación debe encadenar ventanas con el margen de 2 s y segmentar en silencios.
- Transcripción de grabaciones largas en móvil: la lectura por ventanas de ~9 s con solapamiento de 2 s permite procesar audios de minutos con un coste de memoria fijo, y midió 22,2 % de error en FLEURS largo.
- Procesamiento local de audios de archivo en apps de productividad: no requiere GPU dedicada ni servidores, y puede integrarse en un flujo de importación y transcripción en segundo plano.
- Pipelines de validación de transpilaciones Core ML: `check.wav` con texto de referencia permite comprobar automáticamente tras cargar el modelo que el dispositivo calcula correctamente.
- Aplicaciones de accesibilidad en asamés: subtitulado de llamadas o de audio grabado en iPhone/iPad, con la advertencia de añadir una comprobación de voz previa para evitar texto en clips sin habla.
- Investigación sobre ASR en lenguas del sur de Asia en hardware de consumo: el repo ofrece una línea base medible (22,0 % en FLEURS test de 100 clips) con la que comparar conversiones o ajustes.

## Benchmarks y rendimiento

Medidos en el Neural Engine de un Mac, con porcentaje de palabras erróneas (WER) y decodificación greedy:

| Prueba | Esta conversión | Runtime de Telegram (mismo paquete, greedy) |
|---|---|---|
| FLEURS test, 100 clips | 22,0 % | 21,7 % |
| FLEURS, 10 grabaciones de 90 s o más (clips unidos) | 22,2 % | 25,0 % |

Otros resultados: en 79 de 95 clips sin habla (silencio, ruido, calle, voces de cafetería, metro) no generó texto; en los otros 16 produjo unas pocas palabras. El runtime de Telegram leyó cada grabación completa de una pieza y sin detección de voz; esta conversión usa ventanas en grabaciones largas.

## Requisitos de hardware

- Repositorio de 87 MB; el encoder usa pesos de 8 bits con cómputo en 16 bits y el resto de módulos usa 32 bits.
- Destinado al Neural Engine de Apple: probado únicamente en un Mac con Neural Engine; no se ha probado en iPhone ni con dictado real.
- Requiere iOS 17 o macOS 14.
- No requiere GPU dedicada ni despliegue servidor; la inferencia se ejecuta en dispositivo con los frameworks Core ML.
- Opciones de despliegue: aplicación nativa Apple cargando los `.mlmodelc`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, no disponibles para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño / formato | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| DictionLabs/tinyasr-as-engine-coreml | 87 MB, Core ML | asamés medido (paquete de 6 lenguas) | Apache-2.0 | Conversión no oficial, sin beam search ni detección de voz |
| TelegramMessenger/TinyASR (`gu-bn-pa-si-or-as`) | paquete de 4 bits, runtime de Telegram | gujarati, bengalí, panyabí, cingalés, odia, asamés | Apache-2.0 | Base de esta conversión; 21,7 % WER en FLEURS test y 25,0 % en audio largo |
| Otras alternativas ASR para asamés | no disponible | no disponible | no disponible | no se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Conversión no oficial: Telegram no ha revisado ni avalado este repositorio.
- Solo probado en un Mac; no se ha validado en iPhone ni con dictado real.
- Los números corresponden a habla leída; la conversación libre producirá más errores.
- Escribe frases cortas en audio sin habla (16 de 95 clips, con frecuencia "তাক।"); debe colocarse una comprobación de voz por delante.
- No incluye beam search, detección de voz ni acabado de texto del runtime original; la aplicación debe implementarlos o aceptar la decodificación greedy descrita.
- Solo el asamés está medido; las otras cinco lenguas del paquete están disponibles con el parámetro `language`, pero sin evaluación.
- Ventana máxima de 15 s; las grabaciones largas exigen segmentación en silencios con 2 s de margen y pueden perder contexto en los cortes.
- Requiere iOS 17 o macOS 14.
- Licencia Apache-2.0 para los pesos; `check.wav` es CC BY 4.0 y los datos de entrenamiento de origen son YODAS v3 (CC BY 3.0), con atribución por fuente según su tarjeta de dataset; conviene revisar las obligaciones de atribución antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/DictionLabs/tinyasr-as-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento (YODAS v3): https://huggingface.co/datasets/espnet/yodas3
- Dataset de verificación (FLEURS): https://huggingface.co/datasets/google/fleurs
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
