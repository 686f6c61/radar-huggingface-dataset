# DictionLabs/tinyasr-kn-engine-coreml

## Resumen

TinyASR Kannada for Core ML es una conversión no oficial del paquete multilingüe `ta-te-kn-ml` de TinyASR (Telegram) al formato Core ML, realizada por DictionLabs. El modelo realiza reconocimiento automático del habla (ASR) en kannada sobre dispositivos Apple (iPhone, iPad y Mac), con un tamaño de repositorio de aproximadamente 0,1 GB (89 MB de pesos) y una ventana máxima de procesamiento de 15 segundos por pasada de 16 kHz. La arquitectura subyacente es un reconocedor híbrido tipo transducer (encoder + predictor/joint) que produce una fila de salida cada 40 ms; el encoder se almacena con pesos de 8 bits para ejecución en el Neural Engine y el resto de componentes en float de 32 bits.

La relevancia del modelo reside en ofrecer ASR en kannada de baja latencia y huella reducida para inferencia local en hardware Apple, sin depender de la nube. No es un lanzamiento oficial de Telegram: DictionLabs realizó la conversión sin reentrenamiento y excluyó componentes del runtime original (búsqueda por haz, detección de voz y acabado de texto). Solo se ha medido el rendimiento en Mac con el Neural Engine, y solo para el idioma kannada dentro del paquete multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR tipo transducer (encoder + prediction + joint), convertida a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 15 s a 16 kHz por pasada (segmentación por ventanas para grabaciones largas) |
| Tipos de cuantizacion | encoder con pesos de 8 bits (cómputo de 16 bits); otros tres componentes en float de 32 bits; pack original de 4 bits expandido |
| Idiomas soportados | kannada (código `kn`; el paquete completo incluye tamil, telugu, kannada y malayalam, con `language=2` para kannada) |
| Licencia | Apache-2.0 (check.wav: CC BY 4.0) |
| Formato de pesos | Core ML (`.mlmodelc`: `Features`, `Encoder`, `Prediction`, `Joint`) y `vocab.json` con 4127 tokens (blank = 4127) |

## Arquitectura y entrenamiento

El modelo se deriva de `TelegramMessenger/TinyASR` (commit `0b8ad96c02`), concretamente del pack preentrenado `models/ta-te-kn-ml.tzf.gz`. La conversión de DictionLabs consistió en expandir los pesos de 4 bits del pack original, convertir los cuatro componentes a Core ML y almacenar el encoder en 8 bits con cómputo de 16 bits para su ejecución en el Neural Engine, dejando los otros tres modelos en float de 32 bits. No hubo entrenamiento ni ajuste fino adicional.

En cuanto a los datos, la model card de Telegram indica que el entrenamiento se realizó principalmente sobre YODAS v3 de ESPnet, un corpus de audio de YouTube con licencias Creative Commons (CC BY 3.0, con atribución por fuente). El clip de verificación (`check.wav`) procede de FLEURS (Google, conjunto de test de kannada, frase 1941). DictionLabs advierte de que su implementación no incluye la búsqueda por haz, la detección de voz ni el acabado de texto del runtime de Telegram: esta variante funciona con decodificación greedy y segmentación en ventanas para audio largo (unos 9 s de audio nuevo por ventana con 2 s de solapamiento a cada lado).

## Capacidades

- Reconocimiento automático del habla en kannada (código `kn`) sobre audio de 16 kHz.
- Inferencia local en dispositivos Apple mediante Core ML: ejecución del encoder en el Neural Engine y del resto de componentes en el procesador.
- Procesamiento de grabaciones largas mediante ventanas de hasta 15 s con solapamiento y ensamblado especializado.
- Decodificación greedy con vocabulario de 4127 tokens (incluye token blank).
- Clip de verificación integrado (`check.wav`) para validar que el dispositivo calcula correctamente el modelo tras la carga.
- El paquete multilingüe subyacente admite tamil, telugu, kannada y malayalam, seleccionables mediante un parámetro numérico (`language`), pero solo se ha medido kannada.
- No soporta tool calling, agentes, visión, audio de salida ni capacidades adicionales.

## Casos de uso

- Dictado local en apps de iOS y macOS: el modelo permite transcribir voz a texto en kannada sin conexión, dentro de una ventana de 15 s por pasada, usando el Neural Engine para el encoder y reduciendo la latencia en dispositivos Apple.
- Transcripción de notas de voz en el dispositivo: grabaciones más largas se segmentan en ventanas de unos 9 s con solapamiento de 2 s, lo que encaja con mensajes de voz típicos de apps de mensajería.
- Automatización de formularios o búsquedas por voz en kannada: al ser un modelo pequeño (89 MB), puede incrustarse en apps de administración pública o servicios locales que requieran ASR en este idioma sin subir audio a la nube.
- Validación de la ejecución en dispositivo mediante `check.wav`: tras cargar los `.mlmodelc`, la app compara la salida con la transcripción conocida para verificar que el hardware y el runtime calculan correctamente el modelo.
- Prototipado de reconocedores multilingües en el sur de la India: el paquete soporta tamil, telugu, kannada y malayalam con un parámetro de idioma, por lo que kannada se puede usar como caso de referencia al construir pipelines multilingües.
- Investigación y pruebas sobre segmentación de audio largo: el modelo permite experimentar con ventanas y ensamblado de texto; la propia model card reporta mejora en grabaciones muy largas (17,1 % frente a 27,9 % de errores en 10 grabaciones de 90 s o más).

## Benchmarks y rendimiento

Métricas publicadas en la model card (porcentaje de palabras incorrectas, lectura greedy, Mac con Neural Engine):

| Prueba | Esta conversión | Runtime de Telegram (mismo pack, greedy) |
|---|---|---|
| FLEURS test, 100 clips | 18,0 % | 17,2 % |
| FLEURS, 10 grabaciones de 90 s o más (clips unidos) | 17,1 % | 27,9 % |

Además, en 95 clips sin habla (silencio, ruido, calle, voces de cafetería, metro) el modelo no emitió texto en 90 de ellos; en los otros 5 produjo algunas palabras. No se han publicado resultados de benchmarks adicionales (MMLU, WER por idioma distinto de kannada, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia diseñada para Apple Silicon y Neural Engine; la model card requiere iOS 17 o macOS 14.
- VRAM estimada: no disponible; el tamaño del modelo es de 89 MB (repositorio de 0,1 GB), apto para dispositivos consumer.
- GPU recomendadas: no aplica; diseño específico para Core ML y Neural Engine en Mac, iPad e iPhone. No se reportan pruebas en GPU dedicadas (A100, H100, RTX).
- Cabe en GPU consumer: sí, implícitamente al ejecutarse en dispositivos Apple; no se documenta compatibilidad con GPUs NVIDIA o AMD.
- Opciones de despliegue: exclusivamente Core ML (`.mlmodelc` con `Features`, `Encoder`, `Prediction` y `Joint`). No hay formatos GGUF ni soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; solo se reporta que el encoder está optimizado para el Neural Engine y que la salida es una fila cada 40 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictionLabs/tinyasr-kn-engine-coreml | ASR transducer, Core ML | 89 MB | Kannada (`kn`) | Apache-2.0 | Hugging Face (conversión no oficial) |
| TelegramMessenger/TinyASR | ASR transducer (paquete `ta-te-kn-ml`) | Pack de 4 bits; tamaño exacto no disponible | Tamil, telugu, kannada, malayalam | Apache-2.0 | Hugging Face (oficial) |
| Whisper (tamaños pequeños) | ASR transformer | No disponible en esta ficha | Multilingüe | MIT (según distribución) | Disponibilidad amplia (no verificado en esta búsqueda) |

La comparativa directa más pertinente es con el TinyASR oficial de Telegram, con el que comparte pesos e idioma; la conversión de DictionLabs añade el despliegue nativo en Core ML y la segmentación por ventanas, con una ligera pérdida en FLEURS corto (18,0 % frente a 17,2 %) y una mejora en grabaciones largas (17,1 % frente a 27,9 %). No se dispone de números comparativos con otros sistemas ASR de kannada.

## Limitaciones y advertencias

- Solo probado en Mac; no se ha verificado en iPhone ni con dictado real.
- Las métricas publicadas corresponden a habla leída; la conversación libre producirá más errores.
- En 82 grabaciones mayores de 11 s se documentaron 4 fragmentos de 8 o más letras consecutivas ausentes, mayoritariamente en las costuras entre ventanas de lectura.
- La segmentación en ventanas puede producir texto vacío si una ventana empieza en mitad de una frase, por lo que el ensamblado requiere cuidado (conservar el texto previo tras el corte).
- No incluye búsqueda por haz, detección de voz ni acabado de texto del runtime de Telegram.
- Requiere iOS 17 o macOS 14.
- Riesgo de alucinación no cuantificado en producción: en clips sin habla, 5 de 95 generaron algunas palabras.
- Es una conversión no oficial; Telegram no la ha revisado ni respalda el resultado.
- Licencia Apache-2.0 para los pesos, pero `check.wav` está bajo CC BY 4.0 y los datos de entrenamiento (YODAS v3) bajo CC BY 3.0 con atribución por fuente; conviene revisar las obligaciones de atribución antes de uso comercial.

## Enlaces

- [DictionLabs/tinyasr-kn-engine-coreml en Hugging Face](https://huggingface.co/DictionLabs/tinyasr-kn-engine-coreml)
- [TelegramMessenger/TinyASR (modelo base)](https://huggingface.co/TelegramMessenger/TinyASR)
- [Dataset YODAS v3 (ESPnet)](https://huggingface.co/datasets/espnet/yodas3)
- [Dataset FLEURS (Google)](https://huggingface.co/datasets/google/fleurs)
- [Licencia CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)
- [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
