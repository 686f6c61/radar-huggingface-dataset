# MubitLabs/Mubit-Llama-3.1-8B-SecOps-CTI

## Resumen

Mubit-Llama-3.1-8B-SecOps-CTI es un ajuste fino especializado en ciberseguridad defensiva publicado por MubitLabs sobre el checkpoint instructivo de NousResearch, derivado a su vez de Meta Llama 3.1 8B Instruct. El modelo está orientado a tareas de triaje de inteligencia de amenazas (CTI): clasificación de preguntas técnicas de seguridad, mapeo de CVE a CWE para identificar la causa raíz, predicción de vectores CVSS v3.1 con sus ocho métricas y extracción de técnicas MITRE ATT&CK a partir de descripciones de incidentes.

La propuesta de valor es un especialista de 8.030.261.248 parámetros que se distribuye como checkpoint autónomo, sin adaptadores LoRA ni ficheros de modelado personalizados (`trust_remote_code=False`), lo que simplifica su despliegue en infraestructura existente de Llama 3.1. Según la model card, el ajuste se entrenó exclusivamente con CVEs del NVD anteriores a 2023, el subconjunto `wmdp-cyber` de `cais/wmdp` y datos STIX de MITRE ATT&CK, evitando solapamiento con los conjuntos de evaluación CTIBench 2023-2024 y NVD-Fresh 2026.

El resultado declarado son mejoras estadísticamente significativas en tres de las cuatro tareas CTI evaluadas, con un incremento de 30,4 puntos porcentuales en CTIBench-MCQ y de 8,0 puntos en la coincidencia exacta del vector CVSS completo, manteniendo el rendimiento general en IFEval y MMLU dentro del margen de ruido. Es relevante para equipos SecOps que quieran automatizar el enriquecimiento de tickets y alertas sin depender de modelos propietarios ni de contextos masivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino supervisado del checkpoint instructivo |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`; contexto nativo de Llama 3.1) |
| Tipos de cuantizacion | No disponible en la model card (el checkpoint se publica en BF16; al ser arquitectura Llama 3.1 es compatible con cuantizaciones estándar de llama.cpp/AWQ/GPTQ, aunque el autor no las documenta) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Llama 3.1 Community License (`llama3.1`) |
| Formato de pesos | safetensors (BF16, 4 shards, 16,06 GB) |
| Tamaño del repositorio | 27,2 GB |
| `trust_remote_code` | False |
| Modelo base | NousResearch/Meta-Llama-3.1-8B-Instruct |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura Llama 3.1 estándar: transformer decoder-only denso de 8B parámetros con atención por grupos (GQA), RoPE y contexto nativo de 128K tokens en la familia original, aunque el ejemplo de servicio del autor fija 32.768 tokens. No se introducen capas MoE, SSM ni módulos híbridos; el checkpoint es un ajuste fino completo sobre `NousResearch/Meta-Llama-3.1-8B-Instruct`, entregado como pesos safetensors en BF16 sin adaptadores ni código de modelado adicional.

El entrenamiento se realizó sobre datos estrictamente anteriores a 2023 para evitar contaminación: CVEs del NVD del rango CVE-2018 a CVE-2022, el subconjunto `wmdp-cyber` del dataset `cais/wmdp` y datos STIX de MITRE ATT&CK. La model card declara cero solapamiento con CTIBench 2023-2024 y con los CVEs de 2026 de NVD-Fresh, lo que refuerza la validez de las evaluaciones de generalización. No se documentan en la información disponible detalles sobre el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO posteriores al ajuste supervisado. La evaluación se realizó con decodificación greedy (`temperature=0.0`) e intervalos de confianza bootstrap pareados al 95%.

## Capacidades

- Triaje de inteligencia de amenazas: clasificación de preguntas técnicas de ciberseguridad en formato de elección múltiple (CTIBench-MCQ).
- Mapeo CVE a CWE: identificación de la debilidad raíz (CWE) a partir de la descripción de una vulnerabilidad, incluyendo CVEs no vistos de 2026.
- Predicción de vectores CVSS v3.1: generación de las ocho métricas (AV, AC, PR, UI, S, C, I, A) y del vector completo.
- Extracción de técnicas MITRE ATT&CK: identificación del conjunto de técnicas a partir de descripciones de incidentes.
- Conversación multi-turno: hereda el formato de chat instructivo de Llama 3.1 mediante `apply_chat_template`.
- Generación de texto general y retención de capacidades: mantiene el rendimiento en IFEval y MMLU respecto al modelo base.
- Soporte de tool calling y function calling: no documentado explícitamente en la model card; heredable del base instructivo, pero no verificado.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este ajuste.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Triaje automatizado de alertas CTI: el modelo clasifica y responde preguntas técnicas de seguridad en pipelines de enriquecimiento, aprovechando la mejora de 30,4 pp en CTIBench-MCQ para reducir la carga de analistas de nivel 1.
- Enriquecimiento de tickets de vulnerabilidades: dado un CVE recién publicado, el modelo predice el CWE raíz y el vector CVSS v3.1, alimentando automáticamente sistemas de gestión de parches con severidad y categoría de debilidad.
- Priorización de parcheo: la predicción de vectores CVSS completos permite calcular puntuaciones base sin depender de servicios externos, útil en entornos air-gapped o con latencia estricta.
- Mapeo a MITRE ATT&CK en informes de incidentes: extracción del conjunto de técnicas a partir de descripciones textuales de intrusiones, para alimentar matrices de cobertura y detección.
- Asistente de analista SOC en formato conversacional: integrado vía vLLM con 32K de contexto, puede mantener conversaciones multi-turno sobre un incidente concreto, resumiendo hallazgos y proponiendo técnicas asociadas.
- Generación de borradores de informes de threat intelligence: redacción de secciones de análisis técnico a partir de IOCs y descripciones, con terminología CWE/CVSS/ATT&CK consistente.
- Validación de bases de datos internas de vulnerabilidades: contraste automático de las clasificaciones CWE y CVSS almacenadas frente a las predicciones del modelo para detectar entradas mal etiquetadas.

## Benchmarks y rendimiento

Resultados declarados en la model card, con decodificación greedy e intervalos de confianza bootstrap pareados al 95% (`*` indica significancia estadística):

| Benchmark | Metrica | n | Base Llama-3.1-8B | Mubit SecOps-CTI | Delta pareado [IC 95%] | Victorias / Derrotas |
|---|---|---:|---:|---:|---|---:|
| CTIBench-MCQ | Exact accuracy | 500 | 35,4% | 65,8% | +30,4 pp [+25,2, +35,4]* | 187 / 35 |
| CTIBench-VSP | Exact 8-metric vector | 400 | 18,8% | 26,8% | +8,0 pp [+4,0, +12,0]* | 52 / 20 |
| CTIBench-VSP | Per-metric accuracy | 400 | 71,6% | 72,9% | +1,3 pp [-0,1, +2,9] | 128 / 108 |
| CTIBench-RCM | Exact CWE | 400 | 62,0% | 66,5% | +4,5 pp [+0,5, +8,0]* | 38 / 20 |
| NVD-Fresh (CVEs 2026) | Exact CWE | 320 | 29,4% | 33,8% | +4,4 pp [+0,3, +8,8]* | 31 / 17 |
| ATT&CK Extraction (manual) | Exact technique set | 55 | 7,3% | 14,5% | +7,3 pp [+0,0, +16,4] | 5 / 1 |
| IFEval (retención general) | Strict all | 541 | 74,5% | 75,6% | +1,1 pp [-1,8, +4,1] | 39 / 33 |
| MMLU (retención general) | Accuracy | 969 | 70,1% | 69,2% | -0,8 pp [-3,5, +1,9] (no significativo) | 83 / 91 |

Las ganancias son significativas en CTIBench-MCQ, CTIBench-VSP (vector exacto), CTIBench-RCM y NVD-Fresh. La precisión por métrica CVSS y la retención en IFEval/MMLU no muestran diferencias significativas, lo que sugiere que el ajuste no degrada capacidades generales de forma medible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16,06 GB solo para pesos, más overhead de KV cache; en la práctica requiere GPU de 24 GB o superior para contexto corto.
- VRAM con cuantización: no documentada por el autor; al ser arquitectura Llama 3.1, cuantizaciones de 8 bits o 4 bits (GGUF, AWQ, GPTQ) permitirían ejecución en GPUs de 8-12 GB, aunque no se publican checkpoints cuantizados oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servicio en producción; RTX 4090 (24 GB) suficiente para BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en BF16 con contexto limitado; en GPUs de 8-12 GB solo mediante cuantización no oficial.
- Opciones de despliegue: vLLM (`vllm serve ... --dtype bfloat16 --max-model-len 32768`), transformers con `device_map="auto"`, y cualquier runtime compatible con safetensors Llama 3.1 (TGI, llama.cpp, Ollama) aunque el autor solo documenta vLLM y transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Llama-3.1-8B-SecOps-CTI | 8,03B | 32.768 (configurado) | CTI: CWE, CVSS, ATT&CK | Llama 3.1 Community | Hugging Face, 596 descargas |
| NousResearch/Meta-Llama-3.1-8B-Instruct | 8,03B | 128K nativo | Instrucción general | Llama 3.1 Community | Hugging Face |
| Meta Llama 3.1 8B Instruct | 8,03B | 128K | Instrucción general | Llama 3.1 Community | Hugging Face |

La comparación directa con otros especialistas en ciberseguridad de tamaño similar no está disponible en la información proporcionada. Frente a su modelo base, SecOps-CTI mejora en las tareas CTI evaluadas sin degradación significativa en MMLU e IFEval.

## Limitaciones y advertencias

- Idioma: el modelo está entrenado y evaluado únicamente en inglés; el rendimiento en castellano u otros idiomas no está verificado y probablemente sea inferior.
- Riesgo de alucinación: en predicción de vectores CVSS y mapeo CWE, una salida incorrecta puede propagarse a sistemas de priorización; se recomienda validación humana o reglas deterministas en producción.
- Cobertura temporal: el entrenamiento usa CVEs de 2018-2022; aunque la evaluación en NVD-Fresh 2026 muestra generalización, la precisión absoluta en CVEs nuevos (33,8% en CWE exacto) sigue siendo modesta.
- Precisión limitada en vectores completos: solo el 26,8% de los vectores CVSS de ocho métricas son exactos; no apto como sustituto único de un analista.
- Extracción ATT&CK: con n=55 y un intervalo de confianza que incluye el cero en el límite inferior, la mejora no es concluyente estadísticamente.
- Licencia: Llama 3.1 Community License impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales para licencia automática, obligaciones de atribución y política de uso aceptable); revisar antes de despliegue comercial.
- Sin datos de cuantización oficial: no se publican checkpoints GGUF/AWQ/GPTQ, lo que obliga a generarlos localmente si se necesita desplegar en hardware limitado.
- Sin verificación independiente: los benchmarks son autoinformados por el autor; no se han encontrado evaluaciones de terceros en la información disponible.
- Tool calling y comportamiento agéntico no documentados para este ajuste concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Llama-3.1-8B-SecOps-CTI
- Modelo base: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
- Dataset de evaluación CTIBench: https://huggingface.co/datasets/AI4Sec/cti-bench
- Dataset WMDP: https://huggingface.co/datasets/cais/wmdp
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- MITRE ATT&CK (datos STIX): https://attack.mitre.org/
- NVD (National Vulnerability Database): https://nvd.nist.gov/
