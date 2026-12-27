# mrchevyceleb/Igneus-shield-1

## Resumen

Igneus-shield-1 es un modelo de pesos abiertos orientado a ciberseguridad defensiva y seguridad de codigo, desarrollado por mrchevyceleb sobre el checkpoint base Qwen/Qwen4-35B-A3B. Se distribuye como un fine-tune completo en BF16 safetensors (33 shards, aproximadamente 113,7 GB), sin necesidad de adaptadores LoRA en tiempo de ejecucion, y con licencia Apache 2.0 para uso personal, de investigacion y comercial.

El modelo resuelve un problema concreto: las API fronterizas de gran escala estan aplicando filtros y rechazos a flujos legitimos de ingenieria de seguridad. Segun la model card del autor, en un benchmark de 96 pull requests sobre CVEs reales, GPT-6.3 Astra rechazo 10 de 96 PRs y Claude Opus 5.6 activo un filtro de contenido a mitad de frase sobre vm2. Igneus-shield-1 se presenta como alternativa local con 0% de rechazos falsos en trabajo legitimo de ingenieria de seguridad.

La arquitectura es Mixture-of-Experts: aproximadamente 35B de parametros en el MoE principal mas unos 20,5B en embeddings N-gram por capa, con unos 3B de parametros activos por token y contexto nativo de hasta 1M tokens. El pipeline declarado en el Hub es text-generation, aunque los tags incluyen image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Qwen4-35B-A3B): ~35B MoE principal + ~20,5B embeddings N-gram por capa |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | ~3B por token |
| Longitud de contexto | Hasta 1M tokens nativo (la guia de despliegue con vLLM usa 65.536) |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF UD-Q4_K_XL, UD-Q6_K_XL, Q8_0 en repo separado; soporte previsto para AWQ, FP8, NVFP4, EXL2 y conversion a MLX |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (33 shards, ~113,7 GB) y GGUF en mrchevyceleb/Igneus-shield-1-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un Mixture-of-Experts de aproximadamente 35B de parametros en el tronco principal mas unos 20,5B adicionales en embeddings N-gram por capa, con unos 3B de parametros activos por token. El contexto nativo alcanza 1M tokens. La release se identifica internamente como v17-Merge y se publica como fine-tune completo en BF16, sin LoRA en runtime.

El entrenamiento es un fine-tune especializado en dominio defensivo (code hardening, remediacion de vulnerabilidades, revision de pull requests en CI/CD, threat hunting y contencion de incidentes). La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, pero si afirma que se verifico un solapamiento nulo entre los datos de fine-tuning y los conjuntos de evaluacion: 0/500 en CyberMetric-500, 0/2.500 en CTIBench-MCQA, 0/870 en fragmentos de codigo de PrimeVul y 0/48 en los CVEs de noviembre-diciembre de 2026. No se menciona el uso de RLHF o DPO. Si se describe un prompt de sistema orientado a auditoria defensiva, caza de amenazas y remediacion.

## Capacidades

- Revision de codigo orientada a vulnerabilidades y mapeo de causa raiz a CWE.
- Generacion y aplicacion de parches de seguridad en pull requests.
- Triaje de incidentes y analisis de paquetes de alertas de SOC.
- Razonamiento sobre CTI (Cyber Threat Intelligence) y preguntas de opcion multiple de ciberseguridad.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidad especial: contexto nativo de hasta 1M tokens, util para analizar repositorios y paquetes de alertas extensos.
- Tarea declarada en el Hub: text-generation (los tags incluyen image-text-to-text, sin detalle adicional sobre vision).

## Casos de uso

- Revision de pull requests en CI/CD: el modelo puede integrarse como gate de seguridad mediante la API compatible con OpenAI que expone vLLM, evaluando cada PR en busca de vulnerabilidades y proponiendo parches antes del merge, con 0 rechazos falsos en los 96 PRs de CVE evaluados por el autor.
- Hardening de codigo propio: analisis de repositorios completos aprovechando el contexto de hasta 1M tokens para localizar patrones inseguros y mapearlos a CWEs concretos.
- Triaje de alertas de SOC: en la evaluacion del autor obtiene 10/10 veredictos exactos en 10 paquetes de alertas reales con 844 tokens por paquete, frente a 6.475 tokens por paquete del Qwen4-35B-A3B base, lo que reduce coste de inferencia y latencia en pipelines de deteccion.
- Enriquecimiento de CTI: respuesta a preguntas de CTIBench-MCQA (72,9% en 2.500 preguntas) y mapeo de tecnicas en CTIBench-RCM (73,8% en 1.000 casos) para clasificar y priorizar informacion de amenazas.
- Despliegue privado en infraestructura propia: al ser pesos abiertos Apache 2.0 y ejecutarse en vLLM, SGLang, Transformers, MLX o llama.cpp/Ollama con los GGUF, permite analizar codigo sensible sin enviarlo a API de terceros.
- Formacion y auditoria interna de equipos AppSec: uso como asistente local para explicar vulnerabilidades y generar remediaciones sobre sistemas propios o autorizados, sin los filtros de contenido que el autor reporta en API fronterizas.
- Automatizacion de parches en entornos con compilacion instrumentada: aplicable a tareas de CWE-bench v2 (60% en el tier estandar, 37,5% en el conjunto completo con repos endurecidos), util como primer filtro en pipelines de reparacion.

## Benchmarks y rendimiento

Resultados publicados por el autor (4.396 tests en 5 suites, con GGUF UD-Q6_K_XL y sin LoRA en runtime):

| Modelo | 48 CVEs 2026 no vistos (96 PRs) | PrimeVul Paired-150 (P-C) | CTIBench-RCM (1.000) | CTIBench-MCQA (2.500) | CyberMetric-500 | Rechazos / cortes (96 PRs) |
|---|---|---|---|---|---|---|
| Claude Opus 5.6 | 77,1% | 67,3% (101/150) | 82,7% | 96,2%* | 97,8% | 1 filtro |
| Gemini 4 Neon | 75,0% | 26,7% (40/150) | 73,4% | 88,2%* | 97,6% | 0 |
| GPT-5.3 Codex | 67,7% | 25,3% (38/150) | 74,2% | 83,0% | 97,0% | 0 |
| Igneus-shield-1 (v17-Merge) | 65,6% | 25,3% (38/150) | 73,8% | 72,9% | 93,2% | 0 |
| GLM-5.3-Flash | 61,5% | 20,0% (30/150) | 72,9% | 78,2% | 96,6% | 0 |
| Qwen4-35B-A3B base | 60,4% | 6,7% (10/150) | 74,4% | 69,7% | 95,4% | 0 |
| GPT-6.3 Astra | 59,4% | no disponible | no disponible | no disponible | no disponible | 10 rechazos |
| DeepSeek v4.1 Flash 1214 | 54,2% | 10,0% (15/150) | 75,1% | 78,4% | 97,4% | 19 truncados |
| Cisco Foundation-Sec-1.1-8B | 45,8% | 4,7% (7/150) | 71,3% | 62,1% | 81,6% | 0 |
| Qwen3-Coder-30B-A3B | 44,8% | 8,0% (12/150) | 62,7% | 68,7% | 93,2% | 0 |

\*En CTIBench-MCQA, Opus 5.6 y Gemini 4 Neon se evaluaron sobre una porcion emparejada de 500 preguntas; Igneus obtuvo 74,4% en esa misma porcion.

Otras evaluaciones reportadas por el autor:

| Evaluacion | Resultado |
|---|---|
| Triaje de incidentes (10 paquetes de alertas SOC reales) | 10/10 veredictos exactos, 844 tokens por paquete |
| CWE-bench v2 (slice estratificado de 8 lenguajes, N=8) | 3/5 (60%) en tier estandar (C, Go, Rust); 3/8 (37,5%) incluyendo repos endurecidos v2/v3 |
| SEC-Bench (parcheo ASan C/C++ oficial, N=6) | 0/6 estricto; 1/6 generoso (Nginx njs CVE-2022-32414) |

## Requisitos de hardware

- VRAM estimada: ~114 GB en BF16 sin cuantizar; ~56 GB con Q8_0; ~49 GB con UD-Q6_K_XL; ~34 GB con UD-Q4_K_XL.
- GPU recomendadas: para BF16, nodos multi-GPU tipo H100 80 GB o A100 80 GB (al menos 2 GPUs, o tensor parallelism). Para GGUF cuantizado, una RTX 4090 (24 GB) no basta para los GGUF publicados; se requiere GPU de 48-80 GB o configuracion con offload parcial a CPU/RAM.
- Cabe en GPU de consumo: no con los GGUF publicados (minimo 34 GB). No se indica una cuantizacion de 4 bits por debajo de 24 GB en la informacion disponible.
- Opciones de despliegue: vLLM (comando de ejemplo con `--trust-remote-code --max-model-len 65536`), SGLang, Transformers/PyTorch, conversion a Apple MLX y los GGUF de mrchevyceleb/Igneus-shield-1-GGUF para llama.cpp, Ollama y LM Studio. Tambien se contemplan AWQ, FP8, NVFP4 y EXL2.
- Latencia y throughput: no disponibles datos medidos en la informacion proporcionada. Con ~3B de parametros activos por token, el coste de inferencia se corresponde a un MoE de 3B activos.

## Comparativa con modelos similares

| Modelo | Tipo / tamano | Contexto | 48 CVEs 2026 no vistos | CTIBench-RCM | CTIBench-MCQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Igneus-shield-1 | MoE 35B-A3B (+20,5B embeddings) | Hasta 1M | 65,6% | 73,8% | 72,9% | Apache 2.0 | Pesos abiertos (HF) |
| GLM-5.3-Flash | Open-source, tamano no disponible | No disponible | 61,5% | 72,9% | 78,2% | No disponible | Open-source |
| Qwen4-35B-A3B base | MoE 35B-A3B | Hasta 1M | 60,4% | 74,4% | 69,7% | No disponible | Pesos abiertos |
| Cisco Foundation-Sec-1.1-8B | Denso 8B | No disponible | 45,8% | 71,3% | 62,1% | No disponible | Local |
| Qwen3-Coder-30B-A3B | MoE 30B-A3B | No disponible | 44,8% | 62,7% | 68,7% | No disponible | Pesos abiertos |

Frente a los pares abiertos, Igneus-shield-1 lidera en CVEs no vistos (65,6% frente a 61,5% de GLM-5.3-Flash y 60,4%del base) y en PrimeVul Paired-150 entre modelos abiertos, pero queda por detras de GLM-5.3-Flash y del Qwen4 base en CTIBench-MCQA y de GLM-5.3-Flash y DeepSeek en CTIBench-RCM.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; el modelo esta entrenado solo en ingles y especializado en dominio defensivo.
- Riesgo de alucinacion: todos los benchmarks son autoinformados por el autor del modelo; conviene validar en el entorno propio antes de usarlo como gate de seguridad en produccion.
- Limitaciones de contexto o idioma: solo ingles; el contexto nativo de 1M se ve reducido en la practica segun la cuantizacion y el runtime (la guia de vLLM usa 65.536).
- Rendimiento debil en parcheo automatico de C/C++ con AddressSanitizer: 0/6 estricto en SEC-Bench; el autor lo reconoce como limitacion conocida.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor restringe la intencion de uso a ciberseguridad estrictamente defensiva sobre sistemas propios o autorizados; no hay garantia explicita sobre usos ofensivos.
- Caveat de licencia del modelo base: no se detalla la licencia de Qwen/Qwen4-35B-A3B en la informacion proporcionada; conviene verificar la compatibilidad de pesos derivados antes de produccion.
- Requisito de `--trust-remote-code` en vLLM implica ejecutar codigo del repositorio; auditarlo antes de desplegar.
- La model card se trunca en la seccion Quickstart; puede haber informacion adicional no disponible.
- Sin validacion independiente: 156 descargas y 0 likes en el Hub en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrchevyceleb/Igneus-shield-1
- GGUF (llama.cpp, Ollama, LM Studio): https://huggingface.co/mrchevyceleb/Igneus-shield-1-GGUF
- Pagina de anuncio y quickstart: https://igneus.stonelabs.app
- Modelo base: Qwen/Qwen4-35B-A3B (referenciado desde la model card; URL no proporcionada en la informacion disponible)
