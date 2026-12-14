# davolu/mamba-116m-python-security-scanner

## Resumen

Mamba 116M Python Security Scanner es un modelo de clasificación de texto especializado en la detección de vulnerabilidades en código Python, desarrollado por el usuario davolu y publicado en Hugging Face. Se basa en una arquitectura de espacio de estados (SSM, familia Mamba) con 116 millones de parámetros y está entrenado para analizar líneas de código junto con una ventana local de contexto (6 líneas anteriores y posteriores, más la firma de la función contenedora) y señalar cinco problemas de seguridad concretos: inyección SQL, configuración web insegura, criptografía débil, uso peligroso de `eval`/`exec` y verificación TLS desactivada.

Su relevancia radica en que ofrece un análisis estático ligero que se ejecuta íntegramente en CPU y de forma offline, con un archivo de modelo cuantizado a 4 bits de 63,1 MB y un consumo de unos 122 MB de RAM. El autor lo compara con herramientas consolidadas como Bandit y Semgrep sobre conjuntos de validación con CVEs reales y código Python general, reportando métricas de precisión y recall en su model card. El modelo está orientado a un pipeline de clasificación (`text-classification`) y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (state-space model, SSM) |
| Parametros totales | 116M (según el ID del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la ventana de análisis es de 6 líneas antes y 6 después más la firma de la función |
| Tipos de cuantizacion | 4 bits en grupos de 64 (`v2_int4g64.cr4`); exportación `int4g64_all` en safetensors |
| Idiomas soportados | `code` (Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.cr4` (formato empaquetado propio leído por `cr4run`); safetensors en exportación `int4g64_all` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mamba (state-space model) de 116 millones de parámetros, diseñada para procesar secuencias de código con un tokenizador BPE a nivel de byte propio de 32.768 entradas de vocabulario. El escaneo opera línea a línea con una ventana local de contexto de 6 líneas previas y 6 posteriores, además de la firma de la función que contiene la línea analizada, lo que permite detectar patrones que dependen del contexto inmediato del código.

El modelo se distribuye con pesos cuantizados nativamente a 4 bits en grupos de 64, empaquetados en el formato `.cr4`. El autor incluye un runtime nativo en C con OpenMP y AVX-512 (`cr4run`) que reproduce las decisiones del modelo PyTorch de 4 bits: según la model card, coincidió en las 16.920 decisiones de umbral evaluadas, con una diferencia máxima de probabilidad de 1,3e-5. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Detección de inyección SQL: identifica consultas SQL construidas con formateo de cadenas, operador `%`, f-strings o concatenación en lugar de parámetros enlazados.
- Detección de configuración web insegura: por ejemplo `DEBUG = True`, binding a todas las interfaces, autoescape de plantillas inseguro o ajustes de framework inseguros.
- Detección de criptografía débil: uso de MD5 o SHA1 para hashing, cifrados débiles o tamaños de clave insuficientes.
- Detección de `eval`/`exec` peligrosos: evaluación o ejecución de cadenas dinámicas.
- Detección de verificación TLS desactivada: por ejemplo `verify=False` o contextos SSL no verificados.
- Clasificación por línea con contexto local (ventana de 6 líneas antes y después más firma de función).
- Ejecución offline en CPU, sin envío de código a servicios externos.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Integración en pipelines de CI/CD: el escáner puede ejecutarse sobre un directorio de proyecto Python (`scan_focused5.py path/to/project`) para bloquear merges que introduzcan patrones de inyección SQL, `eval`/`exec` o TLS desactivado, con un coste de CPU bajo (17,77 líneas/s con 4 hilos).
- Revisión de código en entornos con requisitos de privacidad: al ejecutarse completamente offline en CPU con unos 122 MB de RAM, es adecuado para escanear repositorios en máquinas sin GPU y sin conexión a internet, donde el código no puede salir del entorno.
- Triaje de hallazgos en auditorías de seguridad: al reportar precisión y falsos positivos por cada 1.000 líneas limpias, puede usarse como primera pasada para priorizar líneas candidatas antes de una revisión manual o de una herramienta más pesada.
- Análisis de código heredado o de terceros: permite escanear grandes bases de código Python en busca de configuraciones web inseguras y criptografía débil sin necesidad de infraestructura de GPU.
- Detección de regresiones de seguridad en pull requests: combinado con el runtime nativo `cr4run`, puede ejecutarse en cada commit sobre los archivos modificados para señalar líneas con `verify=False` o `eval`/`exec`.
- Educación y formación en desarrollo seguro: el modelo puede señalar ejemplos concretos de código vulnerable con las cinco categorías, sirviendo como herramienta de apoyo en talleres de seguridad.
- Pre-filtrado en pipelines de análisis más costosos: al ser ligero, puede descartar líneas limpias antes de pasar el código a analizadores semánticos o a revisión humana.

## Benchmarks y rendimiento

Resultados combinados sobre las cinco comprobaciones (precisión micro, recall, F0.5 y falsos positivos por 1.000 líneas limpias):

| Conjunto de validación | Escáner | Precision | Recall | F0.5 | Falsos positivos / 1.000 líneas limpias |
|---|---|---|---|---|---|
| real_cve_test | Este modelo (4-bit) | 0,909 | 0,675 | 0,850 | 90,2 |
| real_cve_test | Bandit | 0,887 | 0,436 | 0,735 | 73,8 |
| real_cve_test | Semgrep | 0,667 | 0,012 | 0,057 | 8,2 |
| real_cve_evalonly | Este modelo (4-bit) | 0,880 | 0,524 | 0,775 | 42,3 |
| real_cve_evalonly | Bandit | 0,821 | 0,365 | 0,657 | 46,9 |
| real_cve_evalonly | Semgrep | 0,500 | 0,016 | 0,070 | 9,4 |
| general-code label set | Este modelo (4-bit) | 0,761 | 0,869 | 0,780 | 38,0 |
| general-code label set | Bandit | 0,452 | 0,717 | 0,488 | 121,0 |
| general-code label set | Semgrep | 0,540 | 0,616 | 0,554 | 73,1 |

Resultados por comprobación en `real_cve_test` (precisión / recall):

| Comprobación | Positivos | Este modelo | Bandit | Semgrep |
|---|---|---|---|---|
| Inyección SQL | 154 | 0,924 / 0,708 | 0,896 / 0,448 | sin flags / 0,000 |
| eval/exec | 2 | 0,500 / 0,500 | 0,667 / 1,000 | 0,667 / 1,000 |

Resultados por comprobación en `real_cve_evalonly`:

| Comprobación | Positivos | Este modelo | Bandit | Semgrep |
|---|---|---|---|---|
| Inyección SQL | 119 | 0,886 / 0,521 | 0,833 / 0,378 | 0,500 / 0,008 |
| TLS desactivado | 3 | 1,000 / 1,000 | sin flags / 0,000 | sin flags / 0,000 |
| eval/exec | 2 | 0,500 / 0,500 | 0,500 / 0,500 | 0,500 / 0,500 |

Resultados por comprobación en `general-code label set`:

| Comprobación | Positivos | Este modelo | Bandit | Semgrep |
|---|---|---|---|---|
| Inyección SQL | 15 | 0,619 / 0,867 | 0,438 / 0,933 | 1,000 / 0,067 |
| Configuración web insegura | 17 | 0,833 / 0,882 | 0,367 / 0,647 | 0,625 / 0,588 |
| Criptografía débil | 8 | 0,800 / 0,500 | 0,111 / 0,500 | 0,108 / 0,500 |
| eval/exec | 31 | 0,788 / 0,839 | 0,619 / 0,839 | 0,698 / 0,968 |
| TLS desactivado | 28 | 0,778 / 1,000 | 0,941 / 0,571 | 1,000 / 0,571 |

Rendimiento del runtime nativo 4-bit (`cr4run`):

| Métrica | 4 hilos | 1 hilo |
|---|---|---|
| Velocidad | 17,77 líneas/s (2.899 tokens/s) | 4,47 líneas/s |
| RAM pico | 121,9 MB | 80,8 MB |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para ejecutarse en CPU.
- RAM: aproximadamente 122 MB en pico con 4 hilos y 80,8 MB con 1 hilo.
- CPU: Linux x86-64 con AVX-512 (el binario `cr4run` necesita AVX-512). El benchmark se realizó en un Intel Xeon de 8 vCPU con AVX-512.
- GPU recomendadas: no aplica; el modelo no está pensado para GPU.
- Cabe en cualquier equipo con CPU compatible con AVX-512; no se necesita GPU de consumo.
- Opciones de despliegue: runtime nativo en C (`cr4run`) compilado con `gcc` y OpenMP, o el script `scan_focused5.py` con Python 3, `numpy` y `tokenizers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,77 líneas/s con 4 hilos y 4,47 líneas/s con 1 hilo (2.899 tokens/s con 4 hilos).

## Comparativa con modelos similares

| Herramienta | Tipo | Detección | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mamba 116M Python Security Scanner | Modelo SSM de clasificación (4-bit, CPU) | 5 comprobaciones concretas | Apache 2.0 | Hugging Face (descarga pública) |
| Bandit | Analizador estático basado en reglas | Amplio conjunto de reglas de seguridad Python | Apache 2.0 | PyPI / open source |
| Semgrep | Analizador estático basado en patrones | Reglas personalizables y comunidad | Licencia propia (open source con restricciones) | CLI / SaaS |

En los conjuntos de validación del autor, el modelo supera a Bandit y Semgrep en F0.5 combinado en los tres conjuntos, con mayor recall que Semgrep en los conjuntos de CVEs reales y menor tasa de falsos positivos que Bandit en el conjunto de código general. No se dispone de comparativas con otros modelos de la misma categoría (clasificadores de seguridad de código basados en SSM o transformers).

## Limitaciones y advertencias

- El modelo solo cubre cinco comprobaciones concretas; no detecta otras clases de vulnerabilidades (XSS, deserialización insegura, path traversal, etc.).
- Los conjuntos de CVEs reales contienen mayoritariamente líneas de inyección SQL; las otras cuatro comprobaciones tienen entre 0 y 4 positivos en esos conjuntos, por lo que su rendimiento se mide principalmente en el conjunto de código general.
- La tasa de falsos positivos es apreciable: 90,2 por 1.000 líneas limpias en `real_cve_test` y 38,0 en el conjunto de código general.
- El runtime nativo `cr4run` requiere AVX-512 y Linux x86-64; no funcionará en CPUs sin esa extensión.
- El modelo está entrenado y orientado a Python; no se documenta soporte para otros lenguajes.
- No se dispone de información sobre sesgos, datos de entrenamiento ni riesgos de alucinación más allá de los falsos positivos medidos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta garantías ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/mamba-116m-python-security-scanner
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
