# auro-rirum/NetMind-0.6B

## Resumen
NetMind-0.6B es un ajuste fino defensivo de seguridad de red y ciberseguridad construido sobre Qwen/Qwen3-0.6B por el usuario auro-rirum. Cuenta con 596 millones de parámetros (aproximadamente 0,6B), se distribuye en safetensors y está enfocado en seis dominios concretos: análisis de flujos (Zeek/PCAP), DNS/DGA/C2, auditoría de políticas de firewall, triaje de SOC/IDS, detección de payloads WAF y síntesis de reglas defensivas.

Su relevancia radica en proponerse como alternativa de eficiencia frente a baselines de 7B–8B con few-shot en tareas de seguridad, apoyándose en serialización canónica de telemetría, esquemas JSON estrictos (Pydantic v2) y un enrutado dual de las etiquetas think de Qwen3: modo JSON rápido para flujo/DNS/WAF y etiquetas think más JSON para política/SOC/reglas. Se entrenó con SFT empaquetado, minería de negativos duros y RLVR con recompensas verificables (oráculo Z3 para políticas y validadores sintácticos para reglas Suricata/Sigma/ModSecurity/iptables).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen/Qwen3-0.6B |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repositorio ocupa 3,6 GB) |
| Idiomas soportados | ingles (tag `language: en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-0.6B |
| Libreria | transformers (compatible con text-generation-inference y endpoints_compatible) |
| Dataset de entrenamiento | auro-rirum/NetSec-AdvBench |
| Tags tecnicos | rlvr, grpo, structured-json, defensive-rules, flow-analysis, dns-tunneling, firewall-audit, soc-triage, waf |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura transformer decoder-only de Qwen3-0.6B, sin cambios estructurales declarados. La especialización proviene del pipeline de entrenamiento y de la serialización de entradas: se canonicaliza la telemetría de red (estadísticas Zeek/flow anonimizadas, jitter de IAT, indicadores TLS JA3/JA4/SNI, entropía y ratios léxicos de DNS, intervalos CIDR/puerto, vistas triple de payload WAF y reglas defensivas) y se fuerzan salidas JSON validadas con Pydantic v2.

El entrenamiento se ejecuta en cuatro etapas documentadas: SFT empaquetado en dos modos (`packing=True`, `use_liger_kernel=True`, `adamw_bnb_8bit`, 1,5 épocas); minería de negativos duros con K=4 muestras por prompt conservando tasas de acierto en [0,1; 0,7]; RLVR con verificación basada en recompensas deterministas (`loss_type="dr_grpo"`, `num_generations=8`, `use_liger_loss=True`), incluyendo un oráculo de políticas Z3 y validadores de sintaxis de reglas; y evaluación OOD con 1.200 filas estratificadas (200 por dominio). El dataset final agrega fuentes como netFlow (NF-BoT-IoT, NF-CICIDS2018, NF-ToN-IoT, NF-UNSW-NB15), OWASP CRS, WAF_DETECTION_DATASET, suricata-alerts-ctu-13, así como conjuntos hard-benign curados (GraphQL, HTTP, JSON API, multipart, Markdown), tras eliminar 4.923 duplicados.

## Capacidades
- Generacion de JSON estructurado estricto para flujos, DNS, WAF, politicas, SOC y reglas.
- Enrutado dual de modo: JSON rapido (flujo/DNS/WAF) y etiquetas think mas JSON (politica/SOC/reglas).
- Analisis de flujo y PCAP a partir de estadisticas Zeek anonimizadas y pistas TLS JA3/JA4/SNI.
- Deteccion de DNS malicioso (DGA, C2) basada en entropia, ratios lexicos, estadisticas TTL y CV de IAT.
- Auditoria de politicas de firewall con intervalos CIDR/puerto y marcadores default-allow.
- Triaje SOC/IDS sobre ventanas temporales relativas y entidades anonimizadas.
- Clasificacion de payloads WAF con vista triple: payload crudo, vista decodificada y flags de framing.
- Sintesis de reglas defensivas Suricata/Sigma/ModSecurity/iptables validadas sintacticamente.
- Capacidades multilingues: no disponibles; el modelo esta etiquetado solo en ingles.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Vision o audio: no disponible.

## Casos de uso
- Triaje automatizado en un SOC: clasificar alertas IDS/Suricata usando ventanas temporales relativas y entidades anonimizadas; el modelo logra 94,98% de Macro-F1 en el dominio SOC, el mejor resultado de la comparativa.
- Deteccion de dominios DGA y C2 en resolutores DNS: anteponga las estadisticas (entropia, ratios lexicos, TTL, CV de IAT) y obtenga JSON con la clasificacion; en el dominio DNS obtiene 96,40% de Macro-F1 con latencia de 55 ms por muestra.
- Auditoria de reglas de firewall y deteccion de configuraciones default-allow: serialice CIDR/puertos y use el modo con etiquetas think; el modelo obtiene 62,24% de Macro-F1 frente a 3,88% de Qwen2.5-7B-Instruct.
- Generacion de reglas defensivas en produccion: sintetizar firmas Suricata/Sigma/ModSecurity/iptables verificadas por validador sintactico, con 87,58% de Macro-F1 frente a 49,48% de Foundation-Sec-8B-Instruct.
- Deteccion WAF en linea: clasificar payloads en HTTP con vista triple (raw, decoded, framing flags) integrable en modulos de inspeccion; obtiene 49,70% de Macro-F1.
- Analisis de trafico en dispositivos de borde: desplegar el modelo con ~1,19 GB de VRAM pico y 55 ms de latencia, viable en entornos con GPU de 4 GB o CPU con cuantizacion.
- Extraccion automatizada de indicadores con salida JSON: util en pipelines ETL donde se requiere conformidad de esquema (89,25% de JSON valido en test_ood).

## Benchmarks y rendimiento
Evaluado sobre 1.200 filas estratificadas `test_ood` (200 por dominio) con parseo JSON estricto.

| Modelo | Macro-F1 | JSON valido % | FPR | Latencia (ms/muestra) | VRAM pico (GB) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| auro-rirum/NetMind-0.6B | 66,05% | 89,25% | 4,62% | 55,12 | 1,19 |
| Qwen/Qwen2.5-7B-Instruct | 42,70% | 74,25% | 15,06% | 195,01 | 15,23 |
| fdtn-ai/Foundation-Sec-8B-Instruct | 39,02% | 93,08% | 16,27% | 181,85 | 16,06 |
| auro-rirum/NetMind-0.6B-RLVR | 26,38% | 98,67% | 42,57% | 28,40 | 1,19 |
| fdtn-ai/Foundation-Sec-8B-Reasoning | 15,73% | 32,17% | 8,43% | 732,36 | 16,06 |
| Qwen/Qwen3-0.6B | 13,44% | 83,25% | 4,62% | 86,06 | 1,50 |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 8,55% | 32,00% | 3,61% | 627,99 | 15,23 |

Desglose por dominio (Macro-F1):

| Dominio | NetMind-0.6B | Qwen2.5-7B-Instruct | Foundation-Sec-8B-Instruct | NetMind-0.6B-RLVR | Foundation-Sec-8B-Reasoning | Qwen3-0.6B | DeepSeek-R1-Distill-Qwen-7B |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| flow / PCAP | 51,71% | 10,29% | 19,58% | 11,55% | 7,05% | 15,80% | 5,82% |
| DNS / DGA / C2 | 96,40% | 44,14% | 28,26% | 28,32% | 12,40% | 4,13% | 8,79% |
| firewall / policy | 62,24% | 3,88% | 33,11% | 45,01% | 1,96% | 31,25% | 0,00% |
| SOC / IDS triage | 94,98% | 71,41% | 61,14% | 62,34% | 23,40% | 31,27% | 19,76% |
| WAF / payload | 49,70% | 59,09% | 50,59% | 28,77% | 34,57% | 6,44% | 15,55% |
| reglas defensivas | 87,58% | 59,92% | 49,48% | 18,45% | 0,00% | 17,07% | 5,94% |

## Requisitos de hardware
- VRAM estimada: 1,19 GB pico en los benchmarks del autor; 1,5 GB para Qwen3-0.6B sin ajuste. En cuantizacion no disponible en la informacion, pero el peso reduce el requisito muy por debajo de 1 GB.
- GPU recomendadas: cabe con holgura en GPU consumer como RTX 3090, RTX 4090, L4 (24 GB, usada en el entrenamiento) e incluso en GPUs de 4–8 GB. Se puede ejecutar en A100/H100 sin aprovechar sus capacidades.
- Cabe en GPU consumer: si, y tambien es viable en CPU con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (tags `text-generation-inference`, `endpoints_compatible`), vLLM, llama.cpp y Ollama dependiendo de la cuantizacion generada (no confirmadas en la informacion).
- Latencia y throughput: 55,12 ms/muestra con VRAM 1,19 GB (NetMind-0.6B) frente a 195 ms de Qwen2.5-7B-Instruct; la variante NetMind-0.6B-RLVR baja a 28,40 ms. El throughput sostenido no se declara.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Macro-F1 (test_ood) | JSON valido | VRAM pico | Licencia | Disponibilidad |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| auro-rirum/NetMind-0.6B | ~0,6B | no disponible | 66,05% | 89,25% | 1,19 GB | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7B | no disponible | 42,70% | 74,25% | 15,23 GB | Apache-2.0 | Hugging Face |
| fdtn-ai/Foundation-Sec-8B-Instruct | 8B | no disponible | 39,02% | 93,08% | 16,06 GB | no disponible | Hugging Face |
| fdtn-ai/Foundation-Sec-8B-Reasoning | 8B | no disponible | 15,73% | 32,17% | 16,06 GB | no disponible | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible | 13,44% | 83,25% | 1,50 GB | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias
- El propio autor aclara que no sustituye a modelos generales de 7B–8B: su ventaja es especifica de tareas de seguridad con esquemas y serializacion fijos.
- Todos los modelos de la comparativa, incluido NetMind-0.6B, incumplen la puerta de FPR (gate FPR), con 4,62% para NetMind-0.6B frente a 15–16% en los 8B. Para produccion real habria que anadir umbrales secundarios.
- Riesgo de alucinacion: aunque la salida JSON es 89,25% valida estricta, hay un ~10,75% de respuestas fuera de esquema; ademas, la variante RLVR tiene un FPR del 42,57% (muy alta tasa de falsos positivos).
- Idioma: el modelo esta etiquetado solo en ingles; no hay datos de rendimiento en castellano ni otros idiomas.
- Contexto: la model card no declara la longitud de contexto util del ajuste; heredarla de Qwen3-0.6B sin verificar el comportamiento tras el SFT es arriesgado.
- Licencia Apache-2.0: permite uso comercial, pero el modelo hereda responsabilidades del Qwen3 base y debe verificarse el cumplimiento de las condiciones de Qwen3.
- Los datos se evaluan con test_ood, pero el rendimiento WAF (49,70%) es inferior a Qwen2.5-7B-Instruct (59,09%) en ese dominio.
- El uso en seguridad real exige revision humana: las reglas generadas por el modelo deben pasar validadores sintacticos y revision antes de aplicarse en firewalls o WAF.
- El rendimiento en tareas fuera del dominio (consultas generales, generacion de codigo no relacionado) no esta documentado.

## Enlaces
- Hugging Face: https://huggingface.co/auro-rirum/NetMind-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/auro-rirum/NetSec-AdvBench
- Repositorios comparados: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- fdtn-ai/Foundation-Sec-8B-Instruct: https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Instruct
- fdtn-ai/Foundation-Sec-8B-Reasoning: https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning
- deepseek-ai/DeepSeek-R1-Distill-Qwen-7B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Scripts de entrenamiento y evaluacion (referenciados en la model card): train/sft_train.py, train/mine_hard_negatives.py, train/grpo_rlvr.py, eval/benchmark.py (repositorio no disponible)
- Paper, blog, demo: no disponibles
