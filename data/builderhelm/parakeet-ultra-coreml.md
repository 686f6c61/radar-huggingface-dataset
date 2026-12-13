# BuilderHelm/Parakeet-Ultra-CoreML

## Resumen

Parakeet Ultra CoreML es una conversión a Core ML del modelo de reconocimiento automático del habla Parakeet Ultra de Moondream (0,6 mil millones de parámetros, ajustado a partir de NVIDIA Parakeet TDT 0,6B v3), publicada por BuilderHelm AI. Su objetivo es ofrecer transcripción multilingüe totalmente offline sobre Apple Silicon, aprovechando la Neural Engine y el resto del cómputo unificado de los Macs con macOS 15 o superior. No se ha reentrenado ni ajustado el modelo: la conversión preserva el vocabulario de 8.192 piezas y los identificadores de token del checkpoint original.

El paquete se distribuye en dos builds autocontenidos. El build INT8, predeterminado, cuantiza simétricamente por canal el encoder y mantiene el predictor y el joint en FP16, con un frontend de audio en FP32; ocupa 658 MB frente a los 1,27 GB del build FP16. Según la model card, el build INT8 alcanza 171 veces tiempo real bajo `CPU_AND_NE` en un Mac M5, con una latencia p95 un 10 % inferior a FP16 y una precisión prácticamente idéntica sobre el conjunto de test completo de FLEURS en los 25 idiomas.

La relevancia actual radica en que permite integrar ASR multilingüe de calidad en aplicaciones de escritorio y flujos locales sin depender de la nube ni de GPUs dedicadas, algo útil para herramientas de dictado, subtitulado y análisis de reuniones con requisitos de privacidad. La licencia CC BY 4.0 facilita su uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer de 24 capas (encoder en dos etapas) con decoder TDT (Token-and-Duration Transducer); predictor LSTM de dos capas y 640 unidades y red joint |
| Parametros totales | 0,6 mil millones (heredados de Parakeet TDT 0,6B v3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 15 s (`w15`) y 30 s (`w30`) en el encoder; contexto de texto no aplicable (ASR) |
| Tipos de cuantizacion | INT8 simetrico por canal (encoder, build por defecto) y FP16 sin cuantizar (build de referencia); predictor y joint en FP16; frontend de audio en FP32 |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | Paquetes Core ML (`.mlpackage`) con `vocab.json`, `config.json` y `export-record.json`; el repositorio incluye `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo subyacente es un sistema ASR de tipo transducer: un encoder FastConformer de 24 capas procesa las características log-mel y un decoder TDT predice simultáneamente tokens y duraciones, lo que permite decodificación greedy eficiente sin modelo de lenguaje externo. En esta conversión, el encoder se ha dividido en dos etapas (`Encoder` y `EncoderTail`) con funciones de peso compartido para ventanas de 15 y 30 segundos, y el frontend de audio (`Preprocessor`) genera 128 bins log-mel a partir de PCM mono de 16 kHz.

No se realizó reentrenamiento ni ajuste fino durante la conversión: el vocabulario y los identificadores de token permanecen sin cambios respecto al checkpoint fijado. Los datos de entrenamiento originales no se detallan en la información disponible; la evaluación se realizó sobre `google/fleurs` (20.146 clips, 64,7 horas, 411.656 palabras de referencia). La innovación técnica destacable es la cuantización INT8 solo del encoder con cómputo en FP16, que reduce el tamaño un 48,1 % manteniendo la paridad de precisión, junto con la decodificación TDT greedy.

## Capacidades

- Transcripción de voz a texto multilingüe en 25 idiomas europeos, con detección implícita del idioma de la señal.
- Reconocimiento offline en el dispositivo, sin llamadas a servicios externos.
- Procesamiento de audio mono a 16 kHz con ventanas de 15 y 30 segundos.
- Decodificación TDT greedy con predicción conjunta de tokens y duraciones.
- Ejecución sobre Apple Neural Engine y CPU mediante `CPU_AND_NE`.
- Integración mediante la librería Swift BuilderHelmAudio con el cargador de bundles locales de Parakeet TDT v3.
- No soporta tool calling, agentes, visión ni audio de entrada distinto de voz; es un modelo exclusivamente ASR.

## Casos de uso

- Dictado por voz en aplicaciones de macOS: el modelo transcribe en local con latencia baja (171× tiempo real en M5) y sin enviar audio a la nube, lo que encaja en herramientas de productividad con requisitos de privacidad.
- Subtitulado automático de vídeo y reuniones: las ventanas de 15 y 30 segundos del encoder permiten procesar segmentos de audio de forma continua y generar subtítulos en 25 idiomas.
- Transcripción de reuniones y notas de voz: el soporte multilingüe y la ejecución offline facilitan el procesamiento por lotes de grabaciones en un Mac sin infraestructura adicional.
- Aplicaciones de accesibilidad: conversión de voz a texto en tiempo real para personas con dificultades auditivas, con el build INT8 de 658 MB que cabe en el almacenamiento de un portátil.
- Análisis de contenido audiovisual: indexación y búsqueda de archivos de audio o vídeo transcribiéndolos localmente antes de aplicar búsqueda semántica.
- Investigación en ASR: el build FP16 sirve como referencia de paridad para estudiar el impacto de la cuantización INT8 en precisión y latencia sobre FLEURS.
- Herramientas de atención al cliente con grabaciones: transcripción de llamadas para auditoría y análisis de calidad sin salida de datos a terceros.

## Benchmarks y rendimiento

Evaluación sobre los splits de test completos de `google/fleurs` (25 idiomas, 20.146 clips, 64,7 horas, 411.656 palabras de referencia) en un Apple M5 con `CPU_AND_NE` y decodificación TDT greedy. La normalización usa `EnglishTextNormalizer` de Whisper para inglés y `BasicTextNormalizer` con diacríticos para los otros 24 idiomas.

| Build | WER agrupado | WER macro |
|---|---:|---:|
| Core ML INT8 | 12,42 % | 12,57 % |
| Core ML FP16 | 12,40 % | 12,55 % |

La diferencia INT8 frente a FP16 es de +0,018 puntos porcentuales (intervalo bootstrap pareado del 95 %: -0,007 a +0,0xx, según la información disponible). El build INT8 reduce el payload un 48,1 % (658 MB frente a 1,27 GB) y presenta una latencia p95 un 10 % inferior a FP16.

## Requisitos de hardware

- VRAM: no aplica; el modelo usa memoria unificada de Apple Silicon. El build INT8 ocupa 658 MB en disco y el FP16, 1,27 GB, más la caché compilada de Core ML.
- GPU recomendadas: Apple Silicon con Neural Engine (validado en un Mac M5 con `CPU_AND_NE`); requiere macOS 15 o superior.
- Cabe en cualquier Mac con Apple Silicon; no está pensado para GPUs NVIDIA ni para hardware x86.
- Opciones de despliegue: Core ML mediante la librería Swift BuilderHelmAudio; los paquetes se compilan localmente y no se distribuye un modelo compilado específico por dispositivo.
- Latencia y throughput: 171× tiempo real en el build INT8 sobre M5; la latencia p95 es un 10 % inferior a la del build FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet Ultra CoreML (este) | 0,6 B | Ventanas de 15 y 30 s | 25 | CC BY 4.0 | Core ML (INT8/FP16) |
| Parakeet TDT 0,6B v3 (NVIDIA) | 0,6 B | No disponible | No disponible | No disponible | No disponible |
| Whisper large-v3 | No disponible | No disponible | Multilingüe | No disponible | No disponible |

Los datos de los modelos alternativos no están disponibles en la información proporcionada; la comparación cuantitativa de rendimiento entre ellos no puede establecerse con los datos actuales.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con macOS 15 o superior; no es desplegable en GPUs NVIDIA, TPUs ni servidores x86 convencionales.
- El modelo es exclusivamente ASR: no genera texto libre, no razona, no soporta tool calling ni agentes.
- La cobertura lingüística se limita a 25 idiomas europeos; no incluye árabe, chino, japonés, coreano ni otras lenguas fuera de esa lista.
- El WER agrupado del 12,42 % en FLEURS implica un margen de error apreciable en producción, especialmente en audio con ruido, acentos marcados o vocabulario especializado.
- No se han publicado datos sobre sesgos demográficos o acústicos; conviene evaluar el modelo con muestras representativas antes de usarlo en producción.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero debe revisarse el cumplimiento de las condiciones del modelo base original.
- La validación se realizó únicamente en un Mac M5; el rendimiento en otros chips Apple Silicon puede variar.
- El repositorio incluye `SHA256SUMS`, pero la integridad debe verificarse al descargar los paquetes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Parakeet-Ultra-CoreML
- Modelo base Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Repositorio BuilderHelmAudio: https://github.com/BuilderHelm/BuilderHelmAudio
- Perfil de BuilderHelm en Hugging Face: https://huggingface.co/BuilderHelm
- Dataset de evaluación FLEURS: https://huggingface.co/datasets/google/fleurs
- ZenVoice (producto de BuilderHelm): https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
