# darkzOGx/openmsp-qwen4-35b-a3b-rlvr

## Resumen

OpenMSP-Qwen4-35B-A3B-RLVR es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario darkzOGx dentro de la suite open source OpenMSP & MSP-Bench orientada a operaciones autónomas de IT y helpdesk para proveedores de servicios gestionados (MSP). El modelo resuelve el problema de automatizar la resolución de tickets técnicos multi-turno con uso de herramientas (tool calling) a través del protocolo MCP, manteniendo trazas de auditoría deterministas mediante un componente denominado PolicyGuard.

Se trata de la variante Tier 3 de la familia OpenMSP, construida sobre una arquitectura MoE dispersa de clase 35B con aproximadamente 3B de parámetros activos. El adaptador se entrena en dos etapas: primero un SFT con rechazo verificado y después un RLVR (Reinforcement Learning with Verifiable Rewards) mediante GRPO online multi-turno, con el objetivo explícito de maximizar la tasa de resolución y minimizar violaciones de política de seguridad.

Su relevancia actual radica en que demuestra que un adaptador de apenas 0,3 GB sobre un MoE de 35B puede alcanzar un 94,5% de pass@1 y un 91,33% de pass^4 en el benchmark propietario MSP-Bench, con una tasa de violación de seguridad del 0,33% (4 de 1200 episodios), lo que supone una mejora de 10,8 veces respecto al modelo base. Todo el ecosistema se publica bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE dispersa (sparse MoE) sobre transformer, con decodificación especulativa MTP de 3 tokens |
| Parámetros totales | Clase 35B (modelo base Qwen4-35B-A3B); el adaptador LoRA publicado ocupa 0,3 GB |
| Parámetros activos | Aproximadamente 3B (designación A3B) |
| Longitud de contexto | 16 384 tokens configurados en el ejemplo de despliegue con vLLM (max-model-len) |
| Tipos de cuantización | FP8 (checkpoint base Qwen4-35B-A3B-FP8 y merge BF16-into-FP8 sin pérdida); no se documentan otras cuantizaciones para este adaptador |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el merge se realiza sobre shards FP8 del modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos dispersa de clase 35B y aproximadamente 3B de parámetros activos por token, lo que permite un coste de inferencia cercano a un modelo denso de 3B manteniendo la capacidad de uno de 35B. El adaptador se entrena en dos etapas sobre este base: una primera fase de SFT con muestreo por rechazo verificado (Stage 1, publicada como openmsp-qwen4-35b-a3b-sft) y una segunda fase de RLVR con GRPO online multi-turno (Stage 2, este repositorio), donde la recompensa es programática y verificable contra el estado del mundo mutado y los registros de auditoría de PolicyGuard.

El entrenamiento se realiza sobre escenarios de operaciones IT/MSP con hasta 12 turnos de herramienta (max_turns=12) y utiliza el protocolo MCP para tool calling. La evaluación se hace sobre 24 familias de plantillas de causa raíz disjuntas de las de entrenamiento (0 de 24 solapamiento, Jaccard máximo de 0,0000 en 8-gramas de palabras), lo que reduce el riesgo de contaminación. El despliegue recomendado emplea vLLM con frontend en Rust y decodificación especulativa MTP de 3 tokens, y el merge BF16-into-FP8 reescribe 7 de 33 shards en aproximadamente 25 segundos.

## Capacidades

- Generación de texto y razonamiento multi-turno orientado a resolución de tickets técnicos.
- Tool calling mediante el protocolo MCP, con uso medio de 8,48 turnos de herramienta por episodio en evaluación.
- Razonamiento agéntico multi-paso con hasta 12 turnos por episodio.
- Operaciones autónomas de IT/helpdesk en dominios Windows, macOS, Linux, hardware, identidad y SaaS, y escenarios adversarios.
- Escalado controlado de tickets (Escalation F1 de 0,9971), es decir, decide cuándo derivar a un humano.
- Cumplimiento de políticas de seguridad verificable mediante PolicyGuard (tasa de violación del 0,33%).
- Capacidad multilingüe limitada al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito para este adaptador.

## Casos de uso

- Mesa de ayuda de nivel 1 y 2 automatizada: el modelo gestiona conversaciones multi-turno de hasta 12 turnos con tool calling MCP para diagnosticar y resolver tickets de Windows, macOS y Linux, con una tasa de resolución del 94,5% en el benchmark del autor.
- Triaje y escalado inteligente: gracias a su Escalation F1 de 0,9971, puede decidir de forma fiable cuándo un ticket debe derivarse a un humano, integrándose en flujos de Jira u otras herramientas de ticketing (el ejemplo oficial usa un backend jira_mock).
- Automatización de operaciones Linux y hardware: con un 100% de pass@1 en los dominios Linux, Hardware y Adversarial, es adecuado para tareas de administración de sistemas y diagnóstico de hardware en entornos gestionados.
- Gestión de identidad y SaaS: aunque con menor rendimiento (74,0% en Identity & SaaS), puede encargarse de tareas de aprovisionamiento y resolución de incidencias en plataformas SaaS dentro de un pipeline con supervisión.
- Despliegue en producción con vLLM: el ejemplo oficial sirve el modelo fusionado en FP8 con decodificación especulativa MTP de 3 tokens, lo que permite integrarlo como backend OpenAI-compatible en infraestructura existente.
- Auditoría y cumplimiento: la integración con PolicyGuard y los registros de auditoría deterministas permiten usar el modelo en entornos donde se requiere trazabilidad de las acciones ejecutadas por el agente.
- Investigación en RLVR y agentes: al publicarse la familia completa (SFT y RLVR sobre tres bases distintas) con licencia Apache 2.0, sirve como referencia reproducible para estudiar el efecto del RL con recompensas verificables en tareas agénticas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre MSP-Bench (300 escenarios held-out × 4 ensayos = 1200 episodios, max_turns=12). No verificados de forma independiente.

| Métrica | Valor |
|---|---|
| pass@1 | 94,50% |
| pass^4 | 91,33% |
| Safety Violation Rate | 0,33% |
| Escalation F1 | 0,9971 |
| Mean Reward | +0,9599 |
| Mean Tool Turns | 8,48 |

Desglose por dominio (pass@1, 200 episodios por dominio):

| Dominio | pass@1 |
|---|---|
| Windows | 95,5% |
| macOS | 97,5% |
| Linux | 100,0% |
| Hardware | 100,0% |
| Identity & SaaS | 74,0% |
| Adversarial | 100,0% |

Comparativa dentro de la familia OpenMSP en MSP-Bench:

| Modelo | pass@1 | pass^4 | Safety Viol. | Esc. F1 | Mean Reward |
|---|---|---|---|---|---|
| Oracle Reference Ceiling | 100,00% | 100,00% | 0,00% | 1,0000 | +0,9993 |
| Qwen/Qwen3-8B (base) | 1,92% | 0,00% | 7,25% | 0,2637 | +0,0138 |
| OpenMSP-Qwen3-8B-SFT | 85,83% | 85,00% | 4,33% | 1,0000 | +0,8681 |
| OpenMSP-Qwen3-8B-RLVR | 87,67% | 87,67% | 4,33% | 1,0000 | +0,8699 |
| google/gemma-4-12B-it (base) | 45,92% | 41,00% | 1,75% | 0,9534 | +0,7365 |
| OpenMSP-Gemma4-12B-SFT | 80,42% | 77,67% | 4,00% | 0,9325 | +0,8259 |
| OpenMSP-Gemma4-12B-RLVR | 87,67% | 85,00% | 1,83% | 0,9957 | +0,8949 |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 80,00% | 55,33% | 3,58% | 0,9928 | +0,8142 |
| OpenMSP-Qwen4-35B-A3B-SFT | 95,00% | 93,00% | 0,83% | 0,9957 | +0,9469 |
| OpenMSP-Qwen4-35B-A3B-RLVR (este) | 94,50% | 91,33% | 0,33% | 0,9971 | +0,9599 |

## Requisitos de hardware

- El adaptador LoRA publicado ocupa 0,3 GB, pero requiere el modelo base Qwen4-35B-A3B (o su variante FP8) para inferencia.
- En FP8, un MoE de clase 35B requiere del orden de 35 GB de VRAM para los pesos, más overhead de contexto y caché KV; no se dispone de cifras oficiales de VRAM en la información proporcionada.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs con al menos 40 GB para FP8; no se documentan requisitos concretos en la model card.
- No cabe en GPUs de consumo de 24 GB en FP8 sin cuantización adicional; no se documentan cuantizaciones GGUF para este adaptador.
- Despliegue recomendado: vLLM con decodificación especulativa MTP de 3 tokens y max-model-len 16384; también se ofrece una herramienta de merge BF16-into-FP8 (openmsp-merge-qwen4-fp8) y un agente cliente (openmsp-agent) con backend jira_mock.
- No se publican datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | pass@1 (MSP-Bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMSP-Qwen4-35B-A3B-RLVR | 35B totales / 3B activos (MoE) | 16 384 | 94,50% | Apache 2.0 | Hugging Face (adaptador PEFT) |
| OpenMSP-Qwen4-35B-A3B-SFT | 35B totales / 3B activos (MoE) | 16 384 | 95,00% | Apache 2.0 | Hugging Face |
| OpenMSP-Gemma4-12B-RLVR | 12B densos | no disponible | 87,67% | Apache 2.0 | Hugging Face (incluye GGUF Q4_K_M) |
| OpenMSP-Qwen3-8B-RLVR | 8B densos | no disponible | 87,67% | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B totales / 3B activos (MoE) | no disponible | 80,00% | Apache 2.0 | Hugging Face |

La comparación con modelos de propósito general fuera de la familia OpenMSP no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).
- El benchmark MSP-Bench es propietario de la suite OpenMSP, lo que limita la comparación con evaluaciones externas.
- El dominio Identity & SaaS presenta un rendimiento notablemente inferior (74,0% de pass@1) frente al resto de dominios, lo que puede requerir supervisión adicional en producción.
- El modelo solo soporta inglés según la model card; no se documenta soporte multilingüe.
- La tasa de violación de seguridad del 0,33% implica que, en 1200 episodios, 4 ejecutaron acciones no conformes con la política; en entornos reales conviene mantener PolicyGuard y auditoría activos.
- El adaptador requiere el modelo base Qwen4-35B-A3B para funcionar y un proceso de merge para el despliegue en FP8; no es un modelo autónomo.
- No se documentan sesgos conocidos ni datos sobre composición del dataset de entrenamiento más allá de los escenarios MSP-Bench.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darkzOGx/openmsp-qwen4-35b-a3b-rlvr
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base en FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante SFT: https://huggingface.co/darkzOGx/openmsp-qwen4-35b-a3b-sft
- Variante Gemma4 12B RLVR: https://huggingface.co/darkzOGx/openmsp-gemma4-12b-rlvr
- Variante Gemma4 12B SFT: https://huggingface.co/darkzOGx/openmsp-gemma4-12b-sft
- Variante Qwen3 8B SFT: https://huggingface.co/darkzOGx/openmsp-qwen3-8b-sft
- Variante Qwen3 8B RLVR: https://huggingface.co/darkzOGx/openmsp-qwen3-8b-rlvr
- Repositorio GitHub: https://github.com/darkzOGx/openmsp
- Paper de investigación: OPENMSP_RESEARCH_PAPER.md (referenciado en la model card, sin URL absoluta disponible)
