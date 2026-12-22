# desert-ant-labs/title

## Resumen

Title es un modelo de generacion de texto de la organizacion desert-ant-labs, disenado especificamente para una tarea muy concreta: generar un titulo corto y factual junto con una descripcion de una o dos frases para cualquier pasaje de texto. Se distribuye como parte del ecosistema desert-ant-core, una libreria nativa multiplataforma (iOS, macOS, tvOS, visionOS, Android, Linux y Windows) orientada a inferencia on-device.

El modelo esta afinado sobre clips de transcripcion, aunque segun la documentacion del autor tambien produce resultados precisos en parrafos de noticias, descripciones de producto y correos electronicos. Su registro es deliberadamente plano: sin emojis, sin hashtags y sin clickbait, y la descripcion identifica el pasaje concreto en lugar de su tema general. La salida esperada sigue un formato de dos lineas etiquetadas (TITLE y DESC) que el SDK parsea automaticamente.

El modelo se distribuye en un unico archivo `ant/title.antk` de 247 MB que contiene los pesos en cuantizacion de 4 bits, el tokenizer y el token de parada. La longitud de contexto es de 2.048 tokens (prompt y respuesta juntos), y las respuestas se limitan por defecto a 96 tokens. Su relevancia actual radica en que demuestra un patron de despliegue muy especifico: modelos pequenos, cuantizados, ejecutados sobre kernels propios (Ant Kernels) en CPU y GPU, con soporte nativo en movil y en navegador via WebAssembly.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens (prompt y respuesta juntos) |
| Tipos de cuantizacion | 4 bits (formato propietario `antk`) |
| Idiomas soportados | multilingue (el modelo responde en el idioma del pasaje de entrada) |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | `ant/title.antk` (pesos 4-bit + tokenizer + token de parada en un unico archivo) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: no se especifica si es un transformer denso, un modelo MoE ni el numero de capas o dimensiones. Lo unico que se indica es que los pesos se almacenan en cuantizacion de 4 bits dentro del archivo `ant/title.antk`, que se mapea en memoria y se ejecuta sobre los Ant Kernels, los kernels propios de desert-ant-labs. En plataformas Apple, Metal ejecuta el mismo archivo en la GPU (en chips M1, A14 y posteriores desde macOS 15 e iOS 18); en el resto de plataformas, incluidos Android, Linux y Windows x86_64, se ejecuta en CPU. Los dispositivos sin soporte de los kernels, como una CPU x86_64 sin AVX2, devuelven un error `TitleError.unsupported`.

En cuanto al entrenamiento, el autor indica que Title fue afinado sobre clips de transcripcion. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La tarea se formula como generacion condicionada por instrucciones con un formato de salida fijo: dos lineas etiquetadas, `TITLE:` (3-8 palabras, sin puntuacion final) y `DESC:` (1-2 frases). El SDK construye el prompt y parsea la respuesta, y el autor advierte que el modelo a veces se desvia de este formato, por lo que el parseo debe ser tolerante.

## Capacidades

- Generacion de titulos cortos y factuales (3-8 palabras) para cualquier pasaje de texto.
- Generacion de descripciones de una o dos frases que identifican el pasaje concreto, no su tema generico.
- Resumen y sintesis de texto orientados a tarjetas (titulo + descripcion).
- Multilingue: responde en el idioma del pasaje de entrada.
- Procesamiento de lotes de clips: la API `cards(for:)` devuelve las tarjetas alineadas por indice con los clips de entrada.
- Ejecucion on-device en iOS, macOS, tvOS, visionOS, Android, Linux y Windows, y en navegador mediante WebAssembly.
- Modo de ejecucion en CPU entre `suspend()` y `resume()` en iOS para trabajo en segundo plano, donde el sistema no permite uso de GPU.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de titulos y descripciones para clips de transcripcion: es el caso de entrenamiento del modelo. La API `cards(for:)` produce una tarjeta por clip en el mismo orden que la lista de entrada, lo que permite etiquetar automaticamente un video o podcast completo sin infraestructura de servidor.
- Resumen de articulos y parrafos de noticias en el dispositivo: el autor indica que el modelo produce tarjetas precisas en parrafos de noticias, por lo que puede usarse en lectores RSS o agregadores que necesiten un titulo y un resumen corto sin enviar el contenido a la nube.
- Catalogacion de descripciones de producto: para fichas de ecommerce que llegan sin titulo o con titulos inconsistentes, el modelo genera un titulo plano y una descripcion breve a partir del texto del producto.
- Resumen de correos electronicos: en clientes de correo moviles, el modelo puede generar una linea de asunto y un resumen de una o dos frases de cada mensaje, ejecutandose en CPU en segundo plano (con `suspend()`/`resume()` en iOS).
- Procesamiento por lotes en el navegador: mediante `@desert-ant-labs/ant-web`, el modelo se ejecuta en un Web Worker con hasta 16 hilos en escritorio y 4 en movil cuando la pagina sirve las cabeceras COOP/COEP; el archivo de 247 MB se descarga una vez, se verifica por sha256 y se guarda en almacenamiento privado del navegador.
- Etiquetado de contenido en aplicaciones Android: la API Kotlin descarga el modelo a la cache de la app, ejecuta `describe()` fuera del hilo principal y limita cada respuesta a 96 tokens, lo que encaja en flujos de UI que necesitan tarjetas rapidas.
- Normalizacion editorial: el registro deliberadamente plano (sin emojis, sin hashtags, sin clickbait) lo hace adecuado para sistemas que necesitan titulos consistentes y sobrios, por ejemplo en CMS o plataformas de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es la latencia en navegador sobre un M3 Ultra, medida sobre 19 pasajes publicos: 0,54 s por tarjeta con la build rapida (SIMD relajado, disponible en Chrome y Safari actuales) frente a 6,09 s de mediana con la build de SIMD plano. El autor tambien indica que, para un mismo pasaje, la version de navegador genera los mismos tokens que los kernels nativos de CPU, con el mismo contexto de 2.048 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se distribuye en 4 bits dentro de un archivo de 247 MB, pero no se publica el numero de parametros ni el desglose de memoria.
- GPU recomendadas: en plataformas Apple, Metal ejecuta el modelo en GPU en chips M1, A14 y posteriores (macOS 15 e iOS 18 o superiores). En Android, Linux y Windows x86_64 se ejecuta en CPU.
- Cabe en GPU de consumo: si, en el sentido de que el archivo de 247 MB es pequeno, pero la ejecucion documentada en hardware de consumo es via Metal en Apple Silicon y via CPU en el resto de plataformas; no se documenta ejecucion en GPU NVIDIA o AMD.
- Requisito de CPU: los kernels requieren AVX2 en x86_64; sin AVX2 el modelo devuelve `TitleError.unsupported`.
- Opciones de despliegue: SDK nativo de desert-ant-core (Swift 7.0.3+ con el producto `Title`; Kotlin con `ai.desertant:title` y BOM 7.0.3) y `@desert-ant-labs/ant-web` para navegador (WebAssembly en Web Worker). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,54 s por tarjeta con SIMD relajado y 6,09 s con SIMD plano en un M3 Ultra en navegador (mediana sobre 19 pasajes). El autor advierte que las generaciones en paralelo no son mas rapidas, porque una sola generacion ya satura la GPU o todos los nucleos de CPU, y que en movil anaden calentamiento y throttling.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de parametros de Title que permitan una comparativa cuantitativa fiable con alternativas. La comparativa se limita a caracteristicas de despliegue y licencia.

| Modelo | Enfoque | Contexto | Despliegue | Licencia |
|---|---|---|---|---|
| Title (desert-ant-labs) | Titulo + descripcion de pasajes, on-device | 2.048 tokens | SDK nativo (iOS, Android, Linux, Windows) y navegador via WASM | source-available |
| Alternativas de resumen generico | Resumen de texto de proposito general | no disponible | Servidor o local segun runtime | variable |
| Alternativas de titulado en la nube | Generacion de titulos via API | no disponible | API remota | comercial |

No se identifican en la informacion proporcionada modelos comparables concretos de la misma categoria (titulado y descripcion on-device con SDK nativo multiplataforma).

## Limitaciones y advertencias

- Licencia source-available (`desert-ant-labs-source-available`), no open source: es necesario revisar los terminos en https://license.desertant.com/ antes de cualquier uso comercial o redistribucion.
- El modelo esta afinado sobre clips de transcripcion; el autor reconoce que puede equivocarse en detalles con prosa general, aunque funcione bien en noticias, descripciones de producto y correos.
- Riesgo de deriva de formato: el modelo a veces no respeta el formato de dos lineas etiquetadas (`TITLE:` / `DESC:`), por lo que el parseo debe ser tolerante y conviene fijar `maxTokens`.
- Riesgo de generacion sin fin en entradas inusuales; el SDK lo mitiga con un limite por defecto de 96 tokens por respuesta.
- Contexto limitado a 2.048 tokens (prompt y respuesta juntos): los pasajes mas largos se recortan, con la perdida de informacion que ello implica.
- En iOS no se permite trabajo de GPU en segundo plano: entre `suspend()` y `resume()` el modelo se ejecuta en CPU.
- Requiere AVX2 en CPU x86_64; los dispositivos sin ese soporte no pueden ejecutar el modelo.
- En navegador, el rendimiento depende de las cabeceras COOP/COEP (hasta 16 hilos en escritorio y 4 en movil con ellas; un solo hilo sin ellas) y de la disponibilidad de SIMD relajado (la build lenta es aproximadamente 11 veces mas lenta en la medicion del autor).
- Las generaciones en paralelo no aceleran el proceso y, en movil, provocan calentamiento y throttling.
- No se documentan sesgos conocidos, pero al ser un modelo multilingue afinado sobre transcripciones, es razonable esperar sesgos heredados de esos datos; no hay informacion publicada al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/title
- Pesos v0.4.0: https://huggingface.co/desert-ant-labs/title/tree/v0.4.0
- Licencia: https://license.desertant.com/
- Repositorio desert-ant-core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
