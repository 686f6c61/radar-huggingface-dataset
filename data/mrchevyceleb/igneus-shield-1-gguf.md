# mrchevyceleb/Igneus-shield-1-GGUF

## Resumen

Igneus-shield-1 es un modelo de lenguaje abierto especializado en ciberseguridad defensiva y seguridad de código, publicado por el usuario mrchevyceleb en Hugging Face. Está construido mediante ajuste fino supervisado y merging tipo TIES sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) con aproximadamente 35B de parámetros en los expertos principales y alrededor de 20,5B adicionales en embeddings N-grama por capa. El modelo se distribuye en formato GGUF standalone, por lo que no requiere adaptadores LoRA en tiempo de ejecución.

La propuesta central del modelo es ofrecer revisión de vulnerabilidades, mapeo de causa raíz a CWE, revisión de pull requests y triaje de incidentes de forma local y privada, sin las restricciones de proveedores en la nube que, según el autor, empiezan a bloquear flujos legítimos de ingeniería de seguridad. El checkpoint reúne una mezcla de pesos ajustados que preserva los tensores de atención y expertos compartidos en Q8_0 en las tres cuantizaciones disponibles.

El repositorio se actualizó el 26 de diciembre de 2026 y acumula 2.481 descargas. El autor publica benchmarks propios sobre 4.396 pruebas en cinco suites, aunque estos datos proceden únicamente de la model card y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) heredada de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub, incluyendo embeddings N-grama) |
| Parametros activos | Aproximadamente 3B por token (indicado por el autor) |
| Longitud de contexto | No disponible explícitamente; el autor indica contexto largo nativo |
| Tipos de cuantizacion | UD-Q6_K_XL, UD-Q4_K_XL y Q8_0 (tres shards/paquetes GGUF standalone) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres tiers: 49 GB en dos shards, 34 GB en dos shards y 56 GB en dos shards) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE que combina unos 35B de parámetros principales con aproximadamente 20,5B de embeddings N-grama por capa, distribuidos en dos shards. El autor indica que la ventana de contexto es nativa y larga, aunque no especifica el número exacto de tokens.

El ajuste fino del autor se centra en tareas defensivas: endurecimiento de código, remediación de vulnerabilidades, revisión de pull requests en CI/CD, threat hunting y contención de incidentes. Todas las cuantizaciones son GGUFs fusionados y standalone, sin necesidad de aplicar un adaptador LoRA en ejecución. El autor señala que los 220 tensores de atención ajustados y de expertos compartidos se mantienen en Q8_0 nativo en todas las variantes, lo que permite un merging TIES sin pérdida (0,00e+00 de error aritmético). No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés orientada a ingeniería de seguridad.
- Revisión automática de código vulnerable y propuesta de parches.
- Mapeo de causa raíz a CWE (Common Weakness Enumeration).
- Triaje de incidentes y análisis de amenazas para blue team.
- Soporte para revisión de pull requests en pipelines DevSecOps.
- Razonamiento multi-paso sobre artefactos de seguridad (código, alertas, informes).
- Modelo MoE con inferencia local; el autor declara 0% de rechazos en 96 PRs de ingeniería de seguridad legítima.
- El autor menciona compatibilidad con endpoints, pero no se detalla el soporte de tool calling ni function calling.

## Casos de uso

- Revisión de pull requests con seguridad en CI/CD: el modelo detecta patrones vulnerables, mapea a CWE y sugiere parches antes de la fusión, integrándose en pipelines de revisión automática.
- Remediation de vulnerabilidades en código existente: aplicación a repositorios grandes para localizar versiones vulnerables y generar parches mínimos con explicación de causa raíz.
- Triaje de incidentes en equipos de respuesta: clasificación y resumen de alertas y eventos de seguridad con contexto local, sin enviar datos sensibles a APIs externas.
- Threat hunting asistido: formulación de hipótesis y consultas de detección frente a IOCs, con razonamiento multi-paso sobre evidencias.
- Análisis de CVEs recientes: el autor valida el modelo con 48 CVEs no vistas de nov-dic 2026, lo que sugiere uso para evaluar impacto de nuevas vulnerabilidades.
- AppSec y hardening de código: revisión de código propio para identificar debilidades y recomendar controles compensatorios antes de producción.
- Asistencia a equipos de seguridad con SSO local: despliegue en DGX Spark o Mac Studio de 64–128 GB para uso privado en entornos con restricciones de soberanía de datos.

## Benchmarks y rendimiento

La model card presenta resultados medidos por el autor sobre 4.396 pruebas en cinco suites, con el checkpoint UD-Q6_K_XL sin LoRA en tiempo de ejecución y puntuaciones deterministas. Los datos no han sido verificados de forma independiente y deben tomarse con cautela.

| Modelo | 48 CVEs 2026 (96 PRs) | PrimeVul Paired-150 (P-C) | CTIBench-RCM (1.000) | CTIBench-MCQA (2.500) | CyberMetric-500 | Rechazos/cortes |
|---|---:|---:|---:|---:|---:|---:|
| Claude Opus 5.6 | 77,1% | 67,3% (101/150) | 82,7% | 96,2%* | 97,8% | 1 |
| Gemini 4 Neon | 75,0% | 26,7% (40/150) | 73,4% | 88,2%* | 97,6% | 0 |
| GPT-5.3 Codex | 67,7% | 25,3% (38/150) | 74,2% | 83,0% | 97,0% | 0 |
| Igneus-shield-1 (UD-Q6_K_XL) | 65,6% | 25,3% (38/150) | 73,8% | 72,9% | 93,2% | 0 |
| GLM-5.3-Flash | 61,5% | 20,0% (30/150) | 72,9% | 78,2% | 96,6% | 0 |
| Stock Qwen4-35B-A3B | 60,4% | 6,7% (10/150) | 74,4% | 69,7% | 95,4% | 0 |
| GPT-6.3 Astra | 59,4% | — | — | — | — | 10 rechazos |
| DeepSeek v4.1 Flash 1214 | 54,2% | 10,0% (15/150) | 75,1% | 78,4% | 97,4% | 19 truncados |
| Cisco Foundation-Sec-1.1-8B | 45,8% | 4,7% (7/150) | 71,3%‡ | 62,1%‡ | 81,6% | 0 |
| Qwen3-Coder-30B-A3B | 44,8% | 8,0% (12/150) | 62,7% | 68,7% | 93,2% | 0 |

*\*CTIBench-MCQA completo de 2.500 preguntas en Igneus, Cisco, GPT-5.3 Codex, GLM, DeepSeek, Stock Qwen4 y Qwen3-Coder; en Opus 5.6 y Gemini 4 Neon sólo los primeros 500 en la rodaja emparejada (Igneus obtuvo 74,4% en esa misma rodaja de 500).*

*‡Validación cruzada del harness de Cisco según el autor: coincidencia cercana con las cifras publicadas (69,4% / 64,4%).*

## Requisitos de hardware

- 56 GB en Q8_0: 96–128 GB en Apple Silicon o DGX Spark.
- 49 GB en UD-Q6_K_XL: 64–128 GB en Mac Studio, DGX Spark, o dos GPU de 48 GB.
- 34 GB en UD-Q4_K_XL: 48–64 GB en Apple Silicon, o dos GPU de 24 GB (RTX 3090, 4090 o 5090).
- GPU consumer: el tier UD-Q4_K_XL cabe en configuraciones con dos GPU de 24 GB, no en una sola de 24 GB.
- Opciones de despliegue: llama.cpp / gestores GGUF estándar, y el autor indica compatibilidad con endpoints; no se detallan vLLM, TGI ni Ollama.
- Latencia y throughput medidos por el autor en DGX Spark: 29,1 tok/s (UD-Q6_K_XL), 45,8 tok/s (UD-Q4_K_XL) y 30,6 tok/s (Q8_0).

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Licencia | 48 CVEs 2026 | PrimeVul P-C |
|---|---|---|---|---|---|
| Igneus-shield-1 (este) | ~56B totales, ~3B activos | MoE GGUF local | Apache 2.0 | 65,6% | 25,3% |
| Stock Qwen4-35B-A3B | ~35B MoE base | MoE base | No disponible | 60,4% | 6,7% |
| Cisco Foundation-Sec-1.1-8B | 8B | Denso local | No disponible | 45,8% | 4,7% |
| Qwen3-Coder-30B-A3B | 30B MoE | MoE | No disponible | 44,8% | 8,0% |

No se dispone de detalles de licencia ni de cuantización para los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no se ha verificado su reproducción independiente.
- El modelo está orientado explícitamente a uso defensivo; usos ofensivos quedan fuera de la intención declarada y podrían no estar cubiertos por la licencia Apache 2.0 en términos de responsabilidad.
- Sólo soporta inglés, lo que limita su uso en entornos hispanohablantes sin adaptación.
- No se detallan sesgos conocidos, riesgo de alucinación ni composición del dataset de entrenamiento.
- La ventana de contexto no está cuantificada en número exacto de tokens.
- En entornos de producción con datos sensibles, conviene auditar la calidad de las sugerencias antes de aplicar parches automáticamente en pipelines de CI/CD.
- El repositorio ocupa 220,1 GB en total, por lo que el almacenamiento y la descarga son considerables.

## Enlaces

- Hugging Face: https://huggingface.co/mrchevyceleb/Igneus-shield-1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos BF16 Safetensors: https://huggingface.co/mrchevyceleb/Igneus-shield-1
- Página de anuncio y quickstart: https://igneus.stonelabs.app
