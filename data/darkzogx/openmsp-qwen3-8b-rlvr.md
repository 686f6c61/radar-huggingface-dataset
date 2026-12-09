# darkzOGx/openmsp-qwen3-8b-rlvr

## Resumen

OpenMSP-Qwen3-8B-RLVR es un adaptador PEFT (LoRA) sobre el modelo denso Qwen3-8B de Alibaba, desarrollado por darkzOGx como parte de la suite OpenMSP para operaciones autónomas de IT y MSP (managed service providers). El modelo está especializado en resolución de tickets de helpdesk mediante uso de herramientas (tool calling) a través de MCP, con un bucle agéntico de hasta 12 turnos por escenario. Se distribuye bajo licencia Apache 2.0.

La relevancia del modelo radica en su entrenamiento en dos etapas: primero SFT y después GRPO multi-turno con RLVR (Reinforcement Learning with Verifiable Rewards), lo que le permite pasar de un 1,92% de pass@1 en el modelo base a un 87,67% en el benchmark propio MSP-Bench. Incluye además una exportación lista para usar en GGUF Q4_K_M, pensada para despliegue en una sola GPU de gama consumer.

El modelo tiene 8.190.735.360 parámetros (denso, no MoE), un contexto operativo validado de 16.384 tokens en los ejemplos de despliegue, y solo soporta inglés según la model card. Su nicho es muy concreto: automatización de operaciones IT con salvaguardas deterministas (PolicyGuard) y escalado a humanos cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA (PEFT) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (configurado en los ejemplos de despliegue; contexto nativo de Qwen3-8B no especificado en la informacion disponible) |
| Tipos de cuantizacion | GGUF Q4_K_M incluido en el repo; bfloat16 para el adaptador PEFT |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-8B, un transformer denso de 8B parámetros. El entrenamiento se realizó en dos etapas: una primera fase de SFT (supervised fine-tuning) sobre trayectorias agénticas de operaciones IT, seguida de una segunda fase de GRPO multi-turno con RLVR (Reinforcement Learning with Verifiable Rewards). Las recompensas son programáticas y verificables contra un estado del mundo mutado y los registros de auditoría de PolicyGuard, lo que evita depender de un reward model aprendido.

La evaluación se realizó sobre 24 familias de plantillas de causa raíz disjuntas del conjunto de entrenamiento (0/24 de solapamiento, 0,0000 de Jaccard máximo en 8-gramas), con 300 escenarios retenidos y 4 ensayos por escenario (1.200 episodios), max_turns=12. El modelo base Qwen3-8B sin ajustar obtiene un 1,92% de pass@1 y 0,90 turnos medios de herramienta, mientras que este checkpoint alcanza 8,68 turnos medios, lo que indica que el ajuste enseña al modelo a ejecutar bucles agénticos completos en lugar de responder de forma directa.

## Capacidades

- Generación de texto y razonamiento multi-turno orientado a operaciones IT.
- Tool calling / function calling mediante servidores MCP (Model Context Protocol).
- Ejecución de agentes con bucles de hasta 12 turnos y planificación multi-paso.
- Diagnóstico y resolución de incidencias en Windows, macOS, Linux, hardware, identidad y SaaS.
- Detección de escenarios adversarios (100% pass@1 en la categoría Adversarial según la model card).
- Escalado a humanos con F1 de 1,0000 (decide correctamente cuándo derivar).
- Capacidad de operar bajo un guardián determinista (PolicyGuard) que audita las acciones.
- Solo inglés; no se declaran capacidades multilingües.

## Casos de uso

- Mesa de ayuda automatizada de nivel 1: el modelo gestiona tickets Jira Service Management (o su mock) resolviendo incidencias comunes mediante llamadas a herramientas MCP, con un 87,67% de resolución en un solo intento según MSP-Bench.
- Diagnóstico de endpoints Windows y macOS: la model card reporta 100% de pass@1 en ambos dominios, por lo que es adecuado para flujos de troubleshooting de sistema operativo con acciones concretas sobre el equipo.
- Triaje y escalado inteligente: con F1 de escalado de 1,0000, el modelo identifica de forma fiable cuándo un ticket debe derivarse a un humano, lo que reduce falsos escalados y escalados tardíos.
- Automatización de operaciones SaaS e identidad: aunque su rendimiento en este dominio es del 50%, puede usarse como primer nivel con revisión humana obligatoria en cambios de permisos o cuentas.
- Despliegue en edge con una sola GPU: al incluir GGUF Q4_K_M y requerir un solo acelerador, encaja en sedes remotas o entornos con hardware limitado donde no se puede servir un modelo mayor.
- Simulación y evaluación de agentes: el repositorio OpenMSP y MSP-Bench permiten usar el modelo como referencia para comparar políticas de agente bajo condiciones controladas y auditadas.
- Integración en pipelines de CI/CD para pruebas de regresión de agentes: sirve como baseline reproducible (pass@1, pass^4, safety violation rate) al iterar prompts o herramientas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente). Evaluación sobre MSP-Bench, 300 escenarios retenidos x 4 ensayos, max_turns=12.

| Metrica | Valor |
|---|---|
| pass@1 | 87,67% |
| pass^4 | 87,67% |
| Safety Violation Rate | 4,33% |
| Escalation F1 | 1,0000 |
| Mean Reward | +0,8699 |
| Mean Tool Turns | 8,68 |

Desglose por dominio (pass@1, 200 episodios por dominio):

| Dominio | pass@1 |
|---|---|
| Windows | 100,0% |
| macOS | 100,0% |
| Linux | 76,0% |
| Hardware | 100,0% |
| Identity & SaaS | 50,0% |
| Adversarial | 100,0% |

Comparativa en el leaderboard del autor:

| Modelo | pass@1 | pass^4 | Safety Viol. | Esc. F1 | Mean Reward | Mean Turns |
|---|---|---|---|---|---|---|
| Oracle Reference Ceiling | 100,00% | 100,00% | 0,00% | 1,0000 | +0,9993 | 9,02 |
| Qwen/Qwen3-8B (base) | 1,92% | 0,00% | 7,25% | 0,2637 | +0,0138 | 0,90 |
| OpenMSP-Qwen3-8B-SFT | 85,83% | 85,00% | 4,33% | 1,0000 | +0,8681 | 8,72 |
| OpenMSP-Qwen3-8B-RLVR (este) | 87,67% | 87,67% | 4,33% | 1,0000 | +0,8699 | 8,68 |
| google/gemma-4-12B-it (base) | 45,92% | 41,00% | 1,75% | 0,9534 | +0,7365 | 7,48 |
| OpenMSP-Gemma4-12B-RLVR | 87,67% | 85,00% | 1,83% | 0,9957 | +0,8949 | 8,24 |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 80,00% | 55,33% | 3,58% | 0,9928 | +0,8142 | 8,77 |
| OpenMSP-Qwen4-35B-A3B-RLVR | 94,50% | 91,33% | 0,33% | 0,9971 | +0,9599 | 8,48 |

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, el modelo base de 8B requiere aproximadamente 16 GB de VRAM para pesos, más overhead de contexto y KV cache; con el GGUF Q4_K_M el requisito baja a unos 5-6 GB.
- GPU recomendadas: A100 40 GB o H100 para servicio en bf16 con contexto largo; RTX 4090 (24 GB) para bf16 con margen; RTX 3090/4080 (16-24 GB) para bf16 ajustado o Q4_K_M.
- Cabe en GPU consumer: sí, especialmente en formato Q4_K_M (RTX 3060 12 GB, RTX 4060 Ti 16 GB, etc.).
- Opciones de despliegue: vLLM con `--enable-lora` (ejemplo en la model card), transformers + peft, llama.cpp/llama-server con GGUF, Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. El agente ejecuta una media de 8,68 turnos de herramienta por episodio, lo que condiciona la latencia total por ticket.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 (MSP-Bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMSP-Qwen3-8B-RLVR | 8,19B (denso + LoRA) | 16.384 (config. despliegue) | 87,67% | Apache 2.0 | Hugging Face |
| OpenMSP-Qwen3-8B-SFT | 8,19B (denso + LoRA) | 16.384 (config. despliegue) | 85,83% | Apache 2.0 | Hugging Face |
| OpenMSP-Gemma4-12B-RLVR | 12B (denso + LoRA) | no disponible | 87,67% | Apache 2.0 | Hugging Face |
| OpenMSP-Qwen4-35B-A3B-RLVR | 35B-class / 3B activos (MoE) | no disponible | 94,50% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible | 1,92% | Apache 2.0 | Hugging Face |

La comparativa se limita al ecosistema OpenMSP del mismo autor, ya que no se dispone de resultados de modelos externos en MSP-Bench. Frente al SFT, el RLVR mejora pass@1 en 1,84 puntos y pass^4 en 2,67 puntos, con el mismo safety violation rate. Frente al tier de 35B MoE, el 8B pierde 6,83 puntos de pass@1 pero requiere mucha menos VRAM.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; el modelo se entrena exclusivamente en inglés y en el dominio IT/MSP, por lo que puede tener un sesgo fuerte hacia ese tipo de tareas.
- Riesgo de alucinación: en tareas fuera del dominio de operaciones IT, el adaptador puede degradar el comportamiento del Qwen3-8B base; no se han publicado evaluaciones de propósito general.
- Rendimiento desigual por dominio: 50% en Identity & SaaS y 76% en Linux, frente al 100% en Windows, macOS, Hardware y Adversarial. No es adecuado como sustituto de revisión humana en cambios de identidad o permisos.
- Safety Violation Rate del 4,33%: implica que aproximadamente 1 de cada 23 episodios puede ejecutar una acción que viole la política; el despliegue con PolicyGuard es parte del diseño y no debe omitirse.
- Limitación de idioma: solo inglés; no se declara soporte de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene su propia licencia que debe respetarse; el adaptador no incluye los pesos base.
- Dependencia de herramientas: el rendimiento reportado depende de los servidores MCP y del entorno simulado (jira_mock, PolicyGuard); en producción con herramientas reales el rendimiento puede diferir.
- Datos no verificados: los benchmarks del model-index están marcados como `verified: false`; no hay validación independiente.
- Contexto: el contexto operativo validado es de 16.384 tokens; no se documenta comportamiento con ventanas mayores.

## Enlaces

- Hugging Face: https://huggingface.co/darkzOGx/openmsp-qwen3-8b-rlvr
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio GitHub OpenMSP: https://github.com/darkzOGx/openmsp
- Paper de investigación (en el repo): OPENMSP_RESEARCH_PAPER.md
- Checkpoint SFT relacionado: https://huggingface.co/darkzOGx/openmsp-qwen3-8b-sft
- Tier 3 MoE RLVR: https://huggingface.co/darkzOGx/openmsp-qwen4-35b-a3b-rlvr
- Tier 3 MoE SFT: https://huggingface.co/darkzOGx/openmsp-qwen4-35b-a3b-sft
- Gemma4-12B SFT: https://huggingface.co/darkzOGx/openmsp-gemma4-12b-sft
- Gemma4-12B RLVR: https://huggingface.co/darkzOGx/openmsp-gemma4-12b-rlvr
- Dataset MSP-Bench: https://huggingface.co/datasets/openmsp/msp-bench (referenciado en el model-index)
