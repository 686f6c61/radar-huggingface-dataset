# desert-ant-labs/redact

## Resumen

Redact es un modelo de clasificación de tokens (token classification) desarrollado por Desert Ant Labs, especializado en la detección y redacción de información personal identificable (PII) en texto multilingüe. Su objetivo es eliminar nombres, direcciones, correos electrónicos, teléfonos, tarjetas, IBAN y documentos de identidad nacionales antes de que el texto salga del dispositivo, reemplazándolos por marcadores de posición que permiten restaurar los valores originales en la respuesta de un LLM.

El modelo cubre 27 idiomas (principalmente europeos: búlgaro, checo, danés, alemán, griego, inglés, español, estonio, finés, francés, irlandés, croata, húngaro, islandés, italiano, lituano, letón, maltés, noruego, neerlandés, polaco, portugués, rumano, eslovaco, esloveno y sueco) y está diseñado para ejecutarse en el dispositivo (on-device) en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. Con 23 millones de parámetros y 25,1 MB de pesos, es una alternativa ligera a modelos mucho más grandes como GLiNER-PII (570M) o el filtro de privacidad de OpenAI (1,5B).

La relevancia actual radica en su enfoque de privacidad por diseño: permite usar LLMs en la nube sin exponer datos personales, combinando un clasificador neuronal para entidades no estructuradas con una capa de patrones para identificadores estructurados (emails, tarjetas, IBAN, etc.).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador de tokens neuronal (token classification) con capa de patrones para PII estructurada |
| Parámetros totales | 23M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 256 tokens con solapamiento de 64 tokens |
| Tipos de cuantización | No disponible (pesos de 25,1 MB; formato propietario `.antk` en Apple, WASM y binarios nativos en JS) |
| Idiomas soportados | 27: bg, cs, da, de, el, en, es, et, fi, fr, ga, hr, hu, is, it, lt, lv, mt, nb, nl, nn, pl, pt, ro, sk, sl, sv |
| Licencia | desert-ant-labs-source-available (licencia de código disponible, no open source estándar) |
| Formato de pesos | `.antk` (Core ML en Apple), WebAssembly, binarios nativos para linux-x64, linux-arm64 y darwin-arm64 |
| Librería | litert |
| Tamaño del repo | 0,2 GB |
| Versión de pesos | v0.4.3 |

## Arquitectura y entrenamiento

Redact combina dos componentes: un clasificador de tokens neuronal que detecta entidades no estructuradas (nombres, direcciones, organizaciones) y una capa de patrones determinista que captura identificadores estructurados como correos electrónicos, números de tarjeta, IBAN, números de routing, direcciones IP, URLs y documentos de identidad. El modelo detecta 20 etiquetas: `GIVEN_NAME`, `SURNAME`, `STREET_NAME`, `BUILDING_NUMBER`, `SECONDARY_ADDRESS`, `CITY`, `STATE`, `ZIP_CODE`, `EMAIL`, `PHONE`, `CREDIT_CARD`, `BANK_ACCOUNT`, `ROUTING_NUMBER`, `IP_ADDRESS`, `URL`, `GOVERNMENT_ID`, `PASSPORT`, `DRIVERS_LICENSE`, `TAX_ID` y `SSN`. Además, reconoce `ORG` (organización) pero no lo redacta por defecto, y marca `IMEI` mediante una comprobación de patrón con checksum de Luhn y proximidad de 32 caracteres a la palabra "IMEI".

El procesamiento de textos largos se realiza dividiendo el texto en ventanas de 256 tokens con un solapamiento de 64 tokens, de modo que una entidad en el borde de una ventana se recupera completa. El SDK aplica por defecto un umbral de confianza de 0,6 para las detecciones del modelo, mientras que las coincidencias de patrones estructurados siempre se aplican. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Detección y redacción de PII en 27 idiomas europeos, con 20 etiquetas de entidades.
- Reemplazo de entidades por marcadores de posición (p. ej. `[GIVEN_NAME_1]`, `[EMAIL_1]`) y restauración posterior de los valores originales en la respuesta de un LLM mediante `restore()`.
- Filtrado por categoría de etiqueta y ajuste del umbral de confianza mínimo (`minimumConfidence`).
- Capa de patrones para identificadores estructurados: emails, teléfonos, tarjetas de crédito, IBAN, números de routing, direcciones IP, URLs, documentos de identidad, pasaportes, permisos de conducir, TAX ID, SSN e IMEI.
- Reconocimiento de organizaciones (`ORG`) para evitar falsos positivos como apellidos, con opción de redactarlas.
- Ejecución on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador (WebAssembly) y Node (binarios nativos).
- SDKs en Swift, Kotlin y JavaScript/TypeScript.
- Descarga y caché automática de pesos desde Hugging Face en el primer uso.

## Casos de uso

- **Anonimización previa a LLM en la nube**: el modelo redacta nombres, emails, IBAN y documentos de identidad antes de enviar el texto a un LLM externo, y luego restaura los valores originales en la respuesta mediante `result.restore(reply)`. Es adecuado por su tamaño reducido (25,1 MB) y su capacidad de ejecutarse en el dispositivo sin enviar datos sensibles.
- **Cumplimiento de RGPD en aplicaciones móviles**: integrado como SDK en apps iOS/Android, filtra PII de textos de usuario antes de almacenarlos o transmitirlos, con soporte para 27 idiomas europeos y ejecución local que evita transferencias internacionales de datos.
- **Procesamiento de documentos en el navegador**: la build WebAssembly permite redactar formularios, chats o documentos directamente en el cliente sin backend, útil para aplicaciones web con requisitos estrictos de privacidad.
- **Preprocesado de datasets para entrenamiento**: antes de compartir o publicar corpus de texto, el modelo elimina PII de forma automática con alta precisión (99,6% según la comparativa del autor), reduciendo el riesgo de filtrar datos personales en datasets públicos.
- **Atención al cliente automatizada**: en pipelines de soporte que usan LLMs, Redact filtra los datos personales de los tickets antes de pasarlos al modelo, permitiendo mantener conversaciones multi-turno sin exponer información sensible.
- **Análisis de logs y telemetría**: la capa de patrones detecta IPs, emails, URLs e IMEI en logs de servidor, y el clasificador neuronal añade nombres y direcciones, permitiendo sanitizar trazas antes de enviarlas a sistemas de observabilidad.
- **Redacción en servidores Node**: el subpath `/native` con binarios precompilados para linux-x64, linux-arm64 y darwin-arm64 permite integrar Redact en APIs backend para sanitizar peticiones antes de reenviarlas a servicios de terceros.

## Benchmarks y rendimiento

El autor publica una comparativa con el mismo código de evaluación y las mismas filas, con cada sistema en su propio punto de operación. La recall es la proporción de datos personales enmascarados completamente (sin fugas), promediada macro sobre WikiANN, MultiNERD y un conjunto de PII estructurada con formato válido, en 24 idiomas de la UE. La precisión es la proporción de spans enmascarados que realmente eran datos personales.

| Sistema | Recall | Precisión | Tamaño | Parámetros |
|---|---:|---:|---:|---:|
| **redact** | **88,8** | **99,6** | **25,1 MB** | **23M** |
| GLiNER-PII | 91,1 | 90,4 | 2,3 GB | 570M |
| Rampart | 61,4 | 97,2 | 14,7 MB | 18,5M |
| OpenAI privacy filter | 60,2 | 93,5 | 3 GB | 1,5B |

Redact obtiene la precisión más alta (99,6) con un tamaño 92 veces menor que GLiNER-PII y 120 veces menor que el filtro de OpenAI, a costa de una recall ligeramente inferior a GLiNER-PII (88,8 frente a 91,1). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible explícitamente; con 25,1 MB de pesos y 23M de parámetros, la huella de memoria es mínima (del orden de decenas de MB incluyendo overhead del runtime).
- **GPU recomendadas**: no requiere GPU; está diseñado para ejecución on-device en CPU y aceleradores locales (Core ML en Apple, WebAssembly, binarios nativos).
- **Consumer GPU**: no aplica; cabe en cualquier dispositivo móvil, navegador o servidor sin GPU dedicada.
- **Opciones de despliegue**: SDKs oficiales en Swift (Core ML), Kotlin (Android) y JavaScript/TypeScript (WebAssembly en navegador, binarios nativos en Node para linux-x64, linux-arm64 y darwin-arm64). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Recall | Precisión | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| **redact** | 23M | 25,1 MB | 88,8 | 99,6 | desert-ant-labs-source-available | Hugging Face, SDKs Swift/Kotlin/JS |
| GLiNER-PII | 570M | 2,3 GB | 91,1 | 90,4 | no disponible | no disponible |
| Rampart | 18,5M | 14,7 MB | 61,4 | 97,2 | no disponible | no disponible |
| OpenAI privacy filter | 1,5B | 3 GB | 60,2 | 93,5 | no disponible | no disponible |

Redact se posiciona como la opción con mejor precisión y una recall competitiva con un tamaño muy reducido, lo que lo hace adecuado para despliegue on-device donde GLiNER-PII (2,3 GB) o el filtro de OpenAI (3 GB) resultan inviables. Rampart es ligeramente más pequeño (14,7 MB) pero con recall mucho menor (61,4). No se dispone de datos de licencia ni disponibilidad de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- **Licencia**: `desert-ant-labs-source-available` es una licencia de código disponible, no open source estándar; es necesario revisar los términos en https://license.desertant.com/ antes de uso comercial.
- **Recall no perfecta**: con 88,8 de recall, aproximadamente un 11% de los datos personales puede no enmascararse completamente, lo que supone un riesgo residual de fuga en aplicaciones con requisitos estrictos de privacidad.
- **Riesgo de alucinación en detección**: el clasificador neuronal puede producir falsos positivos o falsos negativos en nombres y direcciones, especialmente en idiomas con menor representación o en textos con formato atípico.
- **Ventana de contexto limitada**: el procesamiento en ventanas de 256 tokens con solapamiento de 64 puede perder entidades que crucen los límites de forma compleja, aunque el solapamiento mitiga este efecto.
- **Idiomas**: aunque cubre 27 idiomas europeos, no incluye idiomas fuera de ese conjunto (p. ej. árabe, chino, japonés, coreano, hindi), lo que limita su uso en entornos globales.
- **Dependencia de patrones**: los identificadores estructurados dependen de reglas de formato; variantes regionales no contempladas (formatos de teléfono, documentos de identidad o IBAN no estándar) podrían no detectarse.
- **Umbral de confianza por defecto**: el SDK descarta detecciones con confianza inferior a 0,6; ajustar este valor a la baja aumenta la recall pero también los falsos positivos.
- **Dependencia de descarga de pesos**: el SDK descarga los pesos desde Hugging Face en el primer uso, lo que requiere conectividad o un mecanismo de prefetch para entornos sin red.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/redact
- Pesos v0.4.3: https://huggingface.co/desert-ant-labs/redact/tree/v0.4.3
- Demo: https://desertant.com/models/redact/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación de requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Documentación de requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Documentación de requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descarga y caché de pesos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
