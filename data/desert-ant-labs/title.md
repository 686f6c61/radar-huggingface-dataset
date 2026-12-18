# desert-ant-labs/title

## Resumen

Title es un modelo de generacion de texto especializado en una tarea muy concreta: proponer un titulo factual corto (entre 3 y 8 palabras, sin puntuacion final) y una descripcion de una o dos frases para cualquier pasaje de texto. Lo desarrolla Desert Ant Labs y se distribuye bajo una licencia propia de codigo fuente disponible (`desert-ant-labs-source-available`), con pesos en un formato propietario `ant/title.antk` de 247 MB que empaqueta el modelo cuantizado a 4 bits junto con el tokenizador y el token de parada.

Su rasgo diferencial es que esta disenado para ejecutarse en el dispositivo (on-device), sin llamadas a la nube: en Apple platforms usa Metal en GPU (M1, A14 y posteriores desde macOS 15 e iOS 18) y CPU en el resto de casos; en Android, Linux y Windows x86_64 corre sobre CPU con los Ant Kernels; y en navegador se ejecuta via WebAssembly con el paquete `@desert-ant-labs/ant-web`. El modelo esta afinado sobre transcripciones de clips, aunque funciona sobre prosa general.

La ventana de contexto es de 2.048 tokens (prompt y respuesta combinados) y las respuestas estan limitadas a 96 tokens. Es relevante ahora porque cubre un nicho de procesamiento de texto local, privado y de baja latencia (0,54 s por tarjeta en un M3 Ultra con SIMD relajado) para aplicaciones moviles, de escritorio y web que necesitan titulacion y resumenes breves sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens (prompt y respuesta juntos) |
| Tipos de cuantizacion | 4 bits (formato propietario `ant/title.antk`) |
| Idiomas soportados | multilingue (responde en el idioma del pasaje) |
| Licencia | desert-ant-labs-source-available (licencia propia de codigo fuente disponible) |
| Formato de pesos | `ant/title.antk` (247 MB, incluye modelo 4-bit, tokenizador y token de parada) |
| Tamano del repositorio | 1,3 GB |
| Libreria | mlx (segun metadatos de Hugging Face) |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows y navegador (WebAssembly) |
| Limite de respuesta | 96 tokens por defecto (configurable con `maxTokens`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, numero de capas, dimensiones ni datos de entrenamiento). Lo que si se documenta es el entorno de ejecucion: Title corre sobre los Ant Kernels de Desert Ant Labs, un runtime propio que mapea el fichero `ant/title.antk` y lo ejecuta en CPU en todas las plataformas, y en GPU via Metal en Apple platforms. En navegador, los kernels se compilan a WebAssembly y aprovechan hasta 16 hilos en escritorio y 4 en movil cuando la pagina sirve las cabeceras `Cross-Origin-Opener-Policy` y `Cross-Origin-Embedder-Policy`; sin ellas, se ejecuta en un solo hilo. Los navegadores con SIMD relajado (Chrome y Safari actuales) usan la compilacion rapida; el resto cae a SIMD simple, que es 11 veces mas lento.

En cuanto al entrenamiento, la model card indica que Title esta afinado sobre transcripciones de clips de audio, pero que tambien produce tarjetas precisas para parrafos de noticias, descripciones de producto y correos electronicos. El registro del modelo es deliberadamente plano: sin emojis, sin hashtags y sin clickbait, y la descripcion identifica el pasaje concreto en lugar de su tema general. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de titulos factuales de 3 a 8 palabras, sin puntuacion final.
- Generacion de descripciones de una o dos frases centradas en el pasaje concreto.
- Salida estructurada en dos lineas etiquetadas (`TITLE:` y `DESC:`), que el SDK parsea automaticamente.
- Multilingue: el SDK solicita el titulo y la descripcion en el idioma del pasaje de entrada.
- Procesamiento por lotes de clips: el metodo `cards(for:)` devuelve una tarjeta por clip en el mismo orden que la entrada.
- Ejecucion on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows y navegador (WebAssembly).
- Integracion con el SDK de Desert Ant Labs en Swift (paquete `desert-ant-core`, version 7.0.1 o superior) y Kotlin (`ai.desertant:title`).
- Gestion de ciclo de vida en iOS: metodos `suspend()` y `resume()` para pasar la generacion a CPU cuando la app entra en segundo plano.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Titulacion automatica de clips de audio y video en apps moviles: el modelo esta afinado especificamente sobre transcripciones de clips y devuelve una tarjeta por clip con `cards(for:)`, lo que permite generar titulos y descripciones de un video largo sin salir del dispositivo.
- Resumen de correos electronicos en clientes de correo: la model card indica que Title produce tarjetas precisas para correos; integrarlo en la vista de bandeja permite mostrar una linea de asunto y una descripcion breve generadas localmente, sin enviar el contenido del correo a un servidor.
- Procesamiento de parrafos de noticias en agregadores: el modelo genera titulos y descripciones factuales para parrafos de noticias, util para resumir articulos en lectores RSS o apps de noticias con procesamiento local.
- Descripciones de producto en catalogos de comercio electronico: segun la model card, funciona sobre descripciones de producto; se puede usar para generar resumenes breves de fichas de producto en pipelines de importacion de catalogos.
- Titulacion de contenido en el navegador: con `@desert-ant-labs/ant-web`, el modelo corre en un Web Worker con WebAssembly y almacena el fichero de 247 MB en el almacenamiento privado del navegador, lo que permite ofrecer titulacion de texto en aplicaciones web sin backend ni coste de inferencia en servidor.
- Resumen de notas y documentos en apps de productividad: con 2.048 tokens de contexto, el modelo puede titular y describir notas de hasta unos 1.500 tokens, procesando el texto localmente en Android, iOS o escritorio.
- Generacion de metadatos en pipelines de contenido: para sistemas que ingieren texto y necesitan campos `title` y `description` normalizados, el formato de dos lineas etiquetadas permite parsear la salida de forma determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento documentados son de latencia en inferencia: en un M3 Ultra, con SIMD relajado en navegador, la mediana es de 0,54 s por tarjeta sobre 19 pasajes publicos; con SIMD simple la mediana sube a 6,09 s por tarjeta (11 veces mas lento). El modelo produce los mismos tokens en navegador que en los kernels nativos de CPU, con el mismo contexto de 2.048 tokens.

## Requisitos de hardware

- El fichero de pesos `ant/title.antk` ocupa 247 MB e incluye el modelo cuantizado a 4 bits, el tokenizador y el token de parada. No se publica el numero de parametros ni la VRAM necesaria, pero el modelo esta disenado para ejecutarse en dispositivos moviles, por lo que su huella de memoria es compatible con telefonos de gama media-alta.
- Apple platforms: GPU via Metal en chips M1, A14 y posteriores, con macOS 15 e iOS 18 como minimos; en el resto de casos, CPU.
- Android, Linux y Windows x86_64: ejecucion en CPU con los Ant Kernels. Un x86_64 sin AVX2 devuelve `TitleError.unsupported`.
- Navegador: WebAssembly con hasta 16 hilos en escritorio y 4 en movil si se sirven las cabeceras COOP/COEP; un solo hilo en caso contrario.
- No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI: el unico runtime disponible es el SDK propietario de Desert Ant Labs (Swift, Kotlin y JavaScript/WebAssembly).
- Latencia: 0,54 s por tarjeta en M3 Ultra con SIMD relajado en navegador; 6,09 s con SIMD simple. No se publican datos de throughput en moviles ni en CPU de escritorio.
- El modelo esta pensado para ejecutarse de forma secuencial: la documentacion advierte de que las generaciones en paralelo no son mas rapidas y que en movil anaden calor y provocan throttling.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de arquitectura de Title que permitan una comparacion cuantitativa con alternativas. A nivel cualitativo, Title se diferencia de modelos generativos generalistas de resumen (como los modelos pequenos de la familia Qwen o Phi) en que esta especializado en una unica tarea de formato fijo, se distribuye en un runtime propietario on-device y no expone pesos en formatos estandar como safetensors o GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato de pesos | Ejecucion on-device |
|---|---|---|---|---|---|
| Title (Desert Ant Labs) | no disponible | 2.048 tokens | source-available propia | `ant/title.antk` (4 bits) | Si (iOS, Android, Linux, Windows, navegador) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card advierte de que Title puede equivocarse en detalles cuando se le da prosa general, aunque funciona mejor sobre transcripciones de clips.
- El modelo a veces se desvia del formato esperado de dos lineas etiquetadas (`TITLE:` y `DESC:`); la documentacion indica que el SDK parsea la respuesta, pero no detalla el comportamiento ante formatos malformados.
- Ante entradas inusuales, Title puede seguir generando sin fin; es necesario fijar `maxTokens` (96 por defecto) como salvaguarda.
- El contexto maximo es de 2.048 tokens, y los pasajes mas largos se recortan para encajar, lo que puede perder informacion relevante.
- La licencia `desert-ant-labs-source-available` es propia y no es una licencia open source estandar; las condiciones de uso comercial deben consultarse en https://license.desertant.com/.
- El modelo solo se puede ejecutar con el SDK y los Ant Kernels propietarios de Desert Ant Labs; no hay pesos en safetensors ni GGUF, lo que impide desplegarlo en vLLM, llama.cpp, Ollama o TGI.
- En iOS, la GPU no puede usarse en segundo plano; es necesario llamar a `suspend()` y `resume()` para que la generacion continue en CPU.
- En Android, cada llamada a `describe()` inicia una sesion de generacion nueva y limita la respuesta a 96 tokens.
- En navegador, sin las cabeceras COOP/COEP la ejecucion pasa a un solo hilo, y los navegadores sin SIMD relajado son 11 veces mas lentos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/title
- Pesos v0.4.0: https://huggingface.co/desert-ant-labs/title/tree/v0.4.0
- Licencia: https://license.desertant.com/
- Repositorio del SDK y documentacion: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos para Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos para Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Documentacion fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/title.md
