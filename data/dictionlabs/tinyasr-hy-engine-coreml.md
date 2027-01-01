# DictionLabs/tinyasr-hy-engine-coreml

## Resumen

DictionLabs/tinyasr-hy-engine-coreml es una conversión no oficial a Core ML del paquete `ka-hy` de TinyASR, el modelo de reconocimiento automático del habla de Telegram, para uso en dispositivos Apple (iPhone, iPad y Mac). El modelo base es TelegramMessenger/TinyASR, un sistema compacto de tipo transducer (encoder, predictor y joint) pensado para inferencia local en dispositivos, y este repositorio distribuye sus pesos cuantizados en 4 bits expandidos y convertidos al formato de Apple, con el encoder almacenado en pesos de 8 bits con cómputo en 16 bits y los otros tres módulos en punto flotante de 32 bits. El paquete ocupa unos 81 MB (0,1 GB en el repositorio) y admite únicamente armenio (`hy`) mediante un selector de idioma numérico dentro del encoder.

Su relevancia radica en que permite ejecutar ASR en armenio de forma completamente local en el Neural Engine de Apple, sin depender de servicios en la nube. La conversión incluye una ventana de hasta 15 segundos de audio a 16 kHz, un vocabulario de 2.079 tokens (más el token en blanco, índice 2079) y un clip de verificación `check.wav` de 9,9 segundos para comprobar que el dispositivo calcula correctamente el modelo tras la carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer (encoder, predictor y joint) de TinyASR, convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta 15 s a 16 kHz; encuadre de 40 ms por fila del encoder |
| Tipos de cuantizacion | Pesos originales en 4 bits expandidos; encoder en pesos de 8 bits con cómputo en 16 bits; predictor y joint en float32 |
| Idiomas soportados | Armenio (`hy`) únicamente; el paquete origen cubre también georgiano, con armenio seleccionado por el parámetro `language = 1` |
| Licencia | Apache-2.0 (el clip `check.wav` se distribuye aparte bajo CC BY 4.0) |
| Formato de pesos | Core ML (`.mlmodelc`): `Features.mlmodelc`, `Encoder.mlmodelc`, `Prediction.mlmodelc`, `Joint.mlmodelc`; vocabulario en `vocab.json` |

## Arquitectura y entrenamiento

La arquitectura es la de TinyASR: un sistema de reconocimiento del habla de tipo transducer con un módulo `Features.mlmodelc` que convierte 15 segundos de audio a 16 kHz en características, un `Encoder.mlmodelc` que produce una fila de salida cada 40 ms, y los módulos `Prediction.mlmodelc` y `Joint.mlmodelc` que, a partir de los últimos seis tokens y una fila del encoder, predicen el siguiente token, su probabilidad y los frames a saltar. El encoder se ejecuta en el Neural Engine de Apple con pesos de 8 bits y cómputo en 16 bits; los otros módulos corren en float32. El vocabulario contiene 2.079 tokens más un token en blanco.

La conversión no incluye entrenamiento alguno: solo se expandieron los pesos de 4 bits del paquete `ka-hy` original, se convirtió el modelo a Core ML y se reasignaron los tipos de precisión. Tampoco se incluyen las piezas de Telegram para búsqueda por haz (beam search), detección de voz ni acabado de texto, por lo que el bucle de lectura y el encadenado de ventanas recaen en la aplicación. Según Telegram, los datos de entrenamiento proceden principalmente de YODAS v3 (ESPnet), un corpus de audio de YouTube bajo licencia CC BY 3.0.

## Capacidades

- Reconocimiento automático del habla en armenio sobre audio de 16 kHz.
- Procesamiento en ventanas de hasta 15 segundos; para grabaciones más largas, la model card describe avanzar unos 9 s de audio nuevo con corte en zonas silenciosas y 2 s de solapamiento a cada lado.
- Bucle de lectura voraz (greedy) documentado: un token en blanco avanza al menos un frame; hasta cinco tokens pueden permanecer en un mismo frame antes de avanzar uno; un último token que se prolongue más allá del final se contabiliza.
- `vocab.json` con 2.079 tokens más el token en blanco (índice 2079).
- Clip de autocomprobación `check.wav` (9,9 s, WAV mono 16 kHz, 16 bits) para verificar el cálculo del dispositivo tras cargar el modelo.
- No incluye búsqueda por haz, detección de voz ni puntuación o acabado de texto: son responsabilidad de la aplicación.
- No dispone de tool calling, modo agente, visión ni capacidades multilingües más allá del armenio.

## Casos de uso

- Dictado en aplicaciones de notas en Mac o iPad: el modelo transcribe armenio en local en ventanas de hasta 15 s, lo que permite escribir por voz sin enviar audio a servicios externos.
- Subtitulado o transcripción de reuniones en armenio: una aplicación divide la grabación en ventanas solapadas y concatena la salida, con la lógica de recorte y solapamiento descrita en la model card.
- Búsqueda por voz en aplicaciones nativas de Apple: el encoder a 8 bits y el predictor/joint en float32 se ejecutan en el Neural Engine, con requisito de iOS 17 o macOS 14.
- Verificación de integración en pipelines de aplicaciones: usar `check.wav` y su transcripción de referencia para comprobar que el dispositivo calcula el modelo correctamente antes de habilitar la función.
- Investigación sobre ASR en lenguas de baja representación: el paquete `ka-hy` de TinyASR y su conversión permiten comparar resultados en armenio con el runtime de Telegram y con modelos de mayor tamaño.
- Prototipado de interfaces de voz accesibles sin conexión: el tamaño de 81 MB y la ejecución local facilitan el despliegue en dispositivos Apple sin requisitos de red.
- Integración en aplicaciones de aprendizaje de idiomas: transcripción de pronunciación armenia en el dispositivo, sin depender de servidores externos.

## Benchmarks y rendimiento

Los datos fueron medidos por el autor de la conversión en el Neural Engine de un Mac, midiendo porcentaje de palabras erróneas en lectura voraz (greedy):

| Prueba | Esta conversion | Runtime de Telegram, mismo paquete, greedy |
|---|---|---|
| FLEURS test, 100 clips | 8,8 % de palabras erroneas | 9,1 % |
| FLEURS, 10 grabaciones de 90 s o mas, clips unidos | 10,5 % de palabras erroneas | 29,0 % |

Además, el paquete produjo texto vacío en 87 de 95 clips sin habla (silencio, ruido, calle, voces de café, metro); los 8 restantes produjeron unas pocas palabras. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Entorno objetivo: dispositivos Apple con Neural Engine, con requisito de iOS 17 o macOS 14.
- VRAM/tamaño: el paquete ocupa unos 81 MB (0,1 GB en el repositorio), adecuado para dispositivos de emisión de gama media y alta.
- GPU recomendadas: no disponible; el modelo está diseñado para el Neural Engine de Apple, no para GPU dedicadas de escritorio.
- Cabe en dispositivo de consumo: sí, en iPhone, iPad y Mac compatibles con iOS 17 / macOS 14.
- Opciones de despliegue: runtime de Core ML en iOS/macOS; el paquete original de Telegram (`models/ka-hy.tzf.gz`) se ejecuta en su propio runtime.
- Latencia y throughput: no disponibles; las pruebas solo miden tasa de error, no velocidad.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DictionLabs/tinyasr-hy-engine-coreml | Transducer Core ML | 81 MB | 15 s por ventana | Armenio | Apache-2.0 | Hugging Face (no oficial) |
| TelegramMessenger/TinyASR (`ka-hy`) | Transducer | Paquete 4 bits | no disponible | Armenio y georgiano (`ka-hy`) | Apache-2.0 | Hugging Face (oficial de Telegram) |
| Modelos ASR grandes (por tamaño de paquete) | Transformer ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de parámetros ni de contexto del modelo base completo de Telegram en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: Telegram no ha revisado ni respaldado este repositorio.
- Solo se ha probado en un Mac; no se ha probado en iPhone ni con dictado real.
- Las métricas corresponden a habla leída; la conversación libre produce más errores.
- En 54 grabaciones de más de 11 s, faltan 7 fragmentos de 8 o más letras consecutivas, sobre todo en las uniones entre ventanas de lectura.
- Solo se ha medido el armenio; el paquete origen incluye georgiano, pero esta conversión no está validada para ese idioma.
- Únicamente admite ventanas de hasta 15 s; las grabaciones largas requieren lógica de corte, solapamiento y unión gestionada por la aplicación, con riesgo de pérdida de texto en las fronteras.
- No incluye búsqueda por haz, detección de voz ni acabado de texto: sin estas piezas la salida es más cruda.
- El clip `check.wav` se distribuye bajo CC BY 4.0 y los datos de entrenamiento originales bajo CC BY 3.0 (YODAS v3); la licencia Apache-2.0 cubre los archivos del modelo.
- Riesgo de alucinación en clips sin habla: 8 de 95 produjeron algunas palabras.
- Requiere iOS 17 o macOS 14.

## Enlaces

- Hugging Face: https://huggingface.co/DictionLabs/tinyasr-hy-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
