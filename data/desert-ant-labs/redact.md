# desert-ant-labs/redact

## Resumen

Redact es un modelo de clasificación de tokens (token classification) especializado en la detección y el redactado de información personal identificable (PII) que se ejecuta íntegramente en el dispositivo. Lo desarrolla desert-ant-labs y está pensado para eliminar nombres, direcciones, correos, teléfonos, tarjetas, IBAN y documentos de identidad nacionales del texto antes de que este abandone el dispositivo del usuario. La propuesta central es la privacidad por diseño: el texto sensible nunca sale del terminal, y el texto redactado puede enviarse a un LLM externo con marcadores de posición para después restaurar los valores originales en la respuesta.

El modelo combina dos capas: un clasificador de tokens de tipo BERT que detecta entidades no estructuradas (nombres, apellidos, direcciones) y una capa de patrones que captura identificadores estructurados (correos, tarjetas, IBAN, IP, URL). Cubre 27 idiomas europeos y se distribuye en formatos compactos: 11,6 MB en Core ML a 4 bits para plataformas Apple y 24,5 MB en LiteRT int8 para Android, Linux, Windows, Node y navegador. Su tamaño reducido (23M de parámetros) y su licencia source-available lo sitúan como una alternativa ligera a filtros de PII basados en modelos mucho mayores.

La relevancia actual viene de la presión regulatoria (RGPD, minimización de datos) y de la adopción de LLM en flujos con datos personales. Redact permite anonimizar en el borde antes de cualquier llamada a un servicio en la nube, con una latencia propia de un modelo on-device y sin depender de conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT para clasificacion de tokens, con capa de patrones para identificadores estructurados |
| Parametros totales | 23M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 256 tokens con solapamiento de 64 tokens; el SDK trocea texto largo |
| Tipos de cuantizacion | 4 bits (Core ML) e int8 (LiteRT) |
| Idiomas soportados | 27: bg, cs, da, de, el, en, es, et, fi, fr, ga, hr, hu, is, it, lt, lv, mt, nb, nl, nn, pl, pt, ro, sk, sl, sv |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | Core ML (.mlmodelc) y LiteRT/TFLite (.tflite) |
| Etiquetas detectadas | 20: GIVEN_NAME, SURNAME, STREET_NAME, BUILDING_NUMBER, SECONDARY_ADDRESS, CITY, STATE, ZIP_CODE, EMAIL, PHONE, CREDIT_CARD, BANK_ACCOUNT, ROUTING_NUMBER, IP_ADDRESS, URL, GOVERNMENT_ID, PASSPORT, DRIVERS_LICENSE, TAX_ID, SSN (mas ORG e IMEI como marcas auxiliares) |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

Redact es un clasificador de tokens basado en BERT con 23M de parámetros, complementado por una capa determinista de expresiones regulares y validaciones (por ejemplo, checksum de Luhn para tarjetas e IMEI) que se encarga de los identificadores estructurados. Esta división permite que el modelo neuronal se concentre en entidades ambiguas como nombres y direcciones, mientras que los formatos fijos se detectan con alta precisión sin coste de cómputo neuronal.

El SDK aplica el modelo sobre ventanas de 256 tokens con solapamiento de 64, de modo que una entidad que cae en el borde de una ventana se reconstruye completa. Por defecto descarta detecciones con confianza inferior a 0,6, mientras que las coincidencias de patrones estructurados se aplican siempre. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO; esa información no está disponible. La evaluación publicada se realizó con el mismo código de puntuación sobre WikiANN, MultiNERD y un conjunto de PII estructurada con formato válido.

## Capacidades

- Detección y redactado de PII en 27 idiomas europeos, sustituyendo cada entidad por un marcador numerado (`[GIVEN_NAME_1]`, `[EMAIL_1]`, etc.).
- Restauración de los valores originales en la respuesta de un LLM mediante `result.restore(reply)`, lo que permite el patrón de anonimizar, procesar en la nube y rehidratar.
- Clasificación de 20 etiquetas de PII, incluidas categorías financieras (tarjeta, IBAN, routing number), identificadores gubernamentales (pasaporte, permiso de conducir, SSN, tax ID) y datos de contacto y dirección.
- Detección de organizaciones (ORG) que evita confundir empresas con apellidos; no se redacta por defecto y debe activarse explícitamente.
- Marcado de IMEI mediante validación de checksum Luhn y proximidad léxica a la palabra "IMEI".
- Filtrado por categoría y umbral de confianza configurable (`minimumConfidence`, `labels`).
- Ejecución totalmente on-device, sin envío de texto a servidores, en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Integración mediante SDK nativos en Swift, Kotlin y JavaScript/TypeScript, con descarga y caché de pesos desde Hugging Face.
- No es un modelo generativo: no produce texto libre ni razonamiento, solo etiquetado y sustitución de entidades.

## Casos de uso

- Anonimización previa a llamadas a LLM en la nube: el SDK redacta el prompt en el dispositivo, se envía el texto con marcadores a un modelo externo y se rehidrata la respuesta con `restore`, cumpliendo minimización de datos del RGPD sin exponer PII al proveedor.
- Cumplimiento y auditoría de registros: procesar logs, tickets de soporte o transcripciones antes de almacenarlos o exportarlos, sustituyendo correos, teléfonos e identificadores fiscales por marcadores consistentes.
- Atención al cliente en apps móviles: redactar el texto del usuario en el propio terminal antes de enviarlo a un backend o a un modelo de resumen, reduciendo la superficie de exposición de datos personales.
- Procesamiento de documentos financieros: detección de IBAN, números de tarjeta y routing numbers con validación de checksum, útil en apps de banca o contabilidad que necesitan enmascarar extractos antes de compartirlos.
- Redacción en el navegador para herramientas de productividad: la versión JavaScript con LiteRT permite enmascarar PII en formularios o editores web sin backend, con el modelo cargado en el cliente.
- Sanitización de datasets para investigación: filtrar nombres y direcciones de corpus multilingües (27 idiomas) antes de publicarlos o entrenar modelos, con un modelo de 23M que cabe en pipelines ligeros.
- Aplicaciones de salud o legal en iOS/Android: el tamaño de 11,6 MB en Core ML permite integrar la redacción en apps móviles con recursos limitados y sin conexión.

## Benchmarks y rendimiento

La model card publica una comparativa con el mismo código de puntuación y las mismas filas para todos los sistemas, cada uno en su punto de operación. La recall es la proporción de datos personales enmascarados por completo (sin fuga) y se promedia de forma macro sobre WikiANN, MultiNERD y un conjunto de PII estructurada con formato válido.

| Sistema | Recall | Precision | Tamano | Parametros |
|---|---:|---:|---:|---:|
| redact | 88,8 | 99,6 | 11,6 MB | 23M |
| GLiNER-PII | 91,1 | 90,4 | 2,3 GB | 570M |
| Rampart | 61,4 | 97,2 | 14,7 MB | 18,5M |
| OpenAI privacy filter | 60,2 | 93,5 | 3 GB | 1,5B |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no es un modelo generativo. Tampoco se detallan latencias ni throughput medidos.

## Requisitos de hardware

- Inferencia en CPU o NPU del dispositivo; no requiere GPU dedicada. El modelo pesa 11,6 MB en Core ML 4 bits y 24,5 MB en LiteRT int8.
- Plataformas Apple: ejecución vía Core ML en iPhone, iPad, Mac, Apple TV y Vision Pro.
- Android, Linux, Windows, Node y navegador: ejecución vía LiteRT/TFLite (incluido LiteRT.js en el navegador).
- Cabe holgadamente en cualquier GPU de consumo, pero su diseño es on-device: no está pensado para despliegue en servidores con vLLM, TGI o llama.cpp, que no soportan este formato de clasificación.
- Despliegue mediante los SDK oficiales `ai.desertant:redact` (Kotlin), el paquete Swift `Redact` y `@desert-ant-labs/redact` (JavaScript/Node).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Recall | Precision | Licencia | Despliegue |
|---|---|---:|---:|---:|---|---|
| redact | 23M | 11,6 MB | 88,8 | 99,6 | Source-available | On-device (Core ML, LiteRT) |
| GLiNER-PII | 570M | 2,3 GB | 91,1 | 90,4 | No disponible | Servidor/GPU |
| Rampart | 18,5M | 14,7 MB | 61,4 | 97,2 | No disponible | On-device |
| OpenAI privacy filter | 1,5B | 3 GB | 60,2 | 93,5 | No disponible | Servidor/GPU |

Redact destaca por su relación tamaño/precisión: con 23M de parámetros alcanza una precisión de 99,6, muy por encima de GLiNER-PII (90,4) con 25 veces menos parámetros, a costa de una recall ligeramente inferior (88,8 frente a 91,1). Frente a Rampart y al filtro de OpenAI, mejora la recall de forma notable con un tamaño comparable o mucho menor.

## Limitaciones y advertencias

- La licencia es source-available (`desert-ant-labs-source-available`), no open source; es imprescindible revisar los términos en https://license.desertant.com/ antes de uso comercial.
- La recall de 88,8 implica que aproximadamente un 11 % del PII puede no enmascararse por completo; no debe tratarse como garantía absoluta de anonimización en contextos de alto riesgo.
- El umbral de confianza por defecto (0,6) puede descartar detecciones correctas de baja confianza; conviene ajustarlo según el caso de uso.
- El procesamiento por ventanas de 256 tokens con solapamiento de 64 puede fallar en entidades muy largas o en textos con formato atípico.
- La cobertura lingüística se limita a 27 idiomas europeos; otros idiomas no están soportados.
- ORG no se redacta por defecto y debe activarse explícitamente; las organizaciones no se consideran personas físicas.
- La detección de IMEI depende de un patrón heurístico (Luhn y proximidad a la palabra "IMEI"), no del modelo neuronal.
- No se han publicado detalles sobre sesgos del dataset de entrenamiento ni sobre tasas de alucinación o falsos positivos por dominio.
- El SDK descarga los pesos desde Hugging Face en el primer uso, lo que requiere conectividad salvo que se empaqueten con la aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/redact
- Pesos v0.4.2: https://huggingface.co/desert-ant-labs/redact/tree/v0.4.2
- Demo en vivo (Space): https://huggingface.co/spaces/desert-ant-labs/redact-demo
- Demo oficial: https://desertant.com/models/redact/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Licencia: https://license.desertant.com/
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y caché de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
