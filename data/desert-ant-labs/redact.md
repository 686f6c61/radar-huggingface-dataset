# desert-ant-labs/redact

## Resumen

Redact es un modelo de clasificación de tokens (token classification) especializado en detección y redacción de datos personales (PII) que funciona íntegramente en el dispositivo. Lo desarrolla Desert Ant Labs y se distribuye a través de Hugging Face con un SDK propio (Swift, Kotlin y JavaScript) que descarga 25,1 MB de pesos y ejecuta la inferencia en local mediante Core ML en plataformas Apple, Ant Kernels en WebAssembly para navegador y binarios nativos para Node.

El modelo resuelve un problema concreto de privacidad: eliminar nombres, direcciones, correos, teléfonos, tarjetas, IBAN y documentos de identidad nacionales del texto antes de que salga del dispositivo, sustituyéndolos por marcadores de posición reversibles. De este modo se puede enviar el texto redactado a un LLM externo y restaurar los valores originales en la respuesta. Combina un clasificador neuronal para entidades no estructuradas (nombres, direcciones) con una capa de patrones para identificadores estructurados.

Con 23 millones de parámetros, 27 idiomas soportados y una licencia source-available, es relevante ahora porque ofrece una alternativa de 25 MB frente a sistemas de filtrado de PII de 2-3 GB, con una precisión reportada del 99,6 % en el conjunto de evaluación del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de tokens (token classification) combinado con capa de patrones para identificadores estructurados |
| Parametros totales | 23M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 256 tokens con solapamiento de 64 tokens |
| Tipos de cuantizacion | No disponible (pesos de 25,1 MB; formato interno `ant/redact.antk`) |
| Idiomas soportados | 27: bg, cs, da, de, el, en, es, et, fi, fr, ga, hr, hu, is, it, lt, lv, mt, nb, nl, nn, pl, pt, ro, sk, sl, sv |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | `ant/redact.antk` (Core ML en Apple); descarga desde Hugging Face vía SDK |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens de 23M de parámetros que etiqueta secuencias de texto con 20 categorías de PII: `GIVEN_NAME`, `SURNAME`, `STREET_NAME`, `BUILDING_NUMBER`, `SECONDARY_ADDRESS`, `CITY`, `STATE`, `ZIP_CODE`, `EMAIL`, `PHONE`, `CREDIT_CARD`, `BANK_ACCOUNT`, `ROUTING_NUMBER`, `IP_ADDRESS`, `URL`, `GOVERNMENT_ID`, `PASSPORT`, `DRIVERS_LICENSE`, `TAX_ID` y `SSN`. Además detecta `ORG` (organización o empresa) sin redactarla por defecto, para evitar que nombres de empresas se etiqueten erróneamente como apellidos, y marca `IMEI` mediante una comprobación de patrones (número de 15 dígitos que pasa el checksum de Luhn y aparece a menos de 32 caracteres de la palabra "IMEI").

La arquitectura híbrida separa dos capas: el clasificador neuronal encuentra entidades no estructuradas (nombres, direcciones) y una capa determinista de patrones captura identificadores estructurados como correos, tarjetas o IBAN. El SDK trocea textos largos en ventanas de 256 tokens con 64 tokens de solapamiento para que las entidades en los bordes se devuelvan completas, y aplica un umbral de confianza por defecto de 0,6 para descartar detecciones del modelo (los patrones estructurados siempre se aplican).

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La evaluación reportada cubre 24 idiomas de la UE sobre WikiANN, MultiNERD y un conjunto de PII estructurada con formato válido.

## Capacidades

- Detección y redacción de PII en 27 idiomas, con 20 etiquetas de entidad y marcadores de posición numerados por categoría (`[GIVEN_NAME_1]`, `[EMAIL_1]`, etc.).
- Restauración reversible: el método `restore` reinserta los valores originales en la respuesta de un LLM a partir del texto redactado.
- Filtrado por categoría y ajuste del umbral de confianza (`minimumConfidence`, `labels`).
- Capa de patrones para datos estructurados (correos, tarjetas, IBAN, IP, URL, documentos de identidad) que se aplica siempre, independientemente del umbral del modelo.
- Detección de organizaciones (`ORG`) opcional, desactivada por defecto para no confundir empresas con apellidos.
- Detección de `IMEI` mediante checksum de Luhn y proximidad contextual a la palabra "IMEI".
- Ejecución on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Procesamiento de textos largos mediante ventanas solapadas de 256 tokens.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de razonamiento extendido: es exclusivamente un clasificador de tokens.

## Casos de uso

- **Anonimización previa al envío a un LLM externo**: el SDK redacta nombres, correos, teléfonos e IBAN del prompt antes de enviarlo a un proveedor de API, y `restore` reinserta los valores originales en la respuesta. Es el flujo principal documentado por el autor y evita exponer PII a terceros.
- **Cumplimiento de RGPD en aplicaciones móviles**: en apps iOS o Android que procesan formularios, chats o documentos de clientes, el modelo filtra la PII en el propio dispositivo antes de registrar logs o telemetría, sin enviar datos a un servidor.
- **Enmascarado de registros de soporte y tickets**: integrado en un backend Node (`@desert-ant-labs/redact/native`), limpia direcciones, tarjetas y documentos de identidad de los tickets antes de almacenarlos en bases de datos de analítica o de pasarlos a herramientas de terceros.
- **Procesamiento de documentos financieros**: la capa de patrones detecta IBAN, números de cuenta, routing numbers y tarjetas de crédito en extractos o correos bancarios, lo que permite redactar exportaciones antes de compartirlas con auditores o equipos externos.
- **Redacción en el navegador de formularios y chats**: la build WebAssembly permite enmascarar texto dentro de una aplicación web sin backend, útil en herramientas de atención al cliente o editores colaborativos donde el texto no debe salir del cliente.
- **Preprocesado de corpus para investigación**: antes de publicar o compartir un dataset multilingüe (24 idiomas europeos cubiertos), se pasa por Redact para eliminar PII de forma reproducible y con umbral de confianza configurable.
- **Filtrado selectivo por categoría**: con `labels: [.email, .phone, .creditCard]` se puede redactar solo información de contacto en un CRM, conservando nombres y direcciones para el flujo de negocio.
- **Anonimización en dispositivos con recursos limitados**: con 25,1 MB de pesos y 23M de parámetros, cabe en móviles y navegadores donde un modelo de 2-3 GB como GLiNER-PII o el filtro de privacidad de OpenAI no es viable.

## Benchmarks y rendimiento

El autor publica una comparativa evaluada con el mismo código de puntuación y las mismas filas, con cada sistema en su propio punto de operación. La recall es la proporción de datos personales enmascarados por completo (sin fugas) y la precisión la proporción de fragmentos enmascarados que realmente eran PII. La recall se promedia macro sobre WikiANN, MultiNERD y un conjunto de PII estructurada con formato válido, en 24 idiomas de la UE.

| Sistema | Recall | Precision | Tamano | Parametros |
|---|---:|---:|---:|---:|
| **redact** | **88,8** | **99,6** | **25,1 MB** | **23M** |
| GLiNER-PII | 91,1 | 90,4 | 2,3 GB | 570M |
| Rampart | 61,4 | 97,2 | 14,7 MB | 18,5M |
| OpenAI privacy filter | 60,2 | 93,5 | 3 GB | 1,5B |

Redact obtiene la precisión más alta de la tabla (99,6) con el segundo modelo más pequeño, a costa de una recall 2,3 puntos inferior a GLiNER-PII, que es 92 veces más grande. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- **VRAM estimada**: no aplica en el sentido habitual; los pesos ocupan 25,1 MB y la inferencia se ejecuta en CPU, Core ML o WebAssembly según la plataforma.
- **GPU recomendadas**: no requiere GPU. En Apple usa Core ML (Neural Engine/GPU según disponibilidad); en el resto de plataformas ejecuta en CPU.
- **Consumer GPU**: irrelevante; el modelo está diseñado para ejecutarse sin acelerador dedicado, incluidos móviles y navegadores.
- **Opciones de despliegue**: SDK oficial de Desert Ant Labs para Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android), JavaScript (navegador vía WebAssembly y Node vía subruta `/native` con binarios para linux-x64, linux-arm64 y darwin-arm64). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada. El procesamiento se hace por ventanas de 256 tokens con solapamiento de 64, lo que determina el coste proporcional a la longitud del texto.
- **Almacenamiento**: 0,2 GB de tamaño de repositorio en Hugging Face; el SDK descarga 25,1 MB de pesos en el primer uso y los cachea.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Recall | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| redact | 23M | 25,1 MB | 88,8 | 99,6 | desert-ant-labs-source-available | SDK Swift, Kotlin, JS; pesos en Hugging Face |
| GLiNER-PII | 570M | 2,3 GB | 91,1 | 90,4 | No disponible | No disponible en la información proporcionada |
| Rampart | 18,5M | 14,7 MB | 61,4 | 97,2 | No disponible | No disponible en la información proporcionada |
| OpenAI privacy filter | 1,5B | 3 GB | 60,2 | 93,5 | No disponible | No disponible en la información proporcionada |

Redact se sitúa en el punto medio: más recall que Rampart y el filtro de OpenAI con un tamaño comparable a Rampart, y una precisión muy superior a GLiNER-PII con un modelo 25 veces menor. La comparativa procede del propio autor y no se han verificado de forma independiente.

## Limitaciones y advertencias

- **Licencia source-available, no open source**: la licencia `desert-ant-labs-source-available` (enlace en https://license.desertant.com/) puede restringir el uso comercial, la redistribución o la modificación. Es imprescindible revisar sus términos antes de integrar el modelo en producción.
- **Riesgo de fuga de PII**: con una recall de 88,8, aproximadamente un 11 % de los datos personales no se enmascara por completo en la evaluación del autor. En escenarios regulados esto puede ser insuficiente sin capas adicionales de verificación.
- **Dependencia del SDK propietario**: el formato `ant/redact.antk` y la librería `desert-ant` no son estándar; no hay pesos en safetensors ni GGUF, lo que limita la portabilidad fuera del ecosistema del autor.
- **Cobertura lingüística**: 27 idiomas, todos europeos; no cubre idiomas asiáticos, árabes ni africanos.
- **Ventana de 256 tokens**: los textos largos se procesan por fragmentos solapados; entidades que crucen más de 64 tokens de solapamiento o dependan de contexto muy lejano pueden perderse.
- **Detección de organizaciones desactivada por defecto**: si se necesita redactar empresas hay que activar explícitamente la etiqueta `ORG`.
- **Umbral de confianza de 0,6**: las detecciones del modelo por debajo de ese valor se descartan; bajarlo aumenta la recall a costa de falsos positivos.
- **Comparativa no independiente**: los números de rendimiento provienen del propio autor y no se ha publicado una evaluación de terceros.
- **Sesgos**: no se documentan sesgos específicos en la información disponible; al ser un clasificador de entidades, puede tener un rendimiento desigual entre idiomas y variantes culturales de nombres.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/redact
- Pesos v0.4.3: https://huggingface.co/desert-ant-labs/redact/tree/v0.4.3
- Demo: https://desertant.com/models/redact/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Licencia: https://license.desertant.com/
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y caché de pesos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
