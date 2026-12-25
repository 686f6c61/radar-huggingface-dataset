# desert-ant-labs/redact

## Resumen

Redact es un modelo de clasificación de tokens para detección y redacción de datos personales (PII) que funciona íntegramente en el dispositivo. Lo desarrolla Desert Ant Labs y se publica en Hugging Face como `desert-ant-labs/redact`, con SDK propios para Swift, Kotlin y JavaScript/TypeScript (incluido Node y navegador) orientados a iOS, macOS, tvOS, visionOS, Android, Linux, Windows y entornos Node.

El modelo resuelve un problema concreto de privacidad: eliminar nombres, direcciones, correos, teléfonos, tarjetas, IBAN e identificadores nacionales del texto antes de que salga del dispositivo. Combina un clasificador neuronal de tokens (que detecta nombres y direcciones) con una capa de patrones para identificadores estructurados, y sustituye cada entidad por un placeholder reversible, de modo que la respuesta de un LLM puede rehidratarse con los valores originales.

Es relevante por su relación rendimiento/tamaño: el SDK descarga 25,1 MB de pesos correspondientes a un modelo de 23M de parámetros, cubre 27 idiomas y, según la comparativa publicada por el autor, obtiene 88,8 de recall y 99,6 de precisión frente a sistemas de 570M y 1,5B de parámetros. La versión de pesos indicada es v0.4.3 y la licencia es *source-available* de Desert Ant Labs.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador de tokens neuronal (token-classification) combinado con una capa de reglas/patrones para identificadores estructurados |
| Parámetros totales | 23M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto generativo; la inferencia procesa el texto en ventanas de 256 tokens con solapamiento de 64 tokens |
| Tipos de cuantización | No disponible; distribución en Core ML / Ant Kernels (WebAssembly y nativo) |
| Idiomas soportados | 27: bg, cs, da, de, el, en, es, et, fi, fr, ga, hr, hu, is, it, lt, lv, mt, nb, nl, nn, pl, pt, ro, sk, sl, sv |
| Licencia | desert-ant-labs-source-available (licencia «other», enlace: https://license.desertant.com/) |
| Formato de pesos | `ant/redact.antk` (Core ML en Apple; Ant Kernels en WebAssembly/nativo); tamaño de descarga 25,1 MB, repositorio 0,2 GB |

## Arquitectura y entrenamiento

La model card describe un sistema híbrido de dos capas: un clasificador de tokens neuronal que identifica entidades como nombres y direcciones, y una capa de patrones que captura identificadores estructurados (correos, tarjetas, IBAN, números de ruteo, IP, URL, etc.). El modelo devuelve por cada entidad una etiqueta, el texto original, el placeholder asignado y una puntuación de confianza. La inferencia se realiza en ventanas de 256 tokens con solapamiento de 64 para que una entidad situada en el borde de una ventana no quede partida. Por defecto se descartan las detecciones del modelo con confianza inferior a 0,6, aunque las coincidencias de patrones estructurados siempre se aplican.

El sistema cubre 20 etiquetas: `GIVEN_NAME`, `SURNAME`, `STREET_NAME`, `BUILDING_NUMBER`, `SECONDARY_ADDRESS`, `CITY`, `STATE`, `ZIP_CODE`, `EMAIL`, `PHONE`, `CREDIT_CARD`, `BANK_ACCOUNT`, `ROUTING_NUMBER`, `IP_ADDRESS`, `URL`, `GOVERNMENT_ID`, `PASSPORT`, `DRIVERS_LICENSE`, `TAX_ID` y `SSN`. Además detecta `ORG` (organización o empresa), que reconoce para no etiquetar nombres de empresas como apellidos, pero no redacta por defecto salvo que se incluya explícitamente en la opción `labels`. También marca `IMEI` mediante comprobación de patrón: solo activa un número de 15 dígitos si supera el checksum de Luhn y aparece a menos de 32 caracteres de la palabra «IMEI».

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO. La evaluación publicada se realizó sobre WikiANN, MultiNERD y un conjunto de PII estructurado con formatos válidos, en 24 idiomas de la UE.

## Capacidades

- Detección y redacción de 20 tipos de PII en 27 idiomas europeos.
- Redacción reversible: cada entidad se sustituye por un placeholder indexado (`[GIVEN_NAME_1]`, `[EMAIL_1]`, etc.) y el método `restore` reinserta los valores originales en la respuesta de un LLM.
- Filtrado por categoría (`labels`) y umbral de confianza configurable (`minimumConfidence`, por defecto 0,6).
- Detección de organizaciones (`ORG`) para evitar falsos positivos con nombres de empresa, con opción de redactarlas.
- Detección de `IMEI` mediante patrón con verificación de Luhn y proximidad a la palabra clave.
- Procesamiento local en el dispositivo sin envío de datos a la nube, con pesos descargados de Hugging Face y cacheados.
- Ejecución multiplataforma: Core ML en plataformas Apple, WebAssembly en navegador, binarios nativos para Node en linux-x64, linux-arm64 y darwin-arm64.
- Biblioteca de inferencia: `desert-ant`. Pipeline: `token-classification`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes: es un modelo exclusivamente de etiquetado de tokens.

## Casos de uso

- **Enmascarado previo a llamadas a LLM en aplicaciones móviles**: la app redacta el prompt en el dispositivo, envía el texto con placeholders al modelo remoto y rehidrata la respuesta con `restore`, de modo que los datos personales nunca salen del teléfono.
- **Atención al cliente automatizada**: los tickets y conversaciones se filtran de nombres, correos y teléfonos antes de almacenarse o pasarse a un sistema de terceros, procesando textos largos en ventanas de 256 tokens con solapamiento de 64.
- **Cumplimiento de RGPD en pipelines de datos**: redacción en lotes de documentos antes de la ingestión en un almacén analítico, con filtrado selectivo por categoría (por ejemplo, solo `EMAIL`, `PHONE` y `CREDIT_CARD` mediante la opción `labels`).
- **Registro y telemetría de aplicaciones**: redacción de logs y trazas en el cliente o en el servidor Node (subruta `/native`) para eliminar correos, IP, tarjetas e identificadores nacionales antes de enviarlos a un colector central.
- **Formularios financieros y de onboarding**: detección de IBAN, número de ruta, tarjeta, SSN, NIF y pasaporte con la capa de patrones para validar y enmascarar documentos antes de su revisión manual.
- **Navegador y extensiones**: la build WebAssembly permite enmascarar texto introducido por el usuario en formularios o editores web sin enviar contenido a servidores.
- **Preprocesado de datasets para investigación**: anonimización de corpus multilingües en 27 idiomas antes de compartir conjuntos de evaluación o entrenamiento con terceros.

## Benchmarks y rendimiento

La model card publica una comparativa de detección de PII evaluada con el mismo código y las mismas filas; cada sistema funciona en su propio punto de operación. El recall se macro-promedia sobre WikiANN, MultiNERD y un conjunto de PII estructurado con formatos válidos en 24 idiomas de la UE, y mide la proporción de datos personales enmascarados íntegramente.

| Sistema | Recall | Precisión | Tamaño | Parámetros |
|---|---:|---:|---:|---:|
| redact | 88,8 | 99,6 | 25,1 MB | 23M |
| GLiNER-PII | 91,1 | 90,4 | 2,3 GB | 570M |
| Rampart | 61,4 | 97,2 | 14,7 MB | 18,5M |
| OpenAI privacy filter | 60,2 | 93,5 | 3 GB | 1,5B |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos ocupan 25,1 MB, por lo que la inferencia cabe con holgura en cualquier acelerador o en CPU.
- Plataformas compatibles: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- En Apple se ejecuta mediante Core ML a partir de `ant/redact.antk`; en navegador mediante Ant Kernels en WebAssembly; en Node mediante binarios nativos precompilados para linux-x64, linux-arm64 y darwin-arm64.
- No se especifican GPU recomendadas ni umbrales de VRAM porque el despliegue previsto es *on-device*, no en servidor GPU.
- No se publican cifras de latencia ni throughput. Los parámetros operativos conocidos son el tamaño de ventana de 256 tokens con solapamiento de 64 y el umbral de confianza por defecto de 0,6.

## Comparativa con modelos similares

| Modelo | Parámetros | Recall | Precisión | Tamaño | Licencia | Notas |
|---|---:|---:|---:|---:|---|---|
| redact | 23M | 88,8 | 99,6 | 25,1 MB | Source-available (Desert Ant Labs) | 27 idiomas, 20 etiquetas, ejecución on-device con SDK Swift/Kotlin/JS |
| GLiNER-PII | 570M | 91,1 | 90,4 | 2,3 GB | No disponible en la información | Mayor recall, peor precisión y ~90× más tamaño |
| Rampart | 18,5M | 61,4 | 97,2 | 14,7 MB | No disponible en la información | Similar en tamaño, mucho menor recall |
| OpenAI privacy filter | 1,5B | 60,2 | 93,5 | 3 GB | No disponible en la información | ~65× más parámetros, menor recall |

## Limitaciones y advertencias

- La capa de patrones para datos estructurados (correos, tarjetas, etc.) siempre se aplica y puede producir falsos positivos en cadenas que coincidan con el patrón sin ser PII real.
- El recall de 88,8 implica que una fracción relevante de datos personales no se enmascara por completo; el autor lo evalúa como «enmascarado íntegro» frente a fugas parciales.
- El umbral mínimo de confianza por defecto (0,6) puede descartar detecciones válidas con baja confianza; en entornos de alta exigencia conviene bajarlo y revisar el aumento de falsos positivos.
- `ORG` no se redacta por defecto; si el requisito de cumplimiento exige anonimizar también organizaciones, hay que pasar esa etiqueta explícitamente.
- El procesado de textos largos se hace en ventanas de 256 tokens con solapamiento de 64; no hay un mecanismo de contexto global más allá de la agregación por ventanas.
- La licencia es *source-available* de Desert Ant Labs con condiciones en https://license.desertant.com/; no es una licencia open source estándar (MIT/Apache) y hay que revisar las restricciones de uso comercial y redistribución antes de producción.
- El autor avisa de que la model card se genera desde el repositorio `desert-ant-core`; los cambios en la documentación de Hugging Face pueden sobrescribirse.
- La comparativa de benchmarks está generada por el propio autor; conviene reproducirla con datos propios antes de usar las cifras como garantía contractual.
- No se documentan sesgos por idioma ni evaluaciones por nacionalidad o género; el sistema cubre 27 idiomas, todos europeos, y no ofrece cobertura de otros alfabetos o idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/redact
- Pesos v0.4.3: https://huggingface.co/desert-ant-labs/redact/tree/v0.4.3
- Demo: https://desertant.com/models/redact/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript y TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y caché del modelo: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
- Documentación de origen de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core (ruta `docs/models/redact.md`)
