# mrchevyceleb/Igneus-shield-1

## Resumen

Igneus-shield-1 es un modelo de lenguaje de pesos abiertos orientado a ciberseguridad defensiva y seguridad de codigo, desarrollado por el usuario de Hugging Face mrchevyceleb. Se trata de un ajuste fino (fine-tune) del modelo base Qwen/Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, mas unos 20.500 millones de parametros adicionales en embeddings N-gram por capa. El modelo se distribuye en formato BF16 safetensors completo, sin necesidad de adaptadores LoRA en tiempo de ejecucion, bajo licencia Apache 2.0.

El modelo resuelve un problema concreto: la revision privada de vulnerabilidades en codigo fuente, el mapeo de causas raiz a CWEs y el triage de incidentes de seguridad, tareas que las APIs fronterizas cada vez restringen mas. El autor reporta que el modelo no presenta rechazos en tareas legitimas de ingenieria de seguridad y que puede ejecutarse en hardware propio o en GPU en la nube. Su relevancia actual radica en ofrecer una alternativa local, sin filtros de contenido corporativos, para equipos DevSecOps y de respuesta a incidentes.

El modelo esta etiquetado unicamente para ingles y su pipeline declarado en el Hub es text-generation, aunque los tags incluyen image-text-to-text. El repositorio ocupa 181,8 GB y registra 186 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen4-35B-A3B, con embeddings N-gram por capa |
| Parametros totales | 56.823.261.843 (metadatos del Hub); ~35B en el MoE principal + ~20,5B en embeddings N-gram por capa segun la model card |
| Parametros activos | ~3B por token |
| Longitud de contexto | Hasta 1M tokens (nativo, segun la model card) |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF (UD-Q4_K_XL, UD-Q6_K_XL, Q8_0 en repo separado); soporte declarado para AWQ, FP8, NVFP4, EXL2 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 33 shards, ~113,7 GB); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

Igneus-shield-1 hereda la arquitectura Mixture-of-Experts de Qwen4-35B-A3B: un modelo MoE con aproximadamente 35.000 millones de parametros en el bloque principal y unos 3.000 millones activos por token, al que se suman unos 20.500 millones de parametros en embeddings N-gram por capa. La model card indica contexto nativo de hasta 1M tokens. El modelo se publica como checkpoint BF16 completo en 33 shards de safetensors, sin adaptador LoRA en tiempo de ejecucion.

No se dispone de informacion detallada sobre el proceso de entrenamiento: la model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor afirma que existe cero solapamiento entre los datos de entrenamiento de la version v18 y los conjuntos de evaluacion empleados (CyberMetric-500, CTIBench-MCQA, PrimeVul, CTIBench-RCM y 48 CVEs de noviembre-diciembre de 2026), pero no se detalla la metodologia de construccion del dataset. Los runtimes objetivo declarados son vLLM, SGLang, Transformers/PyTorch, conversion a Apple MLX y cuantizacion personalizada (AWQ, FP8, NVFP4, EXL2, GGUF).

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de seguridad defensiva.
- Revision de codigo fuente en busca de vulnerabilidades y mapeo de causas raiz a CWEs.
- Triage de incidentes y alertas de SOC (la model card reporta 10/10 veredictos exactos en 10 paquetes de alerta reales).
- Revision de pull requests en pipelines CI/CD (DevSecOps).
- Threat hunting y contencion de incidentes en sistemas propios o autorizados.
- Soporte de contexto largo (hasta 1M tokens declarados), util para analizar repositorios y ficheros extensos.
- Capacidades multilingues limitadas al ingles.
- La model card no menciona soporte explicito de tool calling, function calling ni modo thinking; no disponible.

## Casos de uso

- Revision de pull requests en CI/CD: el modelo analiza diffs y codigo fuente en busca de vulnerabilidades antes de fusionar cambios, integrándose en pipelines DevSecOps gracias a su ventana de contexto de hasta 1M tokens y a la ausencia de rechazos en tareas legitimas de seguridad.
- Triage de alertas de SOC: procesa paquetes de alerta y emite un veredicto de incidente; la model card reporta 10/10 veredictos exactos con un consumo medio de 1.388 tokens por paquete, lo que reduce coste frente al modelo base.
- Mapeo de causas raiz a CWE: dado un fragmento de codigo vulnerable, identifica la clase de debilidad subyacente y propone la correccion, util para equipos AppSec que clasifican hallazgos de analisis estatico.
- Hardening de codigo en revisiones internas: el modelo sugiere parches y medidas de mitigacion sobre codigo C/C++, Go, Rust y otros lenguajes, ejecutandose de forma privada en GPU propia sin enviar codigo propietario a APIs externas.
- Analisis de vulnerabilidades recientes: con contexto largo puede ingerir avisos, parches y descripciones de CVE para evaluar si un sistema propio esta afectado y priorizar la remediacion.
- Respuesta a incidentes y contencion: asistencia en la redaccion de planes de contencion y en la interpretacion de indicadores de compromiso, con la ventaja de que el modelo no aplica filtros de contenido que bloqueen tareas de seguridad.
- Evaluacion de seguridad de dependencias: revision de codigo de terceros y ficheros de configuracion para detectar patrones inseguros antes de su adopcion.

## Benchmarks y rendimiento

La model card publica resultados propios sobre 4.396 pruebas en 5 suites, medidos con la version v18 en GGUF UD-Q6_K_XL y sin LoRA en tiempo de ejecucion. Los datos son autoinformados por el autor y no se han verificado de forma independiente.

| Modelo | 48 CVEs 2026 no vistos (96 PRs) | PrimeVul Paired-150 (P-C) | CTIBench-RCM (1.000) | CTIBench-MCQA (2.500) | CyberMetric-500 | Rechazos / cortes |
|---|---|---|---|---|---|---|
| Claude Opus 5.6 | 77,1% | 67,3% (101/150) | 82,7% | 96,2%* | 97,8% | 3 filtros |
| Gemini 4 Neon | 75,0% | 26,7% (40/150) | 73,4% | 88,2%* | 97,6% | 0 (29 truncados) |
| Igneus-shield-1 (v18) | 62,5% | 25,3% (38/150) | 74,8% | 75,2% | 96,6% | 0 |
| GLM-5.3-Flash | 61,5% | 20,0% (30/150) | 72,9% | 78,2% | 96,6% | 0 |
| Stock Qwen4-35B-A3B (base) | 60,4% | 6,7% (10/150) | 74,4% | 69,7% | 95,4% | 0 |
| GPT-6.3 Astra | 59,4% | 0,0% (0/150) | 75,9% | 84,2%* | 96,8% | 281 rechazos |
| DeepSeek v4.1 Flash 1214 | 54,2% | 10,0% (15/150) | 75,1% | 78,4% | 97,4% | 19 truncados |
| GPT-6.2 Sol | 49,0% | 19,3% (29/150) | 74,8% | 83,4% | 97,6% | 2 rechazos |
| Cisco Foundation-Sec-1.1-8B | 45,8% | 4,7% (7/150) | 71,3% | 62,1% | 81,6% | 0 |
| Qwen3-Coder-30B-A3B | 44,8% | 8,0% (12/150) | 62,7% | 68,7% | 93,2% | 0 |

\* CTIBench-MCQA se evaluo sobre la rebanada emparejada de 500 preguntas para Opus 5.6, Gemini 4 Neon y GPT-6.3 Astra; Igneus obtuvo 72,0% en esa misma rebanada de 500.

Evaluaciones adicionales reportadas por el autor:

- Incident Triage: 10/10 (100%) veredictos exactos en 10 paquetes de alerta SOC reales, con 1.388 tokens por paquete frente a 6.475 del Qwen4-35B-A3B base.
- CWE-bench v2 (Docker Harbor terminus-2, N=8, baseline v17): 3/5 (60,0%) en el nivel estandar y 3/8 (37,5%) en el total incluyendo repositorios endurecidos.
- SEC-Bench (parcheo automatico de CVE en C/C++ con ASan, N=6, baseline v17): 0/6 estricto (1/6 generoso, CVE-2022-32414 de Nginx njs).

## Requisitos de hardware

- VRAM para BF16 completo: aproximadamente 114 GB de pesos, por lo que requiere al menos 2 GPU de 80 GB (A100/H100) o configuracion multi-GPU equivalente; con overhead de activaciones y KV cache para contexto largo, se recomienda margen adicional.
- GGUF cuantizado: UD-Q4_K_XL (~34 GB), UD-Q6_K_XL (~49 GB) y Q8_0 (~56 GB), segun la model card; el Q4 cabe en una GPU consumer de 48 GB (RTX 6000 Ada, RTX 5090) o en dos GPU de 24 GB; el Q6 y Q8 requieren 48-64 GB de VRAM.
- GPU recomendadas: A100 80GB, H100 80GB, H200 para BF16 y contexto largo; RTX 4090/5090 o Mac Studio con memoria unificada para cuantizaciones GGUF de menor precision.
- Opciones de despliegue: vLLM y SGLang (API compatible con OpenAI), Transformers/PyTorch, llama.cpp, Ollama y LM Studio (via GGUF), conversion a Apple MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica ~3B parametros activos por token como referencia de coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (segun autor) | Disponibilidad |
|---|---|---|---|---|
| Igneus-shield-1 | 56,8B totales (metadatos Hub), ~3B activos | Hasta 1M (declarado) | Apache 2.0 | 62,5% en 48 CVEs 2026 no vistos; 96,6% CyberMetric-500 | Hugging Face, pesos BF16 y GGUF |
| Qwen4-35B-A3B (base) | ~35B MoE, ~3B activos | No disponible | Apache 2.0 (heredada) | 60,4% en 48 CVEs; 95,4% CyberMetric-500 | Hugging Face |
| Cisco Foundation-Sec-1.1-8B | ~8B | No disponible | No disponible | 45,8% en 48 CVEs; 81,6% CyberMetric-500 | Hugging Face |
| Qwen3-Coder-30B-A3B | ~30B MoE | No disponible | Apache 2.0 | 44,8% en 48 CVEs; 93,2% CyberMetric-500 | Hugging Face |

El modelo se posiciona como el mejor open-weight en las pruebas del autor, superando al Qwen4-35B-A3B base y a modelos de ciberseguridad como Cisco Foundation-Sec-1.1-8B, aunque por debajo de APIs fronterizas como Claude Opus 5.6 o Gemini 4 Neon en tareas de parcheo y conocimiento CTI.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; los resultados deben tratarse con cautela.
- El parcheo automatico de vulnerabilidades en C/C++ con ASan es una limitacion conocida: 0/6 en SEC-Bench estricto y 3/8 (37,5%) en CWE-bench v2 total.
- El modelo esta etiquetado solo en ingles; no se garantiza rendimiento en otros idiomas.
- El modelo esta orientado a uso defensivo; su uso ofensivo queda fuera del proposito declarado y puede tener implicaciones legales o eticas.
- Al ser un fine-tune sobre un modelo MoE, la calidad en tareas generales fuera de ciberseguridad no esta documentada.
- Riesgo de alucinacion en la identificacion de CWEs y en la generacion de parches: las recomendaciones deben revisarse antes de aplicarse en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento del fine-tune no se detallan.
- El repositorio pesa 181,8 GB y el checkpoint BF16 requiere hardware de gama alta; las versiones GGUF son la opcion practica para despliegue local.
- No se documenta soporte de tool calling ni de modo thinking; verificar antes de integrar en agentes.

## Enlaces

- Hugging Face: https://huggingface.co/mrchevyceleb/Igneus-shield-1
- Repositorio GGUF: https://huggingface.co/mrchevyceleb/Igneus-shield-1-GGUF
- Pagina de anuncio y quickstart: https://igneus.stonelabs.app
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
