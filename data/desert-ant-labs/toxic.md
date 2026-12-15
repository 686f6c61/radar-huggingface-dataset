# desert-ant-labs/toxic

## Resumen

Toxic es un modelo de clasificación de texto multilingüe desarrollado por Desert Ant Labs, diseñado para detectar discurso de odio, abuso y amenazas directamente en el dispositivo (on-device). Funciona en 35 idiomas y clasifica el contenido en tres cabeceras de contenido (HATEFUL, ABUSIVE, THREAT) más ocho cabeceras de objetivo (RACE, RELIGION, NATIONAL_ETHNIC_ORIGIN, SEXUAL_ORIENTATION, GENDER, DISABILITY, AGE, OTHER), lo que permite no solo señalar que un texto es tóxico, sino también identificar el grupo protegido al que se dirige.

El modelo está pensado para moderación de contenido en tiempo real en entornos de borde: aplicaciones iOS, Android, navegador, Node, Linux y Windows. En un iPhone 16 Pro puntúa un mensaje corto en 2,0 ms, y todo el procesamiento ocurre localmente sin enviar texto a servidores externos. El repositorio ocupa 1,2 GB y la librería declarada es `litert`, con formatos propietarios "Ant Kernels" (`.antk`) y artefactos auxiliares binarios.

Su relevancia actual radica en la combinación de multilingüismo amplio (35 idiomas), latencia de milisegundos y despliegue offline, lo que lo hace adecuado para aplicaciones móviles y navegadores donde la privacidad y la latencia son críticas. El modelo se encuentra en estado Beta (versión de pesos v0.2.3) y se distribuye bajo una licencia source-available propia de Desert Ant Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificación de texto (detalles de capas no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens por ventana (aproximadamente 80 palabras); textos largos se procesan con ventanas solapadas |
| Tipos de cuantizacion | Tabla de embeddings en 4-bit; capas en 8-bit (formato Ant Kernels) |
| Idiomas soportados | 35: ar, bg, ca, cs, da, de, el, en, es, et, fi, fr, ga, he, hi, hr, hu, id, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh |
| Licencia | desert-ant-labs-source-available (license: other) |
| Formato de pesos | Ant Kernels (`.antk`), tabla binaria (`toxic_table.bin`), tokenizador binario (`toxic_tokenizer.bin`), metadatos JSON (`toxic_meta.json`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo de clasificación de texto con múltiples cabeceras de salida (tres de contenido y ocho de objetivo). El paquete `ant/toxic.antk` contiene la tabla de embeddings y el grafo de cómputo para todas las plataformas, con la tabla cuantizada a 4 bits y las capas a 8 bits, lo que explica el tamaño reducido (95 MB) frente a los 1,2 GB totales del repositorio. En Apple platforms el modelo se ejecuta en el Neural Engine mediante Core ML; en navegador y Node se ejecuta sobre "Ant Kernels" en WebAssembly, y en Node nativo existen builds precompilados para linux-x64, linux-arm64 y darwin-arm64.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. Los umbrales por defecto de cada cabecera se eligieron sobre texto de validación y se distribuyen con el modelo (`Toxic.defaultThresholds()` en Swift).

## Capacidades

- Clasificación de texto tóxico en tres categorías de contenido: HATEFUL (incitación al odio o violencia contra un grupo), ABUSIVE (lenguaje insultante o degradante, dirigido o no) y THREAT (amenaza de violencia).
- Identificación del grupo objetivo en textos hateful mediante ocho cabeceras: RACE, RELIGION, NATIONAL_ETHNIC_ORIGIN, SEXUAL_ORIENTATION, GENDER, DISABILITY, AGE y OTHER.
- Puntuación probabilística por cabecera en el rango 0 a 1, con umbrales configurables por etiqueta.
- Procesamiento de textos largos mediante ventanas solapadas de 128 tokens, tomando la puntuación máxima entre ventanas.
- Ejecución completamente on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Soporte multilingüe en 35 idiomas.
- SDKs oficiales en Swift, Kotlin y JavaScript/TypeScript.
- Cancelación de análisis en curso (en Swift, cancelando la tarea que invoca `analyze`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; se trata exclusivamente de un clasificador.

## Casos de uso

- Moderación de comentarios en aplicaciones móviles: el SDK analiza cada comentario antes de publicarlo y, si `isToxic` es verdadero, la aplicación puede retener el mensaje para revisión. La latencia de 2,0 ms en iPhone 16 Pro permite hacerlo de forma síncrona en el flujo de envío.
- Filtrado de mensajes en chats y foros: al ejecutarse on-device, el texto del usuario nunca sale del dispositivo, lo que encaja con requisitos de privacidad en aplicaciones de mensajería.
- Moderación en navegador: la build WebAssembly permite analizar formularios y cuadros de comentarios en el cliente antes de enviarlos al servidor, reduciendo carga y coste de moderación backend.
- Procesamiento por lotes en servidor Node: la build nativa para linux-x64, linux-arm64 y darwin-arm64 permite moderar colas de contenido en backend sin depender de APIs externas.
- Detección de amenazas en plataformas educativas o infantiles: la cabecera THREAT y las cabeceras de objetivo permiten escalar casos de amenaza a revisión humana con contexto sobre el grupo afectado.
- Cumplimiento normativo en regiones con requisitos de residencia de datos: al no enviar texto a terceros, el modelo facilita despliegues que exigen que el contenido del usuario permanezca en el dispositivo o en infraestructura propia.
- Análisis de contenido en aplicaciones de accesibilidad o lectura: la clasificación multilingüe en 35 idiomas permite advertir al usuario antes de mostrar texto potencialmente dañino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la latencia de inferencia: 2,0 ms para un mensaje corto en un iPhone 16 Pro, ejecutando el modelo en el Neural Engine.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo está diseñado para ejecutarse en dispositivos de borde con recursos limitados; el paquete principal `ant/toxic.antk` ocupa 95 MB y la tabla de embeddings 50 MB.
- GPU recomendadas: no aplica en el sentido tradicional; en Apple platforms se ejecuta en el Neural Engine (Core ML) y permite seleccionar otras unidades de cómputo mediante `computeUnits:` en `Toxic(directory:computeUnits:)`.
- Cabe en dispositivos de consumo: sí, está diseñado explícitamente para iPhone, iPad, Mac, Apple TV, Vision Pro, Android, Linux, Windows, navegador y Node.
- Opciones de despliegue: SDKs oficiales en Swift (Swift Package Manager, desde 7.0.0), Kotlin (BOM `ai.desertant:bom:7.0.0` y artefacto `ai.desertant:toxic`) y JavaScript (`npm i @desert-ant-labs/toxic`, con subruta `/native` para Node). No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,0 ms por mensaje corto en iPhone 16 Pro. No se proporcionan cifras de throughput para otras plataformas.
- Gestión de pesos: el SDK descarga los pesos desde Hugging Face en el primer uso y los cachea localmente.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas con modelos alternativos en la información disponible. Como referencia estructural, el modelo se posiciona en la categoría de clasificadores de toxicidad multilingües on-device, pero no se dispone de cifras para comparar parámetros, contexto, rendimiento o licencia frente a alternativas concretas.

| Aspecto | Toxic (desert-ant-labs) | Alternativas |
|---|---|---|
| Categoría | Clasificador de toxicidad multilingüe on-device | No disponible |
| Idiomas | 35 | No disponible |
| Contexto por ventana | 128 tokens | No disponible |
| Licencia | desert-ant-labs-source-available | No disponible |
| Despliegue | iOS, Android, navegador, Node, Linux, Windows | No disponible |

## Limitaciones y advertencias

- Estado Beta: el modelo se encuentra en versión Beta (pesos v0.2.3), por lo que su comportamiento y API pueden cambiar.
- Licencia source-available: la licencia `desert-ant-labs-source-available` no es open source estándar; es necesario revisar los términos en https://license.desertant.com/ antes de usar el modelo en producción o con fines comerciales.
- Ventana de contexto limitada: 128 tokens por ventana (unas 80 palabras). Los textos largos se resuelven con ventanas solapadas y puntuación máxima, lo que puede perder contexto entre ventanas y no captura dependencias de largo alcance.
- Riesgo de falsos positivos y negativos: los umbrales por defecto se eligieron sobre texto de validación; en dominios distintos puede ser necesario ajustarlos. El modelo devuelve probabilidades, no decisiones calibradas para todos los contextos.
- Sesgos no documentados: no se han publicado análisis de sesgos por idioma, cultura o grupo demográfico en la información disponible.
- Cobertura idiomática desigual: aunque declara 35 idiomas, no se especifica el rendimiento por idioma ni el volumen de datos de entrenamiento por lengua.
- Dependencia de formatos propietarios: los pesos usan formato Ant Kernels (`.antk`) y artefactos binarios propios, lo que limita su uso fuera de los SDKs oficiales de Desert Ant Labs.
- Descarga en primer uso: el SDK descarga los pesos desde Hugging Face, lo que requiere conectividad inicial y gestión de caché.
- No apta para generación ni razonamiento: es un clasificador; no debe esperarse de él generación de texto, explicaciones ni decisiones complejas más allá de la clasificación por cabeceras.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/toxic
- Pesos v0.2.3: https://huggingface.co/desert-ant-labs/toxic/tree/v0.2.3
- Demo: https://desertant.com/models/toxic/
- Licencia: https://license.desertant.com/
- Repositorio core (SDKs y requisitos): https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación de descargas y caché: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
