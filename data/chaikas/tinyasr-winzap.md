# chaikas/tinyasr-winzap

## Resumen

TinyASR for WinZap es una exportación a ONNX de tres modelos de reconocimiento automático del habla (ASR) y del identificador de idioma de TinyASR, el sistema desarrollado por Telegram. La publicación corre a cargo del usuario chaikas y su objetivo es alimentar WinZap, una aplicación de escritorio que transcribe mensajes de voz en el PC. No es un modelo entrenado desde cero: se ha convertido el formato de los checkpoints oficiales de Telegram para su uso en inferencia local y ligera.

La relevancia inmediata está en el tamaño y en la cobertura de idiomas. Los tres modelos ASR ocupan entre 43 y 47 MB cada uno y cubren once idiomas: polaco, checo y eslovaco (un paquete), indonesio y malayo (otro), y neerlandés, sueco, noruego, danés, islandés y afrikáans (el tercero). A ello se suma un identificador de idioma de 12 MB capaz de distinguir 78 lenguas habladas. La cuantización es agresiva: las matrices del encoder pasan a 4 bits y las del decoder, joiner y reconocedor a 8 bits.

El contexto de uso es la transcripción de audio de mensajería comprimido a baja tasa (Opus a 16 kbit/s), con segmentos de hasta 40 segundos por pasada. El autor advierte que solo ha probado polaco, indonesio y neerlandés, y que no es un producto oficial de Telegram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR de tipo transducer (encoder, decoder y joiner) con LSTM en el decoder, más modelo independiente de identificación de idioma; los detalles finos de capas y dimensiones no están disponibles |
| Parametros totales | no disponible (pesos cuantizados: 47 MB, 46 MB, 43 MB y 12 MB según el archivo) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | segmentos de audio de hasta 40 segundos por pasada |
| Tipos de cuantizacion | 4 bits en las matrices del encoder; 8 bits en decoder, joiner y reconocedor; entrada de audio de 16 kHz mono |
| Idiomas soportados | pl, cs, sk, id, ms, nl, sv, nb, nn, da, is, af; identificador adicional para 78 lenguas habladas |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Los modelos son los checkpoints originales de TelegramMessenger/TinyASR exportados a ONNX el 28 de diciembre de 2026 a partir de la revisión `7a22af6`. La conversión introduce el idioma como entrada tanto del encoder como del decoder, y hace que el identificador de idioma reciba directamente el audio (16 kHz, un canal), calculando sus características dentro del grafo.

La cuantización es mixta: las matrices del encoder se redondean a 4 bits y las del decoder, joiner y reconocedor a 8 bits. El flujo de inferencia funciona con cuatro grafos: `encoder` (recibe 80 bancos de filtros Kaldi de 20 a 7600 Hz, sin dither y con `snip_edges=False`, más `features_lens` y `language_id`), `decoder` (últimos `context_size` tokens, `language_id` y estados `h`/`c` del LSTM en el caso de polaco e indonesio), `joiner` (devuelve `logits` y `durations`, con la regla de que tras un blank se avance al menos un frame o la duración más probable) y `languages` (audio de entrada y log-probabilidad por idioma de `languages.json`). No se proporciona información sobre el número de capas, dimensiones ocultas ni el procedimiento de entrenamiento de los modelos originales.

Según la model card, Telegram entrenó los modelos principalmente con YODAS v3 (CC BY 3.0). La exportación se realizó mediante onnx-asr (MIT) y sherpa-onnx (Apache-2.0), y `convert.py` permite reproducir los archivos byte a byte con las versiones indicadas.

## Capacidades

- Reconocimiento automático del habla en once idiomas agrupados en tres paquetes: pl/cs/sk, id/ms y nl/sv/nb/nn/da/is/af.
- Identificación de idioma hablado entre 78 lenguas mediante un grafo independiente.
- Transcriptor optimizado para voz de mensajería: audio Opus a 16 kbit/s y segmentos de hasta 40 segundos.
- Decodificación transducer con estimación de duraciones, pensada para sustituir blanks y controlar el avance de frames.
- Inferencia local mediante ONNX sin dependencias de GPU de gran tamaño.
- No se documenta soporte de tool calling, agentes, visión ni modos de razonamiento.

## Casos de uso

- Transcripción de mensajes de voz en mensajería instantánea: el modelo está ajustado a audio Opus a 16 kbit/s y a clips de hasta 40 segundos, que es exactamente el formato de una nota de voz típica.
- Escritorio de accesibilidad (WinZap): conversión de notas de voz a texto en el PC sin enviar audio a la nube, con los grafos ONNX ejecutándose en CPU.
- Subtitulado offline de grabaciones cortas: el límite de 40 segundos por pasada encaja con fragmentos divididos previamente, y el tamaño de 43-47 MB facilita embarcarlo en aplicaciones de escritorio.
- Enrutado previo por idioma: el identificador de 78 lenguas permite elegir el paquete ASR correcto antes de transcribir, evitando cargar los tres modelos a la vez.
- Archivado y búsqueda de audio en dispositivos con recursos limitados: la cuantización a 4/8 bits reduce la huella a decenas de megas, viable en equipos sin GPU dedicada.
- Prototipado en investigación de ASR multilingüe de bajo coste: servir como punto de partida reproducible (el script `convert.py` regenera los archivos) para experimentos con los checkpoints originales de Telegram.
- Integración en pipelines de transcripción en servidor ligero: los grafos ONNX con sherpa-onnx permiten desplegar de forma sencilla en entornos con CPU y memoria modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo aporta una medida propia: en clips de FLEURS sin números, comprimidos con Opus a 16 kbit/s, entre 6 y 13 palabras de cada 100 salieron erróneas para los tres idiomas probados (polaco, indonesio y neerlandés).

## Requisitos de hardware

- VRAM estimada: muy reducida; los grafos pesan entre 12 y 47 MB cada uno, por lo que la inferencia cabe holgadamente en CPU y en cualquier GPU con poca memoria. No se da una cifra de VRAM publicada.
- GPU recomendadas: no disponible. El tamaño permite ejecución en CPU; cualquier GPU consumer sería suficiente, pero no hay validaciones publicadas.
- Cabe en GPU consumer: sí, previsiblemente en cualquiera, dado el tamaño de los grafo ONNX.
- Opciones de despliegue: ONNX Runtime, sherpa-onnx (citado por el autor) y onnx-asr (usado en la conversión).
- Latencia y throughput estimados: no disponibles. El único dato de referencia es el límite de 40 segundos por pasada del encoder.

## Comparativa con modelos similares

| Modelo | Enfoque | Tamaño | Idiomas | Licencia |
|---|---|---|---|---|
| chaikas/tinyasr-winzap | ASR transducer ONNX cuantizado | 43-47 MB por paquete + 12 MB id. idioma | 11 idiomas + ID de 78 lenguas | GPL-3.0-or-later |
| TelegramMessenger/TinyASR | Checkpoints originales float32 | no disponible en la información | no disponible | GPL-3.0-or-later |
| istupakov/tinyasr-onnx | Same TinyASR en ONNX | no disponible | en, fr, de, it, pt, ru, es, uk | no disponible |

La diferencia clave con los dos anteriores es la cobertura de idiomas: esta publicación añade polaco, checo, eslovaco, indonesio, malayo y las lenguas nórdicas y afrikáans, que no están en la versión de istupakov.

## Limitaciones y advertencias

- Solo se han probado tres idiomas (polaco, indonesio y neerlandés); checo, eslovaco, malayo, sueco, noruego, danés, islandés y afrikáans no están validados por el autor.
- Tasa de error relevante: entre 6 y 13 palabras de cada 100 se transcriben mal en audio comprimido a 16 kbit/s, según FLEURS.
- Límite de 40 segundos por pasada del encoder; audios más largos requieren segmentación previa y eventualmente gestión de contextos entre segmentos.
- No es un modelo de Telegram ni un producto oficial; los pesos pertenecen a Telegram y aquí solo se ha alterado el formato.
- La licencia GPL-3.0-or-later impone obligaciones de copyleft si se distribuye software que lo integra, lo que puede limitar su uso en productos comerciales cerrados.
- La cuantización a 4 bits en el encoder puede degradar la precisión frente a los checkpoints float32 originales; no hay medidas públicas del impacto.
- No se han publicado benchmarks estándar (WER por conjunto de test), sesgos ni evaluación de alucinación de transcripción.
- Los detalles de arquitectura, número de parámetros totales y composición del entrenamiento no constan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chaikas/tinyasr-winzap
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Revisión usada en la conversión: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- Aplicación WinZap: https://github.com/chaika1h/WinZap
- Exportación ONNX de referencia: https://huggingface.co/istupakov/tinyasr-onnx
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- onnx-asr: https://github.com/istupakov/onnx-asr
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
