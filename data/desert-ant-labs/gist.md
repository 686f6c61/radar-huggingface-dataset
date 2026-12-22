# desert-ant-labs/gist

## Resumen

Gist es un clasificador compacto de temas y etiquetas para textos cortos (títulos, posts, descripciones) desarrollado por Desert Ant Labs. A diferencia de los enfoques basados en transformers, emplea una arquitectura de dos flujos (embedding estático multilingüe + n-gramas con hashing) sin transformer en inferencia, lo que permite ejecutarlo íntegramente en dispositivo con un peso de 75 MB en int8 y coste cero por llamada.

El modelo cubre 101 idiomas y clasifica cada elemento en una taxonomía fija de 36 temas con enfoque multi-etiqueta (habitualmente 2-3 temas por ítem). Incluye además una función pura `channelTopics` para agregar las etiquetas de una colección de posts y obtener los temas dominantes de un canal o feed, con decaimiento por recencia opcional.

Su relevancia actual radica en que ofrece clasificación temática multilingüe en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node sin depender de APIs en la nube, con SDKs oficiales en Swift, Kotlin y JavaScript/TypeScript y una variante inglesa de solo 12 MB para texto en alfabeto latino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de dos flujos: embedding estático multilingüe + n-gramas con hashing; sin transformer en inferencia |
| Parametros totales | No disponible (dimensión de características: 8448; salida: 36 temas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (optimizado para textos cortos: títulos, posts y descripciones) |
| Tipos de cuantizacion | int8 (embedding y cabeza clasificadora) |
| Idiomas soportados | 101 |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | `.antk` (Ant Kernels), `gist_embedding.i8` + `.json`, `gist_tokenizer.bin` (Unigram), Core ML en Apple |

## Arquitectura y entrenamiento

Gist es un clasificador multi-etiqueta de dos flujos que combina un embedding estático multilingüe de 101 idiomas (64 MB en int8) con características de n-gramas mediante hashing, produciendo un vector de 8448 dimensiones que alimenta una cabeza clasificadora de 36 salidas. No utiliza transformer durante la inferencia, lo que reduce drásticamente el coste computacional y el tamaño del artefacto: 75 MB para la variante multilingüe y 12 MB para la variante inglesa.

El modelo se distribuye en formato propietario Ant Kernels (`.antk`), empaquetando embedding y cabeza para todas las plataformas; en Apple, el SDK de Swift construye la cabeza en Core ML a partir de `ant/gist.antk`. La tokenización usa un tokenizador Unigram multilingüe de 4 MB. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación multi-etiqueta de temas sobre una taxonomía fija de 36 temas, con puntuaciones por tema (36 probabilidades por ítem).
- Funcionamiento multilingüe en 101 idiomas, con ejemplos en inglés, español y chino en la documentación.
- Agregación a nivel de colección mediante `channelTopics`, que combina las etiquetas de varios posts para obtener los temas dominantes de un canal, con decaimiento por recencia opcional.
- Parámetros ajustables por llamada: `topK` (por defecto 3) y `threshold` (por defecto el umbral ajustado del modelo).
- Mapeo de los 36 temas a taxonomías estándar del sector (IAB y Apple), lo que facilita la integración con sistemas existentes.
- Ejecución totalmente en dispositivo en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador (WebAssembly vía Ant Kernels) y Node.
- Sin capacidades de generación de texto, razonamiento, código, visión, audio, tool calling ni agentes: es exclusivamente un clasificador.

## Casos de uso

- Etiquetado automático de feeds y agregadores: al recibir títulos y descripciones de artículos, Gist asigna 2-3 temas por ítem y `channelTopics` calcula la distribución temática del feed completo, útil para personalización y filtrado.
- Moderación y organización de contenido generado por usuarios: clasificar posts en 101 idiomas en el propio dispositivo del usuario antes de enviarlos, sin coste de API y con privacidad por diseño.
- Recomendación de contenido en apps móviles: los 36 temas con sus puntuaciones permiten construir perfiles de interés por usuario y alimentar motores de recomendación con señales temáticas normalizadas.
- Enrutamiento de soporte y atención al cliente: asignar tickets o mensajes entrantes a colas temáticas (finanzas, tecnología, mascotas, etc.) en función de los temas detectados, con umbral configurable para derivar casos ambiguos.
- Análisis de audiencia y métricas editoriales: agregar las etiquetas de todos los posts de un canal o de un periodo para medir la cuota de cada tema (`share`, `postCount`) y detectar cambios de tendencia.
- Clasificación offline en aplicaciones de escritorio y navegador: la build WebAssembly y las builds nativas para Node permiten integrar el clasificador en extensiones de navegador o apps de escritorio sin conexión.
- Enriquecimiento de bases de datos documentales: etiquetar títulos y descripciones de forma masiva en pipelines batch, aprovechando el tamaño reducido (75 MB) y el coste por llamada nulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU y en dispositivo. El artefacto ocupa 75 MB (variante multilingüe) o 12 MB (variante inglesa) en int8.
- GPU recomendadas: no requiere GPU. Funciona en CPU en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Cabe en cualquier dispositivo consumer: móviles, tablets, ordenadores de escritorio y navegadores; la variante inglesa de 12 MB es especialmente adecuada para entornos con memoria muy restringida.
- Opciones de despliegue: SDKs oficiales de Desert Ant para Swift (Swift Package Manager), Kotlin (Maven/BOM `ai.desertant:bom:7.0.3`) y JavaScript/TypeScript (`@desert-ant-labs/gist` para navegador con WebAssembly y `@desert-ant-labs/gist/native` para Node en linux-x64, linux-arm64 y darwin-arm64). En Apple se genera la cabeza en Core ML.
- Latencia y throughput: no disponibles en la información proporcionada; el modelo declara "zero per-call cost" al ejecutarse en dispositivo.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Temas/etiquetas | Tamaño | Licencia | Ejecución |
|---|---|---|---|---|---|---|
| Gist (desert-ant-labs) | Clasificador de dos flujos sin transformer | 101 | 36 temas, multi-etiqueta | 75 MB (12 MB inglés) | Source-available | En dispositivo (móvil, escritorio, navegador, Node) |
| Clasificadores basados en transformers (p. ej. fine-tunes de BERT multilingüe) | Transformer encoder | Variable, típicamente decenas | Depende del fine-tune | Cientos de MB a varios GB | Variable (a menudo Apache 2.0 o MIT) | CPU/GPU, normalmente con runtime de transformers |
| APIs de clasificación en la nube | Servicio gestionado | Variable | Configurables | No aplica | Comercial | Remota, coste por llamada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Gist con alternativas concretas.

## Limitaciones y advertencias

- Licencia source-available (`desert-ant-labs-source-available`), no open source: es necesario revisar los términos en https://license.desertant.com/ antes de usar el modelo en productos comerciales.
- El modelo está optimizado para textos cortos (títulos, posts, descripciones); su comportamiento en documentos largos no está documentado.
- La taxonomía es fija de 36 temas: no se pueden añadir temas personalizados sin reentrenar o adaptar el modelo.
- No es un modelo generativo: no produce texto, razonamiento, código ni respuestas; solo probabilidades por tema.
- No se han publicado datos sobre sesgos, tasas de alucinación (no aplica en sentido generativo, pero sí posibles errores de clasificación) ni evaluación por idioma dentro de los 101 soportados.
- El formato de pesos `.antk` y la librería `desert-ant` son propietarios; la portabilidad fuera de los SDKs oficiales no está garantizada.
- La variante inglesa (12 MB) está pensada para inglés y texto en alfabeto latino; para el resto de idiomas debe usarse la variante multilingüe de 75 MB.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/gist
- Pesos v2.3.0: https://huggingface.co/desert-ant-labs/gist/tree/v2.3.0
- Demo: https://desertant.com/models/gist/
- Licencia: https://license.desertant.com/
- Repositorio core (SDKs y documentación): https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
