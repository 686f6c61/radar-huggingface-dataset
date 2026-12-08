# coder543/parakeet-tdt-ctc-110m-coreai

## Resumen

Parakeet TDT–CTC 110M para Core AI es una conversión del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt_ctc-110m` de NVIDIA, publicada por el usuario coder543, orientada a su ejecución nativa en el Apple Neural Engine mediante Core ML y Core AI. El modelo original es un sistema ASR en inglés de 110 millones de parámetros con arquitectura FastConformer y doble cabecera de decodificación (TDT y CTC), y esta conversión preserva los pesos originales sin reentrenamiento, comprimiéndolos a W8A16 para reducir el tamaño y acelerar la inferencia en hardware Apple.

La relevancia de esta ficha radica en que demuestra un patrón de despliegue de ASR en el dispositivo (on-device), sin dependencia de la nube, con latencias del orden de decenas de milisegundos para fragmentos cortos y un rendimiento de hasta 1.787× tiempo real en un MacBook Air M3. La conversión ofrece dos perfiles (fast y quality) y cinco bundles que cubren Core AI, Core ML para macOS, iOS y watchOS, con soporte de timings nativos a nivel de token y palabra.

El modelo está pensado para desarrolladores que quieran integrar transcripción de audio en inglés dentro de aplicaciones Apple, con licencia CC BY 4.0 y un tamaño de repositorio de 0,4 GB. No es un modelo de propósito general: es una especialización de ASR monolingüe con un ecosistema de ejecución muy concreto (dispositivos físicos Apple con macOS/iOS 27 y soporte de Core AI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder de 17 capas y 512 de ancho) + predictor LSTM TDT de 1 capa y 640 de ancho + cabecera CTC separada; conversión a Core ML / Core AI |
| Parametros totales | 110 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Fragmentos de hasta 15 s (perfil fast) y hasta 120 s (perfil quality); 192 y 1.504 posiciones de encoder respectivamente |
| Tipos de cuantizacion | W8A16 (matrices acústicas aprendidas); salidas de convolución y proyecciones de posición relativa en FP16; predictor TDT en FP16 y predictor CPU opcional en FP32 original |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.aimodel` (Core AI), `.mlmodelc` (Core ML compilado para macOS/iOS/watchOS), con paquetes fuente en `coreml/` |

## Arquitectura y entrenamiento

El modelo base es un FastConformer de NVIDIA con encoder de 17 capas y dimensión 512, un predictor LSTM TDT de una capa y 640 de ancho, y una cabecera CTC independiente que comparte el mismo encoder. Esta conversión no reentrena ni ajusta los pesos: parte de los pesos publicados por NVIDIA y los transforma para su ejecución en el Apple Neural Engine. La compresión W8A16 se aplica a las matrices acústicas aprendidas, mientras que las salidas de convolución sensibles y las proyecciones de posición relativa se mantienen en FP16 para preservar precisión; el grafo TDT usa FP16 y el predictor CPU opcional conserva los pesos FP32 originales.

Una innovación destacable es que cada perfil de Core AI soporta decodificación TDT y CTC desde el mismo encoder, lo que permite elegir entre ambas estrategias sin cargar dos modelos distintos. Además, se generan timings nativos de token y palabra. La política de fragmentación (chunks) mantiene atención bidireccional completa dentro de cada fragmento y procesa grabaciones largas mediante fragmentos contiguos sin descartar muestras; no hay VAD ni eliminación de silencios en estas políticas. Los bundles Core ML están compilados con Xcode 27 para un target de despliegue 27.0 y se especializan en el dispositivo durante la carga.

## Capacidades

- Reconocimiento automático del habla en inglés con dos modos de decodificación: TDT y CTC, ambos desde el mismo encoder.
- Generación de timings nativos a nivel de token y de palabra, acotados por la duración del audio.
- Procesamiento de grabaciones largas mediante fragmentos contiguos (hasta 15 s en fast y hasta 120 s en quality) sin pérdida de muestras.
- Ejecución en el Apple Neural Engine con trazas que muestran cero intervalos de GPU en el proceso objetivo.
- Soporte de concurrencia de hasta cuatro peticiones simultáneas en el runtime, con decodificación TDT en CPU para un máximo de dos fragmentos y predictor ANE por lotes para grabaciones mayores.
- Distribución multiplataforma: Core AI (macOS/iOS 27) y Core ML compilado para macOS, iOS y watchOS.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo puramente ASR.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Transcripción de reuniones y notas de voz en macOS: el perfil quality, con fragmentos de hasta 120 s y 1.504 posiciones de encoder, permite transcribir grabaciones largas con timings de palabra para generar actas indexadas; en un M3 MacBook Air procesa 18 minutos de audio en 1,17 s con CTC.
- Subtitulado y alineación de audio en aplicaciones iOS: los timings nativos de token y palabra facilitan la generación de subtítulos sincronizados sin post-procesado adicional, con latencias de 21,6 ms para un fragmento de 20 s en un iPhone 15 Pro Max.
- Dictado por voz en el dispositivo: el perfil fast con CTC ofrece 926× tiempo real en iPhone 15 Pro Max, adecuado para transcripción incremental en tiempo real sin enviar audio a la nube.
- Aplicaciones de accesibilidad en watchOS: el bundle coreml-watch permite transcripción local en Apple Watch, aunque el autor indica que Core AI no pudo ejecutar el modelo en la versión de Watch probada y que fue Core ML (CPU+ANE) quien lo hizo.
- Procesamiento por lotes de archivos de audio en servidores Mac: la concurrencia de hasta cuatro peticiones y el rendimiento de 1.787× tiempo real con CTC en M3 permiten transcribir grandes volúmenes de grabaciones en inglés de forma local.
- Integración en pipelines de análisis de llamadas: la combinación de timings y WER del 2,93–3,06 % en el perfil quality sobre el discurso de JFK lo hace viable para extracción de métricas y búsqueda sobre transcripciones.
- Prototipado de asistentes de voz offline: al no requerir red, el modelo sirve para demos y productos con requisitos de privacidad estrictos, siempre que el audio esté en inglés.

## Benchmarks y rendimiento

Los datos publicados corresponden a mediciones del autor sobre el discurso "We choose to go to the Moon" de JFK (extracto de 20 s y grabación completa de 1.095,32 s). RTFx es segundos de audio dividido entre segundos de inferencia; mayor es mejor.

| Dispositivo | Perfil | Modo | Inferencia 20 s | RTFx 20 s | Inferencia completa | RTFx completo |
|---|---|---:|---:|---:|---:|---:|
| M3 MacBook Air, 16 GB | Fast | CTC | 19,3 ms | 1.035× | 0,613 s | 1.787× |
| M3 MacBook Air, 16 GB | Fast | TDT | 73,3 ms | 273× | 0,684 s | 1.602× |
| M3 MacBook Air, 16 GB | Quality | CTC | 115,3 ms | 173× | 1,172 s | 935× |
| M3 MacBook Air, 16 GB | Quality | TDT | 127,5 ms | 157× | 2,354 s | 465× |
| iPhone 15 Pro Max | Fast | CTC | 21,6 ms | 926× | 0,700 s | 1.565× |
| iPhone 15 Pro Max | Fast | TDT | 69,3 ms | 289× | 0,849 s | 1.291× |
| iPhone 15 Pro Max | Quality | CTC | 123,5 ms | 162× | 1,362 s | 804× |
| iPhone 15 Pro Max | Quality | TDT | 136,3 ms | 147× | 2,839 s | 386× |

WER normalizado con Whisper English normalization y distancia de edición por palabra (2.220 palabras de referencia):

| Perfil | Mac CTC | Mac TDT | iPhone CTC | iPhone TDT |
|---|---:|---:|---:|---:|
| Fast | 4,50 % | 4,14 % | 4,50 % | 4,14 % |
| Quality | 3,06 % | 2,93 % | 3,33 % | 3,02 % |

No se han publicado resultados de benchmarks estándar (LibriSpeech, Common Voice, etc.) en la información disponible; los datos anteriores son mediciones propias del autor sobre una única grabación y no constituyen un ranking amplio de precisión.

## Requisitos de hardware

- Dispositivo físico Apple con macOS/iOS 27 y soporte de Core AI para los bundles Core AI; los bundles Core ML requieren macOS/iOS/watchOS 27.0.1 (probados) con target de despliegue 27.0.
- Tamaño de descarga por bundle: 144,7 MB (fast), 149,7 MB (quality), 141,3 MB (coreml-macos, coreml-ios y coreml-watch).
- Memoria: no se publica un requisito explícito de VRAM/RAM; el modelo base es de 110 M de parámetros y el repo completo ocupa 0,4 GB.
- GPU recomendadas: no aplica en el sentido tradicional; el objetivo es el Apple Neural Engine (ANE) y la CPU. El autor reporta ejecución en ANE con cero intervalos de GPU en el proceso objetivo.
- Cabe en hardware de consumo Apple: MacBook Air M3 con 16 GB, iPhone 15 Pro Max y Apple Watch (esta última solo con Core ML CPU+ANE, no con Core AI).
- Opciones de despliegue: Core AI (`.aimodel`) y Core ML (`.mlmodelc`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: ver tabla de benchmarks; el perfil fast con CTC alcanza 1.787× tiempo real en M3 y 1.565× en iPhone 15 Pro Max sobre la grabación completa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / fragmento | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| coder543/parakeet-tdt-ctc-110m-coreai | 110 M | 15 s (fast) / 120 s (quality) | Inglés | CC BY 4.0 | Core AI, Core ML |
| nvidia/parakeet-tdt_ctc-110m (base) | 110 M | no disponible en la información | Inglés | no disponible en la información | Pesos originales (no especificado) |
| Alternativas ASR de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada; la comparación se limita al modelo base del que deriva esta conversión.

## Limitaciones y advertencias

- Modelo monolingüe en inglés; no soporta otros idiomas.
- Los resultados de WER proceden de una única grabación (discurso de JFK) y el propio autor advierte que no constituyen un ranking amplio de precisión.
- Las políticas de fragmentación no incluyen VAD ni eliminación de silencios, lo que puede afectar a grabaciones con pausas largas.
- Los timings nativos son finitos, ordenados y acotados por el audio, pero no se han evaluado contra límites de palabra anotados por humanos.
- Los tiempos del perfil fast en iPhone se midieron con grafos equivalentes antes de eliminar metadatos de localización del compilador; los paquetes finales se volvieron a medir en Mac.
- Las cargas en iPhone y Watch de las distribuciones compiladas no se han vuelto a medir; Core AI no pudo ejecutar el modelo en la versión de Watch probada.
- Requiere hardware Apple físico y versiones de sistema muy recientes (macOS/iOS 27), lo que limita su despliegue en flotas antiguas.
- Riesgo de alucinación y errores en audio con ruido, acentos no representados en el entrenamiento o solapamiento de hablantes; no se documentan sesgos específicos en la información disponible.
- Licencia CC BY 4.0: permite uso comercial con atribución; deben respetarse las condiciones de la licencia del modelo base de NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coder543/parakeet-tdt-ctc-110m-coreai
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Directorios de bundles en el repo: `fast/`, `quality/`, `coreml-macos/`, `coreml-ios/`, `coreml-watch/`, `coreml/`
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
