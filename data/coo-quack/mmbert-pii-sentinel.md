# coo-quack/mmBERT-pii-sentinel

## Resumen

mmBERT-pii-sentinel es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en textos multilingües. Lo desarrolla el usuario coo-quack como un fine-tuning del modelo base jhu-clsp/mmBERT-base, un encoder ModernBERT de aproximadamente 307 millones de parámetros. El modelo etiqueta entidades como nombres de personas, correos electrónicos, teléfonos, direcciones, documentos de identidad, tarjetas de crédito y cuentas bancarias mediante etiquetas BIO, y añade dos cabeceras adicionales que clasifican el documento completo según su nivel de sensibilidad (`none`, `low`, `high`) y en 19 categorías de información personal.

Su relevancia radica en que cubre ocho idiomas (japonés, chino, coreano, inglés, francés, italiano, alemán y español) con una licencia MIT permisiva, y está pensado para integrarse en flujos de revisión previa a la publicación o envío de documentos, mensajes, logs o datasets a servicios externos. Se distribuye como un modelo estándar `ModernBertForTokenClassification` compatible con la librería `transformers`, y forma parte de una herramienta de línea de comandos denominada pii-sentinel que añade reglas regex y post-procesado ejecutándose de forma local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (ModernBertForTokenClassification) |
| Parametros totales | 307.563.307 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ventana de fine-tuning) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ja, zh, ko, en, fr, it, de, es |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en jhu-clsp/mmBERT-base, un encoder de la familia ModernBERT orientado a clasificación de tokens. La cabeza principal emite etiquetas BIO sobre un conjunto de grupos de entidades que incluye `PERSON`, `EMAIL`, `EMAIL_GENERIC`, `PHONE`, `PHONE_CORPORATE`, `MY_NUMBER`, `NATIONAL_ID`, `PASSPORT_LICENCE`, `CREDIT_CARD`, `BANK_ACCOUNT`, `ORDER_TRACKING`, `SERIAL`, `ADDRESS`, `ADDRESS_CORPORATE`, `DATE_OF_BIRTH` y `EMPLOYMENT`, entre otros. Además, el modelo incorpora dos cabeceras de clasificación a nivel de documento: una para el nivel de sensibilidad (`none`, `low`, `high`) y otra para 19 categorías de información personal.

El fine-tuning se realizó sobre ventanas de 1024 tokens, por lo que los textos más largos deben dividirse en fragmentos o procesarse con la herramienta pii-sentinel, que gestiona el troceado automáticamente. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La política de etiquetado se alinea con el RGPD, la ley japonesa de protección de información personal (APPI) y la CPRA californiana, y distingue entre entidades personales y corporativas (por ejemplo, `EMAIL` frente a `EMAIL_GENERIC`, o `PHONE` frente a `PHONE_CORPORATE`).

## Capacidades

- Detección de entidades PII a nivel de span de caracteres: nombres de personas, correos electrónicos, teléfonos, direcciones postales, fechas de nacimiento, documentos de identidad, números de tarjeta, cuentas bancarias, números de serie y de seguimiento de pedidos.
- Distinción entre entidades personales y corporativas o genéricas (correos de rol, teléfonos de empresa, direcciones de empresa).
- Clasificación del nivel de sensibilidad del documento completo (`none`, `low`, `high`) según criterios de RGPD, APPI y CPRA.
- Clasificación en 19 categorías de información personal: nombre, correo o teléfono, dirección postal, fecha de nacimiento, ID gubernamental, cuenta financiera, datos de salud, biométricos o genéticos, IP personal, handle de redes sociales, empleo, raza o religión, opinión política o afiliación sindical, vida sexual u orientación, ciudadanía o inmigración, ubicación precisa, credenciales, comunicaciones privadas y registros de RRHH o penales.
- Soporte multilingüe en ocho idiomas (japonés, chino, coreano, inglés, francés, italiano, alemán y español).
- Integración directa con el pipeline `token-classification` de `transformers` mediante `aggregation_strategy="simple"`.
- No dispone de capacidades de generación de texto, razonamiento generativo, tool calling ni agentes: es un modelo discriminativo de etiquetado.

## Casos de uso

- Revisión previa a la publicación de documentos: antes de compartir un informe, contrato o nota interna, el modelo etiqueta nombres, correos, teléfonos e identificadores y asigna un nivel de sensibilidad, permitiendo bloquear o marcar los documentos con nivel `high`.
- Filtrado de logs y trazas antes de enviarlos a servicios externos: se escanea el log en ventanas de 1024 tokens para detectar correos, IP personales, credenciales o números de cuenta y evitar fugas en plataformas de observabilidad de terceros.
- Auditoría de datasets de entrenamiento: el modelo permite clasificar registros de un dataset por categoría PII y nivel de sensibilidad para decidir qué subconjuntos requieren anonimización o exclusión antes de su publicación.
- Cumplimiento normativo en flujos de RRHH: detección de datos de salud, registros penales, afiliación sindical u opinión política en currículums y expedientes, marcando los documentos que deben revisarse manualmente según RGPD o CPRA.
- Integración en pipelines de CI/CD: la herramienta pii-sentinel permite ejecutar el escaneo como paso de integración continua para impedir que se publiquen artefactos con información personal en repositorios o entornos de staging.
- Atención al cliente y soporte: análisis de tickets y conversaciones para identificar datos personales antes de almacenarlos o reenviarlos a proveedores, aprovechando la distinción entre correos y teléfonos personales frente a corporativos.
- Detección de credenciales y comunicaciones privadas: identificación de contraseñas, tokens o mensajes privados incrustados en documentos compartidos, con la categoría específica correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB para los 307 millones de parámetros, más el overhead de activaciones para ventanas de 1024 tokens (del orden de 1,5 a 2,5 GB en total).
- VRAM estimada en fp16/bf16: aproximadamente 0,6 GB de pesos, con un total práctico de 1 a 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; funcionan tarjetas consumer como RTX 3060, RTX 4060, RTX 4090, así como A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU consumer y también en CPU para volúmenes moderados, dado el tamaño reducido del modelo.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), la herramienta pii-sentinel vía `uvx`, y servidores de inferencia compatibles con modelos de `transformers` como TGI o vLLM en modo encoder. No se documenta soporte GGUF ni llama.cpp en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| mmBERT-pii-sentinel | 307 M | 1024 tokens | 8 (ja, zh, ko, en, fr, it, de, es) | MIT | Token classification PII + clasificación de sensibilidad |
| jhu-clsp/mmBERT-base | no disponible | no disponible | multilingüe | no disponible | Encoder base (sin fine-tuning PII) |
| Modelos NER PII monolingües (p. ej. fine-tunings de BERT en inglés) | típicamente 110-340 M | 512 tokens | 1 | variable | Token classification PII |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el único modelo relacionado documentado es el base jhu-clsp/mmBERT-base, del que este modelo es un fine-tuning. Frente a fine-tunings monolingües de BERT, mmBERT-pii-sentinel cubre ocho idiomas y añade clasificación a nivel de documento, aunque no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Es una ayuda de cribado, no una garantía: la model card advierte explícitamente de que se le escaparán algunos datos personales y no debe ser la única salvaguarda para información que no puede filtrarse.
- No está diseñado para anonimizar texto con fines legales.
- Ventana de 1024 tokens: los textos más largos deben dividirse o procesarse con la herramienta pii-sentinel; el troceado manual puede perder entidades en los límites.
- Riesgo de falsos positivos y negativos en entidades ambiguas (nombres comunes, números que podrían ser IDs o números de pedido); el modelo intenta mitigarlo con etiquetas como `ORDER_TRACKING` y `SERIAL`, pero no elimina el riesgo.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado con criterios RGPD/APPI/CPRA, su definición de "información personal" puede no coincidir con otras jurisdicciones.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo base jhu-clsp/mmBERT-base tiene su propia licencia no detallada en la información disponible, lo que conviene verificar antes de un despliegue comercial.
- El modelo no genera texto ni razona: cualquier flujo que requiera explicaciones o resúmenes necesita un modelo adicional.
- Dependencia de versiones: probado con `transformers` 5.18 y `torch` 2.14; versiones anteriores pueden presentar incompatibilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coo-quack/mmBERT-pii-sentinel
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio de la herramienta pii-sentinel: https://github.com/coo-quack/pii-sentinel
- Política de etiquetado: https://github.com/coo-quack/pii-sentinel/blob/main/docs/labeling-policy.md
- README de la herramienta: https://github.com/coo-quack/pii-sentinel#readme
