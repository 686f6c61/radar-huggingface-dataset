# desert-ant-labs/gist

## Resumen

Gist es un clasificador multilingüe de temas y etiquetas para publicaciones y artículos, desarrollado por Desert Ant Labs. A diferencia de los modelos basados en transformers, emplea una arquitectura compacta de dos flujos (embedding estático más n-gramas con hashing) sin transformer en inferencia, lo que le permite ejecutarse íntegramente en dispositivo con coste por llamada nulo. Clasifica texto en una taxonomía fija de 36 temas y cubre 101 idiomas.

El modelo está pensado para etiquetado de contenido en aplicaciones móviles y de escritorio: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. La variante multilingüe pesa 75 MB en int8 (embedding y cabeza clasificadora), y existe una variante en inglés de 12 MB. Es multi-etiqueta por diseño: la mayoría de los elementos reciben dos o tres temas, y las puntuaciones por elemento pueden agregarse a nivel de canal o feed.

Su relevancia actual radica en ofrecer clasificación temática multilingüe de bajo coste y sin dependencia de la nube, con integración mediante SDK nativos (Swift, Kotlin, JavaScript) y ejecución en WebAssembly o kernels nativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de dos flujos: embedding estático + n-gramas con hashing (sin transformer en inferencia) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (optimizado para texto corto: títulos, publicaciones, descripciones) |
| Tipos de cuantizacion | int8 (embedding y cabeza clasificadora) |
| Idiomas soportados | 101 (variante multilingüe); variante en inglés de 12 MB |
| Licencia | desert-ant-labs-source-available (licencia de código disponible, no open source estándar) |
| Formato de pesos | Ant Kernels (.antk), embedding int8 (.i8 + .json), Core ML en plataformas Apple, WebAssembly y binarios nativos precompilados para Node |

## Arquitectura y entrenamiento

Gist es un clasificador de dos flujos compuesto por un extractor de características semánticas basado en un embedding estático multilingüe de 101 idiomas (64 MB en int8) y un flujo de n-gramas con hashing. La salida del modelo es un vector de características de dimensión `[1, 8448]` que se proyecta sobre 36 probabilidades de tema (`[1, 36]`). No emplea transformer en la fase de inferencia, lo que explica su huella reducida y su capacidad de ejecución en dispositivo.

El tokenizador es de tipo Unigram (4 MB). El modelo incluye una taxonomía de 36 temas con slug, nombre, descripción y correspondencia con las categorías de IAB Content y Apple. Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal, dado que la arquitectura no se basa en atención.

## Capacidades

- Clasificación de temas y etiquetas multi-etiqueta sobre 36 temas fijos.
- Clasificación multilingüe en 101 idiomas, con variante específica en inglés de menor tamaño (12 MB).
- Agregación de temas a nivel de canal o feed mediante la función `channelTopics`, con decaimiento por recencia opcional (halfLifeDays y nowMillis).
- Control de salida mediante `topK` (por defecto 3) y `threshold` ajustado por el modelo; también expone las puntuaciones de los 36 temas.
- Ejecución en dispositivo sin coste por llamada: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador (WebAssembly) y Node (binarios nativos para linux-x64, linux-arm64 y darwin-arm64).
- Integración mediante SDK: Swift (paquete desert-ant-core, desde 7.0.1), Kotlin (ai.desertant:gist, BOM 7.0.1) y JavaScript (@desert-ant-labs/gist).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni modo de razonamiento (etiquetas think).

## Casos de uso

- Etiquetado automático de publicaciones en redes sociales o foros: el modelo recibe el título o el título más la descripción y devuelve los 2-3 temas principales con su puntuación, lo que permite indexar y filtrar contenido sin enviar datos a la nube.
- Clasificación de artículos en aplicaciones de lectura: con 101 idiomas y ejecución en dispositivo, se puede categorizar el contenido localmente en iOS, Android o navegador manteniendo la privacidad del usuario.
- Construcción de feeds temáticos por canal: usando `channelTopics` sobre las puntuaciones de cada publicación se obtienen los temas dominantes de un canal o feed (por ejemplo, share y postCount por tema), útil para recomendación y curación de contenido.
- Enrutado de contenido en pipelines editoriales: la salida multi-etiqueta y la correspondencia con IAB Content y Apple permiten integrar los temas en sistemas de gestión de contenido existentes sin reentrenar.
- Moderación y organización de comunidades: clasificar títulos de hilos para asignar categorías, detectar temas dominantes y ordenar conversaciones en foros o chats.
- Clasificación en el navegador mediante WebAssembly: la build de navegador de @desert-ant-labs/gist permite etiquetar contenido en el cliente sin backend, adecuada para extensiones o aplicaciones web con requisitos de latencia y privacidad.
- Procesamiento por lotes en servidor con Node: la build `/native` (linux-x64, linux-arm64, darwin-arm64) permite clasificar grandes volúmenes de títulos y descripciones con coste por llamada nulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo está diseñado para ejecución en dispositivo con huella de 75 MB (multilingüe, int8) o 12 MB (inglés). No se dispone de cifras de memoria en tiempo de ejecución más allá del tamaño de los pesos.
- GPU recomendadas: no disponible; el modelo no requiere GPU y se ejecuta en CPU en las plataformas soportadas.
- Cabe en hardware de consumo: sí, por su tamaño (75 MB multilingüe, 12 MB inglés) y su ejecución en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Opciones de despliegue: SDK Swift (desert-ant-core), SDK Kotlin (ai.desertant:gist), paquete JavaScript (@desert-ant-labs/gist, build de navegador en WebAssembly y subruta `/native` para Node), Core ML en plataformas Apple y Ant Kernels (.antk) multiplataforma.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de modelos alternativos en la información proporcionada. Como referencia estructural, se trata de un clasificador de texto multilingüe de 36 clases y ejecución en dispositivo; no se han documentado comparaciones con otros clasificadores de temas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gist (desert-ant-labs) | no disponible | no disponible | no disponible | desert-ant-labs-source-available | Hugging Face, SDK Swift/Kotlin/JS |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es `desert-ant-labs-source-available`, no una licencia open source estándar; es necesario revisar los términos en https://license.desertant.com/ antes de usar el modelo en producción o con fines comerciales.
- El modelo está optimizado para texto corto (títulos, publicaciones, descripciones); su comportamiento en documentos largos no está documentado.
- La salida está restringida a una taxonomía fija de 36 temas; no puede clasificar en categorías personalizadas sin adaptación.
- No se han publicado datos de entrenamiento ni benchmarks, por lo que no es posible evaluar sesgos, riesgo de alucinación en clasificación o precisión por idioma.
- No se documentan sesgos conocidos ni limitaciones específicas por idioma más allá de la cobertura declarada de 101 idiomas.
- En JavaScript, la build de navegador depende de WebAssembly y la build nativa de Node solo está precompilada para linux-x64, linux-arm64 y darwin-arm64.
- El modelo no genera texto ni razona; cualquier expectativa de uso como LLM queda fuera de su ámbito.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/gist
- Pesos v2.3.0: https://huggingface.co/desert-ant-labs/gist/tree/v2.3.0
- Demo: https://desertant.com/models/gist/
- Licencia: https://license.desertant.com/
- Repositorio desert-ant-core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
