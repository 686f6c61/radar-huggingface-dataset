# Luigi/Prime6-v2-meeting-summarizer-zh-LiteRT

## Resumen

Prime6 v2 es un modelo de resumen de reuniones en chino tradicional (Taiwán) desarrollado por el usuario Luigi y distribuido en formato LiteRT/TFLite para ejecución íntegra en dispositivos móviles. Toma transcripciones de reuniones con marcas de tiempo y genera un resumen estructurado en 3 a 6 temas, con una referencia `[min:seg]` al final de cada afirmación que apunta a su origen en la transcripción. El modelo está afinado a partir de NVIDIA Nemotron 3.5 Bolt E4B (cuyo origen es Google Gemma 4 E4B) y se integra en la aplicación Prime Minutes para Android e iOS desde la versión 0.59.0.

La relevancia inmediata del modelo está en su perfil de despliegue: es una descarga de unos 3,7 GB y alcanza un pico de 2,11 GiB de RAM en un Galaxy Note 10+ con transcripciones de 32k tokens, sin enviar datos a la nube. El modelo lee hasta 32k tokens en una sola pasada, emplea una cuantización media de ~3 bits por peso y requiere el motor Prime6 mfa engine, que implementa una operación personalizada (`voxsum.split_attn`). La versión v2 se publicó inicialmente como RC2 el 20 de diciembre de 2026 y se renombró en esta página.

Las métricas publicadas son internas: sobre 43 reuniones de prueba (20 laborales, 13 parlamentarias y 10 programas financieros), el 8,12 % de las afirmaciones del resumen contradicen la transcripción y la puntuación de cobertura de puntos clave es de 0,662.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de NVIDIA Nemotron 3.5 Bolt E4B (origen Google Gemma 4 E4B); inferencia con LiteRT y kernels nativos XNNPACK |
| Parametros totales | No disponible (el nombre del modelo base indica E4B) |
| Parametros activos | No disponible |
| Longitud de contexto | 32 000 tokens (lectura en una sola pasada); ventana deslizante de 512 en la KV caché |
| Tipos de cuantizacion | ~3 bits/peso de media, 2 o 4 bits por canal (Option C), con QAT y OPD; KV caché INT8 por token y por cabeza |
| Idiomas soportados | Chino tradicional (Taiwán) y inglés (etiquetas zh, en); salida en chino tradicional |
| Licencia | OpenMDW-1.1 (pesos); motor de inferencia GPL-3.0 |
| Formato de pesos | TFLite (`.tflite` + `.ids`), empaquetado `.litertlm` (3,68 GB); repo total 7,4 GB |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Nemotron 3.5 Bolt E4B, cuyo ascendente es Google Gemma 4 E4B, y se ha comprimido mediante una cuantización de ~3 bits por peso en la que cada canal usa 2 o 4 bits (denominada Option C). De acuerdo con la model card, el proceso combina entrenamiento consciente de cuantización (QAT) y destilación de políticas en línea (OPD). La inferencia se ejecuta en CPU a través de LiteRT con kernels nativos XNNPACK, sin operaciones de desquantización personalizadas, y emplea una KV caché INT8 por token y por cabeza de atención con ventana deslizante de 512.

El vocabulario de salida se reduce a 31 735 tokens y el motor reconstruye los identificadores completos mediante los ficheros `.ids`. La ejecución requiere una operación personalizada llamada `voxsum.split_attn` y el motor Prime6 mfa engine. El muestreo usa SamplerProfile v2.1 con temperatura 0; antes del muestreo hay que aplicar la transformación `30 · tanh(x / 30)`, que el motor no realiza por sí solo. Los detalles completos de la canalización se documentan en la integración §11–§13 del repositorio `meeting-summarizer`.

## Capacidades

- Resumen de transcripciones de reuniones en chino tradicional, estructurado en 3 a 6 temas y con marcas de tiempo `[min:seg]` al final de cada afirmación.
- Generación de títulos para reuniones.
- Preguntas y respuestas sobre el contenido de una reunión (según la tabla de usos de la model card).
- Procesamiento de hasta 32 000 tokens en una sola pasada, lo que permite manejar reuniones largas sin troceado manual.
- Ejecución completamente local en Android e iOS, sin envío de transcripciones a la nube.
- Integración en la aplicación Prime Minutes (Android y beta de iOS vía TestFlight).
- Punto de control de consistencia: los PR #60 y #61 indican que las apps de Android e iOS reproducen exactamente el muestreo y postprocesado de referencia en 7 de 7 pruebas.
- No consta soporte de tool calling, función de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Resumen de reuniones corporativas en empresas taiwanesas: alimentar la app Prime Minutes con la transcripción de la reunión para obtener conclusiones por tema y comprobar cada dato con la marca de tiempo antes de enviar las actas.
- Redacción preliminar de actas: el modelo produce un borrador estructurado por temas que luego revisa una persona, aprovechando que las afirmaciones llevan referencia temporal para comprobar cifras, decisiones y nombres.
- Análisis de sesiones parlamentarias o de comisiones: las pruebas del autor incluyen 13 sesiones legislativas; el modelo permite segmentar debates extensos en temas con citas de tiempo.
- Resumen de programas de divulgación financiera: entre las pruebas figuran 10 programas del sector; útil para generar un índice temático con referencias antes de publicar o emitir un resumen editado.
- Flujos de trabajo sin conexión o con requisitos de confidencialidad: ejecución local con ~2,1 GiB de RAM en teléfonos de 8 GB, adecuada para entornos donde las transcripciones no pueden salir del dispositivo.
- Generación de títulos y búsqueda posterior: la model card indica que el modelo sirve también para títulos de reunión y para responder preguntas sobre la transcripción, lo que sirve de base para un índice de reuniones consultable.
- Integración en pipelines de aplicaciones móviles de terceros: el motor Prime6 mfa engine permite incrustar el resumen en apps Android/iOS propias siempre que se respete la licencia GPL-3.0 del motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks comparativos estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí aporta métricas internas de calidad y velocidad.

Calidad (43 reuniones de prueba: 20 laborales, 13 legislativas y 10 financieras; evaluación con el juez Gemini Hydrogen y 577 preguntas de opción múltiple):

| Métrica | Resultado |
|---|---|
| Afirmaciones que contradicen la transcripción | 8,12 % |
| Contradicciones por cada 1 000 palabras | 2,05 |
| Afirmaciones sin respaldo en la transcripción | 0,32 % |
| Puntuación de cobertura de puntos clave (d3) | 0,662 |
| Cierre normal sin truncar | 42 de 43 |

Comparación con versiones anteriores:

| Modelo | Tamaño de la imagen principal | Contradicciones | Contradicciones por 1 000 palabras | Cobertura |
|---|---|---|---|---|
| Prime6 v2 (este modelo) | 1,90 GB | 8,12 % | 2,05 | 0,662 |
| Prime6-3.5GB (retirado) | 2,66 GB | 7,64 % | 2,23 | 0,698 |
| Prime6-2GB v1 (retirado) | 1,65 GB | 14,37 % | 4,44 | 0,615 |

Velocidad medida en Galaxy Note 10+ (Snapdragon 855), CPU con 4 hilos y bloque de prellenado de 128:

| Longitud de transcripción | Velocidad de lectura | Velocidad de escritura |
|---|---|---|
| ~4k tokens | 56,6 tokens/s | 7,35 tokens/s |
| ~32k tokens | 26,9 tokens/s | 3,13 tokens/s |

La model card advierte que a 128 de bloque de prellenado la cobertura baja a 0,607 y que el conjunto de programas financieros (`msdev`) obtiene 0,632, por debajo del umbral interno de 0,645. En un iPhone 13 la generación cae a ~0,3 tokens/s.

## Requisitos de hardware

- VRAM/RAM de inferencia: pico medido de 2,11 GiB en Galaxy Note 10+ con transcripciones de 32k tokens.
- Dispositivo mínimo recomendado: Android con 7 GiB o más de memoria total (móviles de gama 8 GB); iPhone con 6 GB o más.
- Descarga total del modelo (incluyendo ficheros del motor, sin los `.litertlm`): repo de 7,4 GB; el paquete `.litertlm` único ocupa 3,68 GB y la imagen principal 1,90 GB.
- No está pensado para GPU de servidor: la ejecución se hace en CPU con LiteRT y kernels XNNPACK. No se publican requisitos de A100, H100 ni RTX 4090.
- Opciones de despliegue: motor Prime6 mfa engine + app Prime Minutes (Android/TestFlight iOS) o integración propia con LiteRT. No se menciona soporte para vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia orientativa: en Snapdragon 855, lectura de 32k tokens a 26,9 tokens/s y escritura a 3,13 tokens/s; según la model card, leer 32k tokens requiere unos 20 minutos. En 4k tokens: lectura 56,6 tokens/s y escritura 7,35 tokens/s.
- No se debe usar en móviles de 4 GB de RAM: en iPhone 13 la generación baja a ~0,3 tokens/s y la app solo ofrece grabación y transcripción.

## Comparativa con modelos similares

| Modelo | Tamaño de la imagen principal | Contradicciones | Contradicciones por 1 000 palabras | Cobertura |
|---|---|---|---|---|
| Prime6 v2 | 1,90 GB | 8,12 % | 2,05 | 0,662 |
| Prime6-3.5GB (retirado) | 2,66 GB | 7,64 % | 2,23 | 0,698 |
| Prime6-2GB v1 (retirado) | 1,65 GB | 14,37 % | 4,44 | 0,615 |

La comparación con otros modelos de resumen en chino o modelos de IA en el dispositivo distintos del linaje Prime6 no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Aproximadamente el 8 % de las afirmaciones pueden contradecir la transcripción; hay que verificar cifras, decisiones y nombres pinchando en la marca de tiempo correspondiente.
- El resumen omite detalles y no sustituye un acta de reunión formal.
- La cobertura obtuvo 0,662 en una única ejecución, ligeramente por encima del mínimo interno de 0,66, y cayó a 0,607 con bloque de prellenado 128; el subconjunto financiero (`msdev`) quedó por debajo del umbral.
- Idiomas: la salida es chino tradicional; el conjunto de idiomas admitidos según las etiquetas son zh y en, pero la model card solo describe el resumen en chino tradicional. El comportamiento en inglés no está documentado.
- Licencias: los pesos son OpenMDW-1.1, pero la API desplegada exige el motor Prime6 mfa engine, que se distribuye bajo GPL-3.0, con implicaciones para uso comercial y para aplicaciones propietarias integradas.
- Hardware: no apto para dispositivos de 4 GB de RAM; en iPhone 13 la generación es de ~0,3 tokens/s y la aplicación solo facilita grabación y transcripción.
- El muestreo requiere aplicar la transformación `30 · tanh(x / 30)` antes de la temperatura 0 y usar SamplerProfile v2.1; sin ello los resultados difieren de los publicados.
- La operación personalizada `voxsum.split_attn` impide ejecutar el modelo con un runtime LiteRT estándar sin el motor.
- La latencia en 32k tokens (~20 minutos solo para leer) es alta para flujos interactivos.
- Repositorio con 0 descargas y 0 likes en el momento de redactar la ficha; las métricas de calidad son autoinformadas sobre 43 reuniones, no evaluaciones en modelo abierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luigi/Prime6-v2-meeting-summarizer-zh-LiteRT
- Motor Prime6 mfa engine: https://huggingface.co/Luigi/Prime6-mfa-engine
- Versión anterior (Prime6-3.5GB, retirada): https://huggingface.co/Luigi/Prime6-3.5GB-meeting-summarizer-zh-LiteRT
- Versión anterior (Prime6-2GB v1, retirada): https://huggingface.co/Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT
- Modelo base NVIDIA Nemotron 3.5 Bolt E4B: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Aplicación Prime Minutes (Android): https://github.com/vieenrose/PrimeMinutes/releases/latest
- Aplicación Prime Minutes (beta iOS): https://testflight.apple.com/join/saH9YxEA
- Repositorio Prime Minutes: https://github.com/vieenrose/PrimeMinutes
- Repositorio meeting-summarizer (documentación de integración §11–§13): https://github.com/vieenrose/meeting-summarizer/blob/main/docs/voxsumdroid-integration.md
- Informe de evaluación RC2: https://github.com/vieenrose/meeting-summarizer/tree/main/reports/rc2
- Pull request de consistencia de muestreo #60: https://github.com/vieenrose/PrimeMinutes/pull/60
- Pull request de consistencia de muestreo #61: https://github.com/vieenrose/PrimeMinutes/pull/61
