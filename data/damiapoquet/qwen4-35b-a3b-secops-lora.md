# DamiaPoquet/Qwen4-35B-A3B-SecOps-LoRA

## Resumen

DamiaPoquet/Qwen4-35B-A3B-SecOps-LoRA es un adaptador LoRA de tipo PEFT que se aplica sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos. El adaptador especializa el modelo para operaciones de seguridad (SecOps) y triaje de incidentes en centros de operaciones de seguridad (SOC), un dominio donde los modelos genericos suelen fallar por falta de grounding en telemetria, marcos como MITRE ATT&CK y formatos de consulta como KQL o Sigma. El adaptador tiene 42.332.160 parametros entrenables (80,83 MiB en BF16) con rango r=32 y alpha=64.

El entrenamiento combina un SFT de 49.952 ejemplos (52,59 millones de tokens) con una segunda fase de RLVR (aprendizaje por refuerzo con recompensas verificables) mediante Dr. GRPO en cinco rondas iterativas on-policy. La propuesta es relevante porque demuestra un pipeline completo de post-entrenamiento especializado sobre una arquitectura MoE hibrida con atencion lineal Gated DeltaNet, incluyendo un cortafuegos de contaminacion SHA-256 y 13-gram Jaccard contra el conjunto de evaluacion, y particionado estrictamente disjunto por OrgId en los datos de Microsoft GUIDE.

El adaptador congela deliberadamente los componentes mas costosos del modelo base (tabla PLE de n-gramas de 20,5B, expertos enrutados de 32,2B, codificador de vision y cabeza MTP) y solo ajusta modulos de atencion QSA, expertos compartidos y atencion lineal DeltaNet, lo que reduce el coste de entrenamiento y preserva capacidades generales. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE hibrido con atencion QSA y atencion lineal Gated DeltaNet |
| Parametros totales | 42.332.160 parametros entrenables en el adaptador (modelo base: 35B totales) |
| Parametros activos | 3B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en BF16; cuantizacion del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), 80,83 MiB en BF16 |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre tres familias de modulos del modelo base: atencion QSA completa (q/k/v/o_proj en 10 capas), expertos compartidos always-on (gate/up/down_proj en 40 capas) y atencion lineal Gated DeltaNet (in_proj_qkv/z/a/b y out_proj en 30 capas). En total se adaptan 310 modulos con 620 tensores LoRA. El learning rate de DeltaNet se limita a 3 veces menos que el resto para preservar la fidelidad del estado recurrente y retener capacidades generales. Se congelan la tabla PLE de n-gramas de capa 1 (20,5B), los expertos enrutados MoE (32,2B), el codificador de vision, la cabeza de borrador MTP y el indexer.index_qk_proj de QSA, lo que preserva la recuperacion HiSparse de contexto largo sin perdidas.

El post-entrenamiento tiene dos fases ejecutadas en una H200 NVL con BF16 completo y PLE anclada en CPU. La fase 1 es SFT con 1.561 pasos, 49.952 ejemplos y 52,59 millones de tokens, usando tokenizacion nativa encoding_qwen4.py para evitar inyeccion de tokens de control, batching por longitud seguro para DeltaNet sin packing y entropia cruzada chunked sobre tokens validos en lm_head; la NLL de validacion balanceada baja de 1,27019 a 0,00376. La fase 2 es RLVR con Dr. GRPO iterativo en cinco rondas on-policy: 4.684 rollouts con vLLM y 80 actualizaciones PPO recortadas con KL Schulman k3 ancladas a sft_best, con recompensas verificables deterministas sobre incidentes GUIDE disjuntos por OrgId, pares contrafactuales de OpenSec, verificadores estaticos de KQL y Sigma, y trampas de inyeccion de prompt (penalizacion asimetrica por falsos negativos, calibracion Brier, grounding estricto de IOC y MITRE, y guardia anti-hijack de -1,0).

Los datos de entrenamiento pasaron por un cortafuegos de contaminacion SHA-256 exacto y Jaccard de 13-gramas con umbral 0,50 contra los 4.890 elementos de evaluacion bloqueados (4.579 hashes registrados). Las fuentes principales incluyen Microsoft GUIDE (15.000 filas SFT y 1.600 prompts RLVR), tegridydev/opensec-triage (9.000 y 875), Primus-Reasoning (4.500), Fenrir-v2.1 (3.800), Trendyol Cybersecurity (3.700), una suite sintetica de inyeccion de prompt (3.000 y 500), Bespoke-Stratos-17k (2.500), python_code_instructions_18k (2.500), MITRE STIX/CVE (2.200), Advanced_SIEM (1.500), MITRE ATT&CK TTP (1.492), Primus-Instruct (808) y prompts verificables de KQL y Sigma (266).

## Capacidades

- Triaje de incidentes SOC: clasificacion en 7 clases contrafactuales de alertas de seguridad.
- Razonamiento multi-paso sobre telemetria de seguridad y trazas de CTI.
- Generacion y validacion de consultas KQL para Microsoft Defender y reglas Sigma en YAML.
- Clasificacion de tecnicas MITRE ATT&CK y mapeo de TTP a partir de descripciones de incidentes.
- Grounding de indicadores de compromiso (IOC) y referencias CVE/STIX.
- Resistencia a inyeccion de prompt en telemetria (entrenado con suite adversarial sintetica y guardia anti-hijack).
- Calibracion de veredictos y confianza (entrenado con recompensa Brier).
- Replay de capacidades generales de razonamiento y codigo Python (5% del SFT).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: parcialmente cubiertas via RLVR, sin detalle explicito.
- Capacidades multilingues: no disponible.
- Modo thinking: el modelo base y el adaptador emplean etiquetas think en las trazas de razonamiento autodestiladas.

## Casos de uso

- Triaje automatizado de alertas en un SOC: el adaptador clasifica alertas en 7 clases contrafactuales y prioriza incidentes, aprovechando el entrenamiento especifico sobre OpenSec y GUIDE para reducir falsos positivos en la cola de analisis.
- Generacion de reglas de deteccion: produce consultas KQL para Defender y reglas Sigma en YAML validadas por verificadores estaticos, lo que permite integrarlas en pipelines de deteccion continua con validacion automatica previa al despliegue.
- Enriquecimiento de incidentes con MITRE ATT&CK: mapea telemetria y descripciones de alertas a tecnicas y TTP concretas, facilitando la correlacion en plataformas SIEM y la generacion de informes de cobertura.
- Analisis de indicadores de compromiso: extrae y valida IOCs (hashes, IPs, dominios) con grounding estricto, util para playbooks de respuesta a incidentes y para alimentar listas de bloqueo.
- Respuesta a incidentes asistida: genera pasos de contencion y erradicacion basados en el marco MITRE y en datos de CVE/STIX, apoyando al analista de nivel 1 y 2 en la fase de investigacion.
- Hardening frente a inyeccion de prompt en telemetria: al haberse entrenado con una suite adversarial y una guardia anti-hijack, es adecuado para entornos donde los logs o correos procesados pueden contener instrucciones maliciosas.
- Analisis de logs SIEM: interpreta y resume eventos de Advanced_SIEM y guias de triaje, reduciendo el tiempo de lectura manual de alertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de entrenamiento: NLL de validacion balanceada de 1,27019 a 0,00376 en la fase SFT, 4.684 rollouts y 80 actualizaciones PPO en RLVR, y un cortafuegos de contaminacion contra 4.890 elementos de evaluacion.

## Requisitos de hardware

- El adaptador LoRA ocupa 80,83 MiB en BF16 y requiere cargar el modelo base Qwen4-35B-A3B completo para inferencia.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada; depende de la cuantizacion del base (35B totales, 3B activos).
- GPU recomendadas: el entrenamiento se realizo en una H200 NVL; para inferencia se requiere hardware capaz de alojar el modelo base segun cuantizacion.
- Cabe en GPU consumer: no confirmado; con 3B parametros activos y cuantizacion agresiva podria ser viable en GPUs de 24 GB, pero no hay dato oficial.
- Opciones de despliegue: vLLM (usado en los rollouts RLVR), PEFT para carga del adaptador; llama.cpp, Ollama y TGI no estan confirmados para el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de SecOps sobre MoE) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; el adaptador hereda los sesgos del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion: presente como en cualquier LLM; el entrenamiento con grounding estricto de IOC y MITRE y la calibracion Brier mitigan pero no eliminan el riesgo en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto del adaptador no se especifica; los idiomas soportados no estan documentados.
- Restricciones de licencia: el adaptador y el codigo se publican bajo Apache-2.0, pero la mezcla de entrenamiento incorpora corpus con atribucion (CC-BY-4.0 para Microsoft GUIDE y opensec-triage; ODC-BY para Primus-Reasoning y Primus-Instruct) y 1.492 filas (3,0% del SFT) con licencia CC-BY-NC-SA-4.0 (skyylord/mitre-attack-ttp-labeled-instructions), lo que puede condicionar el uso comercial downstream.
- El dataset iamtarun/python_code_instructions_18k_alpaca figura como "Unspecified on Hub", lo que anade incertidumbre sobre la procedencia de parte de los datos de replay.
- El adaptador congela los expertos enrutados y el codificador de vision, por lo que no mejora capacidades multimodales ni de conocimiento general mas alla del replay del 5%.
- No hay resultados de benchmarks publicados, por lo que el rendimiento real en produccion debe validarse con un conjunto de evaluacion propio antes del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/DamiaPoquet/Qwen4-35B-A3B-SecOps-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Microsoft GUIDE: https://www.kaggle.com/datasets/Microsoft/microsoft-security-incident-prediction
- tegridydev/opensec-triage: https://huggingface.co/datasets/tegridydev/opensec-triage
- trendmicro-ailab/Primus-Reasoning: https://huggingface.co/datasets/trendmicro-ailab/Primus-Reasoning
- trendmicro-ailab/Primus-Instruct: https://huggingface.co/datasets/trendmicro-ailab/Primus-Instruct
- AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1: https://huggingface.co/datasets/AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1
- Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- jason-oneal/mitre-stix-cve-exploitdb-dataset-alpaca-chatml-harmony: https://huggingface.co/datasets/jason-oneal/mitre-stix-cve-exploitdb-dataset-alpaca-chatml-harmony
- darkknight25/Advanced_SIEM_Dataset: https://huggingface.co/datasets/darkknight25/Advanced_SIEM_Dataset
- skyylord/mitre-attack-ttp-labeled-instructions: https://huggingface.co/datasets/skyylord/mitre-attack-ttp-labeled-instructions
- bespokelabs/Bespoke-Stratos-17k: https://huggingface.co/datasets/bespokelabs/Bespoke-Stratos-17k
- iamtarun/python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Paper arXiv 2407.09017: https://arxiv.org/abs/2407.09017
- Paper arXiv 2502.11191: https://arxiv.org/abs/2502.11191
- Paper arXiv 2406.07599: https://arxiv.org/abs/2406.07599
- Paper arXiv 2402.07688: https://arxiv.org/abs/2402.07688
