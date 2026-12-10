# DamiaPoquet/Qwen4-35B-A3B-SecOps

## Resumen

Qwen4-35B-A3B-SecOps es un checkpoint fusionado en BF16 de precisión completa publicado por DamiaPoquet sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo de arquitectura MoE (mixture of experts) especializado en ciberseguridad y operaciones de seguridad (SecOps), obtenido mediante la fusión quirúrgica de un adaptador LoRA (r=32, alpha=64, scaling=2) entrenado sobre el modelo base. El resultado es un checkpoint autónomo que conserva intactos los componentes no adaptados del original y modifica únicamente 310 proyecciones lineales 2D.

El modelo aborda el triaje de alertas SOC, el razonamiento sobre inteligencia de amenazas (CTI), la clasificación de TTP de MITRE ATT&CK y la generación de consultas de detección verificables (KQL y Sigma). Su relevancia radica en que combina el conocimiento general del modelo base con un ajuste fino supervisado (50.000 registros SFT) y un refinamiento por RLVR con GRPO (3.241 prompts), todo ello con un firewall de contaminación SHA-256 y Jaccard de 13-gramas contra 4.890 elementos de evaluación bloqueados.

El checkpoint se distribuye con licencia Apache-2.0, en formato safetensors, con 56.823.261.843 parámetros totales según los pesos reales, y está pensado para despliegue en vLLM. La fusión se verificó bit a bit en los 310 tensores fusionados, sin NaN ni Inf, con un delta máximo de peso de 0,024074 y un RMS delta medio de 0,000758.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención QSA (Full QSA), Gated DeltaNet, expertos compartidos y enrutados, encoder de visión y cabeza MTP; incluye tabla PLE de n-gramas de capa 1 |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es BF16; el tag vLLM sugiere despliegue en precisión completa) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 7/33 shards modificados, 26 intactos) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con atención híbrida: 10 bloques de Full QSA, 30 bloques de Gated DeltaNet y 40 bloques de expertos compartidos, con 256 expertos enrutados de dimensión 40, encoder de visión y cabeza de decodificación especulativa MTP. El checkpoint incluye además una tabla PLE de n-gramas de capa 1 de 20,5B parámetros que se preserva bit a bit. La fusión se realizó en FP32 con la fórmula W_merged = bf16(W_base_fp32 + 2 · (B_fp32 @ A_fp32)) sobre 310 proyecciones lineales, manteniendo congelados el encoder de visión, la cabeza MTP, los expertos enrutados y el indexer QSA.

El entrenamiento consta de dos etapas. La primera es SFT con 50.000 registros procedentes de Microsoft GUIDE (15.000 filas, con 155 trazas think autodestiladas), tegridydev/opensec-triage (9.000), Primus-Reasoning (4.500), Fenrir v2.1 (3.800), Trendyol (3.700), una suite sintética de prompt-injection (3.000), Bespoke-Stratos-17k (2.500), python_code_instructions_18k_alpaca (2.500), MITRE STIX/CVE (2.200), Advanced_SIEM (1.500), MITRE ATT&CK TTP (1.492) y Primus-Instruct (808). La segunda etapa aplica RLVR con GRPO sobre 3.241 prompts disjuntos, incluyendo 1.600 de GUIDE, 875 de opensec-triage, 500 de la suite de prompt-injection y 266 de KQL/Sigma con verificador estático. Todo el corpus pasó un firewall de contaminación SHA-256 más Jaccard de 13-gramas (umbral 0,50) contra 4.890 elementos de evaluación.

## Capacidades

- Generación de texto y razonamiento multi-paso sobre telemetría de seguridad y trazas de razonamiento CTI.
- Triaje de alertas SOC en 7 clases con contrafactuales, orientado a la priorización de incidentes.
- Clasificación y mapeo de TTP de MITRE ATT&CK, además de conocimiento STIX y CVE.
- Generación de consultas de detección verificables: KQL para Microsoft Defender y reglas Sigma en YAML.
- Capacidades de visión (pipeline image-text-to-text) heredadas del modelo base, con encoder preservado bit a bit.
- Razonamiento con etiquetas think y modo de esfuerzo de razonamiento configurable (reasoning_effort).
- Endurecimiento frente a prompt injection embebida en telemetría, entrenado con una suite sintética específica.
- Replay de capacidades generales de razonamiento y código Python (5% del SFT) para mitigar el olvido catastrófico.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Triaje automatizado de alertas SOC: el modelo clasifica alertas en 7 categorías con razonamiento contrafactual, adecuado por su entrenamiento específico sobre opensec-triage y GUIDE con partición disjunta por OrgId.
- Investigación de incidentes con grafos de Microsoft GUIDE: puede razonar sobre incidentes estructurados y trazas autodestiladas, útil para reconstruir cadenas de ataque en entornos Microsoft Defender.
- Generación de reglas de detección Sigma y KQL: produce consultas verificables estáticamente, lo que permite integrarlas en pipelines de CI/CD de detección con validación automática antes de desplegarlas.
- Enriquecimiento de CTI: mapea indicadores y técnicas a MITRE ATT&CK y STIX, apoyándose en los datasets de trendmicro-ailab y jason-oneal para priorizar amenazas.
- Análisis de logs SIEM: interpreta y resume eventos de Advanced_SIEM para reducir el volumen de alertas que llega a analistas humanos.
- Asistente de respuesta a incidentes en cloud: genera comandos y flujos de Terraform defensivos heredados de Primus-Instruct para tareas de remediación.
- Hardening frente a prompt injection en telemetría: puede desplegarse en pipelines que procesan logs no confiables, ya que fue entrenado con 3.000 ejemplos de inyección embebida en telemetría.
- Análisis de imágenes de evidencia (capturas, diagramas): el pipeline image-text-to-text permite procesar evidencia visual en flujos de investigación.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación comparativa entre el modelo base, la etapa 1 (SFT) y la etapa 2 (SFT+GRPO), evaluada con vLLM BF16 en H200, reasoning_effort=low y 1.790 elementos por modelo en 8 suites bloqueadas. Sin embargo, los valores numéricos de esa tabla no están disponibles en la información proporcionada (la tabla aparece truncada). Por tanto:

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB solo para pesos, más overhead de KV cache y activaciones; se recomienda al menos 140-160 GB de VRAM agregada.
- GPU recomendadas: H200 (usada en la evaluación oficial), H100 80GB en configuración multi-GPU (2-4 unidades), A100 80GB en multi-GPU.
- No cabe en GPU de consumo individual: un RTX 4090 (24 GB) no puede alojar el checkpoint BF16; requeriría cuantización, no publicada en el repo.
- Opciones de despliegue: vLLM (etiqueta oficial y usado en la evaluación), transformers (librería declarada). llama.cpp, Ollama y TGI no están confirmados para esta arquitectura.
- Throughput y latencia: no disponibles.
- Almacenamiento: el repo ocupa 113,7 GB en safetensors BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SecOps | 56,8B (MoE) | no disponible | SecOps, SOC triage, CTI | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B (MoE) | no disponible | Generalista multimodal | Apache-2.0 | Hugging Face |
| Alternativas SecOps comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros modelos especializados en ciberseguridad del mismo tamaño no está disponible en la información proporcionada. El principal referente es el propio modelo base, del que SecOps hereda arquitectura y pesos no adaptados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo generalista, puede heredar sesgos del corpus original.
- Riesgo de alucinación: presente como en cualquier LLM; en dominios de seguridad, una regla KQL o Sigma incorrecta puede generar falsos positivos o negativos, por lo que se recomienda validación estática (el propio modelo fue entrenado con verificador estático para KQL/Sigma).
- Licencia de datos upstream: el mix incorpora 1.492 filas (3,0% del SFT) de skyylord/mitre-attack-ttp-labeled-instructions bajo CC-BY-NC-SA-4.0, lo que puede restringir el uso comercial; además, 2.500 filas de python_code_instructions_18k_alpaca tienen licencia no especificada en Hugging Face. Verificar compatibilidad antes de despliegues comerciales.
- Aunque los pesos se publican como Apache-2.0, la procedencia de datos con cláusulas NC-SA requiere revisión legal para uso comercial.
- Idiomas soportados no documentados; el entrenamiento parece centrado en inglés técnico de seguridad.
- Longitud de contexto no especificada; no se garantiza el rendimiento en ventanas muy largas.
- El checkpoint es BF16 de 113,7 GB, lo que limita su despliegue a infraestructura con múltiples GPU de datacenter.
- No se han publicado métricas numéricas de benchmarks en la información disponible, lo que impide verificar empíricamente la mejora frente al base.
- Tool calling y capacidades de agente no confirmadas explícitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DamiaPoquet/Qwen4-35B-A3B-SecOps
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA: https://huggingface.co/DamiaPoquet/Qwen4-35B-A3B-SecOps-LoRA
- Dataset Microsoft GUIDE: https://www.kaggle.com/datasets/Microsoft/microsoft-security-incident-prediction
- Dataset opensec-triage: https://huggingface.co/datasets/tegridydev/opensec-triage
- Dataset Primus-Reasoning: https://huggingface.co/datasets/trendmicro-ailab/Primus-Reasoning
- Dataset Primus-Instruct: https://huggingface.co/datasets/trendmicro-ailab/Primus-Instruct
- Dataset Fenrir v2.1: https://huggingface.co/datasets/AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1
- Dataset Trendyol Cybersecurity: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Dataset MITRE STIX/CVE: https://huggingface.co/datasets/jason-oneal/mitre-stix-cve-exploitdb-dataset-alpaca-chatml-harmony
- Dataset Advanced SIEM: https://huggingface.co/datasets/darkknight25/Advanced_SIEM_Dataset
- Dataset MITRE ATT&CK TTP: https://huggingface.co/datasets/skyylord/mitre-attack-ttp-labeled-instructions
- Dataset Bespoke-Stratos-17k: https://huggingface.co/datasets/bespokelabs/Bespoke-Stratos-17k
- Dataset python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Papers referenciados en tags: arxiv:2407.09017, arxiv:2502.11191, arxiv:2406.07599, arxiv:2402.07688
