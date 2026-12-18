# desert-ant-labs/redact

## Resumen

Redact es un modelo de clasificación de tokens (token classification) desarrollado por Desert Ant Labs, especializado en la detección y redacción de información personal identificable (PII) directamente en el dispositivo (on-device). A diferencia de los grandes modelos generativos, Redact es un modelo compacto de 23 millones de parámetros y 25,1 MB de pesos que combina un clasificador neuronal de tokens con una capa de patrones regex para identificar entidades estructuradas como correos electrónicos, tarjetas de crédito, IBAN o identificadores nacionales.

El modelo cubre 27 idiomas europeos (incluyendo español, catalán, gallego, euskera y las principales lenguas de la UE) y está diseñado para ejecutarse en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.js. Su propuesta de valor es permitir que aplicaciones que envían texto a un LLM externo puedan redactar los datos personales antes de la salida, y restaurar los valores originales en la respuesta del modelo mediante marcadores de posición como `[GIVEN_NAME_1]` o `[EMAIL_1]`.

La relevancia actual de Redact radica en su enfoque de privacidad por diseño: al ejecutarse localmente con un tamaño reducido (25,1 MB), ofrece una alternativa práctica a los filtros de PII basados en modelos grandes (como GLiNER-PII de 570M parámetros y 2,3 GB, o el filtro de privacidad de OpenAI de 1,5B parámetros y 3 GB), manteniendo una precisión del 99,6% según la comparativa publicada por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de tokens (token classification) con capa de patrones para entidades estructuradas |
| Parametros totales | 23M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 256 tokens con solapamiento de 64 tokens (procesamiento por fragmentos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 27: bg, cs, da, de, el, en, es, et, fi, fr, ga, hr, hu, is, it, lt, lv, mt, nb, nl, nn, pl, pt, ro, sk, sl, sv |
| Licencia | desert-ant-labs-source-available (licencia source-available, enlace: https://license.desertant.com/) |
| Formato de pesos | LiteRT (biblioteca `litert`), empaquetado en `ant/redact.antk` para Core ML en plataformas Apple; 25,1 MB de pesos descargados por el SDK |

## Arquitectura y entrenamiento

Redact es un clasificador de tokens (token classification) de 23 millones de parámetros que combina dos capas de detección: un modelo neuronal que identifica entidades como nombres, apellidos, direcciones y ciudades, y una capa de patrones (regex) que captura identificadores estructurados como correos electrónicos, números de teléfono, tarjetas de crédito, IBAN, IP, URL, pasaportes, permisos de conducir, identificadores fiscales y números de la seguridad social. El modelo se distribuye en formato LiteRT y, en plataformas Apple, el SDK de Swift construye el clasificador Core ML a partir del archivo `ant/redact.antk`.

El procesamiento de textos largos se realiza mediante ventanas de 256 tokens con un solapamiento de 64 tokens, de modo que una entidad situada en el borde de una ventana se recupera completa. El SDK aplica por defecto un umbral de confianza de 0,6 (`minimumConfidence`) para descartar detecciones del modelo, mientras que las coincidencias de patrones para datos estructurados siempre se aplican. El modelo detecta 20 etiquetas: `GIVEN_NAME`, `SURNAME`, `STREET_NAME`, `BUILDING_NUMBER`, `SECONDARY_ADDRESS`, `CITY`, `STATE`, `ZIP_CODE`, `EMAIL`, `PHONE`, `CREDIT_CARD`, `BANK_ACCOUNT`, `ROUTING_NUMBER`, `IP_ADDRESS`, `URL`, `GOVERNMENT_ID`, `PASSPORT`, `DRIVERS_LICENSE`, `TAX_ID` y `SSN`. Además, reconoce `ORG` (nombre de organización) sin redactarlo por defecto, para evitar etiquetar empresas como apellidos, y marca `IMEI` mediante una comprobación de patrón (15 dígitos que pasan el checksum de Luhn y aparecen a menos de 32 caracteres de la palabra "IMEI").

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La comparativa publicada por el autor indica que el modelo se evaluó sobre WikiANN, MultiNERD y un conjunto de PII estructurada con formato válido, en 24 idiomas de la UE.

## Capacidades

- Detección y redacción de PII en 27 idiomas europeos, con 20 etiquetas de entidad más `ORG` e `IMEI`.
- Redacción con marcadores de posición numerados (`[GIVEN_NAME_1]`, `[EMAIL_1]`, etc.) y restauración posterior de los valores originales en la respuesta de un LLM mediante el método `restore`.
- Filtrado por categoría de etiqueta y ajuste del umbral de confianza mínimo (por defecto 0,6).
- Procesamiento de textos largos mediante ventanas de 256 tokens con solapamiento de 64 tokens.
- Ejecución on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador (WebAssembly) y Node.js (builds nativos para linux-x64, linux-arm64 y darwin-arm64).
- SDKs oficiales en Swift, Kotlin y JavaScript/TypeScript.
- No es un modelo generativo: no produce texto libre, razonamiento, código ni matemáticas; su función es exclusivamente la clasificación de tokens y la redacción de PII.

## Casos de uso

- **Envío seguro de texto a LLMs externos**: la aplicación redacta nombres, correos, teléfonos e IBAN antes de enviar el texto a un proveedor de LLM, y restaura los valores originales en la respuesta mediante `result.restore(reply)`. Es adecuado porque el modelo se ejecuta localmente con 25,1 MB de pesos y evita que los datos personales salgan del dispositivo.
- **Cumplimiento de RGPD en aplicaciones móviles**: apps de iOS y Android pueden filtrar PII de formularios, chats o registros antes de almacenarlos o sincronizarlos con servidores, usando los SDKs de Swift y Kotlin incluidos.
- **Redacción de documentos antes de compartirlos**: procesamiento de contratos, correos o informes en el navegador (build WebAssembly) para eliminar datos personales antes de exportarlos o enviarlos por correo.
- **Anonimización de logs y telemetría en servidores**: el build nativo de Node.js (linux-x64, linux-arm64, darwin-arm64) permite redactar PII en pipelines de ingesta de logs antes de enviarlos a sistemas de observabilidad.
- **Preprocesado de datasets para entrenamiento**: eliminación de PII de corpus multilingües (27 idiomas) antes de usarlos en el entrenamiento de modelos o en la publicación de datasets abiertos.
- **Filtrado selectivo por categoría en atención al cliente**: con `Options(minimumConfidence: 0.7, labels: [.email, .phone, .creditCard])` se pueden redactar solo los datos sensibles relevantes en conversaciones multi-turno, dejando intacto el resto del texto.
- **Detección de identificadores estructurados en formularios**: la capa de patrones captura tarjetas de crédito, IBAN, números de ruta, IP, URL, pasaportes, permisos de conducir, identificadores fiscales y SSN, útil para validación y redacción en procesos de onboarding.

## Benchmarks y rendimiento

La model card publica una comparativa con el mismo código de puntuación y las mismas filas para todos los sistemas, cada uno en su propio punto de operación. La recall se macro-promedia sobre WikiANN, MultiNERD y un conjunto de PII estructurada con formato válido, en 24 idiomas de la UE. La precisión es la proporción de spans enmascarados que realmente eran datos personales.

| Sistema | Recall | Precision | Tamano | Parametros |
|---|---:|---:|---:|---:|
| **redact** | **88.8** | **99.6** | **25.1MB** | **23M** |
| GLiNER-PII | 91.1 | 90.4 | 2.3GB | 570M |
| Rampart | 61.4 | 97.2 | 14.7MB | 18.5M |
| OpenAI privacy filter | 60.2 | 93.5 | 3GB | 1.5B |

Redact obtiene la precisión más alta (99,6) con el segundo tamaño más pequeño (25,1 MB), y una recall de 88,8, ligeramente por debajo de GLiNER-PII (91,1) pero muy por encima de Rampart (61,4) y del filtro de OpenAI (60,2). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita; los pesos ocupan 25,1 MB, por lo que el modelo cabe en memoria de cualquier dispositivo móvil o de escritorio moderno.
- **GPU recomendadas**: no se especifican GPU concretas; el modelo está diseñado para ejecutarse en CPU/NPU de dispositivos iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.js.
- **Consumer GPU**: cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada, dado el tamaño de 25,1 MB.
- **Opciones de despliegue**: SDKs oficiales en Swift (Core ML en Apple), Kotlin (Android), JavaScript/TypeScript (WebAssembly en navegador y builds nativos para Node.js en linux-x64, linux-arm64 y darwin-arm64). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Recall | Precision | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| **redact** | 23M | 25.1MB | 88.8 | 99.6 | desert-ant-labs-source-available | Hugging Face, SDKs Swift/Kotlin/JS |
| GLiNER-PII | 570M | 2.3GB | 91.1 | 90.4 | No disponible | No disponible |
| Rampart | 18.5M | 14.7MB | 61.4 | 97.2 | No disponible | No disponible |
| OpenAI privacy filter | 1.5B | 3GB | 60.2 | 93.5 | No disponible | No disponible |

Redact se posiciona como la opción con mayor precisión y el segundo menor tamaño del grupo, con una recall cercana a GLiNER-PII pese a tener 25 veces menos parámetros. Frente a Rampart, de tamaño similar, la recall es 27,4 puntos superior. Frente al filtro de OpenAI, es 65 veces más pequeño y con 28,6 puntos más de recall.

## Limitaciones y advertencias

- **Licencia source-available**: la licencia `desert-ant-labs-source-available` no es una licencia open source estándar; es necesario revisar los términos en https://license.desertant.com/ antes de usar el modelo en producción o con fines comerciales.
- **Riesgo de fuga de PII**: la recall de 88,8 implica que aproximadamente un 11,2% de los datos personales no se enmascara completamente; en escenarios de cumplimiento estricto debe considerarse como una capa adicional, no como única garantía.
- **Sesgos y cobertura**: la evaluación se realizó sobre 24 idiomas de la UE (el modelo soporta 27); no hay datos sobre rendimiento en otros idiomas o dominios fuera de WikiANN, MultiNERD y el conjunto de PII estructurada.
- **Dependencia de la capa de patrones**: los identificadores estructurados dependen de regex; formatos no estándar o identificadores nacionales poco comunes pueden no detectarse.
- **`ORG` no se redacta por defecto**: las organizaciones no se enmascaran salvo que se pase explícitamente la etiqueta `ORG` en las opciones del SDK.
- **Ventana de contexto limitada**: el procesamiento se hace en ventanas de 256 tokens con solapamiento de 64; entidades que crucen más de esa ventana o aparezcan en contextos muy largos pueden requerir revisión.
- **Umbral de confianza**: el valor por defecto de 0,6 descarta detecciones de baja confianza; ajustarlo a la baja aumenta la recall a costa de precisión.
- **No es un modelo generativo**: no puede usarse para tareas de generación, razonamiento o código; su única función es la clasificación de tokens y la redacción de PII.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/redact
- Pesos v0.4.3: https://huggingface.co/desert-ant-labs/redact/tree/v0.4.3
- Demo: https://desertant.com/models/redact/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y caché del modelo: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
