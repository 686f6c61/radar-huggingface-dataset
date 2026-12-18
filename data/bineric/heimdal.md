# bineric/Heimdal

## Resumen

Heimdal es un modelo de deteccion y pseudonimizacion de datos personales (PII) desarrollado por Bineric, disenado para actuar como filtro de privacidad entre el usuario y cualquier LLM. Su funcion es identificar informacion personal en texto (nombres, tarjetas, telefonos, identificadores nacionales, direcciones, secretos) y sustituirla por marcadores tipo `[PERSON_1]`, `[CARD_1]`, manteniendo un mapeo que permite restaurar los valores originales en la respuesta del modelo, incluso durante el streaming.

El modelo se ofrece exclusivamente como API gestionada: los pesos no se publican y no hay archivos descargables en el repositorio de Hugging Face. Cubre 25 idiomas europeos, reconoce formatos de identificacion nacional especificos de cada pais (DNI, NIF, PESEL, BSN, CNP, codice fiscale, etc.) y procesa documentos PDF, Word, PowerPoint, Excel y OpenDocument. Su propuesta de valor es cumplir requisitos de RGPD antes de enviar datos a modelos de terceros.

La relevancia actual reside en la presion regulatoria europea sobre tratamiento de datos personales en pipelines de IA generativa: Heimdal permite anonimizar en origen sin cambiar de proveedor de LLM, con un precio de 1,00 USD por millon de caracteres y restauracion gratuita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tarea: token-classification) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo API) |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, nb, nn, pl, pt, ro, sr, sk, sl, es, sv |
| Licencia | bineric-terms (licencia propietaria; enlace: https://bineric.com/legal/terms-of-use) |
| Formato de pesos | no disponible (los pesos no se distribuyen; acceso solo via API) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de transformer, numero de capas, dimensiones, mecanismo de atencion) ni sobre el proceso de entrenamiento (volumen de tokens, composicion del dataset, uso de RLHF/DPO o fine-tuning supervisado). La unica informacion tecnica disponible es la tarea declarada en la model card: `token-classification`, lo que indica un modelo de etiquetado de tokens orientado a deteccion de entidades nombradas (NER) aplicado a PII.

Tampoco se detallan innovaciones tecnicas como decodificacion especulativa, atencion lineal o tecnicas de compresion. El aspecto diferencial documentado es de producto, no de arquitectura: el procesamiento se realiza en la UE, los textos, valores y mapeos no se almacenan ni registran, y el sistema falla de forma segura (si un texto no puede enmascararse, devuelve error en lugar del texto sin enmascarar).

## Capacidades

- Deteccion y pseudonimizacion de PII en texto: nombres de persona, tarjetas de credito, telefonos, direcciones, correos electronicos, cuentas bancarias/IBAN, fechas de nacimiento, secretos (contrasenas) e identificadores nacionales.
- Reconocimiento de formatos de identificacion nacional por pais: DNI espanol, NIF portugues, PESEL polaco, BSN neerlandes, CNP rumano, codice fiscale italiano, numero de seguridad social frances, Steuer-ID aleman, AMKA griego, personnummer sueco, henkilotunnus finlandes, rodne cislo checo, entre otros.
- Restauracion del mapeo en la respuesta del LLM, incluido el modo streaming (reinsercion de valores reales mientras llega la respuesta).
- Soporte multilingue en 25 idiomas europeos, con deteccion adaptada al idioma del texto.
- Procesamiento de documentos: PDF con capa de texto, Word, PowerPoint, Excel, OpenDocument y archivos de texto.
- Independiente del LLM: funciona delante de OpenAI, Azure, Anthropic, Gemini, Mistral, modelos abiertos o modelos propios.
- Modo fail-safe: ante un fallo de enmascaramiento devuelve error, nunca el texto sin anonimizar.
- Orientado a guardrail de privacidad y cumplimiento RGPD.

## Casos de uso

- Atencion al cliente automatizada: antes de reenviar el mensaje del usuario a un LLM de terceros, Heimdal sustituye nombres, tarjetas y telefonos por marcadores; la respuesta del modelo se restaura con el mapeo para que el cliente reciba sus datos reales. Reduce la exposicion de PII a proveedores externos sin cambiar de LLM.
- Cumplimiento RGPD en pipelines de IA generativa: permite documentar y garantizar que los datos personales no salen de la jurisdiccion europea ni se envian en claro al modelo, con procesamiento en la UE y sin almacenamiento ni registro de textos, valores ni mapeos.
- Procesamiento de documentos empresariales: extraccion y anonimizacion de PDF con capa de texto, Word, PowerPoint, Excel y OpenDocument antes de enviarlos a un modelo para resumen, clasificacion o analisis, manteniendo la posibilidad de reidentificar la salida.
- Soporte tecnico con credenciales: deteccion de secretos como contrasenas (ejemplo documentado: `[SECRET_1]`) en mensajes de usuarios que reportan problemas de acceso, evitando que credenciales lleguen al LLM.
- Analisis de reclamaciones y tickets multilingues: con 25 idiomas europeos y reconocimiento de identificadores nacionales por pais, un mismo flujo puede atender reclamaciones en espanol, aleman, frances, polaco, griego, etc., sin reglas manuales por idioma.
- Integracion como guardrail en aplicaciones de agentes: envolver las llamadas a herramientas o al modelo para que cualquier texto que cruce la frontera usuario-LLM pase por Heimdal, con restauracion en streaming para mantener la experiencia de respuesta en tiempo real.
- Auditoria de datos antes de entrenamiento o evaluacion: anonimizar corpus de documentos internos para compartirlos con equipos o proveedores externos sin exponer PII.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo no se distribuye en pesos; la inferencia se realiza en la infraestructura de Bineric via API).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica, al ser un servicio API-only.
- Opciones de despliegue: exclusivamente la API de Bineric (https://bineric.com/heimdal); no hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni despliegue local.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Precio del servicio: 1,00 USD por millon de caracteres (aproximadamente 0,006 USD para un documento de 1.000 palabras); la restauracion es gratuita.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Idiomas | Enfoque | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Bineric Heimdal | API gestionada | 25 europeos | PII detection y pseudonimizacion con restauracion | bineric-terms (propietaria) | No (solo API) |
| Modelos NER genericos tipo spaCy / GLiNER | Libreria local | Variable | NER general, requiere adaptacion a PII | MIT / Apache 2.0 (segun modelo) | Si |
| Microsoft Presidio | Framework open source | Multiples | Deteccion de PII con reglas + NER | MIT | Si (framework, usa modelos NER) |

Nota: la comparativa se basa en categorias conocidas de herramientas de deteccion de PII; no se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada para cuantificar diferencias de precision o recall.

## Limitaciones y advertencias

- Los pesos no se publican: no es posible auditar el modelo, ejecutarlo en local ni integrarlo en entornos sin salida a Internet hacia la API de Bineric.
- Dependencia de un proveedor unico: la disponibilidad del servicio, los precios y las condiciones de licencia (bineric-terms) estan controlados por Bineric.
- Licencia propietaria: el uso comercial esta sujeto a los terminos de uso en https://bineric.com/legal/terms-of-use; deben revisarse antes de integrarlo en produccion.
- No se han publicado metricas de precision, recall ni F1 sobre deteccion de PII, por lo que el rendimiento real en dominios especificos no puede verificarse con datos publicos.
- Riesgo de falsos negativos: al ser un filtro de privacidad, cualquier PII no detectada se filtraria al LLM; el modo fail-safe cubre errores de proceso, pero no garantiza deteccion perfecta.
- Cobertura documental limitada a PDF con capa de texto (no OCR de PDF escaneado), Word, PowerPoint, Excel, OpenDocument y texto plano.
- Cobertura linguistica limitada a 25 idiomas europeos; otros idiomas no estan soportados segun la model card.
- No se dispone de informacion sobre sesgos, longitud maxima de texto por peticion ni limites de tasa de la API.
- El repositorio de Hugging Face no contiene archivos de modelo (tamano 0.0 GB); la pagina es unicamente documental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bineric/Heimdal
- Pagina del producto: https://bineric.com/heimdal
- Alta y clave de API: https://platform.bineric.com/signup
- Documentacion de la API: https://bineric.com/platform/docs#privacy
- Ejemplos en GitHub: https://github.com/binericai/heimdal-examples
- Terminos de uso: https://bineric.com/legal/terms-of-use
