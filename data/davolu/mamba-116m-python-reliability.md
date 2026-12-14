# davolu/mamba-116m-python-reliability

## Resumen

Mamba 116M Python Production Reliability Scanner es un modelo de clasificación de texto basado en arquitectura de espacio de estados (SSM, tipo Mamba) desarrollado por el usuario davolu. Su propósito es escanear código Python línea a línea para detectar tres problemas concretos de fiabilidad en producción: llamadas bloqueantes sin timeout, fugas de recursos (handles no cerrados) y excepciones silenciadas. El modelo analiza cada línea junto con una ventana local de contexto (6 líneas anteriores y posteriores más la firma de la función contenedora).

Con 116 millones de parámetros y una versión nativa cuantizada a 4 bits de 63,05 MB, el modelo está diseñado para ejecutarse íntegramente en CPU y de forma offline, con un consumo de RAM estimado entre 116 y 130 MB. Esto lo posiciona como una alternativa ligera a analizadores estáticos tradicionales como Bandit, Semgrep o Ruff, con la particularidad de que no requiere enviar código a servicios externos.

Su relevancia radica en que combina la eficiencia de los modelos SSM con una tarea muy específica de seguridad y calidad de código, ofreciendo métricas de precisión y recall competitivas frente a herramientas estáticas consolidadas en la detección de excepciones silenciadas y timeouts ausentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mamba (state-space model, SSM) |
| Parámetros totales | 116M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana local de 6 líneas antes y 6 después más firma de función) |
| Tipos de cuantización | 4 bits nativa (fichero de 63,05 MB) |
| Idiomas soportados | Código Python |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (tamaño del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mamba, un modelo de espacio de estados (SSM) que procesa secuencias con complejidad lineal en lugar de la complejidad cuadrática de la atención estándar en transformers. Esta elección arquitectónica es coherente con el objetivo de despliegue en CPU con bajo consumo de memoria. El modelo tiene 116 millones de parámetros y se distribuye en una versión nativa cuantizada a 4 bits que ocupa 63,05 MB.

La tarea es de clasificación de texto a nivel de línea, con tres etiquetas posibles: `missing_timeout`, `resource_leak` y `swallowed_exception`. El modelo recibe cada línea de código junto con una ventana local de contexto (6 líneas anteriores y posteriores, más la firma de la función contenedora). Los datos de entrenamiento no se detallan en la información disponible, aunque se mencionan conjuntos de validación y test derivados de the-stack-dedup (solo licencias permisivas) y de commits reales de corrección de bugs en 935 repositorios públicos de GitHub con licencias permisivas. Los umbrales de decisión (0,83 para missing timeout, 0,96 para resource leak y 0,25 para swallowed exception) se seleccionaron sobre un split de validación de 11.441 líneas con un suelo de precisión de 0,85 y se congelaron antes de la evaluación en test.

## Capacidades

- Detección de llamadas bloqueantes sin timeout: identifica `requests.get/post`, `urllib.request.urlopen`, `socket.create_connection`, `http.client`, `smtplib`, `ftplib`, `imaplib`, `poplib`, `telnetlib`, `xmlrpc`, `sock.connect` sin `settimeout`, `redis` sin `socket_timeout`, `psycopg2.connect` sin `connect_timeout`, llamadas a `subprocess` en código de servidor o worker, y cualquiera de estas con `timeout=None` explícito.
- Detección de fugas de recursos: identifica handles de fichero, socket, base de datos, sesión o ficheros temporales que nunca se cierran, incluyendo `open(p)` sin cierre, uso inline como `open(p).read()` o `json.load(open(p))`, `sqlite3.connect(db).execute(...)`, `requests.Session().get(...)` y descriptores de `tempfile.mkstemp()` descartados.
- Detección de excepciones silenciadas: identifica handlers amplios (`except:`, `except Exception`, `except BaseException`) cuyo cuerpo solo hace `pass`, `...`, `continue`, `break` o devuelve un valor falsy sin logging ni re-raise, así como `with contextlib.suppress(Exception)`.
- Clasificación a nivel de línea con contexto local (ventana de 6 líneas antes y después más firma de función).
- Ejecución completamente offline en CPU sin envío de código a servicios externos.
- No se mencionan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Integración en pipelines de CI/CD para análisis estático de código Python: el modelo puede ejecutarse como un paso adicional en el pipeline que escanea cada fichero modificado y marca líneas con problemas de fiabilidad antes de fusionar un pull request, gracias a su ejecución en CPU sin dependencias externas.
- Auditoría de seguridad de código heredado: permite escanear repositorios completos en busca de llamadas de red sin timeout y handles sin cerrar que podrían provocar cuelgues de workers en producción, sin necesidad de infraestructura GPU.
- Revisión de código en entornos con requisitos de privacidad: al ejecutarse completamente offline, es adecuado para organizaciones que no pueden enviar código a servicios en la nube, como entornos sanitarios, financieros o gubernamentales.
- Detección de excepciones silenciadas en bases de código grandes: con un recall del 100% en el conjunto general y del 99,2% en commits reales de corrección, el modelo puede priorizar líneas candidatas para revisión manual en proyectos con miles de ficheros.
- Formación y mentoría de desarrolladores: el modelo puede señalar patrones concretos de malas prácticas (como `except Exception: pass`) en ejercicios o revisiones de código, sirviendo como herramienta educativa con explicaciones basadas en los tres checks definidos.
- Preprocesamiento para herramientas de remediación automática: las líneas marcadas pueden alimentar sistemas que propongan parches automáticos (añadir `timeout=`, convertir `open()` en context manager, añadir logging en handlers), reduciendo el espacio de búsqueda de dichos sistemas.
- Monitorización de calidad en repositorios de código abierto: permite generar informes periódicos de deuda técnica relacionada con fiabilidad en producción sin coste de infraestructura GPU.

## Benchmarks y rendimiento

Resultados medidos en conjuntos de test retenidos (el modelo en versión 4-bit nativa en CPU):

### test_general (15.570 líneas, 3.407 positivos)

| Check | Este modelo (4-bit C) | Bandit | Semgrep (p/gitlab) | Ruff | Ruff strict |
|---|---|---|---|---|---|
| Missing timeout (1.070 positivos) | 0,967 P / 0,977 R (F0,5 0,969) | 0,587 P / 0,651 R | 0,594 P / 0,650 R | 1,000 P / 0,664 R | 1,000 P / 0,664 R |
| Resource leak (1.201 positivos) | 0,972 P / 0,912 R (F0,5 0,959) | sin regla / 0,000 R | sin flags / 0,000 R | 0,620 P / 0,779 R | 0,620 P / 0,779 R |
| Swallowed exception (1.136 positivos) | 1,000 P / 1,000 R (F0,5 1,000) | 0,978 P / 0,715 R | sin flags / 0,000 R | 0,782 P / 0,998 R | 0,978 P / 0,727 R |
| Overall (micro) | 0,980 P / 0,962 R | 0,748 P / 0,443 R | 0,594 P / 0,204 R | 0,758 P / 0,816 R | 0,807 P / 0,725 R |
| Falsas alarmas por 1.000 líneas limpias | 5,6 | 41,7 | 38,9 | 73,0 | 48,6 |

### test_real_bugs (29.013 líneas, 1.135 positivos)

| Check | Este modelo (4-bit C) | Bandit | Semgrep (p/gitlab) | Ruff | Ruff strict |
|---|---|---|---|---|---|
| Missing timeout (405 positivos) | 0,947 P / 0,978 R (396/405) | 0,984 P / 0,778 R | 1,000 P / 0,763 R | 1,000 P / 0,775 R | 1,000 P / 0,775 R |
| Resource leak (239 positivos) | 0,986 P / 0,891 R (213/239) | sin regla / 0,000 R | sin flags / 0,000 R | 0,751 P / 0,795 R | no disponible |
| Swallowed exception (491 positivos) | 0,894 P / 0,992 R (487/491) | 0,772 P / 0,772 R | sin flags / 0,000 R | no disponible | no disponible |

En validación, el modelo 4-bit nativo obtiene 0,978 de precisión micro y 0,963 de recall micro. Las versiones de herramientas comparadas son Bandit 1.9.4, Semgrep 1.189.0 y Ruff 0.17.7.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (ejecución en CPU).
- RAM estimada: entre 116 y 130 MB.
- GPU recomendadas: no requiere GPU; diseñado para CPU.
- Cabe en cualquier consumer GPU y en CPU de gama baja.
- Opciones de despliegue: no se especifican en la información disponible; el modelo se distribuye con un fichero de 63,05 MB en cuantización 4-bit para ejecución en CPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mamba 116M Python Reliability | SSM (Mamba) | 116M | Ventana local (6+6 líneas + firma) | Clasificación de líneas Python (3 checks) | Apache 2.0 | Hugging Face |
| Bandit 1.9.4 | Analizador estático (reglas) | No aplica | Fichero completo | Seguridad Python | Apache 2.0 | PyPI |
| Semgrep 1.189.0 | Analizador estático (patrones) | No aplica | Fichero completo | Seguridad y calidad multi-lenguaje | LGPL 2.1 | PyPI |
| Ruff 0.17.7 | Linter estático (Rust) | No aplica | Fichero completo | Calidad y estilo Python | MIT | PyPI |

La comparativa de rendimiento se detalla en la sección de benchmarks: el modelo supera a Bandit, Semgrep y Ruff en recall para las tres comprobaciones, con una tasa de falsas alarmas de 5,6 por 1.000 líneas limpias frente a 41,7 de Bandit, 38,9 de Semgrep y 73,0 de Ruff.

## Limitaciones y advertencias

- El modelo solo cubre tres checks concretos de fiabilidad (missing timeout, resource leak, swallowed exception); no detecta otras categorías de vulnerabilidades o malas prácticas.
- El análisis es a nivel de línea con una ventana local de 6 líneas antes y después más la firma de función; problemas que requieran contexto más amplio (por ejemplo, flujo de datos entre funciones o ficheros) pueden no detectarse.
- Solo soporta código Python; no se menciona soporte para otros lenguajes.
- En el conjunto test_real_bugs, la precisión en swallowed exception baja al 89,4% (frente al 100% en test_general), lo que implica falsos positivos en código real.
- En missing timeout sobre test_real_bugs, Bandit, Semgrep y Ruff alcanzan mayor precisión (98,4%, 100% y 100% respectivamente) que este modelo (94,7%), aunque con menor recall.
- La detección de resource leak en test_real_bugs tiene un recall del 89,1% (213 de 239), inferior al de swallowed exception y missing timeout.
- No se dispone de información sobre sesgos del modelo, comportamiento en código generado por IA, ni robustez frente a código ofuscado o patrones poco comunes.
- Aunque la licencia es Apache 2.0 (permite uso comercial), no se detallan restricciones adicionales ni términos de uso responsable en la información disponible.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.
- No se especifica el formato de pesos ni las herramientas de inferencia compatibles (por ejemplo, si requiere un runtime Mamba específico).

## Enlaces

- Hugging Face: https://huggingface.co/davolu/mamba-116m-python-reliability
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
