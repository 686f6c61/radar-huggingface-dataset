# davolu/mamba-116m-python-async-db-footguns

## Resumen

El modelo `davolu/mamba-116m-python-async-db-footguns` es un clasificador de texto especializado en análisis estático de código Python, desarrollado por el usuario davolu y publicado bajo licencia Apache 2.0. Su función concreta es detectar tres tipos de errores de corrección en código Python: uso incorrecto de `async` (llamadas bloqueantes dentro de funciones asíncronas o corrutinas sin `await`), argumentos por defecto mutables y enlaces tardíos en bucles, y comparaciones incorrectas con `None` o literales.

El modelo se basa en una arquitectura Mamba (state-space model) de 116 millones de parámetros, cuantizada de forma nativa a 4 bits para ejecutarse íntegramente en CPU sin conexión a red. El repositorio ocupa aproximadamente 0,1 GB, con un archivo de modelo de 63,0 MB y un consumo de RAM de entre 118 y 131 MB. La longitud de contexto efectiva se define por una ventana local de 6 líneas antes y 6 después de la línea analizada, más la firma de la función contenedora.

Es relevante porque demuestra que un modelo de estado espacio pequeño y cuantizado puede competir con herramientas deterministas como Ruff, Bandit o Semgrep en la detección de footguns de Python, con mayor recall en bugs reales de `async` (94,0 % frente al 71,4 % de Ruff) a costa de menor precisión. Su enfoque en CPU y su tamaño reducido lo hacen apto para entornos de desarrollo locales, CI y auditorías de código sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (state-space model) |
| Parametros totales | 116M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana local de 6 lineas antes y 6 despues, mas la firma de la funcion contenedora (no se especifica un limite de tokens formal) |
| Tipos de cuantizacion | 4-bit nativo (modelo de 63,0 MB) |
| Idiomas soportados | code (Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio ocupa 0,1 GB; no se detalla el formato exacto) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mamba, un modelo de estado espacio (SSM) que procesa secuencias con coste lineal en lugar de la atención cuadrática de los transformers. Se trata de un modelo de 116 millones de parámetros, cuantizado de forma nativa a 4 bits, lo que reduce el archivo a 63,0 MB y permite inferencia exclusivamente en CPU con un consumo de RAM de 118 a 131 MB.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Sí se indica que el etiquetado de los conjuntos de evaluación se realizó mediante un etiquetador AST del proyecto y que los datos provienen de `the-stack-dedup` (solo licencias permisivas) y de commits reales de corrección de bugs en 1.050 repositorios públicos de GitHub con licencias permisivas. Los umbrales de decisión (0,99 para `async_misuse`, 0,69 para `mutable_default_late_binding` y 0,78 para `none_literal_compare`) se seleccionaron sobre un split de validación de 10.007 líneas maximizando F0.5 con un suelo de precisión de 0,85, y se congelaron antes de evaluar los conjuntos de test.

## Capacidades

- Clasificación de líneas de código Python en tres categorías de error: `async_misuse`, `mutable_default_late_binding` y `none_literal_compare`.
- Detección de llamadas bloqueantes dentro de `async def` (`time.sleep`, `requests.get/post`, `urllib.request.urlopen`, `subprocess.run/call/check_call/check_output`, `os.system`, `os.popen`) y de corrutinas invocadas sin `await`.
- Detección de argumentos por defecto mutables (`def f(x=[])`, `x={}`, `x=set()`) que se mutan o escapan, y de lambdas o `def` anidados en bucles que capturan la variable de iteración.
- Detección de comparaciones `x == None`, `x != None` y de `is`/`is not` con literales (`x is "a"`, `x is 0`), excluyendo `x is None`, `x is not None` y `== None` en constructores de consultas ORM que sobrecargan `==`.
- Análisis con contexto local: cada línea se evalúa junto con 6 líneas anteriores y 6 posteriores más la firma de la función contenedora.
- Ejecución completamente offline en CPU, sin envío de código a servicios externos.
- No se mencionan capacidades de generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso; el modelo es un clasificador de texto.

## Casos de uso

- Integración en pipelines de CI/CD: el modelo puede ejecutarse como paso de análisis estático sobre cada pull request para señalar líneas con `async_misuse`, `mutable_default_late_binding` o `none_literal_compare` antes del merge, con un coste de 118-131 MB de RAM y sin GPU.
- Revisión de código en entornos sin GPU: al ejecutarse en CPU con un archivo de 63 MB, es adecuado para portátiles de desarrollo o contenedores ligeros donde no hay acelerador disponible.
- Auditoría de repositorios heredados: su recall del 94,0 % en bugs reales de `async` lo hace útil para localizar llamadas bloqueantes en código asíncrono existente que herramientas como Ruff (71,4 % de recall) dejan pasar.
- Detección de footguns en código generado por LLM: el patrón de argumentos mutables por defecto y de comparaciones con `None` es frecuente en código sintetizado; el modelo puede filtrar esas líneas antes de aceptar una contribución.
- Análisis de seguridad de código propio sin fuga de datos: al ser offline y no requerir red, encaja en organizaciones que no pueden enviar código a servicios externos.
- Priorización de revisiones manuales: con una tasa de falsos positivos de 1,2 a 1,5 por cada 1.000 líneas limpias, el modelo puede usarse para ordenar líneas candidatas a revisión humana en lugar de bloquear automáticamente.
- Complemento a linters deterministas: combinado con Ruff o Bandit, cubre los casos de `async` que las reglas ASYNC210/220/221/222/251 no detectan, a cambio de una precisión menor (79,0 % en bugs reales frente al 100 % de Ruff).

## Benchmarks y rendimiento

Los resultados se midieron con el modelo 4-bit nativo en CPU, con umbrales congelados antes de la evaluación. Se comparan con Ruff en las mismas filas y las mismas tres comprobaciones, ejecutado sobre el archivo fuente completo de cada fila (Ruff 0.17.7).

### Conjunto de validación (val, 10.007 líneas, 4-bit nativo)

| Comprobacion | Precision | Recall | F0.5 |
|---|---|---|---|
| Async misuse (550 positivos) | 0,993 | 0,985 | 0,991 |
| Mutable default / late binding (462 positivos) | 0,996 | 0,989 | 0,994 |
| None / literal comparison (737 positivos) | 1,000 | 0,993 | 0,999 |
| **Global (micro)** | **0,997** | **0,990** | F0.5 medio **0,9947** |

Falsas alarmas: 0,7 por cada 1.000 líneas limpias (6 de 8.258 filas limpias marcadas).

### Conjunto test_general (14.510 líneas, 3.287 positivos)

| Comprobacion | Este modelo (4-bit C) | Ruff | Ruff strict |
|---|---|---|---|
| Async misuse (943 positivos) | **0,997 P / 0,992 R** (F0.5 0,996) | 0,999 P / 0,917 R | 0,999 P / 0,917 R |
| Mutable default / late binding (1.174 positivos) | **0,996 P / 0,986 R** (F0.5 0,994) | 0,991 P / 0,990 R | 0,991 P / 0,990 R |
| None / literal comparison (1.170 positivos) | **0,996 P / 0,998 R** (F0.5 0,996) | 0,997 P / 0,997 R | 0,989 P / 0,159 R |
| **Global (micro)** | **0,996 P / 0,992 R** | 0,995 P / 0,971 R | 0,994 P / 0,673 R |
| **F0.5 medio** | **0,9953** | 0,9897 | no disponible |
| **Falsas alarmas por 1.000 líneas limpias** | 1,2 | 1,3 | 1,2 |

### Conjunto test_real_bugs (29.543 líneas, 794 positivos)

| Comprobacion | Este modelo (4-bit C) | Ruff | Ruff strict |
|---|---|---|---|
| Async misuse (84 positivos) | 0,790 P / **0,940 R** (79/84, F0.5 0,816) | 1,000 P / 0,714 R | 1,000 P / 0,714 R |
| Mutable default / late binding (203 positivos) | 0,907 P / **0,966 R** (196/203, F0.5 0,918) | 1,000 P / 0,951 R | 1,000 P / 0,951 R |
| None / literal comparison (507 positivos) | **0,998 P / 0,988 R** (501/507, F0.5 0,996) | 1,000 P / 0,964 R | 1,000 P / 0,493 R |
| **Global (micro)** | 0,949 P / **0,977 R** | 1,000 P / 0,935 R | 1,000 P / 0,634 R |
| **F0.5 medio** | 0,9100 | **0,9697** | no disponible |
| **Falsas alarmas por 1.000 líneas limpias** | 1,5 | no disponible | no disponible |

## Requisitos de hardware

- VRAM: 0 GB; el modelo es solo CPU y no requiere GPU.
- RAM estimada: 118 a 131 MB en ejecución con el modelo 4-bit de 63,0 MB.
- GPU recomendadas: ninguna; el modelo está diseñado para ejecutarse en CPU.
- Cabe en cualquier equipo con al menos ~150 MB de RAM libre, incluidos portátiles y contenedores ligeros.
- Opciones de despliegue: no se especifican en la información disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El autor indica ejecución offline en CPU con el archivo 4-bit nativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (bugs reales, micro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| davolu/mamba-116m-python-async-db-footguns | Mamba SSM, clasificador | 116M | Ventana local ±6 líneas + firma | 0,949 P / 0,977 R | Apache 2.0 | Hugging Face |
| Ruff (reglas ASYNC210/220/221/222/251, B006, B023) | Linter determinista | no aplica | Archivo completo | 1,000 P / 0,935 R | MIT | PyPI / open source |
| Ruff strict | Linter determinista | no aplica | Archivo completo | 1,000 P / 0,634 R | MIT | PyPI / open source |
| Bandit 1.9.4 | Analizador de seguridad | no aplica | Archivo completo | no disponible en la información | Apache 2.0 | PyPI |
| Semgrep 1.189.0 | Analizador de patrones | no aplica | Archivo completo | no disponible en la información | Licencia propia (open source con restricciones) | SaaS / CLI |

La comparativa directa con modelos neuronales de la misma categoría no está disponible en la información proporcionada; las alternativas evaluadas son herramientas deterministas de análisis estático.

## Limitaciones y advertencias

- Precisión menor que Ruff en bugs reales de `async_misuse`: 79,0 % frente al 100 % de Ruff, aunque con mayor recall (94,0 % frente a 71,4 %). En el conjunto real global, el F0.5 medio es 0,9100 frente a 0,9697 de Ruff.
- Riesgo de falsos positivos: tasa de 1,2 a 1,5 falsas alarmas por cada 1.000 líneas limpias, lo que puede generar ruido en bases de código grandes.
- Alcance limitado a tres patrones concretos de Python; no detecta otros tipos de errores ni problemas de seguridad generales.
- Contexto local restringido: la decisión se toma con 6 líneas antes y 6 después más la firma de la función, por lo que patrones que dependan de contexto más amplio (por ejemplo, definiciones de clases o flujos entre archivos) pueden escaparse.
- Dependencia del etiquetador AST del proyecto para generar los datos de entrenamiento y evaluación; los sesgos de ese etiquetador pueden trasladarse al modelo.
- Evaluación limitada a código Python con licencias permisivas de `the-stack-dedup` y a 1.050 repositorios públicos de GitHub; el rendimiento en código propietario o con estilos muy distintos no está medido.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y la ausencia de garantías.
- No se dispone de información sobre sesgos lingüísticos, comportamiento con código no inglés (comentarios, identificadores) ni robustez ante código ofuscado.
- No se han publicado datos de latencia, throughput ni requisitos de versión de Python o de dependencias para la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/mamba-116m-python-async-db-footguns
- Ruff (referencia comparativa): https://docs.astral.sh/ruff/
- Bandit (referencia comparativa): https://bandit.readthedocs.io/
- Semgrep (referencia comparativa): https://semgrep.dev/
- the-stack-dedup (dataset citado): https://huggingface.co/datasets/bigcode/the-stack-dedup
