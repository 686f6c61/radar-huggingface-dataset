# desert-ant-labs/redact

## Resumen

Redact es un modelo de clasificación de tokens especializado en la detección y el enmascaramiento de información personal identificable (PII) que se ejecuta íntegramente en el dispositivo. Lo desarrolla Desert Ant Labs y se distribuye con un SDK multiplataforma que cubre iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. Su función principal es sustituir nombres, direcciones, correos electrónicos, teléfonos, tarjetas, IBAN e identificadores nacionales por marcadores de posición antes de que el texto salga del dispositivo, de modo que se pueda enviar el texto redactado a un LLM y restaurar después los valores originales en la respuesta.

El modelo combina dos capas: un clasificador de tokens de arquitectura BERT que detecta entidades de texto libre como nombres y direcciones, y una capa de patrones que captura identificadores estructurados como correos, tarjetas o IBAN. Con 23 millones de parámetros, ocupa 11,6 MB en formato 4 bits Core ML en plataformas Apple y 24,5 MB en int8 LiteRT para el resto de plataformas. Cubre 27 idiomas, en su mayoría lenguas europeas.

Su relevancia actual radica en la combinación de tamaño reducido, cobertura multilingüe amplia y ejecución local sin dependencia de servicios en la nube, lo que lo hace adecuado para aplicaciones que manejan datos personales bajo marcos regulatorios estrictos como el RGPD. El repositorio acumula más de 15.000 descargas y la versión de pesos publicada es v0.4.2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) para clasificación de tokens, más capa de patrones para PII estructurada |
| Parámetros totales | 23M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 256 tokens con solapamiento de 64 tokens en el SDK |
| Tipos de cuantización | 4 bits (Core ML), int8 (LiteRT) |
| Idiomas soportados | 27: bg, cs, da, de, el, en, es, et, fi, fr, ga, hr, hu, is, it, lt, lv, mt, nb, nl, nn, pl, pt, ro, sk, sl, sv |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | Core ML, LiteRT (TFLite) |
| Etiquetas detectadas | 20: GIVEN_NAME, SURNAME, STREET_NAME, BUILDING_NUMBER, SECONDARY_ADDRESS, CITY, STATE, ZIP_CODE, EMAIL, PHONE, CREDIT_CARD, BANK_ACCOUNT, ROUTING_NUMBER, IP_ADDRESS, URL, GOVERNMENT_ID, PASSPORT, DRIVERS_LICENSE, TAX_ID, SSN |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens basado en BERT con 23 millones de parámetros, optimizado para inferencia en el dispositivo. La detección se reparte entre dos componentes: el clasificador neuronal identifica entidades de texto libre como nombres propios, apellidos y direcciones, mientras que una capa de patrones determinista captura identificadores estructurados como correos electrónicos, números de tarjeta, IBAN, direcciones IP y URLs. Esta separación permite que los formatos estructurados se detecten con alta precisión sin depender del modelo neuronal.

El SDK gestiona textos largos dividiéndolos en ventanas de 256 tokens con un solapamiento de 64 tokens, de forma que una entidad situada en el borde de una ventana se reconstruye completa. El umbral de confianza por defecto es 0,6 para las detecciones del modelo, mientras que las coincidencias de patrones estructurados se aplican siempre. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o ajuste fino supervisado. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Detección y enmascaramiento de PII en 27 idiomas europeos, con sustitución por marcadores de posición numerados (por ejemplo, `[GIVEN_NAME_1]`, `[EMAIL_1]`).
- Restauración de los valores originales en la respuesta de un LLM mediante el método `restore`, lo que permite enviar texto redactado a un modelo remoto y recuperar los datos reales en la salida.
- Detección de 20 etiquetas de PII, incluidas categorías estructuradas (correo, teléfono, tarjeta, IBAN, IP, URL) y de texto libre (nombres, apellidos, direcciones).
- Etiqueta `ORG` para reconocer organizaciones y evitar que se confundan con apellidos; no se redacta por defecto salvo que se incluya explícitamente en las opciones.
- Detección de `IMEI` mediante comprobación de patrón con validación de checksum Luhn y proximidad a la palabra "IMEI".
- Filtrado por categoría de etiqueta y ajuste del umbral mínimo de confianza por parte de la aplicación.
- Ejecución local en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node, con SDK en Swift, Kotlin y JavaScript/TypeScript.
- Descarga y caché automática de pesos desde Hugging Face en el primer uso, con opción de precarga o empaquetado con la aplicación.

## Casos de uso

- Atención al cliente con LLM externo: la aplicación redacta nombres, correos y teléfonos del mensaje del usuario antes de enviarlo a un modelo remoto, y restaura los valores originales en la respuesta para mantener la coherencia de la conversación.
- Cumplimiento del RGPD en aplicaciones móviles: el SDK procesa el texto en el propio dispositivo, de modo que los datos personales no abandonan el terminal antes de la seudonimización, lo que reduce la superficie de exposición regulatoria.
- Procesamiento de documentos en escritorio: integración en herramientas de Linux o Windows que redactan contratos o formularios antes de enviarlos a servicios de análisis o almacenamiento en la nube.
- Enmascaramiento en pipelines de datos: uso en Node o en el navegador para limpiar registros y textos antes de incorporarlos a un almacén analítico o a un conjunto de entrenamiento.
- Aplicaciones de mensajería y correo: filtrado en tiempo real de correos, IBAN y números de tarjeta en el cliente antes de que el texto se transmita o se registre.
- Transcripción y notas de voz: redacción de nombres y direcciones en transcripciones generadas localmente antes de sincronizarlas con servidores externos.
- Formularios y onboarding financiero: detección de IBAN, números de tarjeta y documentos de identidad en la entrada del usuario para validar y enmascarar antes del envío.

## Benchmarks y rendimiento

La model card publica una comparativa con otros sistemas de detección de PII, evaluados con el mismo código y las mismas filas. El recall se calcula como media macro sobre WikiANN, MultiNERD y un conjunto de PII estructurada con formato válido, en 24 lenguas de la UE; la precisión se mide sobre el conjunto estructurado.

| Sistema | Recall | Precisión | Tamaño | Parámetros |
|---|---:|---:|---:|---:|
| redact | 88,8 | 99,6 | 11,6 MB | 23M |
| GLiNER-PII | 91,1 | 90,4 | 2,3 GB | 570M |
| Rampart | 61,4 | 97,2 | 14,7 MB | 18,5M |
| OpenAI privacy filter | 60,2 | 93,5 | 3 GB | 1,5B |

Redact obtiene un recall ligeramente inferior al de GLiNER-PII (88,8 frente a 91,1) pero una precisión muy superior (99,6 frente a 90,4) con un tamaño dos órdenes de magnitud menor. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- El modelo está diseñado para inferencia en el dispositivo y no requiere GPU dedicada: funciona en CPU en todas las plataformas soportadas.
- Tamaño de pesos: 11,6 MB en 4 bits Core ML (Apple) y 24,5 MB en int8 LiteRT (Android, Linux, Windows, Node, navegador).
- Cabe holgadamente en cualquier dispositivo de consumo, incluidos móviles y navegadores, sin necesidad de GPU.
- Despliegue mediante el SDK oficial de Desert Ant Labs en Swift, Kotlin y JavaScript/TypeScript; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- La latencia y el throughput no se especifican en la información disponible; el procesamiento por ventanas de 256 tokens con solapamiento de 64 condiciona el coste en textos largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Recall | Precisión | Licencia | Ejecución local |
|---|---|---:|---:|---:|---|---|
| redact | 23M | 11,6 MB | 88,8 | 99,6 | source-available | Sí |
| GLiNER-PII | 570M | 2,3 GB | 91,1 | 90,4 | no disponible | Sí, pero con más recursos |
| Rampart | 18,5M | 14,7 MB | 61,4 | 97,2 | no disponible | Sí |
| OpenAI privacy filter | 1,5B | 3 GB | 60,2 | 93,5 | no disponible | No especificado |

Redact se posiciona como la opción de menor tamaño con la precisión más alta de la comparativa, a costa de un recall algo inferior al de GLiNER-PII. Frente a Rampart y al filtro de OpenAI, mejora el recall de forma notable con un tamaño comparable o muy inferior.

## Limitaciones y advertencias

- El recall del 88,8 % implica que aproximadamente una de cada nueve entidades de PII podría no enmascararse por completo; en entornos de alto riesgo conviene combinar con revisiones adicionales.
- La licencia es source-available, no open source: el uso comercial está sujeto a los términos de desert-ant-labs-source-available, que deben revisarse antes de integrar el modelo en productos.
- El modelo no redacta organizaciones (`ORG`) por defecto, lo que puede ser insuficiente si la política de privacidad exige tratar nombres de empresas como datos sensibles.
- La cobertura lingüística se limita a 27 lenguas europeas; no se soportan otros idiomas ni se especifica el comportamiento fuera de ese conjunto.
- El procesamiento por ventanas de 256 tokens puede afectar a la detección de entidades que crucen los límites, aunque el solapamiento de 64 tokens mitiga el problema.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni evaluación de robustez frente a texto adversario.
- El umbral de confianza por defecto (0,6) puede requerir ajuste según el dominio; las coincidencias de patrones estructurados se aplican siempre y no son configurables.
- La model card no documenta latencia ni throughput, por lo que el rendimiento en producción debe medirse en el dispositivo objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/redact
- Pesos v0.4.2: https://huggingface.co/desert-ant-labs/redact/tree/v0.4.2
- Demo: https://desertant.com/models/redact/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Licencia: https://license.desertant.com/
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript y TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y caché de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
