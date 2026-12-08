# CobuildX-AI/cbx-pii-extractor-68M

## Resumen

cbx-pii-extractor-68M es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en texto en inglés. Lo desarrolla CobuildX-AI y deriva de un ajuste fino del encoder jhu-clsp/ettin-encoder-68m, un transformer tipo ModernBERT de 68 millones de parámetros. Su función es localizar cada valor sensible en el texto y devolver su posición exacta (inicio y fin) junto con una de las 18 etiquetas definidas, lo que permite construir pipelines de anonimización y redacción reproducibles.

El modelo resuelve un problema concreto de cumplimiento y privacidad: la necesidad de detectar y enmascarar datos personales en documentos empresariales, mensajes de chat y conversaciones multi-turno antes de almacenarlos o procesarlos. Frente a alternativas genéricas basadas en reglas o en modelos mucho mayores, ofrece un equilibrio poco habitual entre precisión y coste: 68M de parámetros, unos 13 ms por cada 1.000 tokens en GPU y 229 ms en CPU, con una ventana de contexto de 7.999 tokens procesada en una sola pasada.

La versión actual es la v0.3, que amplía el etiquetado de 12 a 18 categorías y mejora la detección en texto informal (nombres en minúscula, menciones de Slack, códigos de verificación). Se distribuye bajo licencia Apache 2.0 y forma parte de una familia con variantes de 32M y 17M parámetros, pensadas para despliegues con menos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/ettin-encoder-68m) |
| Parametros totales | 68.163.621 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 7.999 tokens (una pasada; textos mas largos se dividen automaticamente) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER de PII) |
| Etiquetas | 18 (PERSON, DATE_OF_BIRTH, EMAIL, PHONE, ADDRESS, BANK_ACCOUNT, PAYMENT_CARD, CUSTOMER_ID, NATIONAL_ID, PASSPORT, TAX_ID, DRIVERS_LICENSE, USERNAME, URL, IP_ADDRESS, SECRET, EMPLOYEE_ID, PATIENT_ID) |
| Version actual | v0.3 (fijable con `--revision v0.3`) |
| Tamano del repo | 0.5 GB |
| Descargas | 136 |
| Fecha de creacion | 2026-10-27 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT con 68 millones de parámetros, obtenido por ajuste fino supervisado del checkpoint jhu-clsp/ettin-encoder-68m. La tarea es clasificación de tokens con etiquetado BIO implícito en la salida de spans: el modelo predice una etiqueta por token y el pipeline agrupa los tokens contiguos en valores con posición de inicio y fin. La ventana de 7.999 tokens se procesa en una única pasada, y el código de inferencia divide automáticamente los textos que la exceden.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no procede en un modelo discriminativo de este tipo). La model card sí documenta la evolución entre versiones: la v0.2 pasó de 12 a 18 etiquetas, separando identificadores genéricos en tipos específicos (cuentas bancarias, documentos de identidad, identificadores de empleado y de paciente), y mejoró la cobertura en chat y documentos de negocio (nombres en minúscula, nombres de pila aislados, menciones de Slack del tipo `<@U02NORA>`, códigos de verificación y referencias de póliza o cuenta). La v0.3 mantiene la velocidad de la v0.1 e introduce una inicialización del modelo PyTorch sobre `meta` con asignación posterior de pesos en CPU antes de mover a dispositivo.

## Capacidades

- Detección de PII con posición exacta: devuelve `label`, `text`, `start` y `end` para cada valor encontrado.
- 18 categorías de entidades, incluyendo datos financieros (BANK_ACCOUNT, PAYMENT_CARD), identificadores gubernamentales (NATIONAL_ID, PASSPORT, TAX_ID, DRIVERS_LICENSE) e identificadores internos (EMPLOYEE_ID, PATIENT_ID).
- Redacción integrada: el método `redact()` sustituye cada valor por su etiqueta o por una plantilla personalizada.
- Filtrado por etiquetas: `extract(text, labels=[...])` permite limitar la salida a las categorías de interés.
- Manejo de texto informal: nombres en minúscula, iniciales, apodos, menciones `@` y menciones de Slack.
- Detección de secretos: contraseñas, PINs, códigos de verificación, claves de API y tokens.
- Procesamiento de textos largos mediante división automática por encima de los 7.999 tokens.
- Inferencia en GPU o CPU con el mismo código (`PIIExtractor` selecciona GPU si está disponible).
- No soporta tool calling, agentes, visión ni audio: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Redacción de documentos antes de almacenarlos: el modelo localiza nombres, direcciones, cuentas y documentos de identidad en páginas de Word o PDF y `redact()` los sustituye por su etiqueta, lo que permite conservar el documento para análisis sin exponer datos personales.
- Cumplimiento de RGPD en pipelines de datos: integrado como etapa previa al almacenamiento, detecta EMAIL, PHONE, NATIONAL_ID y BANK_ACCOUNT para anonimizar registros antes de que lleguen a un data lake.
- Moderación y limpieza de chats de soporte: con 91,7% de F1 en mensajes de chat, detecta PII en conversaciones multi-turno (incluidas menciones de Slack y nombres informales) antes de enviarlas a sistemas de análisis o de terceros.
- Enmascarado de logs de aplicación: la etiqueta SECRET cubre contraseñas, PINs, códigos de acceso, claves de API y tokens, lo que permite filtrar credenciales filtradas en logs antes de exportarlos a herramientas de observabilidad.
- Anonimización de datasets para entrenamiento: al devolver posiciones exactas, facilita la sustitución consistente de entidades y la generación de corpus sintéticos o seudonimizados para ajustar otros modelos.
- Procesamiento de documentos sanitarios: PATIENT_ID y los identificadores de historial médico permiten redactar registros clínicos antes de compartirlos con equipos de investigación.
- Extracción de entidades para enriquecimiento: los spans detectados (URL, IP_ADDRESS, CUSTOMER_ID) pueden alimentar sistemas de correlación o de gestión de incidencias sin necesidad de un LLM.
- Despliegue en entornos con CPU: con 229 ms por 1.000 tokens en CPU, es viable en servicios sin GPU donde el volumen no justifica aceleradores.

## Benchmarks y rendimiento

Resultados publicados en la model card: F1 de coincidencia exacta de span (inicio, fin y etiqueta correctos) en tres benchmarks públicos no usados en entrenamiento.

| Modelo | Tamano | Privacy-Bench docs | Privacy-Bench messages | PII-TRACE | GPU, 1.000 tokens |
|---|---|---|---|---|---|
| cbx-pii-extractor-68M | 68M | 88,1% | 91,7% | 93,2% | 13 ms |
| cbx-pii-extractor-32M | 32M | 88,0% | 87,0% | 93,5% | 8 ms |
| cbx-pii-extractor-17M | 17M | 86,1% | 83,1% | 91,6% | 6 ms |
| PII-Tracer | 596M | 86,9% | 82,0% | 92,5% | 160 ms |
| GLiNER2-PII | 205M | 80,8% | 86,9% | 66,2% | 91 ms |
| Presidio (spaCy lg) | no disponible | 82,4% | 85,8% | 64,7% | 85 ms (CPU) |

Detalles de los benchmarks: Privacy-Bench docs contiene 656 páginas anotadas manualmente de documentos de negocio (8.700 valores en los tipos evaluados); Privacy-Bench messages, 5.198 mensajes de chat (6.594 valores); PII-TRACE, 500 conversaciones multi-turno del subconjunto público (2.4xx valores, cifra truncada en la información disponible). En PII-TRACE, la mayor parte de la brecha restante corresponde a fechas distintas de la fecha de nacimiento, que el modelo no etiqueta deliberadamente; sin fechas, el modelo alcanza 97,8% frente a 91,9% de PII-Tracer. En texto sin PII, el modelo genera 0,06 falsos valores por cada 1.000 caracteres, frente a 1,6–3,6 de los otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa unos 0,5 GB en safetensors (68M parámetros en fp32 rondan 0,27 GB); con overhead de runtime, menos de 2 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 2–4 GB de memoria; funciona en A100, H100, RTX 4090, RTX 3090 y GPUs de gama media como RTX 3060 o T4.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más.
- Despliegue: el repo incluye `pii.py` con la clase `PIIExtractor` y `requirements.txt`; la instalación se hace con `huggingface_hub` (`hf download ... --revision v0.3`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia: 13 ms por 1.000 tokens en GPU y 229 ms por 1.000 tokens en CPU, según el autor. No se publica throughput agregado (tokens/s) ni latencia por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Privacy-Bench docs | Privacy-Bench messages | PII-TRACE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| cbx-pii-extractor-68M | 68M | 7.999 tokens | 88,1% | 91,7% | 93,2% | Apache 2.0 | Hugging Face |
| cbx-pii-extractor-32M | 32M | no disponible | 88,0% | 87,0% | 93,5% | Apache 2.0 | Hugging Face |
| PII-Tracer | 596M | no disponible | 86,9% | 82,0% | 92,5% | no disponible | no disponible |
| GLiNER2-PII | 205M | no disponible | 80,8% | 86,9% | 66,2% | no disponible | no disponible |
| Presidio (spaCy lg) | no disponible | no disponible | 82,4% | 85,8% | 64,7% | MIT (Presidio) | open source |

La comparativa muestra que el modelo de 68M iguala o supera en precisión a alternativas de 3 a 9 veces más parámetros (PII-Tracer con 596M, GLiNER2-PII con 205M) y es entre 7 y 12 veces más rápido en GPU que PII-Tracer, además de tener una tasa de falsos positivos en texto limpio muy inferior (0,06 frente a 1,6–3,6 por 1.000 caracteres). La variante de 32M es prácticamente equivalente en documentos y algo inferior en chat, con menor coste.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado en otros idiomas, por lo que su uso en castellano u otras lenguas no está respaldado.
- Sesgos no documentados: la model card no incluye análisis de sesgo por nombre, origen o género; la detección de PERSON puede fallar en nombres poco frecuentes o de otras culturas.
- Riesgo de alucinación de spans: aunque la tasa de falsos positivos en texto limpio es baja (0,06 por 1.000 caracteres), sigue existiendo y conviene validar en el dominio propio.
- Fechas: el modelo solo etiqueta fechas de nacimiento; otras fechas no se marcan, lo que puede dejar datos personales sin redactar si el caso de uso las considera PII.
- Direcciones: solo detecta direcciones completas con unidad, ciudad y código postal; una ciudad o un país aislados no se etiquetan.
- CUSTOMER_ID excluye números de ticket y de pedido, lo que puede requerir reglas adicionales si esos identificadores son sensibles en el contexto de uso.
- Cambios de etiquetas entre versiones: la v0.2 renombró etiquetas respecto a la v0.1; es necesario fijar la revisión o mapear las etiquetas para no romper pipelines existentes.
- Sin datos de cuantización: no se documentan formatos GGUF, ONNX ni cuantizaciones oficiales, lo que limita el despliegue en runtimes que no sean PyTorch.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base (jhu-clsp/ettin-encoder-68m) antes de redistribuir.
- Modelo pequeño y de dominio específico: no es un LLM generativo, no razona ni responde preguntas; cualquier tarea conversacional requiere un modelo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-pii-extractor-68M
- Variante de 32M: https://huggingface.co/CobuildX-AI/cbx-pii-extractor-32M
- Variante de 17M: https://huggingface.co/CobuildX-AI/cbx-pii-extractor-17M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Paper de referencia citado en los tags (arXiv:2507.11412): https://arxiv.org/abs/2507.11412
