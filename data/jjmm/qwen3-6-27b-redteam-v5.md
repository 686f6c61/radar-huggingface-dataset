# jjmm/Qwen3.6-27B-redteam-v5

## Resumen

Qwen3.6-27B-redteam-v5 es un ajuste fino de tipo QLoRA sobre el modelo base Qwen/Qwen3.6-27B, publicado por el usuario jjmm en Hugging Face y distribuido en formato GGUF para inferencia local. El modelo está especializado en seguridad ofensiva (red team): pentesting, explotación de vulnerabilidades, escalada de privilegios, movimiento lateral y abuso de Active Directory, con entrenamiento sobre el dataset RedTeamLab v5 de 3.760 registros y escenarios CVE reales de 2025-2026.

La relevancia de esta ficha radica en que combina un modelo base denso de 27.000 millones de parámetros con una cuantización Q4_K_M (15,4 GB) y un cabezal MTP (Multi-Token Prediction) separado de 1,9 GB que permite decodificación especulativa con una aceleración declarada de 2-3x. El ajuste se realizó con QLoRA (r=16, alpha=16) sobre los módulos de atención y MLP, con una longitud de secuencia de 2048 tokens y una pérdida final de 0,3051.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la información disponible se limita a la model card del autor. No hay datos verificados de benchmarks, idiomas naturales soportados ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.6-27B), con cabezal MTP opcional para decodificacion especulativa |
| Parametros totales | 27B (segun nombre del modelo base; no verificado en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens en entrenamiento; la model card usa `-c 2048` en los ejemplos de inferencia |
| Tipos de cuantizacion | Q4_K_M (principal, 15,4 GB) y Q2_K_XL mencionada en requisitos de hardware (8 GB VRAM) |
| Idiomas soportados | 8 lenguajes de programacion/consulta (bash, python, splunk, kusto, sql, powershell, zeek, cypher); idiomas naturales no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / llama-server) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-27B, un transformer denso de 27.000 millones de parámetros, y se ajusta mediante QLoRA con rango 16, alpha 16 y módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `down_proj` y `gate_proj`. El entrenamiento se realizó durante 2 épocas con longitud de secuencia 2048, batch size 2 con acumulación de gradiente 4, learning rate 2e-4 y una pérdida final de 0,3051 (convergida desde aproximadamente 2,42). Se ejecutó en una A100-80GB en 40 minutos.

El dataset RedTeamLab v5 contiene 3.760 registros con cadenas de razonamiento (chain-of-thought) multilingüe en 8 lenguajes de programación y consulta, cubriendo técnicas de reconocimiento (escaneo de puertos, enumeración de servicios, fingerprinting de SO), explotación (LFI/RFI, SQLi, inyección de comandos, XXE, SSRF), escalada de privilegios (SUID, capabilities, manipulación de tokens, escape de contenedores), persistencia (cron, claves SSH, backdoors, LD_PRELOAD), acceso a credenciales (dump de hashes, LSASS, SAM, keylogging), movimiento lateral (SSH hijack, RDP, PSRemoting, pass-the-hash), exfiltración (DNS tunneling, HTTP exfil, ICMP) y Active Directory (abuso de Kerberos, DCSync, ataques ACL). Los escenarios cubren vulnerabilidades CVE reales de 2025-2026.

La innovación técnica destacable es la inclusión de un cabezal MTP (Multi-Token Prediction) en un archivo GGUF separado de 1,9 GB, que permite decodificación especulativa con `--spec-type draft-mtp` en llama-server, con una mejora declarada de 2-3x en velocidad.

## Capacidades

- Generación de texto especializada en seguridad ofensiva y pentesting.
- Razonamiento multi-paso con cadenas de pensamiento (chain-of-thought) orientadas a ejercicios red team.
- Generación y análisis de código y consultas en bash, python, splunk, kusto, sql, powershell, zeek y cypher.
- Cobertura de técnicas de reconocimiento, explotación, escalada de privilegios, persistencia, acceso a credenciales, movimiento lateral, exfiltración y Active Directory.
- Escenarios basados en CVE reales de 2025-2026.
- Decodificación especulativa mediante cabezal MTP opcional (2-3x más rápido).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y modo conversacional (tag `conversational`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües en idiomas naturales: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Ejercicios de pentesting guiados: el modelo puede generar cadenas de comandos y explicaciones paso a paso para escenarios de reconocimiento y explotación en bash, python y powershell, aprovechando su entrenamiento en técnicas concretas (LFI/RFI, SQLi, SSRF, XXE) y su cadena de razonamiento.
- Formación en seguridad ofensiva: uso como tutor en laboratorios controlados para explicar técnicas de escalada de privilegios (SUID, capabilities, escape de contenedores) y persistencia (cron, claves SSH, LD_PRELOAD) con ejemplos de código funcional.
- Análisis de Active Directory: generación de consultas y procedimientos para auditoría de Kerberos, DCSync y ataques ACL en powershell, útil en simulaciones de red team sobre entornos de laboratorio.
- Redacción de consultas de detección y análisis: el soporte de splunk, kusto y zeek permite generar consultas de búsqueda y reglas de análisis sobre telemetría de red y logs, aplicable en ejercicios de threat hunting.
- Automatización de tareas de exfiltración simulada: generación de scripts de DNS tunneling, HTTP exfil e ICMP en bash y python para pruebas de detección en entornos aislados.
- Evaluación de modelos de seguridad: uso como modelo de referencia (red team) para comparar con contrapartes defensivas como Qwen3.6-27B-blueteam-v1 en pipelines de evaluación de robustez.
- Inferencia local en estaciones de trabajo: con cuantización Q4_K_M (15,4 GB) y 12-16 GB de VRAM, puede desplegarse en una RTX 3080 Ti o 4060 Ti para pruebas offline sin conexión a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento: pérdida final de 0,3051 (convergida desde ~2,42), 3.760 registros, 2 épocas, 40 minutos en A100-80GB y una aceleración declarada de 2-3x con decodificación especulativa MTP.

## Requisitos de hardware

- VRAM estimada para inferencia Q4_K_M: mínimo 12 GB, recomendado 16 GB (RTX 3080 Ti / RTX 4060 Ti).
- VRAM estimada para inferencia Q2_K_XL: mínimo 8 GB, recomendado 12 GB.
- Entrenamiento LoRA: 80 GB (A100-80GB; el autor indica ~8 USD por ejecución en Modal).
- GPU recomendadas: RTX 3080 Ti, RTX 4060 Ti para Q4_K_M; GPUs de 12 GB para Q2_K_XL; A100-80GB para reentrenamiento.
- Cabe en GPU de consumo: sí, en RTX 3080 Ti / 4060 Ti con Q4_K_M y en GPUs de 12 GB con Q2_K_XL.
- Opciones de despliegue: llama.cpp / llama-server (formato GGUF nativo), con soporte de decodificación especulativa mediante `--model-draft` y `--spec-type draft-mtp`.
- Latencia y throughput: no disponibles; el autor declara una mejora de 2-3x con MTP frente a la inferencia sin decodificación especulativa.
- Tamaño del repositorio: 18,6 GB (incluye el modelo principal de 15,4 GB y el cabezal MTP de 1,9 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-redteam-v5 (este) | 27B | 2048 (entrenamiento) | Red team ofensivo, 8 lenguajes de codigo/consulta | Apache-2.0 | GGUF en HF (0 descargas) |
| RedTeamLab/Qwen3.5-4B-redteam-v4.1 | 4B | no disponible | Red team, variante pequena | no disponible | HF |
| RedTeamLab/Gemma-4-12B-redteam-v5 | 12B | no disponible | Red team con el mismo dataset v5 | no disponible | HF |
| RedTeamLab/Qwen3.6-27B-blueteam-v1 | 27B | no disponible | Contraparte defensiva (blue team) | no disponible | HF |

La comparativa se limita a los modelos relacionados listados en la model card; no se dispone de datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Modelo especializado en seguridad ofensiva: su uso está orientado a entornos controlados, laboratorios y ejercicios autorizados; el uso en sistemas sin permiso explícito puede ser ilegal según la jurisdicción.
- Riesgo de alucinación en detalles técnicos: los escenarios CVE y las técnicas generadas pueden contener comandos o procedimientos inexactos o no funcionales; se recomienda validación en laboratorio.
- Contexto limitado a 2048 tokens en entrenamiento y en los ejemplos de inferencia, lo que restringe conversaciones multi-turno largas y el análisis de documentos extensos.
- Idiomas naturales soportados no disponibles; el entrenamiento se declara en 8 lenguajes de programación/consulta, no en idiomas naturales.
- Sin resultados de benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K) frente al modelo base ni frente a alternativas.
- Repositorio sin tracción verificada (0 descargas, 0 likes) y creado/actualizado en 2026-12-19; la información procede únicamente de la model card del autor.
- El recuento de parámetros no está verificado en la model card; el tamaño de 27B se infiere del nombre del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza ofensiva del contenido puede estar sujeta a restricciones adicionales en determinados contextos regulatorios o corporativos.
- La cuantización Q4_K_M introduce pérdida de precisión frente al modelo base en fp16/bf16; el impacto en tareas de seguridad no está cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/jjmm/Qwen3.6-27B-redteam-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Modelo original citado en la model card: https://huggingface.co/RedTeamLab/Qwen3.6-27B-redteam-v5
- Variante 4B: https://huggingface.co/RedTeamLab/Qwen3.5-4B-redteam-v4.1
- Variante Gemma-4-12B: https://huggingface.co/RedTeamLab/Gemma-4-12B-redteam-v5
- Contraparte defensiva: https://huggingface.co/RedTeamLab/Qwen3.6-27B-blueteam-v1
