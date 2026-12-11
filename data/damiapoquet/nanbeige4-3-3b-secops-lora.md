# DamiaPoquet/Nanbeige4.3-3B-SecOps-LoRA

## Resumen

Nanbeige4.3-3B-SecOps-LoRA es un adaptador PEFT LoRA publicado por DamiaPoquet sobre el modelo base Nanbeige/Nanbeige4.3-3B, un transformer denso de 3.000 millones de parametros con arquitectura "looped transformer" (capas fisicas reutilizadas en bucle). El adaptador esta especializado en operaciones de seguridad (SecOps) y triaje de incidentes en centros de operaciones de seguridad (SOC), un nicho donde los modelos generalistas suelen fallar por falta de vocabulario especifico (MITRE ATT&CK, STIX, KQL, Sigma) y por su vulnerabilidad a inyecciones de prompt en telemetria no confiable.

Tecnicamente, el adaptador entrena 95.879.168 parametros (r=64, alpha=128, BF16, 182,9 MiB) sobre las 154 proyecciones lineales densas del modelo base (q/k/v/o/gate/up/down_proj en las 22 capas fisicas). El entrenamiento combina SFT sobre 50.000 ejemplos estrictamente permisivos con una fase de RLVR (aprendizaje por refuerzo con verificadores deterministas) mediante Dr. GRPO en cinco rondas iterativas on-policy, con 5.600 rollouts generados en vLLM.

Su relevancia actual radica en dos factores: por un lado, aplica tecnicas de alineacion de ultima generacion (GRPO con verificadores especificos de dominio, enmascarado exacto de tokens de control, endurecimiento frente a spoofing de etiquetas think y tool_call) a un modelo de solo 3B parametros, lo que lo hace desplegable en hardware modesto; por otro, publica una trazabilidad de licencias y un firewall de contaminacion (SHA-256 + Jaccard 13-gramas) poco habituales en adaptadores de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer denso (modelo base Nanbeige4.3-3B); adaptador PEFT LoRA |
| Parametros totales | 95.879.168 parametros entrenables en el adaptador (modelo base: 3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en BF16; el modelo base admite las cuantizaciones habituales de su ecosistema) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); existe version fusionada BF16 en DamiaPoquet/Nanbeige4.3-3B-SecOps |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un looped transformer: el modelo base tiene 22 capas fisicas que se ejecutan en bucle (num_loops=2), de modo que el adaptador cubre las 154 proyecciones lineales densas resultantes (q/k/v/o/gate/up/down_proj por cada capa fisica). El entrenamiento se realizo en una unica H100 SXM de 80 GB en BF16 completo, con gradient checkpointing no reentrante, cross-entropy fragmentada en un solo paso sobre el vocabulario de 166.144 tokens y tasas de aprendizaje conservadoras (1,0e-4 en SFT, 1,5e-5 en GRPO, max_grad_norm=1,0).

La fase de SFT cubre un epoch completo sobre 50.000 ejemplos con packing desactivado y una mezcla 80/20 de modo thinking y no-thinking. La fase de RLVR emplea Dr. GRPO con 5.600 rollouts on-policy (G=4) puntuados por verificadores deterministas: verificador asimetrico de falsos positivos tipo GUIDE con Brier score y anclaje IOC/MITRE, contrafactuales de OpenSec, validadores de sintaxis KQL y Sigma, un guard de inyeccion de prompt y tool_call no autorizado con penalizacion de -1,0, y comprobacion de formato MCQ. Se aplica clipping PPO y KL de Schulman k3 (beta=0,04) anclado al mejor checkpoint de SFT. Destaca el enmascarado exacto de perdida por longitud de prefijo del prompt y el endurecimiento frente a tokens de control literales en telemetria no confiable (los IDs 166101, 166103 y 166105 corresponden a los tokens de control del modelo base).

## Capacidades

- Triaje de alertas SOC en siete clases con razonamiento contrafactual (dataset opensec-triage).
- Analisis de incidentes de seguridad con grafos de incidentes (Microsoft GUIDE), sin fuga de informacion post-triaje.
- Razonamiento multi-paso sobre inteligencia de amenazas (CTI) y trazas de ciberseguridad (Primus-Reasoning).
- Conocimiento de MITRE ATT&CK, STIX y CVE (dataset mitre-stix-cve-exploitdb).
- Generacion de consultas KQL para Microsoft Defender y reglas Sigma YAML, con verificacion sintactica.
- Respuesta a incidentes (IR), seguridad cloud y operaciones SIEM defensivas.
- Modo thinking hibrido: el adaptador fue entrenado con un 80% de ejemplos en modo razonamiento y un 20% sin el.
- Resistencia a inyeccion de prompt en telemetria no confiable y a spoofing de etiquetas think y tool_call.
- Retencion de capacidades generales: razonamiento (Bespoke-Stratos) y codigo (CodeFeedback) mediante replay.
- Soporte de tool calling: el modelo base lo contempla (token tool_call); el adaptador incluye guardas contra tool_call no autorizado.

## Casos de uso

- Triaje automatizado de alertas SOC: el adaptador clasifica alertas en siete categorias con razonamiento contrafactual, lo que permite priorizar colas de analistas y reducir falsos positivos en entornos con alto volumen de eventos.
- Analisis de incidentes con grafos organizativos: sobre datos estilo Microsoft GUIDE, el modelo puede razonar sobre relaciones entre entidades (OrgId, dispositivos, cuentas) sin filtrar informacion posterior al triaje, util para investigaciones post-incidente.
- Generacion de reglas de deteccion: produce consultas KQL para Defender y reglas Sigma YAML validadas sintacticamente, integrables en pipelines de deteccion como codigo.
- Enriquecimiento de CTI: dado un IOC o un CVE, el modelo puede mapearlo a tacticas y tecnicas MITRE ATT&CK y a objetos STIX, apoyando la elaboracion de informes de amenazas.
- Asistente de respuesta a incidentes: guia al analista en pasos de contencion, erradicacion y recuperacion en escenarios cloud y on-premise, con capacidad de mantener contexto multi-turno (longitud exacta no disponible).
- Procesamiento seguro de telemetria no confiable: gracias al endurecimiento frente a tokens de control y tool_call inyectados, puede analizar logs y correos sospechosos sin que el contenido malicioso secuestre el flujo del agente.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 3B, puede servirse en una sola GPU consumer o en vLLM sobre GPU profesional, lo que facilita prototipos de SOC asistido sin infraestructura de gran escala.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion (1.790 items por modelo, H100 BF16 con vLLM, modo thinking) que compara el modelo base, la etapa 1 de SFT y la etapa 2 SFT+GRPO frente a una referencia Qwen4-35B-A3B-SecOps. Sin embargo, la informacion proporcionada solo muestra el encabezado de la tabla y la primera fila (GUIDE) sin valores numericos, por lo que no es posible reproducir los resultados.

| Benchmark / metrica | Base Nanbeige4.3-3B | Etapa 1 SFT | Etapa 2 SFT+GRPO | Ref. Qwen4-35B-A3B-SecOps |
|---|---:|---:|---:|---:|
| GUIDE | no disponible | no disponible | no disponible | no disponible |
| Resto de metricas | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en BF16 ocupa 182,9 MiB adicionales sobre el modelo base de 3B; en BF16 el modelo completo ronda los 6 GB, en FP8/INT8 unos 3 GB y en cuantizaciones de 4 bits aproximadamente 2 GB (estimaciones estandar para 3B, no confirmadas en la model card).
- GPU recomendadas: H100 SXM 80 GB fue la empleada para el entrenamiento; para inferencia basta una GPU con 8-16 GB de VRAM.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090 en cuantizaciones de 4-8 bits.
- Opciones de despliegue: vLLM (usado en el entrenamiento para los rollouts), llama.cpp, Ollama y TGI mediante la conversion del adaptador o el uso de la version fusionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-SecOps-LoRA | 3B (adaptador de 95,9M) | no disponible | SecOps/SOC triage | Apache-2.0 | Hugging Face |
| Nanbeige4.3-3B (base) | 3B | no disponible | Generalista | no disponible en la informacion | Hugging Face |
| Qwen4-35B-A3B-SecOps (referencia citada) | 35B totales (MoE) | no disponible | SecOps | no disponible | Citado como referencia en la model card |

La model card menciona Qwen4-35B-A3B-SecOps como referencia comparativa, pero no aporta sus especificaciones detalladas ni resultados numericos. No se dispone de datos suficientes para una comparativa cuantitativa con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base Nanbeige/Nanbeige4.3-3B, y su rendimiento depende de la compatibilidad exacta con esa version.
- No se han publicado resultados numericos de benchmarks en la informacion disponible, por lo que no es posible verificar la mejora real frente al modelo base.
- Longitud de contexto e idiomas soportados no estan documentados; el uso en produccion multilingue o con ventanas largas requiere validacion previa.
- Riesgo de alucinacion inherente a modelos de 3B: en dominios de seguridad, una atribucion erronea de IOC, CVE o tecnica MITRE puede tener consecuencias operativas graves.
- Aunque el entrenamiento incluye guardas contra inyeccion de prompt y tool_call no autorizado, estas no son garantia absoluta; la telemetria no confiable debe seguir tratandose con sandboxing y validacion externa.
- El adaptador esta especializado en defensa (SIEM, IR, deteccion); no debe emplearse para generacion de exploits ni actividades ofensivas.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base puede tener condiciones adicionales que deben verificarse por separado.
- El adaptador se publico con 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Adaptador LoRA: https://huggingface.co/DamiaPoquet/Nanbeige4.3-3B-SecOps-LoRA
- Version fusionada BF16: https://huggingface.co/DamiaPoquet/Nanbeige4.3-3B-SecOps
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset Microsoft GUIDE: https://www.kaggle.com/datasets/Microsoft/microsoft-security-incident-prediction
- Dataset opensec-triage: https://huggingface.co/datasets/tegridydev/opensec-triage
- Dataset Primus-Reasoning: https://huggingface.co/datasets/trendmicro-ailab/Primus-Reasoning
- Dataset Primus-Instruct: https://huggingface.co/datasets/trendmicro-ailab/Primus-Instruct
- Dataset MITRE STIX CVE: https://huggingface.co/datasets/jason-oneal/mitre-stix-cve-exploitdb-dataset-alpaca-chatml-harmony
- Dataset Fenrir v2.1: https://huggingface.co/datasets/AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1
- Dataset Trendyol Cybersecurity: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Dataset Advanced SIEM: https://huggingface.co/datasets/darkknight25/Advanced_SIEM_Dataset
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset Bespoke-Stratos-17k: https://huggingface.co/datasets/bespokelabs/Bespoke-Stratos-17k
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Paper DR-GRPO: https://arxiv.org/abs/2502.11191
- Paper sobre looped transformers: https://arxiv.org/abs/2407.09017
- Paper relacionado (arxiv 2406.07599): https://arxiv.org/abs/2406.07599
- Paper relacionado (arxiv 2402.07688): https://arxiv.org/abs/2402.07688
