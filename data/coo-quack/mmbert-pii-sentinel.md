# coo-quack/mmBERT-pii-sentinel

## Resumen

mmBERT-pii-sentinel es un modelo de clasificación de tokens (token classification) obtenido por ajuste fino de `jhu-clsp/mmBERT-base`, desarrollado por el usuario coo-quack. Detecta información personal en texto y la marca como intervalos de caracteres: nombres de personas, direcciones de correo, teléfonos y números de identificación, tarjeta y cuenta. Se carga como un modelo estándar `ModernBertForTokenClassification`, por lo que funciona directamente con el pipeline de transformers.

Además de la cabeza de etiquetado de entidades, el modelo incorpora dos cabezas adicionales que evalúan el documento completo: un nivel de sensibilidad (`none`, `low`, `high`) y 19 categorías de información personal. Estas salidas las consume la herramienta `pii-sentinel`, que añade un conjunto de reglas basadas en expresiones regulares y ejecuta todo el análisis en local, sin enviar el texto a servicios externos.

El modelo cubre ocho idiomas (japonés, chino, coreano, inglés, francés, italiano, alemán y español) y está pensado para revisar documentos, mensajes, registros o conjuntos de datos antes de compartirlos o publicarlos, así como para ordenar documentos por sensibilidad. Su relevancia actual radica en que combina detección multilingüe de PII con una clasificación de sensibilidad alineada con el RGPD, la APPI japonesa y la CPRA estadounidense, en un paquete de 307,6 millones de parámetros con licencia MIT y ejecución totalmente local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) con cabeza de token classification (BIO) y dos cabezas de documento (nivel de sensibilidad y 19 categorias) |
| Parametros totales | 307.563.307 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de entrenamiento de 1024 tokens (textos mas largos deben dividirse o procesarse con la herramienta pii-sentinel) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | ja, zh, ko, en, fr, it, de, es (8 idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca transformers; repo de 3.7 GB) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder basado en ModernBERT, y se ajusta como `ModernBertForTokenClassification` para emitir etiquetas BIO sobre entidades de información personal. La cabeza de tokens reconoce nombres de persona, correos electrónicos, teléfonos, identificadores nacionales y gubernamentales, pasaportes y permisos de conducir, tarjetas de crédito, cuentas bancarias, direcciones postales, fechas de nacimiento y otros grupos, incluyendo categorías explícitamente "no personales" (correos y teléfonos corporativos, direcciones de empresa, números de seguimiento y series de producto) con el fin de no confundirlas con datos personales.

Sobre esa base, el modelo añade dos cabezas a nivel de documento: una clasifica la sensibilidad en `none`, `low` o `high`, y otra asigna 19 categorías de información personal (salud, datos biométricos o genéticos, religión, opinión política, orientación sexual, situación migratoria, credenciales, registros laborales o penales, etc.). Las reglas de etiquetado siguen el RGPD, la Ley japonesa de Protección de Información Personal (APPI) y la CPRA. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la documentación proporcionada.

## Capacidades

- Detección de entidades con etiquetado BIO: `PERSON`, `EMAIL`, `EMAIL_GENERIC`, `PHONE`, `PHONE_CORPORATE`, `MY_NUMBER`, `NATIONAL_ID`, `PASSPORT_LICENCE`, `CREDIT_CARD`, `BANK_ACCOUNT`, `ORDER_TRACKING`, `SERIAL`, `ADDRESS`, `ADDRESS_CORPORATE`, `DATE_OF_BIRTH`, `EMPLOYMENT` y otros grupos incluidos en la política de etiquetado.
- Clasificación de sensibilidad del documento completo en tres niveles: `none`, `low` y `high`.
- Clasificación en 19 categorías de información personal (salud, datos biométricos, genéticos, religión, opinión política, afiliación sindical, vida sexual, orientación sexual, ciudadanía o inmigración, ubicación precisa, credenciales, comunicaciones privadas, registros de RRHH o penales, etc.).
- Capacidad multilingüe en ocho idiomas (ja, zh, ko, en, fr, it, de, es).
- Ejecución local: la herramienta `pii-sentinel` procesa el texto íntegramente en la máquina del usuario; la única conexión de red es la descarga inicial del modelo.
- Integración con pipelines de CI para escaneo automatizado, con informe en JSON.
- Soporte de tool calling: no disponible (el modelo es de clasificación de tokens, no generativo).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Modo de razonamiento (thinking), visión o audio: no disponible.

## Casos de uso

- Revisión previa de documentos compartidos: antes de enviar un documento a un cliente o publicarlo, se ejecuta `pii-sentinel` para identificar nombres, correos y teléfonos con sus intervalos de caracteres; la clasificación `high` permite priorizar qué documentos requieren revisión manual antes de salir.
- Escaneo de registros y logs de aplicación: el modelo identifica IP de personas, identificadores, credenciales y números de cuenta en logs que van a compartirse para depuración, reduciendo el riesgo de filtrar datos personales al adjuntar registros en tickets o informes.
- Depuración de conjuntos de datos para entrenamiento: antes de publicar o reutilizar un dataset, se analiza la presencia de información personal y se ordenan los documentos por sensibilidad, con especial atención a los marcados como `high` (salud, datos biométricos, registros penales).
- Cumplimiento normativo en flujos de CI: la herramienta soporta su uso en CI, de modo que un paso de pipeline puede escanear ficheros o artefactos y bloquear la publicación si detecta categorías `high` (documenta la integración en el README del repositorio).
- Gestión de solicitudes de acceso o eliminación de datos (RGPD, APPI, CPRA): permite localizar dónde aparecen datos personales de un titular en repositorios de documentos y ordenar su localización por categoría.
- Atención al cliente y transcripciones: los mensajes multilingües (ocho idiomas) se pueden filtrar antes de enviarse a herramientas externas de análisis, detectando nombres, teléfonos y correos.
- Traducción y publicación de contenidos: al pasar textos de japonés, chino o coreano a otros idiomas públicos, el modelo ayuda a identificar fechas de nacimiento, direcciones postales y números de identificación que deberían redactarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente un ejemplo de uso (detección de `PERSON`, `PHONE` y `EMAIL` en una frase de prueba con puntuaciones de 0,98–1,0) y una sección de evaluación sin cifras reproducidas en la información proporcionada.

## Requisitos de hardware

- Parámetros totales: 307.563.307; el tamaño del repositorio es de 3,7 GB, coherente con pesos en fp32 (no se indica la disponibilidad de variantes cuantizadas).
- VRAM estimada para inferencia: no se proporciona una cifra en la información; para un modelo de ~308 M de parámetros en fp16 se sitúa en el orden de 1 GB de pesos, más activaciones, aunque este dato no está confirmado en la documentación.
- GPU recomendadas: no disponible (el autor no publica lista de GPU probadas).
- Encaje en GPU de consumo: no confirmado en la información proporcionada.
- Opciones de despliegue: transformers `pipeline` (`token-classification`) con Python; la herramienta de línea de comandos `pii-sentinel` (requiere `uv`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que se probó con transformers 5.18 y torch 2.14.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Rendimiento comparado | Disponibilidad |
|---|---|---|---|---|---|---|
| mmBERT-pii-sentinel | 307,6 M | Ventana de 1024 tokens | Token classification PII + sensibilidad de documento | MIT | No publicado | Hugging Face |
| jhu-clsp/mmBERT-base | No disponible | No disponible | Modelo base multilingüe (encoder ModernBERT) | No disponible | No aplica | Hugging Face |
| Otros detectores de PII multilingües | No disponible | No disponible | Detección de PII | Variable | No disponible | No disponible en la información |

La información proporcionada no incluye cifras de rendimiento ni especificaciones de modelos competidores directos, por lo que la comparativa cuantitativa no está disponible. La diferencia funcional frente al modelo base es que este únicamente se usa como backbone y el modelo finetuneado añade las etiquetas BIO de PII y las dos cabezas de documento.

## Limitaciones y advertencias

- El propio autor lo describe como una ayuda de cribado y no como una garantía: fallará en detectar parte de la información personal y no debe ser la única salvaguarda para datos que no pueden filtrarse.
- No está diseñado para anonimizar texto con validez legal; es decir, no sustituye un proceso de anonimización conforme a la norma aplicable.
- La ventana de entrenamiento es de 1024 tokens; los textos más largos deben segmentarse, por lo que el modelo puede perder entidades que crucen los límites de los fragmentos si se divide de forma ingenua.
- Riesgo de falsos positivos y negativos inherente a la detección de entidades; la model card solo muestra un ejemplo con puntuaciones altas, sin métricas de precisión o recall.
- La definición de qué es información personal depende de reglas documentadas (RGPD, APPI, CPRA) y del criterio de personajes fallecidos frente a vivos; puede no encajar con normativas de otras jurisdicciones.
- Sesgos no documentados en la información disponible.
- La licencia MIT permite uso comercial sin restricciones de atribución más allá de conservar el aviso de copyright y la licencia.
- En producción, la salida del modelo depende de la herramienta `pii-sentinel` para el nivel de sensibilidad y las categorías, con una versión concreta indicada en la documentación (`v0.6.9`); cambios de versión de la herramienta pueden alterar el comportamiento del post-procesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coo-quack/mmBERT-pii-sentinel
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio de la herramienta: https://github.com/coo-quack/pii-sentinel
- Política de etiquetado: https://github.com/coo-quack/pii-sentinel/blob/main/docs/labeling-policy.md
- README de la herramienta (opciones, informe JSON, uso en CI): https://github.com/coo-quack/pii-sentinel#readme
- Instalación de uv: https://docs.astral.sh/uv/getting-started/installation/
- Licencia MIT: https://opensource.org/licenses/MIT
