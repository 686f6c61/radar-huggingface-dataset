# davolu/mamba-116m-python-files-net-auth-logs

## Resumen

Mamba 116M Python Files, Network, Auth & Log Leaks Scanner (Model 4) es un modelo de clasificación de texto basado en arquitectura Mamba (state-space model) desarrollado por el usuario davolu. Su propósito es detectar cuatro clases concretas de vulnerabilidades de seguridad en código Python: autenticación rota / JWT, fugas de PII y secretos en logs, path traversal y SSRF. Opera sobre ventanas locales de líneas (6 líneas antes y después, más la firma de la función contenedora) y está diseñado para ejecutarse íntegramente en CPU, sin conexión a red.

El modelo tiene 116 millones de parámetros y se distribuye en un fichero cuantizado a 4 bits de 63,05 MB, con un consumo de RAM de entre 103 y 126 MB. Su relevancia radica en que ofrece detección estática de vulnerabilidades con precisión y recall medidos frente a herramientas clásicas como Bandit y Semgrep, especialmente en las categorías de autenticación rota/JWT y fugas de PII en logs, donde Bandit no tiene reglas y Semgrep obtiene recalls muy bajos.

La ficha se basa únicamente en la información pública disponible en la model card y los metadatos de Hugging Face; no se han publicado detalles sobre el dataset de entrenamiento, la arquitectura interna exacta ni el proceso de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (state-space model) |
| Parametros totales | 116M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana local de 6 líneas antes y 6 después, más firma de función) |
| Tipos de cuantizacion | 4-bit nativa (fichero de 63,05 MB) |
| Idiomas soportados | code (Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,1 GB; la model card menciona fichero de modelo 4-bit de 63,05 MB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mamba, un state-space model (SSM) lineal con selección dependiente de la entrada, en lugar de un transformer clásico. Con 116 millones de parámetros, está optimizado para inferencia en CPU y para procesar ventanas locales de código: cada línea se evalúa junto con 6 líneas de contexto previo y 6 posteriores, más la firma de la función que la contiene. Esta ventana local permite detectar patrones de vulnerabilidad que dependen del contexto inmediato (por ejemplo, si una ruta controlada por la petición se pasa a `open` sin comprobación de contención en la función).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que los umbrales de decisión se ajustaron en un split de validación con el modelo 4-bit nativo y se congelaron antes de evaluar en los conjuntos de test. Las etiquetas de los conjuntos de evaluación provienen de un etiquetador AST del proyecto y de filas gold del corpus de tests de CodeQL para Python, además de fixes reales de CVE y avisos de seguridad (GitHub Security Advisories y CVEfixes).

## Capacidades

- Clasificación de líneas de código Python en cuatro categorías de vulnerabilidad: `broken_auth_jwt`, `log_pii_secret_leak`, `path_traversal` y `ssrf`.
- Detección de autenticación rota / JWT: `jwt.decode` con verificación de firma desactivada (`verify=False`, `options={"verify_signature": False}`), `algorithms=["none"]`, comprobaciones de expiración deshabilitadas, claims no verificados usados para identidad o autorización, comparaciones de tokens, firmas, API keys o contraseñas con `==` / `!=` (timing-unsafe) y configuración que desactiva la autenticación (`LOGIN_DISABLED = True`, `JWT_VERIFY = False`). No marca decodificaciones verificadas con algoritmo fijado y `hmac.compare_digest` / `secrets.compare_digest`.
- Detección de PII y secretos en logs: contraseñas, API keys, tokens, cookies, cabeceras `Authorization`, SSN, números de tarjeta y similares escritos en `logging` / `logger.*`, `structlog`, `print()` o `sys.stdout/stderr.write()`, incluyendo argumentos con f-string, `%` y `.format`, y volcados completos de `request.headers` / `request.cookies`.
- Detección de path traversal: `open`, `send_file`, `FileResponse`, `Path(...)` y eliminación de ficheros sobre rutas controladas por la petición sin comprobación de contención en la función, `send_from_directory` con directorio controlado por la petición, extracción de `tarfile` sin filtrar y bucles manuales de extracción Zip Slip. No marca rutas protegidas con `realpath` + `startswith`, `commonpath`, `secure_filename`, `basename` o `filter='data'`.
- Detección de SSRF: llamadas HTTP salientes con `requests`, `urllib`, `httpx` y similares cuya URL está controlada por la petición entrante, sin validación visible de host o esquema en la función.
- Ejecución completamente offline en CPU, sin envío de código a servicios externos.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Escaneo de seguridad en pipelines de CI/CD: el modelo puede integrarse como paso de análisis estático sobre ficheros Python antes de fusionar un pull request, marcando líneas sospechosas de las cuatro categorías con umbrales ajustados por categoría (path traversal 0,90; SSRF 0,98; broken auth/JWT 0,99; PII/secretos en logs 0,64). Su ejecución en CPU y su tamaño (63,05 MB) permiten desplegarlo en runners sin GPU.
- Revisión de código en entornos con requisitos de confidencialidad: al ejecutarse offline y sin salida de red, es adecuado para auditorías de código propietario donde no se permite enviar fragmentos a servicios en la nube.
- Detección de fugas de credenciales en logs de aplicaciones Python: el modelo identifica líneas que escriben contraseñas, tokens, cookies o cabeceras `Authorization` en `logging`, `structlog`, `print()` o `sys.stdout/stderr.write()`, lo que permite corregir puntos de fuga antes de que los logs lleguen a sistemas de agregación.
- Auditoría de endpoints de descarga y ficheros: detecta `send_file`, `FileResponse`, `send_from_directory`, `open` y extracción de `tarfile` o ZIP sobre rutas controladas por la petición, útil para revisar handlers de Flask, Django o FastAPI.
- Revisión de llamadas HTTP salientes en microservicios: identifica llamadas con `requests`, `urllib` o `httpx` cuya URL proviene de la petición, señalando candidatos a SSRF para revisión manual.
- Análisis de autenticación en servicios con JWT: localiza `jwt.decode` con verificación desactivada, algoritmos `"none"`, comparaciones timing-unsafe de tokens o configuración que desactiva la autenticación, como fase previa a una auditoría de seguridad más profunda.
- Priorización de hallazgos en herramientas SAST: combinado con Bandit o Semgrep, el modelo puede usarse para reducir falsos positivos o para cubrir categorías donde esas herramientas no tienen reglas (autenticación rota/JWT y fugas de PII en logs).

## Benchmarks y rendimiento

Los resultados publicados en la model card se midieron sobre dos conjuntos held-out: `test_general` (14.062 líneas de Python general, 2.815 positivas) y `test_real_cve` (2.307 líneas de fixes reales de CVE y avisos, 95 positivas). Los umbrales se fijaron en validación con el modelo 4-bit nativo y se congelaron antes de la evaluación en test.

### test_general (14.062 líneas, 2.815 positivas)

| Check | Este modelo (4-bit C) | Bandit | Semgrep |
|---|---|---|---|
| Broken auth / JWT (488 positivas) | 1.000 P / 0.916 R (F0.5 0.982) | sin reglas / 0.000 R | 1.000 P / 0.027 R (F0.5 0.120) |
| PII / secretos en logs (858 positivas) | 0.944 P / 0.908 R (F0.5 0.937) | sin reglas / 0.000 R | 0.510 P / 0.155 R (F0.5 0.350) |
| Path traversal (1.086 positivas) | 0.913 P / 0.816 R (F0.5 0.892) | 0.916 P / 0.379 R (F0.5 0.714) | 0.821 P / 0.101 R (F0.5 0.339) |
| SSRF (383 positivas) | 0.939 P / 0.559 R (F0.5 0.826) | 0.380 P / 0.078 R (F0.5 0.215) | 0.735 P / 0.527 R (F0.5 0.681) |
| Overall (micro) | 0.942 P / 0.826 R | 0.836 P / 0.157 R | 0.671 P / 0.163 R |
| Falsas alarmas por 1.000 líneas limpias | 12.8 | 7.7 | 20.0 |

### test_real_cve (2.307 líneas, 95 positivas)

| Check | Este modelo (4-bit C) | Bandit | Semgrep |
|---|---|---|---|
| Broken auth / JWT (9 positivas) | 1.000 P / 1.000 R (9/9) | sin reglas / 0.000 R | sin flags / 0.000 R |
| PII / secretos en logs (2 positivas) | 1.000 P / 1.000 R (2/2) | sin reglas / 0.000 R | sin flags / 0.000 R |
| Path traversal (36 positivas) | 0.833 P / 0.139 R (5/36) | 0.667 P / 0.056 R (2/36) | sin flags / 0.000 R |
| SSRF (48 positivas) | 1.000 P / 0.042 R (2/48) | 1.000 P / 0.042 R (2/48) | 1.000 P / 0.042 R (2/48) |
| Overall (micro) | 0.947 P / 0.189 R | 0.800 P / 0.042 R | 1.000 P / 0.021 R |
| Falsas alarmas por 1.000 líneas limpias | 0.5 | 0.5 | 0.0 |

La precisión micro se calcula como aciertos divididos entre todas las alertas emitidas, agregando las cuatro comprobaciones. Una falsa alarma es una línea limpia marcada como positiva. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (ejecución en CPU); consumo de RAM de aproximadamente 103 a 126 MB.
- Tamaño del modelo: fichero 4-bit de 63,05 MB; repositorio de 0,1 GB.
- GPU recomendadas: no aplica; el modelo está diseñado para ejecutarse en CPU sin GPU.
- Cabe en cualquier equipo consumer: sí, por su consumo de RAM inferior a 130 MB y su tamaño de 63 MB.
- Opciones de despliegue: no se especifican en la model card (no se mencionan vLLM, llama.cpp, Ollama ni TGI). La model card indica ejecución offline en CPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card compara el modelo con dos herramientas SAST clásicas (Bandit y Semgrep) sobre las mismas líneas y las mismas cuatro comprobaciones. No se proporcionan comparativas con otros modelos de machine learning para detección de vulnerabilidades.

| Herramienta | Tipo | Cobertura de las 4 comprobaciones | Overall test_general (P/R) | Overall test_real_cve (P/R) | Licencia |
|---|---|---|---|---|---|
| Este modelo (Mamba 116M, 4-bit) | Modelo SSM de clasificación | 4 de 4 | 0.942 / 0.826 | 0.947 / 0.189 | Apache 2.0 |
| Bandit | Analizador estático por reglas | 2 de 4 (sin reglas para auth/JWT ni PII en logs) | 0.836 / 0.157 | 0.800 / 0.042 | no disponible en la información proporcionada |
| Semgrep | Analizador estático por reglas | 4 de 4 | 0.671 / 0.163 | 1.000 / 0.021 | no disponible en la información proporcionada |

No se dispone de comparativas con otros modelos de la misma categoría (clasificadores de código basados en Mamba o transformers) en la información proporcionada.

## Limitaciones y advertencias

- Recall bajo en fixes reales de CVE para path traversal (13,9 %, 5 de 36) y SSRF (4,2 %, 2 de 48): el modelo detecta pocos casos reales de estas dos categorías en el conjunto `test_real_cve`, aunque su precisión sea alta.
- Tasa de falsas alarmas de 12,8 por 1.000 líneas limpias en `test_general`, superior a la de Bandit (7,7) aunque inferior a la de Semgrep (20,0); en producción puede requerir revisión manual o filtrado adicional.
- El modelo está entrenado y evaluado únicamente sobre código Python; no se ha validado en otros lenguajes.
- La ventana de contexto es local (6 líneas antes y después más la firma de la función): vulnerabilidades que dependan de contexto más lejano (por ejemplo, validaciones en otra función o en otro fichero) pueden no detectarse.
- No se dispone de información sobre sesgos, datos de entrenamiento ni comportamiento fuera de la distribución evaluada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Los umbrales por categoría (path traversal 0,90; SSRF 0,98; broken auth/JWT 0,99; PII/secretos en logs 0,64) están ajustados a los conjuntos de evaluación del autor; pueden requerir recalibración en otros dominios de código.
- No se especifica el formato de pesos ni las herramientas de despliegue soportadas, lo que puede complicar la integración en pipelines existentes.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/mamba-116m-python-files-net-auth-logs
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
