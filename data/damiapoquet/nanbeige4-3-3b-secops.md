# DamiaPoquet/Nanbeige4.3-3B-SecOps

## Resumen

Nanbeige4.3-3B-SecOps es un ajuste fino del modelo base Nanbeige4.3-3B, desarrollado por el usuario DamiaPoquet y publicado en Hugging Face. El modelo está especializado en tareas de ciberseguridad y operaciones de seguridad (SecOps), concretamente en la triaje de alertas de SOC (Security Operations Center), razonamiento sobre inteligencia de amenazas y generación de consultas de detección (KQL, Sigma). Se distribuye como un checkpoint fusionado en precisión completa BF16 que integra un adaptador LoRA sobre el modelo base.

El modelo hereda la arquitectura de transformer con bucles (looped transformer) de Nanbeige4.3-3B: 22 capas físicas ejecutadas dos veces (num_loops=2), lo que da 44 capas efectivas, con 4.170 millones de parámetros totales y 3.150 millones no pertenecientes a embeddings. El entrenamiento combina SFT sobre 50.000 ejemplos con un proceso de RLVR (aprendizaje por refuerzo con recompensas verificables) en cinco rondas iterativas usando Dr. GRPO, con un modo de pensamiento híbrido (80% thinking / 20% no thinking).

Su relevancia radica en que aplica técnicas de alineación avanzadas (RLVR con verificadores deterministas, enmascaramiento estricto de pérdida y endurecimiento frente a inyección de prompts) a un modelo compacto de 3B parámetros, con el objetivo de ofrecer un asistente especializado en seguridad que pueda desplegarse en infraestructura modesta. La licencia Apache 2.0 y la procedencia estrictamente permisiva de los datos de entrenamiento facilitan su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), 22 capas físicas × num_loops=2 = 44 capas efectivas |
| Parametros totales | 4.169.800.704 (4,17B); 3,15B no pertenecientes a embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; el modelo base admite cuantización estándar vía herramientas como llama.cpp o vLLM, pero no se documentan formatos concretos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 8,36 GB) |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige4.3-3B, un transformer con bucles en el que las 22 capas físicas se ejecutan dos veces, dando lugar a 44 capas efectivas. El ajuste se realizó mediante un LoRA de rango 64 y alpha 128 (escala 2) aplicado a las 7 proyecciones lineales densas de las 22 capas físicas (154 módulos en total), con una tasa de aprendizaje conservadora (1,0e-4 en SFT, 1,5e-5 en GRPO) y checkpointing de gradientes no reentrante. La fusión del adaptador se verificó bit a bit: se fusionaron los 154 pesos adaptados en FP32→BF16 (delta absoluto máximo de 0,015225, delta RMS medio de 0,000499, sin NaN ni Inf) y se preservaron los 47 tensores no adaptados (embeddings, lm_head, RMSNorms) sin cambios.

El entrenamiento se estructuró en dos fases. La primera fue un SFT de una época sobre 50.000 ejemplos estrictamente permisivos (Apache-2.0, MIT, CC-BY-4.0 u ODC-BY), con enmascaramiento de pérdida solo para el asistente calculado por longitud exacta del prefijo del prompt, y con endurecimiento frente a la suplantación de tokens de control y de tool calling en telemetría SOC no confiable. La segunda fase consistió en cinco rondas de RLVR con Dr. GRPO en política, usando 5.600 rollouts generados con vLLM (G=4) y puntuados por verificadores deterministas: verificación asimétrica de TP con Brier e IOC/MITRE para GUIDE, contrafactuales de OpenSec, validadores de sintaxis KQL/Sigma, una penalización de -1,0 por inyección de prompts o tool calling no autorizado, y cumplimiento de formato MCQ, todo con PPO recortado y KL de Schulman k3 (beta=0,04) anclado al mejor checkpoint de SFT. El conjunto de datos se filtró mediante un cortafuegos de contaminación SHA-256 y Jaccard de 13-gramas (umbral 0,50) contra 4.890 ítems de evaluación bloqueados.

## Capacidades

- Generación de texto y razonamiento especializado en ciberseguridad, con modo de pensamiento híbrido (80% thinking / 20% no thinking).
- Triaje de alertas de SOC: clasificación de alertas en 7 categorías con razonamiento contrafactual.
- Razonamiento multi-paso sobre inteligencia de amenazas (CTI), incluyendo trazas de razonamiento de Trend Micro Primus.
- Conocimiento de MITRE ATT&CK, STIX y CVE/ExploitDB.
- Generación y validación de consultas de detección en KQL y Sigma.
- Respuesta a incidentes (IR) y seguridad en la nube mediante instrucciones defensivas.
- Análisis de logs SIEM y triaje de alertas.
- Soporte de tool calling / function calling (se menciona tool_call y se entrena contra su suplantación).
- Capacidades generales de razonamiento y codificación preservadas mediante datos de replay (Bespoke-Stratos, CodeFeedback).
- Capacidades multilingües: no disponible.

## Casos de uso

- Triaje automatizado de alertas de SOC: el modelo clasifica alertas en 7 categorías y genera razonamiento contrafactual sobre la evidencia, adecuado por su entrenamiento específico con el conjunto OpenSec y los grafos de incidentes de Microsoft GUIDE.
- Análisis de incidentes con MITRE ATT&CK: dado un conjunto de indicadores, el modelo mapea TTPs, CVEs y objetos STIX, apoyándose en su conocimiento del dataset MITRE/STIX/CVE.
- Generación de reglas de detección: produce consultas KQL y reglas Sigma validadas sintácticamente, útil para equipos de detección que necesitan borradores de reglas a partir de descripciones de amenazas.
- Asistencia en respuesta a incidentes: guía pasos de contención y erradicación a partir de instrucciones defensivas de SIEM/IR/cloud, con capacidad de razonamiento multi-paso.
- Enriquecimiento de inteligencia de amenazas: resume y razona sobre trazas de CTI (Primus-Reasoning) para priorizar indicadores y contextualizar campañas.
- Análisis de logs SIEM: interpreta y triaja eventos de SIEM (Advanced_SIEM_Dataset) para reducir el ruido en la cola de alertas.
- Asistente de seguridad con tool calling: integrable en pipelines de automatización donde el modelo invoca herramientas de consulta o enriquecimiento, con endurecimiento frente a tool calling no autorizado.
- Despliegue en infraestructura modesta: al ser un modelo de 3B parámetros en BF16 (8,36 GB), puede ejecutarse en una única GPU consumer de gama alta para prototipos y entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de evaluación de ciberseguridad, y solo menciona que se usaron 4.890 ítems de evaluación bloqueados para el cortafuegos de contaminación, sin reportar sus resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,4 GB en BF16 para los pesos; en cuantización de 8 bits alrededor de 4,5 GB y en 4 bits alrededor de 2,5 GB (estimaciones a partir del tamaño del checkpoint, no confirmadas por el autor).
- GPU recomendadas: el entrenamiento se realizó en una H100 SXM de 80 GB; para inferencia son suficientes GPUs con 10-16 GB de VRAM en BF16 (por ejemplo, RTX 4090, L40S, A10) y GPUs con 4-8 GB en cuantización de 4 bits.
- Cabe en GPU consumer: sí, en tarjetas con al menos 10-12 GB de VRAM en BF16 (RTX 3080 Ti, RTX 4070 Ti, RTX 4090) y en tarjetas de 6-8 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), vLLM (usado durante el entrenamiento para los rollouts), y previsiblemente llama.cpp/Ollama y TGI mediante conversión, aunque no se documentan explícitamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-SecOps | 4,17B (3,15B no embedding) | No disponible | SecOps / SOC triage | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B (base) | 4,17B | No disponible | Generalista | Apache 2.0 | Hugging Face |
| Modelos de ciberseguridad de 3-8B (p. ej. variantes de Primus, Trendyol) | No disponible | No disponible | Ciberseguridad defensiva | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativos publicados para este modelo frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- No se han publicado evaluaciones de rendimiento ni de seguridad del modelo; el autor no reporta métricas de benchmarks.
- Riesgo de alucinación en la generación de indicadores, CVEs, TTPs y consultas de detección; los resultados deben validarse con verificadores deterministas antes de su uso operativo.
- El modelo está entrenado principalmente para triaje y razonamiento defensivo; su comportamiento fuera del dominio de ciberseguridad depende de los datos de replay y puede degradarse.
- Idiomas soportados no documentados; el rendimiento multilingüe es incierto.
- Longitud de contexto no documentada; no se puede garantizar el manejo de telemetría muy extensa.
- Aunque el entrenamiento incluye endurecimiento frente a inyección de prompts y tool calling no autorizado, la telemetría SOC es un vector de ataque real y el modelo no debe operar sin sandboxing y validación de salidas.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las licencias de los conjuntos de datos subyacentes si redistribuye derivados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DamiaPoquet/Nanbeige4.3-3B-SecOps
- Adaptador LoRA: https://huggingface.co/DamiaPoquet/Nanbeige4.3-3B-SecOps-LoRA
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset OpenSec Triage: https://huggingface.co/datasets/tegridydev/opensec-triage
- Dataset Primus-Reasoning: https://huggingface.co/datasets/trendmicro-ailab/Primus-Reasoning
- Dataset Primus-Instruct: https://huggingface.co/datasets/trendmicro-ailab/Primus-Instruct
- Dataset MITRE/STIX/CVE: https://huggingface.co/datasets/jason-oneal/mitre-stix-cve-exploitdb-dataset-alpaca-chatml-harmony
- Dataset Fenrir v2.1: https://huggingface.co/datasets/AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1
- Dataset Trendyol Cybersecurity: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Dataset Advanced SIEM: https://huggingface.co/datasets/darkknight25/Advanced_SIEM_Dataset
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset Bespoke-Stratos-17k: https://huggingface.co/datasets/bespokelabs/Bespoke-Stratos-17k
- Dataset CodeFeedback: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset Microsoft GUIDE: https://www.kaggle.com/datasets/Microsoft/microsoft-security-incident-prediction
- Paper referenciado (arXiv 2407.09017): https://arxiv.org/abs/2407.09017
- Paper referenciado (arXiv 2502.11191): https://arxiv.org/abs/2502.11191
- Paper referenciado (arXiv 2406.07599): https://arxiv.org/abs/2406.07599
- Paper referenciado (arXiv 2402.07688): https://arxiv.org/abs/2402.07688
