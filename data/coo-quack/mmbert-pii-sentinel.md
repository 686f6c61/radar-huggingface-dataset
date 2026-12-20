# coo-quack/mmBERT-pii-sentinel

## Resumen

mmBERT-pii-sentinel es un modelo de clasificación de tokens (token classification) desarrollado por coo-quack, obtenido mediante fine-tuning de jhu-clsp/mmBERT-base. Su tarea principal es detectar información personal identificable (PII) en texto en ocho idiomas (japonés, chino, coreano, inglés, francés, italiano, alemán y español), etiquetando entidades como nombres de personas, correos electrónicos, teléfonos y números de identificación como spans de caracteres.

El modelo se carga como un `ModernBertForTokenClassification` estándar, por lo que funciona directamente con el pipeline de transformers. Además de la cabeza de token classification, incorpora dos cabezas adicionales que evalúan el documento completo: un nivel de sensibilidad (`none`, `low`, `high`) y 19 categorías de información personal. Estas cabezas se leen mediante la herramienta pii-sentinel del mismo autor, que añade reglas regex y permite ejecutar todo localmente.

Con 307,5 millones de parámetros y una ventana de entrenamiento de 1024 tokens, el modelo está pensado como ayuda de cribado (screening) para detectar PII antes de compartir, publicar o enviar documentos a servicios externos, así como para clasificar documentos por nivel de sensibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 307.563.307 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ja, zh, ko, en, fr, it, de, es |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder de la familia ModernBERT, y se ha afinado para clasificación de tokens con etiquetado BIO sobre grupos de entidades. La cabeza principal marca spans de caracteres para nombres de persona (`PERSON`), correos (`EMAIL`, `EMAIL_GENERIC`), teléfonos (`PHONE`, `PHONE_CORPORATE`), identificadores (`MY_NUMBER`, `NATIONAL_ID`, `PASSPORT_LICENCE`), tarjetas (`CREDIT_CARD`), cuentas bancarias (`BANK_ACCOUNT`), direcciones (`ADDRESS`, `ADDRESS_CORPORATE`), fechas de nacimiento (`DATE_OF_BIRTH`), empleo (`EMPLOYMENT`), además de etiquetas no personales como `ORDER_TRACKING` y `SERIAL`, aprendidas para evitar confusiones con identificadores.

Sobre la representación del encoder se añaden dos cabezas a nivel de documento: una que predice el nivel de sensibilidad (`none`, `low`, `high`) y otra que clasifica 19 categorías de información personal. Los niveles siguen el RGPD, la Ley japonesa de Protección de Información Personal y la CPRA. El modelo se afinó sobre ventanas de 1024 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Detección de entidades PII como spans de caracteres: nombres de persona, correos electrónicos, teléfonos, direcciones, fechas de nacimiento, identificadores nacionales, pasaportes o licencias, tarjetes de crédito, cuentas bancarias y números de empleo.
- Distinción entre entidades personales y no personales (por ejemplo, `EMAIL` frente a `EMAIL_GENERIC`, `PHONE` frente a `PHONE_CORPORATE`, `ADDRESS` frente a `ADDRESS_CORPORATE`).
- Clasificación del nivel de sensibilidad del documento completo (`none`, `low`, `high`).
- Clasificación en 19 categorías de información personal (salud, datos biométricos o genéticos, religión, opiniones políticas, orientación sexual, situación migratoria, registros laborales o penales, etc.).
- Soporte multilingüe en ocho idiomas: japonés, chino, coreano, inglés, francés, italiano, alemán y español.
- Integración directa con el pipeline `token-classification` de transformers mediante `aggregation_strategy="simple"`.
- Uso local mediante la herramienta pii-sentinel, que añade reglas regex y post-procesado, sin enviar el texto fuera de la máquina.
- No se menciona soporte de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Cribado de documentos antes de compartirlos: el modelo etiqueta nombres, correos, teléfonos e identificadores en un documento para revisar posibles fugas de PII antes de publicarlo o enviarlo a un tercero.
- Clasificación por sensibilidad en pipelines de datos: usar la cabeza de nivel de sensibilidad para separar documentos `high` y priorizar su revisión manual, por ejemplo en conjuntos de datos que se van a publicar.
- Análisis de logs y mensajes: detectar correos, teléfonos y nombres en logs de aplicación o mensajes de soporte antes de almacenarlos o compartirlos con proveedores externos.
- Cumplimiento normativo (RGPD, APPI, CPRA): apoyar la identificación de categorías especiales de datos personales (salud, datos biométricos, opiniones políticas) en documentos internos para orientar evaluaciones de privacidad.
- Integración en CI/CD: la herramienta pii-sentinel permite ejecutar el escaneo en pipelines para bloquear la publicación de artefactos que contengan PII, según se describe en el README del repositorio.
- Procesamiento multilingüe de atención al cliente: detectar datos personales en conversaciones en japonés, chino, coreano, inglés, francés, italiano, alemán o español antes de reenviarlas a sistemas externos.
- Enmascarado previo a anonimización: usar los spans detectados como paso previo de cribado antes de aplicar un proceso de anonimización, teniendo en cuenta que el modelo no está diseñado para anonimizar con fines legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 307,5 millones de parámetros, en precisión completa (fp32) serían aproximadamente 1,2 GB de pesos; en fp16/bf16 alrededor de 0,6 GB, más el overhead de activaciones para ventanas de 1024 tokens.
- GPU recomendadas: no disponible. Por tamaño, el modelo cabe en GPUs consumer con al menos 4 GB de VRAM en fp16, aunque no se especifican modelos concretos.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque el autor no lo confirma.
- Opciones de despliegue: pipeline de transformers (`token-classification`), herramienta pii-sentinel (CLI con uv). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el modelo base es jhu-clsp/mmBERT-base (encoder multilingüe ModernBERT), pero no se dispone de métricas comparativas con otros detectores de PII.

## Limitaciones y advertencias

- Es una ayuda de cribado, no una garantía: el autor advierte explícitamente de que el modelo pasará por alto parte de la información personal y no debe ser la única salvaguarda para datos que no deben filtrarse.
- No está diseñado para anonimizar texto con fines legales.
- Ventana de entrenamiento de 1024 tokens: los textos más largos deben dividirse en fragmentos o procesarse con la herramienta pii-sentinel, que lo hace automáticamente.
- Riesgo de alucinación y falsos positivos/negativos no cuantificado en la información disponible.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: MIT, permite uso comercial con atribución; no se indican restricciones adicionales.
- El modelo distingue entidades personales de no personales, pero la precisión de esa distinción no está cuantificada en la información disponible.
- Los niveles de sensibilidad siguen criterios normativos (RGPD, APPI, CPRA) que pueden no coincidir con requisitos legales específicos de cada jurisdicción.

## Enlaces

- Hugging Face: https://huggingface.co/coo-quack/mmBERT-pii-sentinel
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio GitHub: https://github.com/coo-quack/pii-sentinel
- Política de etiquetado: https://github.com/coo-quack/pii-sentinel/blob/main/docs/labeling-policy.md
- README del repositorio: https://github.com/coo-quack/pii-sentinel#readme
