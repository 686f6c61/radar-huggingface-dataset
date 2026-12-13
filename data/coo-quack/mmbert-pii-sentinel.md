# coo-quack/mmBERT-pii-sentinel

## Resumen

mmBERT-pii-sentinel es un modelo de clasificación de tokens (token classification) obtenido por ajuste fino de jhu-clsp/mmBERT-base, orientado a la detección de información personal identificable (PII) en textos multilingües. Lo desarrolla el autor independiente coo-quack y se publica bajo licencia MIT. Su función principal es localizar en el texto fragmentos correspondientes a nombres de personas, correos electrónicos, teléfonos y números de identificación, tarjeta o cuenta, devolviendo los límites exactos de cada entidad (character spans).

El modelo no se limita a la extracción de entidades: incorpora dos cabeceras adicionales que evalúan el documento completo. Una asigna un nivel de sensibilidad (`none`, `low`, `high`) y la otra clasifica el contenido en 19 categorías de información personal. Estas salidas están pensadas para ser consumidas por la herramienta pii-sentinel, que añade reglas regex y postprocesado, y que se ejecuta localmente sin enviar el texto a servicios externos.

Es relevante para equipos que necesitan filtrar documentos, mensajes, logs o conjuntos de datos antes de compartirlos, publicarlos o enviarlos a un servicio externo, así como para priorizar por sensibilidad los documentos que requieren revisión manual. El modelo tiene 307.563.307 parámetros, una ventana de entrenamiento de 1024 tokens y cubre ocho idiomas: japonés, chino, coreano, inglés, francés, italiano, alemán y español.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), con cabecera de clasificación de tokens y dos cabeceras adicionales de clasificación de documento |
| Parametros totales | 307.563.307 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de entrenamiento de 1024 tokens; los textos más largos deben dividirse |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ja, zh, ko, en, fr, it, de, es |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder de la familia ModernBERT, y se ajusta para token classification con etiquetado BIO sobre grupos de entidades. Se carga como un `ModernBertForTokenClassification` estándar, por lo que es compatible directamente con el `pipeline` de transformers. Además de la cabecera de tokens, incorpora dos cabeceras de nivel de documento: una de tres clases para el nivel de sensibilidad y otra de 19 categorías de información personal.

El ajuste se realizó sobre ventanas de 1024 tokens. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de este tipo). La política de etiquetado sigue criterios de GDPR, la ley japonesa de protección de información personal (APPI) y la CPRA, con reglas específicas como no considerar información personal la de una persona famosa fallecida. Los detalles completos están en la política de etiquetado del repositorio del proyecto.

## Capacidades

- Extracción de entidades PII como spans de caracteres: `PERSON`, `EMAIL`, `PHONE`, `MY_NUMBER`, `NATIONAL_ID`, `PASSPORT_LICENCE`, `CREDIT_CARD`, `BANK_ACCOUNT`, `ADDRESS` y `DATE_OF_BIRTH`.
- Distinción entre entidades personales y no personales: `EMAIL_GENERIC`, `PHONE_CORPORATE`, `ADDRESS_CORPORATE`, `ORDER_TRACKING` y `SERIAL` se etiquetan para evitar falsos positivos.
- Clasificación de sensibilidad del documento completo en tres niveles: `none`, `low` y `high`.
- Clasificación en 19 categorías de información personal (nombre, contacto, dirección postal, fecha de nacimiento, identificación gubernamental, cuenta financiera, salud, datos biométricos o genéticos, IP, redes sociales, empleo, raza o religión, opinión política o afiliación sindical, vida sexual u orientación, ciudadanía o inmigración, ubicación precisa, credenciales, comunicaciones privadas, expedientes de RRHH o penales).
- Capacidad multilingüe en ocho idiomas: japonés, chino, coreano, inglés, francés, italiano, alemán y español.
- Integración con la herramienta pii-sentinel para análisis de documentos completos, reglas regex, informes JSON y uso en CI.
- No dispone de tool calling, capacidades de agente, visión ni audio: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Filtrado previo a la publicación de documentos: antes de subir un documento a un repositorio público o a un servicio externo, el modelo localiza nombres, correos y números de identificación para que el equipo decida qué redactar.
- Revisión de logs y trazas de aplicación: se escanean logs antes de compartirlos con terceros o de almacenarlos en sistemas de observabilidad, detectando teléfonos, correos y direcciones que hayan podido quedar registrados.
- Clasificación y triaje de documentos por sensibilidad: el nivel `high` permite enrutar automáticamente los documentos con datos de salud, identificaciones o expedientes de RRHH a un flujo de revisión manual.
- Sanitización de conjuntos de datos para entrenamiento: se detectan y eliminan PII de corpus antes de usarlos en el ajuste de otros modelos, con la ventaja de que el escaneo es local.
- Cumplimiento normativo en pipelines de CI: la herramienta pii-sentinel puede ejecutarse en integración continua para bloquear commits o artefactos que contengan información personal, con informes JSON como salida.
- Atención al cliente y soporte: se revisan transcripciones o mensajes de usuarios antes de almacenarlos o analizarlos, separando datos personales de contenido no sensible.
- Análisis de documentación multilingüe: al cubrir japonés, chino, coreano y cinco lenguas europeas, sirve para organizaciones con documentación en varios idiomas sin desplegar un modelo por lengua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 307,5 millones de parámetros, en fp32 ocupa aproximadamente 1,2 GB de pesos; en fp16 o bf16, alrededor de 0,6 GB; en cuantización de 8 bits, unos 0,3 GB. A ello hay que sumar la memoria de activaciones, que depende de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en fp16; una RTX 4090, A100 o H100 ofrece margen sobrado y mayor throughput en procesamiento por lotes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers con `pipeline("token-classification")`, la herramienta pii-sentinel (vía `uvx`), y servidores de inferencia compatibles con modelos de transformers como TGI o vLLM. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con otros modelos de detección de PII en la información proporcionada. Como referencia estructural, el modelo se basa en jhu-clsp/mmBERT-base (encoder multilingüe de aproximadamente 307 millones de parámetros), pero no se han encontrado métricas que permitan una comparación cuantitativa con alternativas como modelos NER multilingües genéricos o detectores de PII comerciales.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| coo-quack/mmBERT-pii-sentinel | 307,5 M | 1024 tokens | MIT | Detección de PII y sensibilidad en 8 idiomas |
| jhu-clsp/mmBERT-base | no disponible | no disponible | no disponible | Encoder base multilingüe, sin ajuste de PII |
| Alternativas NER multilingües genéricas | no disponible | no disponible | variable | NER general, sin clasificación de sensibilidad ni categorías PII |

## Limitaciones y advertencias

- Es una ayuda de cribado, no una garantía: puede pasar por alto información personal y no debe ser el único mecanismo de protección de datos que no pueden filtrarse.
- No está diseñado para anonimizar texto con fines legales.
- La ventana de entrenamiento es de 1024 tokens; los textos más largos deben dividirse o procesarse con la herramienta pii-sentinel, con el riesgo de perder entidades en los límites de los fragmentos.
- Puede producir falsos positivos y falsos negativos en nombres ambiguos, formatos de identificación poco habituales o números con estructura similar a identificadores.
- La cobertura se limita a los ocho idiomas declarados; en otras lenguas el rendimiento no está garantizado.
- Las decisiones de sensibilidad siguen criterios de GDPR, APPI y CPRA; pueden no coincidir con otras normativas o con políticas internas.
- La licencia MIT permite uso comercial, pero no se documentan garantías ni responsabilidad por parte del autor.
- No se han publicado benchmarks ni métricas de evaluación en la información disponible, lo que dificulta estimar su precisión antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coo-quack/mmBERT-pii-sentinel
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio de la herramienta pii-sentinel: https://github.com/coo-quack/pii-sentinel
- Política de etiquetado: https://github.com/coo-quack/pii-sentinel/blob/main/docs/labeling-policy.md
- README de la herramienta: https://github.com/coo-quack/pii-sentinel#readme
