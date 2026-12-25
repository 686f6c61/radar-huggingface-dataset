# desert-ant-labs/title

## Resumen

Title es un modelo de generacion de texto de Desert Ant Labs disenado para una tarea muy concreta: generar un titulo corto y factual (de 3 a 8 palabras, sin puntuacion final) y una descripcion de una o dos frases para cualquier pasaje de texto. El modelo esta ajustado (fine-tuned) sobre fragmentos de transcripciones, aunque la model card indica que tambien funciona con prosa general como parrafos de noticias, descripciones de producto o correos electronicos.

Su principal singularidad es la ejecucion en dispositivo (on-device). Los pesos se distribuyen en un unico fichero `ant/title.antk` de 247 MB que empaqueta el modelo en 4 bits junto con el tokenizador y el token de parada, ejecutado sobre los Ant Kernels propios de Desert Ant Labs en CPU en Android, Linux y Windows, y en GPU via Metal en Apple (M1, A14 y posteriores desde macOS 15 e iOS 18). Tambien existe una version WebAssembly para navegador mediante `@desert-ant-labs/ant-web`.

Es relevante ahora porque encaja en el patron de modelos de tarea unica y muy comprimidos que se despliegan sin servidor ni nube, con una ventana de 2.048 tokens y un limite de generacion de 96 tokens por respuesta. La licencia es propietaria de codigo disponible (source-available), no open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se especifica en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | 2.048 tokens (prompt y respuesta combinados) |
| Tipos de cuantizacion | 4 bits (formato propio `ant/title.antk`); no se documentan otras |
| Idiomas soportados | multilingue (etiqueta `multilingual`; sin listado de idiomas) |
| Licencia | desert-ant-labs-source-available (propietaria, con enlace a https://license.desertant.com/) |
| Formato de pesos | `ant/title.antk` (contiene modelo 4-bit, tokenizador y token de parada); no se distribuyen safetensors ni GGUF |

Otros datos disponibles: tamano del repositorio 1,3 GB; version de pesos citada v0.4.0; plataformas soportadas iOS, macOS, tvOS, visionOS, Android, Linux y Windows; SDK Swift 7.1.1 y Kotlin `ai.desertant:bom:7.1.1`; 1.740 descargas y 16 likes en Hugging Face.

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna (tipo de transformer, numero de capas, dimensiones ni parametros totales). Lo que si se describe es la capa de ejecucion: el modelo se ejecuta sobre los Ant Kernels, un conjunto de kernels propio de Desert Ant Labs disponible para CPU (Android, Linux, Windows x86_64), para GPU via Metal en Apple y para WebAssembly en navegador. En Apple, la inferencia se lanza en GPU en chips M1, A14 y posteriores con macOS 15 e iOS 18, y cae a CPU en el resto de casos, incluido el simulador. En Android, Linux y Windows se ejecuta en CPU y requiere AVX2 en x86_64; una CPU sin AVX2 devuelve `TitleError.unsupported`.

En cuanto al entrenamiento, la model card indica unicamente que Title fue ajustado sobre fragmentos de transcripciones, con un registro deliberadamente sobrio: sin emojis, sin hashtags y sin clickbait, y con descripciones que identifican el pasaje concreto en lugar de su tema. No se publican datos sobre volumen de tokens, composicion del dataset, ni uso de RLHF o DPO. El comportamiento de salida esperado es un formato de dos lineas (`TITLE: ...` y `DESC: ...`), que el SDK analiza y devuelve como estructura; la model card advierte que el modelo en ocasiones se desvia de ese formato. En navegador, la build con SIMD relajado es la rapida (mediana de 0,54 s por tarjeta frente a 6,09 s en la build de SIMD plano, medido sobre 19 pasajes publicos en un M3 Ultra), y con las cabeceras COOP/COEP se usan hasta 16 hilos en escritorio y 4 en movil.

## Capacidades

- Generacion de titulos cortos y factuales de 3 a 8 palabras, sin puntuacion final.
- Generacion de descripciones de una o dos frases centradas en el pasaje, no en su tema general.
- Tarea de resumen extractivo breve orientada a tarjetas (cards) de contenido.
- Generacion en el idioma del pasaje, con soporte multilingue declarado.
- Procesamiento por lotes indexado: `cards(for:)` devuelve las tarjetas en el mismo orden que los clips o pasajes de entrada.
- Recorte automatico de entradas largas para encajar en la ventana de 2.048 tokens.
- Ejecucion on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows y navegador mediante WebAssembly.
- Control de longitud de generacion con `maxTokens` (96 tokens por defecto) para evitar generaciones sin fin en entradas atipicas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Tarjetas automaticas para clips de video o audio: el SDK `cards(for:)` genera en una sola pasada un titulo y una descripcion para cada fragmento de una transcripcion, en orden, sin salir del dispositivo. Es adecuado porque esta ajustado precisamente sobre clips de transcripciones.
- Etiquetado de archivo y biblioteca de podcasts: crear titulo y descripcion de cada episodio o segmento en iOS o Android mientras la app esta en primer plano, con `suspend()` y `resume()` para gestionar el paso a segundo plano en iOS.
- Resumen de correos en cliente de escritorio: la model card indica que funciona con correos; se usaria para mostrar un titulo y una descripcion breve de cada mensaje o hilo sin enviar contenido a un servidor.
- Titulacion de articulos en un lector de noticias: con pasajes de noticias, el modelo genera titulo y descripcion; el recorte a 2.048 tokens lo hace adecuado para parrafos y articulos cortos, no para documentos extensos.
- Generacion de borradores de descripcion de producto en comercio electronico: la model card lo cita como caso valido; util para catalogos donde se necesita texto plano sin ganchos publicitarios ni emojis.
- Procesado en navegador sin servidor: mediante `@desert-ant-labs/ant-web`, con el fichero de 247 MB descargado una vez, verificado por sha256 y cacheado en almacenamiento privado del navegador, sirve para herramientas web que no pueden enviar texto a backend.
- Estructuracion de transcripciones de estudios cualitativos: para anotar fragmentos con un codigo corto y una descripcion descriptiva, aprovechando que la descripcion identifica el pasaje concreto y no el tema.
- Preprocesado de datos a gran volumen en CPU: al ejecutarse en CPU en Linux y Windows con 16 hilos en escritorio, se puede integrar en scripts de preprocesado que generen titulos para lotes de pasajes antes de indexarlos o publicarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos de rendimiento en la model card son de latencia en navegador sobre 19 pasajes publicos en un M3 Ultra: mediana de 0,54 s por tarjeta con SIMD relajado y de 6,09 s con SIMD plano. Tambien se indica que una generacion ya satura la GPU o todos los nucleos de CPU, por lo que generar en paralelo no aumenta el rendimiento y, en movil, provoca limitacion termica (throttling) durante videos largos.

## Requisitos de hardware

- Almacenamiento: el fichero `ant/title.antk` ocupa 247 MB e incluye modelo 4-bit, tokenizador y token de parada. El repositorio completo pesa 1,3 GB.
- VRAM: no disponible de forma directa. Al ejecutarse en 4 bits y en CPU en la mayoria de plataformas, el requisito principal es memoria en RAM, no VRAM; la cifra exacta no esta publicada.
- GPU compatibles: Apple Silicon desde M1 y chips A14 o posteriores, con macOS 15 e iOS 18 como minimo, ejecutando en GPU via Metal. En el resto de plataformas la ejecucion documentada es en CPU.
- CPU: Android, Linux y Windows x86_64; se requiere AVX2 en x86_64 (sin AVX2 se devuelve `TitleError.unsupported`).
- Compatibilidad con GPU de escritorio de consumo (RTX 4090, etc.): no documentada; el camino soportado en Linux y Windows es CPU.
- Navegador: build WebAssembly con hasta 16 hilos en escritorio y 4 en movil si se sirven las cabeceras `Cross-Origin-Opener-Policy: same-origin` y `Cross-Origin-Embedder-Policy: require-corp`; sin ellas, un solo hilo.
- Despliegue: SDK Swift (paquete `desert-ant-core` desde 7.1.1), SDK Kotlin (`ai.desertant:bom:7.1.1` y `ai.desertant:title`) y paquete `@desert-ant-labs/ant-web`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI: el formato `ant/title.antk` no es GGUF ni safetensors.
- Latencia: mediana de 0,54 s por tarjeta en navegador con SIMD relajado sobre M3 Ultra; el resto de plataformas no publica cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables publicados en la documentacion proporcionada para una comparacion cuantitativa. Como referencia cualitativa de la misma categoria (modelos pequenos de resumen o titulacion en 4 bits para ejecucion local), las diferencias observables son:

| Modelo | Parametros | Contexto | Formato de pesos | Licencia | Execucion local |
|---|---|---|---|---|---|
| Title (Desert Ant Labs) | no disponible | 2.048 tokens | `ant/title.antk` (4-bit) | source-available propietaria | Si, via Ant Kernels en CPU, Metal y WebAssembly |
| Modelos tipo T5/BART pequenos | no disponible | no disponible | safetensors, GGUF | segun modelo | Si, via llama.cpp o transformers |
| Modelos de resumen generativos generales | no disponible | no disponible | GGUF | segun modelo | Si |

La comparacion cuantitativa de parametros y rendimiento no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia source-available propietaria (`desert-ant-labs-source-available`, https://license.desertant.com/): no es open source; revisar los terminos antes de cualquier uso comercial, redistribucion o integracion en producto.
- La ventana de 2.048 tokens cubre prompt y respuesta juntos, y las entradas mas largas se recortan, con perdida de informacion.
- El limite por defecto de 96 tokens por respuesta (configurable con `maxTokens`) puede truncar descripciones; en entradas atipicas el modelo puede generar de forma indefinida sin ese limite.
- La model card advierte que el modelo en ocasiones se desvia del formato esperado (`TITLE:` / `DESC:`) y que el parseo del SDK no siempre lo resuelve.
- Aunque esta ajustado sobre transcripciones, la model card reconoce explicitamente que puede equivocarse en detalles sobre prosa general.
- La evaluacion cualitativa se ha hecho sobre 19 pasajes publicos; no hay benchmarks publicados de exactitud, sesgo ni robustez.
- Sesgos: no disponibles. No se documenta auditoria de sesgos ni de idiomas concretos, pese a la etiqueta multilingue.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de descripcion, puede introducir detalles no presentes en el pasaje.
- En Apple, el trabajo en GPU no esta permitido en segundo plano: es obligatorio llamar a `suspend()` y `resume()` en torno al paso a segundo plano en iOS.
- En movil, la ejecucion en paralelo de generaciones puede provocar limitacion termica y degradar la calidad sostenida.
- Plataforma restringida: en x86_64 sin AVX2 se devuelve `TitleError.unsupported`, y en escritorio Linux o Windows no hay camino GPU documentado.
- El fichero de pesos tiene un formato propio; no hay conversiones publicadas a GGUF ni safetensors para usarlo con runtimes estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/title
- Peso v0.4.0: https://huggingface.co/desert-ant-labs/title/tree/v0.4.0
- Licencia: https://license.desertant.com/
- Repositorio desert-ant-core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentacion del SDK y requisitos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md
- Documentacion fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/title.md
