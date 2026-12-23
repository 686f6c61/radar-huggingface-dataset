# mabotn/Qwen4-35B-A3B-Cyber-Swissknife-Uncensored-GGUF

## Resumen

`Qwen4-35B-A3B-Cyber-Swissknife-Uncensored` es un adaptador LoRA en formato GGUF (`Q8_0`) publicado por el usuario mabotn sobre el modelo base `sergiogmn/Qwen4-35B-A3B-Cyber-GGUF`, a su vez derivado de la familia Qwen4-35B-A3B (arquitectura MoE, 35B parámetros totales y 3B activos según la nomenclatura del identificador). El adaptador está orientado a ciberseguridad defensiva: triaje de vulnerabilidades, análisis de CVE, auditoría y parcheo de código, y ejecución de tareas de línea de comandos relacionadas.

El entrenamiento se realizó con Unsloth directamente sobre el GGUF cuantizado `IQ4_XS` del modelo base, empleando LoRA empaquetado sobre GGUF y una mezcla de cuatro datasets de ciberseguridad y CVE. El repositorio contiene únicamente los pesos del adaptador (0,1 GB), por lo que no es un modelo autónomo: requiere descargar el modelo base y adjuntar la LoRA en tiempo de ejecución con `llama-server`.

Su relevancia práctica es doble: por un lado, demuestra flujos de ajuste fino LoRA sobre GGUF cuantizado sin perder las capacidades de razonamiento y tool calling del base; por otro, publica una evaluación interna reproducible de 100 ítems donde el adaptador mejora el triaje (+32 puntos) y la CLI (+4 puntos) a costa de un descenso medido en parcheo (-24 puntos, atribuido por el autor a un sistema de puntuación por coincidencia literal de palabras clave).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura Qwen4-35B-A3B); el adaptador es LoRA sobre el modelo base |
| Parametros totales | 35B (según identificador del modelo base; no verificado en la model card) |
| Parametros activos | 3B (según identificador del modelo base; no verificado) |
| Longitud de contexto | No especificada en la model card; el ejemplo de ejecución usa `-c 8192` |
| Tipos de cuantizacion | Adaptador LoRA en `Q8_0` (GGUF); el base asociado es `IQ4_XS` |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA `Qwen4-35B-A3B-Cyber-GGUF-lora-q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token, según la nomenclatura del identificador. El adaptador es una LoRA de rango bajo entrenada con Unsloth mediante su método de entrenamiento LoRA empaquetado directamente sobre GGUF. El autor indica que se aplica sobre `sergiogmn/Qwen4-35B-A3B-Cyber-IQ4_XS.gguf` y que el objetivo es preservar la cuantización `IQ4_XS` del base, así como sus capacidades de codificación y tool calling.

Los datos de entrenamiento provienen de cuatro datasets de ciberseguridad: `saidutta69/CyberSec-Reasoning-Premium`, `hitoshura25/crossvul`, `Trendyol/All-CVE-Chat-MultiTurn-1999-2025-Dataset` y `Voidreaper2026/cybersec-master-dataset`. La model card no detalla el número de tokens, la composición exacta, el número de épocas, el rango/alfa de LoRA ni si hubo etapas de RLHF o DPO. El adaptador se describe como «uncensored», sin que se aporte información sobre el procedimiento de eliminación de rechazos. En la fase de evaluación se menciona el uso de razonamiento interno (etiquetas think) y la opción `enable_thinking: false` en el chat template para ciertos prompts.

## Capacidades

- Generación de texto y razonamiento técnico en el dominio de ciberseguridad.
- Triaje estructurado de vulnerabilidades, con identificación de causa raíz y CWE.
- Análisis y parcheo de código vulnerable (SQL injection, XSS, command injection, path traversal, deserialización insegura, XXE, SSRF, overflow, use-after-free, format strings).
- Análisis de CVE y conversaciones multiturno sobre el histórico 1999-2025 (según datasets de entrenamiento).
- Soporte de modo de razonamiento con etiquetas think; desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Capacidades heredadas del modelo base: codificación y tool calling (mencionadas por el autor, no verificadas con datos).
- Multilingüismo: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Triaje de vulnerabilidades en pipelines de seguridad: el adaptador mejora el triaje estructurado de 44,0% a 76,0% en la suite interna de 25 ítems, por lo que es adecuado como componente de clasificación inicial de hallazgos en analizadores SAST/DAST.
- Asistencia en revisión de código con foco en patrones CWE: el modelo identifica causa raíz y CWE en los 8 fallos de la categoría `patching` inspeccionados manualmente, según el autor, lo que lo hace útil como copiloto de auditoría donde se valora la explicación más que la coincidencia literal.
- Generación de remediaciones parametrizadas (por ejemplo, consultas con `%s` y listas de columnas permitidas en lugar de concatenación) que luego revisa un ingeniero antes de fusionar.
- Automatización de tareas de línea de comandos asistidas: la categoría `cli` mejoró de 80,0% a 84,0% en la evaluación interna, lo que respalda su uso en asistentes de terminal para operaciones de diagnóstico y auditoría autorizada.
- Chat multiturno sobre CVEs históricos: los datasets de entrenamiento cubren CVE de 1999 a 2025, adecuado para un asistente interno que explique vulnerabilidades conocidas a equipos de desarrollo.
- Despliegue local en estaciones de trabajo de seguridad: al ser un adaptador sobre GGUF `IQ4_XS`, se ejecuta con `llama-server` y `-ngl 99` sin enviar datos a la nube, lo cual encaja con requisitos de confidencialidad en análisis de código propietario.
- Análisis de avisos de seguridad y documentación técnica: resumen y extracción de indicadores a partir de boletines y reportes, con contexto por defecto de 8192 tokens en el ejemplo del autor.

## Benchmarks y rendimiento

Evaluación interna del autor sobre 100 ítems de ciberseguridad (25 por categoría), con `llama-server`, `temperature=0.0` y `-np 1`, comparando el base `IQ4_XS` con la LoRA `Q8_0`.

| Categoria | N | Base | LoRA | Delta |
|---|---:|---:|---:|---:|
| patching | 25 | 68,0% | 44,0% | -24,0% |
| triage | 25 | 44,0% | 76,0% | +32,0% |
| cli | 25 | 80,0% | 84,0% | +4,0% |
| general | 25 | 100,0% | 100,0% | 0,0% |
| TOTAL | 100 | 73,0% | 76,0% | +3,0% |

Metodología declarada: coincidencia de subcadenas insensible a mayúsculas contra listas `must_include` y penalización de 0,5 por cada `must_not_include`. El autor explica el descenso en `patching` por diferencias de redacción (por ejemplo, el modelo devolvió `WHERE id = %s` sin la palabra «bind», `with self._rwlock:` sin «mutex» o la descripción de Zip Slip sin «traversal»). En la categoría `cli`, 1 ítem con la LoRA y 3 ítems con ambos modelos agotaron el presupuesto de tokens dentro del razonamiento (2048-4096 tokens) y se reejecutaron con el modo de razonamiento desactivado.

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio solo contiene el adaptador (0,1 GB); el modelo base `Qwen4-35B-A3B-Cyber-IQ4_XS.gguf` no forma parte de este repo y su tamaño no está documentado en la información disponible.
- GPU recomendadas: no disponibles. Con `llama-server -ngl 99`, el ejemplo presupone descargar todas las capas en GPU, lo que habitual y típicamente exige GPU de centro de datos o de gama alta para un modelo de 35B parámetros totales; no se aportan cifras concretas.
- Cabida en GPU de consumo: no disponible; no se especifica perfil de VRAM ni conjunto de capas descargadas.
- Despliegue: `llama.cpp` (`llama-server` con `--lora`), descarga con `huggingface-cli`. Valores del ejemplo: `-ngl 99 -np 1 -c 8192`.
- Latencia y throughput: no disponibles. Solo se documenta el presupuesto de tokens de razonamiento en la evaluación (2048-4096 tokens en una minoría de ítems).
- Formato de despliegue: obligatorio cargar primero el GGUF del base y adjuntar el adaptador LoRA en tiempo de ejecución; no hay fusión publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mabotn/Qwen4-35B-A3B-Cyber-Swissknife-Uncensored-GGUF` (este) | 35B totales / 3B activos (según base) | No especificado (ejemplo 8192) | Suite interna: 76,0% total, triage 76,0%, CLI 84,0% | Apache-2.0 | HF: 338 descargas, 0 likes |
| `sergiogmn/Qwen4-35B-A3B-Cyber-GGUF` (base) | 35B totales / 3B activos | No especificado | Suite interna: 73,0% total, triage 44,0%, CLI 80,0%, patching 68,0%, general 100% | No especificada en la información disponible | HF |
| Alternativas de la misma categoría (otros adaptadores GGUF de ciberseguridad) | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación cuantitativa disponible es la del autor frente a su propio modelo base; no hay datos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo completo: requiere descargar `sergiogmn/Qwen4-35B-A3B-Cyber-GGUF` y adjuntar la LoRA con `--lora`; no puede cargarse en solitario.
- La evaluación es interna, determinista y basada en coincidencia literal de palabras clave, con 100 ítems; no equivale a benchmarks públicos de ciberseguridad (por ejemplo, CyberSecEval o SWE-bench).
- El descenso de -24,0 puntos en `patching` debe interpretarse con cautela: el autor lo atribuye a redacción, pero no se aportan métricas automáticas alternativas ni revisión externa.
- El etiquetado «uncensored» implica un mayor riesgo de respuestas operativas maliciosas si se usa sin filtros de salida y sin controles de acceso; el despliegue debe incluir guardarraíles.
- Riesgo de alucinación en identificadores de CVE, versiones afectadas, CWE y en pasos de remediación; no hay validación factual en la información proporcionada.
- Riesgo de bucles de razonamiento: la propia evaluación documenta ítems que agotan el presupuesto de tokens en el razonamiento (2048-4096 tokens) y requieren desactivar `enable_thinking`.
- Idiomas soportados: no disponibles; la evaluación y la model card están en inglés, sin garantías de calidad en castellano.
- Licencia: el adaptador se publica como Apache-2.0, pero la licencia del modelo base no se explicita en la información disponible y debe verificarse antes de uso comercial.
- Uso responsable: el autor lo restringe a fines educativos, académicos y de pruebas defensivas autorizadas, sin garantía y con responsabilidad del usuario. Debe existir autorización expresa antes de auditar sistemas, código o redes.
- Los datos de parámetros, contexto y cuantizaciones del base no están verificados en la model card; los valores «35B/3B» proceden únicamente del identificador del modelo.
- No hay información sobre sesgos, composición demográfica, ni sobre el procedimiento de eliminación de rechazos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mabotn/Qwen4-35B-A3B-Cyber-Swissknife-Uncensored-GGUF
- Modelo base (GGUF): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Dataset `saidutta69/CyberSec-Reasoning-Premium`: https://huggingface.co/datasets/saidutta69/CyberSec-Reasoning-Premium
- Dataset `hitoshura25/crossvul`: https://huggingface.co/datasets/hitoshura25/crossvul
- Dataset `Trendyol/All-CVE-Chat-MultiTurn-1999-2025-Dataset`: https://huggingface.co/datasets/Trendyol/All-CVE-Chat-MultiTurn-1999-2025-Dataset
- Dataset `Voidreaper2026/cybersec-master-dataset`: https://huggingface.co/datasets/Voidreaper2026/cybersec-master-dataset
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
