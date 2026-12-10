# coo-quack/mmBERT-pii-sentinel

## Resumen

mmBERT-pii-sentinel es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en textos multilingües. Lo desarrolla el autor independiente coo-quack y se publica bajo licencia MIT. Se trata de un fine-tuning del modelo base jhu-clsp/mmBERT-base, un transformer de tipo encoder (ModernBERT) con 307,6 millones de parámetros, adaptado mediante una cabeza de clasificación BIO para etiquetar tramos de caracteres correspondientes a nombres de personas, correos electrónicos, teléfonos, direcciones, documentos de identidad, tarjetas y cuentas bancarias, entre otras categorías.

El modelo resuelve un problema concreto y muy demandado en entornos de desarrollo y cumplimiento normativo: la necesidad de revisar documentos, mensajes, registros (logs) o conjuntos de datos antes de compartirlos, publicarlos o enviarlos a servicios externos, detectando la presencia de datos personales. Además de la cabeza de etiquetado por tokens, incorpora dos cabezas adicionales que clasifican el documento completo: un nivel de sensibilidad (`none`, `low`, `high`) y 19 categorías de información personal, alineadas con el RGPD europeo, la ley japonesa de protección de información personal y la CPRA californiana.

Es relevante ahora porque los flujos de trabajo con modelos de lenguaje y agentes envían cada vez más texto a APIs externas, y disponer de una herramienta local, ligera (3,7 GB de repositorio) y multilingüe para el cribado previo de PII reduce el riesgo de fuga de datos. El modelo cubre ocho idiomas (japonés, chino, coreano, inglés, francés, italiano, alemán y español) y se integra tanto con la librería `transformers` como con la herramienta de línea de comandos pii-sentinel, que añade reglas regex y ejecuta todo el análisis en la máquina local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), con cabeza de token classification y dos cabezas de clasificación de documento |
| Parametros totales | 307.563.307 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Ventana de entrenamiento de 1024 tokens; textos más largos deben dividirse en fragmentos |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | ja, zh, ko, en, fr, it, de, es |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder de la familia ModernBERT, y se ha afinado como `ModernBertForTokenClassification`. La cabeza principal emite etiquetas BIO sobre grupos de entidades que distinguen, por un lado, información personal real (PERSON, EMAIL, PHONE, MY_NUMBER, NATIONAL_ID, PASSPORT_LICENCE, CREDIT_CARD, BANK_ACCOUNT, ADDRESS, DATE_OF_BIRTH, EMPLOYMENT, entre otras) y, por otro, entidades no personales que el modelo aprende a no confundir con datos personales (EMAIL_GENERIC, PHONE_CORPORATE, ADDRESS_CORPORATE, ORDER_TRACKING, SERIAL). Sobre la misma representación se añaden dos cabezas de clasificación a nivel de documento: una de tres niveles de sensibilidad y otra de 19 categorías de PII.

El entrenamiento se realizó sobre ventanas de 1024 tokens, según indica la model card. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; al tratarse de un modelo de clasificación, cabría esperar un ajuste supervisado con anotaciones BIO y etiquetas de documento, pero este extremo no se confirma en la documentación proporcionada. La política de etiquetado sigue criterios normativos (RGPD, ley japonesa y CPRA) y distingue, por ejemplo, entre personas vivas y fallecidas a efectos de consideración como dato personal.

## Capacidades

- Detección de PII a nivel de span de caracteres con etiquetas BIO: nombres de persona, correo electrónico, teléfono, dirección postal, fecha de nacimiento, documento nacional de identidad, pasaporte o carné de conducir, tarjeta de crédito, cuenta bancaria, número individual japonés (My Number), entre otros.
- Distinción entre entidades personales y no personales (correos genéricos de rol, teléfonos corporativos, direcciones de empresas, números de pedido o seguimiento y números de serie), lo que reduce falsos positivos en documentos comerciales.
- Clasificación de sensibilidad a nivel de documento en tres niveles (`none`, `low`, `high`), con criterios alineados con categorías especiales de datos del RGPD.
- Clasificación en 19 categorías de información personal (salud, datos biométricos o genéticos, religión, opinión política, orientación sexual, situación migratoria, credenciales, comunicaciones privadas, registros de recursos humanos o penales, etc.).
- Capacidad multilingüe en ocho idiomas: japonés, chino, coreano, inglés, francés, italiano, alemán y español.
- Integración directa con el pipeline `token-classification` de `transformers` mediante `aggregation_strategy="simple"`.
- Soporte de análisis completo de documentos mediante la herramienta pii-sentinel, que añade reglas regex, post-procesado y generación de informes JSON.
- No se documenta soporte de tool calling, agentes, visión ni audio; es un modelo exclusivamente de clasificación de texto.

## Casos de uso

- Cribado previo al envío de prompts a APIs externas: antes de mandar un texto a un modelo de lenguaje alojado en la nube, el modelo etiqueta nombres, correos y teléfonos para que un paso de anonimización o de bloqueo actúe en consecuencia; su ventana de 1024 tokens permite procesar mensajes y fragmentos de conversación habituales.
- Revisión de registros (logs) de aplicaciones: se escanean trazas y mensajes de error en busca de PII antes de almacenarlos en sistemas de observabilidad o compartirlos con terceros, aprovechando la distinción entre datos personales y datos corporativos para no generar ruido.
- Clasificación y triaje de documentos por sensibilidad: la cabeza de nivel de documento permite ordenar un repositorio y priorizar la revisión manual de los documentos marcados como `high`, que incluyen datos de salud, identificadores oficiales o información financiera.
- Cumplimiento normativo y auditoría interna: la detección de categorías alineadas con el RGPD, la ley japonesa y la CPRA facilita inventariar qué tipos de datos personales contiene un conjunto de datos antes de un tratamiento o una publicación.
- Preparación de datasets para entrenamiento o publicación: se detectan y eliminan identificadores personales de corpus multilingües antes de liberarlos o de usarlos en pipelines de aprendizaje automático.
- Análisis local de documentos confidenciales: la herramienta pii-sentinel ejecuta todo el escaneo en la máquina del usuario, con la única conexión de red para descargar el modelo, lo que encaja en entornos con requisitos estrictos de confidencialidad.
- Filtrado en pipelines de CI/CD: la generación de informes JSON permite integrar el escaneo como paso automatizado que falle la build si se detectan datos personales en ficheros de configuración, fixtures o documentación.
- Atención al cliente y gestión de tickets: se pueden revisar conversaciones multi-turno (divididas en fragmentos de 1024 tokens) para enmascarar datos personales antes de que se almacenen o se analicen con otras herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 307,6 millones de parámetros; en precisión completa (fp32) requiere aproximadamente 1,2 GB solo para los pesos, y en fp16/bf16 alrededor de 0,6 GB, a lo que hay que sumar la memoria de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problema, aunque para un encoder de este tamaño la GPU no es imprescindible.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna con 4 GB o más de VRAM; también puede ejecutarse en CPU con latencia aceptable para volúmenes moderados.
- Opciones de despliegue: `transformers` (pipeline de token-classification), la herramienta pii-sentinel (vía `uvx`), y potencialmente servidores de inferencia compatibles con modelos de `transformers` como TGI o vLLM; no se documentan integraciones específicas con llama.cpp u Ollama en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| mmBERT-pii-sentinel | 307,6 M | 1024 tokens (ventana de entrenamiento) | 8 (ja, zh, ko, en, fr, it, de, es) | MIT | Detección de PII y clasificación de sensibilidad |
| mmBERT-base (modelo base) | no disponible | no disponible | multilingüe | no disponible | Encoder base, sin fine-tuning de PII |
| Modelos NER multilingües genéricos (p. ej. variantes de XLM-R o mBERT afinadas para NER) | variable (a partir de ~270 M) | variable | variable | variable | Reconocimiento de entidades nombradas, sin categorías específicas de PII ni niveles de sensibilidad |

No se dispone en la información proporcionada de resultados de benchmarks que permitan comparar el rendimiento de mmBERT-pii-sentinel con alternativas concretas; la comparación anterior es estructural y de licencia, no de rendimiento.

## Limitaciones y advertencias

- El propio autor lo describe como una ayuda de cribado, no como una garantía: puede pasar por alto información personal y no debe ser la única salvaguarda para datos que no pueden filtrarse.
- No está diseñado para anonimizar texto con fines legales.
- El modelo se entrenó con ventanas de 1024 tokens; los textos más largos deben dividirse, lo que puede romper entidades que crucen los límites de fragmento.
- Riesgo de alucinación o de falsos positivos y negativos en la clasificación de entidades y de niveles de sensibilidad; la salida debe tratarse como una señal probabilística, no como una certeza.
- No se documentan en la información disponible los sesgos conocidos del modelo ni la composición del dataset de entrenamiento, lo que dificulta evaluar su cobertura y equidad entre idiomas y dominios.
- La cobertura lingüística se limita a ocho idiomas; otros idiomas no están soportados explícitamente.
- Aunque la licencia es MIT y permite uso comercial, conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-base antes de un despliegue en producción.
- La herramienta pii-sentinel requiere `uv` y realiza una descarga inicial del modelo; el análisis posterior es local, pero el modelo no incluye por sí mismo las reglas regex ni el post-procesado, que aportan valor añadido al flujo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coo-quack/mmBERT-pii-sentinel
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio de la herramienta pii-sentinel: https://github.com/coo-quack/pii-sentinel
- Política de etiquetado: https://github.com/coo-quack/pii-sentinel/blob/main/docs/labeling-policy.md
- README de la herramienta: https://github.com/coo-quack/pii-sentinel#readme
- Guía de instalación de uv: https://docs.astral.sh/uv/getting-started/installation/
