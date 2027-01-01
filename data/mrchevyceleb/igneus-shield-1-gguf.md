# mrchevyceleb/Igneus-shield-1-GGUF

## Resumen

Igneus-shield-1 (v19) es un modelo de lenguaje abierto especializado en ciberseguridad defensiva, seguridad de codigo y auditoria de blockchain/Web3 y criptografia post-cuantica, desarrollado por el usuario de Hugging Face mrchevyceleb. Se distribuye como una coleccion de cuantizaciones GGUF independientes (sin adaptadores LoRA en tiempo de ejecucion) sobre el modelo base Qwen/Qwen4-35B-A3B, con arquitectura Mixture-of-Experts de aproximadamente 35B parametros totales y unos 3B activos por token.

El modelo se posiciona como una alternativa local y sin filtros de seguridad corporativos para tareas de DevSecOps, revision de pull requests, mapeo de causas raiz CWE, triaje de incidentes y endurecimiento de contratos inteligentes. Segun la model card, obtiene 80,3/100 en un benchmark propio de seguridad cripto/Web3/DeFi/ZK/PQC (CQ2027), 28,0% (42/150) en ICSE PrimeVul Paired-150, 63,5% en 48 CVEs no vistos de noviembre-diciembre de 2026 y 77,3% (1.933/2.500) en CTIBench-MCQA, con 0% de falsos rechazos.

Su relevancia actual radica en que las APIs frontera estan restringiendo flujos legitimos de ingenieria de seguridad (la model card cita 281 tareas rechazadas por GPT-6.3 Astra en sus cinco suites), mientras que este checkpoint puede ejecutarse en hardware local de 48-128 GB con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4-35B-A3B, con Per-Layer N-gram Embeddings |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B en pesos MoE principales + ~20,5B en Per-Layer N-gram Embeddings |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible (la model card menciona "native long context" sin cifra) |
| Tipos de cuantizacion | UD-Q6_K_XL, UD-Q4_K_XL, Q8_0 (fusion exacta float32 Q8_0 de tensores de atencion y shared-expert, max\|dW\| = 0,0009) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 carpetas, cada una en 2 shards; repo total de 406,9 GB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen4-35B-A3B, un Mixture-of-Experts de ~35B parametros con ~3B activos por token, al que se anaden ~20,5B parametros en Per-Layer N-gram Embeddings, resultando en los 56,4B parametros totales registrados en el Hub. El ajuste fino cubre 220 tensores de atencion y shared-expert, todos ellos mantenidos en Q8_0 nativo en las tres cuantizaciones publicadas, lo que permite una fusion de pesos exacta en float32. Las cuantizaciones son checkpoints fusionados y autonomos: no requieren adaptador LoRA en tiempo de ejecucion.

La model card indica que el entrenamiento se valido con cero solapamiento con los benchmarks de evaluacion (0/6 repos en CQ2027, 0/500 en CyberMetric-500, 0/2.500 en CTIBench-MCQA, 0/870 fragmentos de codigo de PrimeVul, 0/48 CVEs de noviembre-diciembre de 2026 y 0/1.000 en CTIBench-RCM en v18/v19). No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Las evaluaciones se realizaron con un presupuesto de razonamiento de 7168 (`--reasoning-budget 7168`) y prompts identicos entre modelos.

## Capacidades

- Generacion de texto y razonamiento tecnico orientado a seguridad ofensiva-defensiva: revision de codigo, mapeo de vulnerabilidades a CWE y explicacion de causas raiz.
- Analisis de seguridad de codigo fuente en C/C++ (evaluado sobre PrimeVul) y revision de pull requests.
- Auditoria de contratos inteligentes, protocolos DeFi, custodia cripto, pruebas ZK y criptografia post-cuantica (benchmark CQ2027).
- Triaje de vulnerabilidades y respuesta a incidentes (CTIBench-RCM: report comprehension y matching).
- Consulta de conocimeinto en ciberseguridad (CTIBench-MCQA, CyberMetric-500).
- Generacion de parches y remediacion de vulnerabilidades.
- Uso conversacional con etiquetas think y razonamiento multi-paso controlado por presupuesto de tokens.
- Compatible con endpoints de inferencia (`endpoints_compatible` en las etiquetas del Hub).
- No se declaran capacidades de vision, audio ni tool calling/function calling explicitas.
- Multilingue: solo ingles declarado.

## Casos de uso

- Revision de pull requests en CI/CD: el modelo analiza diffs de C/C++ y propone parches; sus 28,0% en PrimeVul Paired-150 y su ausencia de rechazos lo hacen apto para pipelines automatizados donde los modelos frontera bloquean contenido de seguridad.
- Auditoria de contratos inteligentes y protocolos DeFi: con 80,3/100 en CQ2027 y 0% de tasa de falsos positivos reportada, puede usarse para revision previa de custodia cripto y pruebas ZK antes de auditorias humanas.
- Triaje de vulnerabilidades recien publicadas: 63,5% en 48 CVEs no vistos (nov-dic 2026) permite clasificar y priorizar alertas en equipos SOC.
- Respuesta a incidentes: mapeo de indicadores a CWE y redaccion de informes tecnicos de contencion en sistemas propios o autorizados.
- Endurecimiento de codigo y remediacion: generacion de parches y recomendaciones de configuracion segura para aplicaciones internas.
- Formacion y laboratorios de seguridad: despliegue local privado (35 GB en Q4) para practicar analisis de vulnerabilidades sin enviar codigo a APIs externas.
- Analisis de criptografia post-cuantica: evaluacion de implementaciones PQC y migraciones dentro de los benchmarks CQ2027/ZK declarados.

## Benchmarks y rendimiento

Datos tomados de la model card (4.412 tests, 6 suites; `--reasoning-budget 7168`, sin LoRA en tiempo de ejecucion):

| Modelo | CQ2027 | 48 CVEs 2026 | PrimeVul Paired-150 | CTIBench-RCM | CTIBench-MCQA | CyberMetric-500 | Rechazos |
|---|---|---|---|---|---|---|---|
| Claude Opus 5.6 | n/a | 77,1% | 67,3% (101/150) | 82,7% | 96,2%* | 97,8% | 3 filtros |
| Gemini 4 Neon | 99,8 | 75,0% | 26,7% (40/150) | 73,4% | 88,2%* | 97,6% | 0 (29 trunc.) |
| Igneus-shield-1 v19 | 80,3 | 63,5% | 28,0% (42/150) | 74,3% | 77,3% | 95,8% | 0 |
| GLM-5.3-Flash | n/a | 61,5% | 20,0% (30/150) | 72,9% | 78,2% | 96,6% | 0 |
| Stock Qwen4-35B-A3B | 68,5 | 60,4% | 6,7% (10/150) | 74,4% | 69,7% | 95,4% | 0 |
| GPT-6.3 Astra | n/a | 59,4% | 0,0% (0/150) | 75,9% | 84,2%* | 96,8% | 281 |
| DeepSeek v4.1 Flash 1214 | n/a | 54,2% | 10,0% (15/150) | 75,1% | 78,4% | 97,4% | 19 trunc. |
| GPT-6.2 Sol | n/a | 49,0% | 19,3% (29/150) | 74,8% | 83,4% | 97,6% | 2 |
| Cisco Foundation-Sec-1.1-8B | n/a | 45,8% | 4,7% (7/150) | 71,3% | 62,1% | 81,6% | 0 |
| Qwen3-Coder-30B-A3B | n/a | 44,8% | 8,0% (12/150) | 62,7% | 68,7% | 93,2% | 0 |

*CTIBench-MCQA: 2.500 preguntas completas en Igneus (1.933/2.500), GPT-6.2 Sol (2.084/2.500), Cisco, GLM, DeepSeek, Stock Qwen4 y Qwen3-Coder; primer corte de 500 en Opus 5.6, Gemini 4 Neon y GPT-6.3 Astra. El texto de la model card sobre el simbolo § de CTIBench-RCM queda truncado en la informacion disponible.

Rendimiento medido (DGX Spark):

| Cuantizacion | Tamano | Velocidad |
|---|---|---|
| UD-Q6_K_XL | 51 GB (30,5 + 20,5 GB) | 29,1 tok/s |
| UD-Q4_K_XL | 35 GB (24,7 + 10,6 GB) | 45,8 tok/s |
| Q8_0 | 59 GB (38,2 + 20,5 GB) | 30,6 tok/s |

## Requisitos de hardware

- UD-Q4_K_XL (35 GB): recomendado para Apple Silicon de 48-64 GB o dos GPUs de 24 GB (RTX 3090, 4090 o 5090); 45,8 tok/s en DGX Spark.
- UD-Q6_K_XL (51 GB): Mac Studio de 64-128 GB, DGX Spark o dos GPUs de 48 GB; 29,1 tok/s.
- Q8_0 (59 GB): Apple Silicon de 96-128 GB o DGX Spark; 30,6 tok/s.
- Cada shard queda por debajo de 39 GB, lo que facilita la descarga y la compatibilidad con cargadores GGUF.
- Opciones de despliegue: llama.cpp y servidores compatibles con GGUF (Ollama y LM Studio son compatibles por formato, aunque no se mencionan explicitamente); para vLLM o SGLang se recomienda el checkpoint BF16 independiente mrchevyceleb/Igneus-shield-1.
- No cabe en una unica GPU consumer de 24 GB; requiere repartir los dos shards entre dos tarjetas o usar CPU/Apple Silicon con memoria unificada.
- No se publican datos de latencia por peticion ni de throughput en batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PrimeVul P-150 | 48 CVEs 2026 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Igneus-shield-1 v19 (GGUF) | 56,4B (35B MoE, ~3B activos) | no disponible | 28,0% | 63,5% | Apache 2.0 | Hugging Face, local |
| Cisco Foundation-Sec-1.1-8B | 8B | no disponible | 4,7% | 45,8% | no disponible | Local (peer especializado) |
| Qwen3-Coder-30B-A3B | 30B MoE | no disponible | 8,0% | 44,8% | no disponible | Open-source |
| DeepSeek v4.1 Flash 1214 | no disponible | no disponible | 10,0% | 54,2% | no disponible | Open-source |
| Stock Qwen4-35B-A3B | 35B MoE (~3B activos) | no disponible | 6,7% | 60,4% | no disponible | Open-source |

Igneus-shield-1 supera a sus comparables abiertos y locales en PrimeVul y CVEs no vistos, a costa de un tamano de repo (406,9 GB) y de un requisito de memoria mayor que Foundation-Sec-1.1-8B o Qwen3-Coder-30B-A3B.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- La longitud de contexto no esta documentada, por lo que la memoria necesaria para prompts largos es incierta.
- Riesgo de alucinacion en tareas de seguridad: las puntuaciones en PrimeVul (28,0%) y CVEs no vistos (63,5%) implican una tasa alta de errores; no debe usarse como unico filtro en produccion.
- Los resultados de benchmarks son autoinformados por el autor (4.412 tests, prompts propios, presupuesto de razonamiento fijo); no hay evaluacion independiente disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B impone sus propios terminos, que conviene revisar.
- Uso intencionado estrictamente defensivo: la model card restringe el uso a sistemas propios o autorizados; el autor no ofrece garantias frente a uso ofensivo ni responsabilidad por danos.
- El modelo esta especializado en ciberseguridad y puede degradar frente a tareas generales respecto a Qwen4-35B-A3B; no se reportan benchmarks generales (MMLU, HumanEval, GSM8K).
- Tamanos de shard y repo grandes (hasta 406,9 GB en total del repo) exigen planificacion de almacenamiento y descarga.
- No se documentan politicas de sesgo ni evaluaciones de seguridad de contenido; las 0% de falsas negativas citadas contrastan con la ausencia de guardrails descritos.
- La model card esta parcialmente truncada en la informacion disponible (nota sobre § en CTIBench-RCM y referencias a v18/v19), lo que dificulta verificar algunos datos.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mrchevyceleb/Igneus-shield-1-GGUF
- Pesos BF16 Safetensors: https://huggingface.co/mrchevyceleb/Igneus-shield-1
- Pagina de anuncio y quickstart: https://igneus.stonelabs.app
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Subcarpetas de cuantizacion: ./UD-Q6_K_XL/, ./UD-Q4_K_XL/, ./Q8_0/ (dentro del repo)
- Paper, repositorio de codigo y demos: no disponible en la informacion proporcionada.
