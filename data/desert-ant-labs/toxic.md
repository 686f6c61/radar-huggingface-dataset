# desert-ant-labs/toxic

## Resumen

Toxic es un modelo de clasificación de texto multilingüe desarrollado por desert-ant-labs, diseñado específicamente para la detección de discurso de odio, lenguaje abusivo y amenazas en entornos de moderación de contenido. A diferencia de los grandes modelos de lenguaje generativos, Toxic es un clasificador compacto orientado a la inferencia en dispositivo (on-device), con soporte para iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.js, lo que permite procesar texto localmente sin enviar datos a servidores externos.

El modelo clasifica el texto en once cabeceras de salida: tres de contenido (`HATEFUL`, `ABUSIVE`, `THREAT`) y ocho de objetivo (`RACE`, `RELIGION`, `NATIONAL_ETHNIC_ORIGIN`, `SEXUAL_ORIENTATION`, `GENDER`, `DISABILITY`, `AGE`, `OTHER`), devolviendo probabilidades en el rango 0-1 y umbrales configurables. Soporta 35 idiomas y procesa textos en ventanas de 128 tokens (aproximadamente 80 palabras), aplicando ventanas solapadas para textos más largos. Su relevancia actual radica en la combinación de moderación multilingüe precisa con despliegue local de baja latencia: en un iPhone 17 Pro puntúa un mensaje corto en 2,52 ms.

El repositorio ocupa 1,2 GB e incluye pesos en formato Ant Kernels (tabla de embeddings en 4 bits, capas en 8 bits) de 95 MB, junto con el tokenizador y metadatos del grafo. El estado del modelo es beta y su licencia es source-available propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de texto basado en grafo (Ant Kernels) con cabeceras de clasificación múltiple; detalles de la arquitectura interna no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens por ventana (aproximadamente 80 palabras); ventanas solapadas para textos más largos |
| Tipos de cuantizacion | Tabla de embeddings en 4 bits, capas en 8 bits |
| Idiomas soportados | 35 idiomas: ar, bg, ca, cs, da, de, el, en, es, et, fi, fr, he, hi, hr, hu, id, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh |
| Licencia | desert-ant-labs-source-available (licencia propietaria source-available) |
| Formato de pesos | Ant Kernels (.antk), tabla de embeddings binaria (toxic_table.bin), tokenizador binario (toxic_tokenizer.bin), metadatos JSON (toxic_meta.json); también compatible con Core ML y ONNX según etiquetas |

## Arquitectura y entrenamiento

Toxic es un clasificador de texto con múltiples cabeceras de salida (multi-head classification) que evalúa simultáneamente tres dimensiones de contenido (discurso de odio, lenguaje abusivo y amenazas) y ocho categorías de objetivo (características protegidas como raza, religión, orientación sexual, género, discapacidad, edad, origen nacional/étnico y otros). El modelo procesa el texto tal cual se recibe, sin normalización previa (no aplica minúsculas, recorte ni eliminación de puntuación, emoji o marcado), lo que preserva señales relevantes para la detección.

La inferencia se ejecuta a través de Ant Kernels, un formato de grafo propio del ecosistema desert-ant, con la tabla de embeddings cuantizada a 4 bits y las capas a 8 bits, lo que reduce el tamaño del artefacto principal a 95 MB. En plataformas Apple, el modelo se ejecuta íntegramente en el Neural Engine, con opción de seleccionar otras unidades de cómputo mediante el parámetro `computeUnits`. En navegador, la inferencia utiliza Ant Kernels compilados a WebAssembly; en Node.js se distribuyen binarios nativos precompilados para linux-x64, linux-arm64 y darwin-arm64.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. Los umbrales por defecto de cada cabecera se eligieron sobre texto de validación y se distribuyen con el modelo.

## Capacidades

- Clasificación de texto multilingüe en 35 idiomas con once cabeceras de salida independientes.
- Detección de discurso de odio (`HATEFUL`): incitación al odio o la violencia contra un grupo.
- Detección de lenguaje abusivo (`ABUSIVE`): insultos o lenguaje degradante, dirigido o no.
- Detección de amenazas (`THREAT`): amenazas de violencia.
- Identificación del grupo objetivo en textos de odio: raza, religión, origen nacional/étnico, orientación sexual, género, discapacidad, edad u otros.
- Umbrales configurables por cabecera para ajustar la sensibilidad (subir el umbral para marcar menos, bajarlo para marcar más).
- Procesamiento de textos largos mediante ventanas solapadas de 128 tokens, asignando al texto la puntuación máxima de cualquiera de sus ventanas.
- Inferencia completamente en dispositivo (on-device) sin envío de datos a servidores.
- Soporte multiplataforma: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.js.
- SDKs nativos en Swift, Kotlin y JavaScript/TypeScript.
- Cancelación de análisis en curso mediante cancelación de la tarea (lanza `CancellationError` en Swift).
- No dispone de generación de texto, razonamiento generativo, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Moderación de comentarios en redes sociales y foros: el modelo evalúa cada comentario antes de publicarlo y, si `isToxic` es verdadero, permite retener el mensaje para revisión humana o mostrar una advertencia al autor. La latencia de 2,52 ms en iPhone 17 Pro permite moderar en tiempo real sin afectar la experiencia de escritura.
- Filtrado previo en aplicaciones de mensajería: integrado en el cliente móvil, Toxic analiza los mensajes salientes antes de enviarlos y advierte al usuario si el texto contiene lenguaje abusivo o amenazas, todo sin salir del dispositivo.
- Moderación en navegador para plataformas web: mediante el build WebAssembly del SDK de JavaScript, el modelo puede ejecutarse en el navegador del usuario para prefiltrar formularios, chats o comentarios antes de que lleguen al servidor, reduciendo la carga de moderación backend.
- Cumplimiento normativo y privacidad: en sectores con requisitos estrictos de protección de datos (salud, educación, administración pública), el procesamiento local evita enviar contenido sensible a servicios externos, manteniendo la moderación dentro del perímetro del dispositivo.
- Clasificación por tipo de objetivo para análisis de incidentes: al devolver las ocho cabeceras de objetivo, el modelo permite agregar estadísticas sobre qué grupos son más atacados en una plataforma, orientando políticas de moderación y respuesta.
- Moderación en aplicaciones sin conectividad: en entornos offline (aviones, zonas rurales, dispositivos sin red), Toxic funciona íntegramente en local, permitiendo moderar contenido en aplicaciones de notas, foros locales o sistemas embebidos.
- Procesamiento por lotes en servidores Node.js: el subpath `/native` con binarios precompilados para linux-x64, linux-arm64 y darwin-arm64 permite integrar Toxic en pipelines de moderación backend con latencia baja y sin dependencia de GPU.
- Filtrado de contenido en herramientas de productividad: integrado en clientes de correo o gestores de tareas, el modelo puede marcar mensajes recibidos con lenguaje abusivo o amenazante para priorizar su revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento proporcionado es la latencia de inferencia: 2,52 ms para un mensaje corto en un iPhone 17 Pro, con el modelo ejecutándose en el Neural Engine.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto principal (`ant/toxic.antk`) ocupa 95 MB, la tabla de embeddings 50 MB y el tokenizador 9,4 MB, lo que sugiere un consumo de memoria del orden de cientos de MB, compatible con dispositivos móviles.
- GPU recomendadas: no aplica en el sentido habitual; el modelo está optimizado para Neural Engine en Apple, CPU/GPU en Android y WebAssembly en navegador. No se especifican GPU de servidor (A100, H100, RTX 4090).
- Compatibilidad con GPU de consumo: sí, el modelo está diseñado para ejecutarse en dispositivos de consumo (iPhone, iPad, Mac, Android, PC) y no requiere GPU dedicada.
- Opciones de despliegue: SDKs nativos desert-ant para Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android), JavaScript/TypeScript (navegador vía WebAssembly y Node.js vía binarios nativos para linux-x64, linux-arm64 y darwin-arm64). Etiquetas que indican compatibilidad con Core ML y ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 2,52 ms por mensaje corto en iPhone 17 Pro (Neural Engine). No se dispone de datos de throughput para otros dispositivos.
- Carga del modelo: el SDK descarga los pesos desde Hugging Face en el primer uso y los cachea localmente.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No obstante, por categoría (clasificación de toxicidad multilingüe on-device), se pueden considerar alternativas genéricas del ecosistema open source, aunque no se dispone de datos de rendimiento comparativo:

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| desert-ant-labs/toxic | no disponible | 128 tokens por ventana | source-available propietaria | On-device (iOS, Android, navegador, Node) |
| Alternativas de clasificación de toxicidad open source | no disponible | no disponible | no disponible | no disponible |

No se han publicado comparativas de benchmarks en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; como clasificador de toxicidad, es susceptible a los sesgos presentes en los datos de entrenamiento (no detallados).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación; los umbrales por defecto se calibraron sobre texto de validación y pueden requerir ajuste según el dominio.
- Limitaciones de contexto: ventana de 128 tokens (aproximadamente 80 palabras) por ventana; los textos más largos se procesan con ventanas solapadas y se asigna la puntuación máxima, lo que puede sobrerrepresentar fragmentos aislados.
- Limitaciones de idioma: aunque soporta 35 idiomas, no se documenta el rendimiento por idioma; los idiomas con menos datos de entrenamiento pueden tener menor precisión.
- Restricciones de licencia: la licencia `desert-ant-labs-source-available` es propietaria y source-available; es necesario revisar los términos en https://license.desertant.com/ antes de cualquier uso comercial. No es una licencia open source estándar.
- Estado beta: el modelo está marcado como Beta, lo que implica que la API, los umbrales y el comportamiento pueden cambiar.
- Dependencia del ecosistema desert-ant: el uso requiere los SDKs propios del fabricante (Swift, Kotlin, JavaScript) y el formato Ant Kernels; no se documenta compatibilidad directa con frameworks estándar como transformers o vLLM.
- Procesamiento sin normalización: el SDK no aplica minúsculas, recorte ni eliminación de puntuación, emoji o marcado; los usuarios deben pasar el texto tal cual para obtener el comportamiento esperado.
- Descarga de pesos: el SDK descarga los pesos desde Hugging Face en el primer uso, lo que requiere conectividad inicial y almacenamiento local (el repositorio ocupa 1,2 GB).

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/toxic
- Pesos v0.2.3: https://huggingface.co/desert-ant-labs/toxic/tree/v0.2.3
- Demo: https://desertant.com/models/toxic/
- Licencia: https://license.desertant.com/
- Repositorio desert-ant-core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y caché de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
