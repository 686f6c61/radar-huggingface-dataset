# DictionLabs/tinyasr-sv-engine-coreml

## Resumen

TinyASR Swedish for Core ML es una conversión no oficial del paquete multilingüe `nl-sv-no-da-is-af` de TinyASR (Telegram) a Core ML, realizada por DictionLabs. El modelo resuelve reconocimiento automático de voz (ASR) en sueco sobre dispositivos Apple, con el encoder almacenado en 8 bits y el resto de componentes en 32 bits, sin reentrenamiento.

El artefacto ocupa unos 87 MB (0,1 GB en el repositorio) y procesa ventanas de hasta 15 s de audio a 16 kHz, con un vocabulario de 3.615 tokens. Su relevancia actual es que permite dictado y transcripción local en iPhone, iPad y Mac usando el Neural Engine, sin depender de servicios en la nube, aunque la validación publicada se limita a macOS y a habla leída.

La ficha se basa únicamente en la model card y los metadatos de Hugging Face; no hay información adicional sobre hiperparámetros, datos de entrenamiento o benchmarks más allá de las mediciones de tasa de palabras erróneas que reporta el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR tipo transducer (encoder, prediction, joint) con extractor de características; conversión a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de hasta 15 s por inferencia; ventanas deslizantes de ~9 s con 2 s de solape para audio largo |
| Tipos de cuantizacion | encoder en 8 bits con computación en 16 bits; prediction, joint y features en float32; pesos originales de 4 bits expandidos |
| Idiomas soportados | sueco (`sv`); el paquete fuente incluye neerlandés, noruego bokmål y nynorsk, danés, islandés y afrikáans, pero solo se midió sueco |
| Licencia | Apache-2.0 (el clip `check.wav` es CC BY 4.0) |
| Formato de pesos | Core ML (`Features.mlmodelc`, `Encoder.mlmodelc`, `Prediction.mlmodelc`, `Joint.mlmodelc`) y `vocab.json` |

## Arquitectura y entrenamiento

El modelo es una conversión de un paquete TinyASR de Telegram a Core ML. Se expandieron los pesos de 4 bits del paquete original, se convirtió el grafo a Core ML, se almacenó el encoder en 8 bits con cómputo en 16 bits y el resto de modelos en float32. No hubo entrenamiento ni ajuste fino durante la conversión. El encoder convierte características acústicas en una fila cada 40 ms; los módulos de predicción y joint generan el siguiente token, su probabilidad y el número de frames a saltar. El decoder usa lectura voraz (greedy), con un token en blanco de índice 3615 y un vocabulario de 3.615 tokens.

Los datos de entrenamiento provienen del modelo base `TelegramMessenger/TinyASR`, que según Telegram se entrenó principalmente con YODAS v3 (corpus de audio de YouTube con licencias Creative Commons, de ESPnet, CC BY 3.0). El clip de verificación `check.wav` procede de FLEURS (Google, conjunto de test en sueco, frase 1879). No está disponible información sobre número de tokens, composición exacta del dataset ni uso de RLHF o DPO. Tampoco se incluyen la búsqueda por haz, la detección de voz ni el postprocesado de texto de la implementación original de Telegram.

## Capacidades

- Reconocimiento automático de voz en sueco sobre audio de 16 kHz mono.
- Transcripción de clips de hasta 15 s por ventana y de grabaciones largas mediante segmentación en puntos silenciosos.
- Control del idioma mediante el parámetro `language` del encoder (sueco = 1).
- Salida de tokens con probabilidad asociada y frames a saltar, útil para control de la decodificación.
- Ejecución local en dispositivos Apple con Core ML (Neural Engine en el encoder).
- Verificación de integridad numérica mediante el clip incluido `check.wav`.
- No incluye detección de voz, puntuación ni generación de texto libre.
- No se reportan capacidades de traducción, visión, tool calling ni agentes.

## Casos de uso

- Dictado en aplicaciones de notas para iPhone, iPad y Mac: el modelo se ejecuta en local con Core ML y permite transcribir frases de hasta 15 s sin enviar audio a servidores externos.
- Transcripción de reuniones o notas de voz largas: la segmentación en ventanas de ~9 s con 2 s de solape permite procesar grabaciones extensas en el dispositivo, aunque hay que gestionar con cuidado los empalmes.
- Subtitulado o etiquetado de archivos de audio en sueco en Mac: el pipeline de ASR puede integrarse en utilidades de línea de comandos que consumen el Core ML model y generan texto por segmentos.
- Asistencia a personas con discapacidad motora en dispositivos Apple: la inferencia local y el bajo consumo del Neural Engine lo hacen adecuado para entrada por voz continua en apps de accesibilidad.
- Búsqueda por voz en catálogos o archivos de audio en sueco: transcripción local para indexar grabaciones sin sacar datos del dispositivo.
- Validación de pipelines de ASR en iOS/macOS: el clip `check.wav` y su transcripción esperada sirven para comprobar que el dispositivo calcula el modelo correctamente antes de desplegar una app.

## Benchmarks y rendimiento

Mediciones publicadas por el autor con lectura voraz en el Neural Engine de un Mac, expresadas como porcentaje de palabras erróneas:

| Prueba | Esta conversión | Runtime de Telegram (mismo paquete) |
|---|---|---|
| FLEURS test, 100 clips | 15,9 | 15,6 |
| FLEURS, 10 grabaciones de 90 s o más, clips unidos | 16,4 | 23,9 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. En 93 de 95 clips sin habla (silencio, ruido, calle, voces de cafetería, metro) el modelo no generó texto; en los 2 restantes produjo algunas palabras.

## Requisitos de hardware

- Tamaño del modelo: ~87 MB en disco; la huella en memoria depende del runtime de Core ML y del Neural Engine.
- Inferencia local en Apple Silicon: el encoder está optimizado para el Neural Engine; el resto se ejecuta en CPU/GPU del dispositivo.
- Compatibilidad declarada: iOS 17 o macOS 14 como mínimo.
- Cabe holgadamente en cualquier iPhone, iPad o Mac compatible con iOS 17/macOS 14; no se requiere GPU de escritorio.
- No se proporcionan estimaciones de VRAM, latencia ni throughput; solo se indica que las mediciones se hicieron en un Mac con Neural Engine.
- Despliegue: Core ML (integrado en apps con Xcode); no se documenta soporte de vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este formato.
- No probado en iPhone ni con dictado real según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictionLabs/tinyasr-sv-engine-coreml | no disponible | 15 s por ventana | 15,9 % WER en FLEURS test (100 clips) | Apache-2.0 | Hugging Face, Core ML |
| TelegramMessenger/TinyASR (`nl-sv-no-da-is-af`, 4 bits) | no disponible | ventana completa sin detección de voz | 15,6 % WER en FLEURS test; 23,9 % en audio largo | Apache-2.0 | Hugging Face, runtime propio |
| Otros ASR suecos (p. ej., Whisper, wav2vec2) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos comparativos frente al paquete original de Telegram; para otros modelos de ASR en sueco no hay información en la documentación proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: Telegram no ha revisado ni respaldado el modelo.
- Validado únicamente en macOS; no se ha probado en iPhone ni con dictado real.
- Las cifras de error corresponden a habla leída; la conversación espontánea tendrá más errores.
- En 52 grabaciones de más de 11 s se detectaron 7 fragmentos de 8 o más letras ausentes, principalmente en los empalmes entre ventanas.
- Ventana máxima de 15 s; el manejo de audio largo requiere segmentación y unir cuidadosamente los resultados, ya que una ventana que empieza a mitad de frase puede no emitir texto.
- Sin detección de voz ni puntuación: puede emitir palabras en clips con ruido (2 de 95 clips sin habla produjeron texto).
- Solo se midió sueco; el resto de idiomas del paquete no está evaluado en este repositorio.
- Restricción de licencia: Apache-2.0 para el modelo; `check.wav` es CC BY 4.0 y los datos de entrenamiento YODAS v3 son CC BY 3.0, con obligaciones de atribución por fuente.
- Requiere iOS 17 o macOS 14 o superior.
- No se han publicado parámetros totales, detalles de entrenamiento ni benchmarks adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-sv-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
