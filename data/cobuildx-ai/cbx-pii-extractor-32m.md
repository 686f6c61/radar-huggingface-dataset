# CobuildX-AI/cbx-pii-extractor-32M

## Resumen

cbx-pii-extractor-32M es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en texto en inglés. Lo desarrolla CobuildX-AI y se presenta como la opción por defecto recomendada de su familia, que también incluye variantes de 17M y 68M de parámetros. Está afinado a partir del encoder jhu-clsp/ettin-encoder-32m, un transformer encoder de tipo ModernBERT con 31,9 millones de parámetros.

El modelo resuelve un problema concreto y recurrente en producción: localizar valores sensibles (nombres, correos, teléfonos, tarjetas, identificadores fiscales, secretos, etc.) y devolver su posición exacta en el texto, con una de 18 etiquetas posibles. Su valor diferencial es la relación entre precisión y coste computacional: ronda el 88-93 % de F1 en coincidencia exacta de span en tres benchmarks públicos, con un tiempo de inferencia de unos 8 ms por cada 1.000 tokens en GPU y 78 ms en CPU.

La versión actual es la v0.3, publicada con licencia Apache 2.0 y pesos en safetensors. Su tamaño reducido permite desplegarlo en CPU o en GPU de consumo sin comprometer la calidad de detección, lo que lo hace adecuado para pipelines de redacción previa a logs, almacenamiento o envío de datos a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 31.897.381 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 7.999 tokens (procesamiento en una sola pasada; textos más largos se dividen automáticamente) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo es lo bastante pequeño para ejecutarse en FP32/FP16 sin cuantización) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, concretamente un fine-tuning del checkpoint jhu-clsp/ettin-encoder-32m. La tarea es clasificación de tokens con 18 etiquetas, lo que permite extraer spans con posición de inicio y fin exactas. El contexto de 7.999 tokens se procesa en una sola pasada, y el pipeline incluido en el repositorio divide automáticamente los textos más largos.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a token classification). Sí documenta la evolución entre versiones: la v0.2 amplió de 12 a 18 etiquetas, separando números de cuenta, identificadores gubernamentales y otros identificadores en tipos específicos, y mejoró la detección en chat y documentos de negocio (nombres en minúscula, nombres de pila aislados, menciones de Slack, códigos de verificación, referencias de pólizas y cuentas, identificadores de empleado en tablas) manteniendo la misma velocidad que la v0.1. La v0.3 introduce una inicialización del modelo PyTorch sobre `meta` con asignación posterior de pesos en CPU antes de moverlo al dispositivo seleccionado.

## Capacidades

- Extracción de PII con 18 etiquetas: PERSON, DATE_OF_BIRTH, EMAIL, PHONE, ADDRESS, BANK_ACCOUNT, PAYMENT_CARD, CUSTOMER_ID, NATIONAL_ID, PASSPORT, TAX_ID, DRIVERS_LICENSE, USERNAME, URL, IP_ADDRESS, SECRET, EMPLOYEE_ID y PATIENT_ID.
- Devolución de la posición exacta de cada valor (start/end) además de la etiqueta, lo que permite redacción selectiva.
- Función `redact()` que sustituye cada valor detectado por su etiqueta o por una plantilla personalizable.
- Filtrado por subconjunto de etiquetas mediante el parámetro `labels` en `extract()`.
- Detección de menciones de Slack con delimitadores incluidos (`<@...>`) y de menciones con `@`.
- Reconocimiento de nombres en minúscula, iniciales, apodos y nombres de pila aislados.
- Detección de secretos: contraseñas, PINs, códigos de verificación y acceso, claves de API y tokens.
- Detección de direcciones IPv4 e IPv6 y de URL con o sin esquema.
- No soporta tool calling, agentes, visión ni audio: es un modelo puramente de clasificación de tokens.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Redacción de logs y trazas: antes de persistir logs de aplicación o de acceso, el modelo identifica correos, IPs, tokens y nombres para enmascararlos, con un coste de 78 ms por 1.000 tokens en CPU que permite procesarlo en línea.
- Cumplimiento de RGPD en pipelines de datos: como paso previo a almacenar o exportar textos de clientes, se ejecuta `extract()` y se aplica `redact()` para eliminar PII de forma selectiva según la base legal aplicable.
- Anonimización de datasets para entrenamiento: sobre corpus de documentos de negocio o conversaciones, el modelo etiqueta y sustituye valores sensibles antes de reutilizar los datos en el entrenamiento de otros modelos.
- Moderación y auditoría de chats de soporte: con 87,0 % de F1 en mensajes de chat y detección de menciones de Slack, es adecuado para revisar conversaciones multi-turno en busca de datos personales filtrados por error.
- Protección de secretos en repositorios y tickets: la etiqueta SECRET cubre contraseñas, PINs, claves de API y tokens, lo que permite integrar el modelo en hooks de pre-commit o en el análisis de texto libre de incidencias.
- Enmascaramiento en atención al cliente automatizada: antes de enviar el texto a un LLM externo o a un tercero, se redactan nombres, teléfonos, tarjetas e identificadores, reduciendo la exposición de datos en la cadena de proveedores.
- Procesamiento de documentos médicos: la etiqueta PATIENT_ID y los números de historia clínica permiten anonimizar registros antes de su análisis agregado.

## Benchmarks y rendimiento

F1 de coincidencia exacta de span (inicio, fin y etiqueta correctos) en tres benchmarks públicos no usados en entrenamiento:

| Modelo | Tamaño | Privacy-Bench docs | Privacy-Bench messages | PII-TRACE | GPU, 1.000 tokens |
|---|---|---|---|---|---|
| cbx-pii-extractor-68M | 68M | 88,1 % | 91,7 % | 93,2 % | 13 ms |
| cbx-pii-extractor-32M | 32M | 88,0 % | 87,0 % | 93,5 % | 8 ms |
| cbx-pii-extractor-17M | 17M | 86,1 % | 83,1 % | 91,6 % | 6 ms |
| PII-Tracer | 596M | 86,9 % | 82,0 % | 92,5 % | 160 ms |
| GLiNER2-PII | 205M | 80,8 % | 86,9 % | 66,2 % | 91 ms |
| Presidio (spaCy lg) | No disponible | 82,4 % | 85,8 % | 64,7 % | 85 ms (CPU) |

Detalles de los benchmarks: Privacy-Bench docs contiene 656 páginas anotadas manualmente de documentos de negocio (8.700 valores anotados en los tipos evaluados); Privacy-Bench messages contiene 5.198 mensajes de chat (6.594 valores); PII-TRACE contiene 500 conversaciones multi-turno y es el benchmark propio de PII-Tracer. En PII-TRACE, la mayor parte de la brecha restante corresponde a fechas distintas de la fecha de nacimiento, que el modelo no etiqueta deliberadamente; sin fechas, el modelo alcanza 98,0 % frente a 91,9 % de PII-Tracer. En texto sin PII, el modelo genera 0,07 falsos positivos por cada 1.000 caracteres, frente a 1,6-3,6 de los otros modelos. Todas las evaluaciones se ejecutaron con los mismos textos y el mismo criterio de puntuación para todos los modelos.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para los 31,9M de parámetros (el repositorio ocupa 0,3 GB), por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; A100, H100, RTX 4090 o GPUs de gama media son suficientes. El modelo también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en hardware integrado.
- Opciones de despliegue: el repositorio incluye `pii.py` con la clase `PIIExtractor` y un `requirements.txt`; se descarga con `huggingface_hub` (`hf download`) y se ejecuta con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son el formato natural para un encoder de clasificación de tokens.
- Latencia y throughput: aproximadamente 8 ms por 1.000 tokens en GPU y 78 ms por 1.000 tokens en CPU, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Privacy-Bench docs | Privacy-Bench messages | PII-TRACE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| cbx-pii-extractor-32M | 31,9M | 7.999 tokens | 88,0 % | 87,0 % | 93,5 % | Apache 2.0 | Hugging Face |
| cbx-pii-extractor-68M | 68M | No disponible | 88,1 % | 91,7 % | 93,2 % | Apache 2.0 | Hugging Face |
| PII-Tracer | 596M | No disponible | 86,9 % | 82,0 % | 92,5 % | No disponible | No disponible |
| GLiNER2-PII | 205M | No disponible | 80,8 % | 86,9 % | 66,2 % | No disponible | No disponible |
| Presidio (spaCy lg) | No disponible | No disponible | 82,4 % | 85,8 % | 64,7 % | No disponible | No disponible |

El modelo de 32M ofrece una precisión comparable o superior a alternativas entre 6 y 18 veces más grandes, con una latencia mucho menor (8 ms frente a 91-160 ms por 1.000 tokens). La variante de 68M mejora en mensajes de chat (91,7 % frente a 87,0 %) a costa de un 60 % más de latencia.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está documentado y no debería asumirse.
- No etiqueta fechas distintas de la fecha de nacimiento, lo que explica parte de la brecha en PII-TRACE y puede requerir un detector complementario si el caso de uso necesita fechas genéricas.
- Las etiquetas ADDRESS solo cubren direcciones completas con unidad, ciudad y código postal; una ciudad o un país aislados no se etiquetan.
- CUSTOMER_ID no cubre números de ticket ni de pedido, lo que puede dejar pasar identificadores que algunos equipos consideran sensibles.
- El modelo detecta PII pero no decide la política de tratamiento: la sustitución por etiqueta o plantilla debe definirla el integrador.
- Riesgo de alucinación bajo por la naturaleza de la tarea, pero existe riesgo de falsos positivos y negativos; la model card reporta 0,07 falsos positivos por 1.000 caracteres en texto sin PII, un valor que conviene validar en el dominio propio.
- Los nombres de etiqueta cambiaron entre v0.1 y v0.2; es necesario fijar la revisión (`--revision v0.3`) para evitar roturas en producción.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni auditorías de sesgo; conviene evaluar el rendimiento en los tipos de documento y la demografía propios antes de desplegar.
- No se han publicado resultados de sesgo por grupo demográfico ni de robustez frente a texto adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-pii-extractor-32M
- Variante de 68M: https://huggingface.co/CobuildX-AI/cbx-pii-extractor-68M
- Variante de 17M: https://huggingface.co/CobuildX-AI/cbx-pii-extractor-17M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Paper de referencia citado en los tags: arxiv:2507.11412
