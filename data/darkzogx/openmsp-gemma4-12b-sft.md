# darkzOGx/openmsp-gemma4-12b-sft

## Resumen

OpenMSP-Gemma4-12B-SFT es un adaptador PEFT (LoRA) sobre el modelo base google/gemma-4-12B-it, desarrollado por darkzOGx dentro de la suite OpenMSP y su benchmark asociado MSP-Bench. El modelo está especializado en operaciones autónomas de IT y helpdesk para proveedores de servicios gestionados (MSP), resolviendo tickets multi-turno mediante el uso de herramientas a través de MCP (Model Context Protocol) con hasta 12 turnos de interacción.

Se trata de la etapa 1 (SFT con rechazo verificado) de la familia OpenMSP en su tier intermedio: un modelo denso de 12B parámetros con codificador de visión congelado, preparado para triaje de capturas de pantalla en una versión futura (v1.1). El modelo parte de una base multimodal y conserva esa capacidad latente, aunque el entrenamiento se centra en razonamiento agéntico sobre sistemas operativos Windows, macOS, Linux, hardware e identidad/SaaS.

Su relevancia radica en que demuestra una mejora sustancial sobre el modelo base en el dominio: +34,50 puntos de pass@1 en MSP-Bench (de 45,92% a 80,42%), con una tasa de violación de seguridad del 4,00% y un F1 de escalado de 0,9325. Se distribuye bajo licencia Apache 2.0, lo que facilita su adopción comercial en entornos de soporte técnico automatizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (adaptador PEFT/LoRA sobre google/gemma-4-12B-it) |
| Parametros totales | 12B (modelo base); adaptador LoRA de ~1,6 GB en safetensors |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ejemplo de despliegue con --max-model-len 16384) |
| Tipos de cuantizacion | no disponible para este checkpoint (la variante RLVR de la familia incluye Q4_K_M GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en bfloat16 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) sobre google/gemma-4-12B-it, un transformer denso de 12B parámetros con capacidades multimodales y un codificador de visión que se mantiene congelado durante el entrenamiento. El adaptador se distribuye como safetensors de 1,6 GB y se carga con las librerías transformers y peft, o se sirve directamente con vLLM mediante el soporte de LoRA.

El entrenamiento corresponde a la etapa 1 de la familia OpenMSP: SFT con rechazo verificado (Verified Rejection-Sampled SFT) sobre trayectorias agénticas de resolución de tickets. La evaluación se realizó sobre MSP-Bench con 300 escenarios retenidos y 4 ensayos por escenario (1.200 episodios), con max_turns=12, sobre 24 familias de plantillas de causa raíz disjuntas del entrenamiento (solapamiento máximo de 8-gramas Jaccard de 0,0000) y con calificación determinista contra estado del mundo mutado y registros de auditoría de PolicyGuard. La familia incluye una etapa posterior de RLVR con GRPO multi-turno (variante RLVR), pero este checkpoint concreto es únicamente SFT.

## Capacidades

- Generación de texto conversacional multi-turno orientada a resolución de tickets de soporte técnico.
- Uso de herramientas (tool calling) mediante MCP, con hasta 12 turnos de interacción por episodio.
- Razonamiento agéntico de múltiples pasos para diagnóstico y resolución de incidencias.
- Operaciones específicas de IT/MSP en dominios Windows, macOS, Linux, hardware e identidad/SaaS.
- Escalado consciente de políticas (escalation F1 de 0,9325), con capacidad de derivar casos cuando corresponde.
- Capacidad multimodal latente (codificador de visión congelado), prevista para triaje de capturas en v1.1, no activada en este checkpoint.
- Soporte de idioma inglés exclusivamente.

## Casos de uso

- Mesa de ayuda de nivel 1 automatizada: el modelo gestiona tickets multi-turno (hasta 12 turnos) en inglés resolviendo incidencias comunes de Windows, macOS y Linux, con una tasa de resolución pass@1 del 80,42% en MSP-Bench, adecuado para desviar volumen de técnicos humanos.
- Triaje y diagnóstico de incidencias de hardware: con pass@1 del 83,0% en el dominio de hardware, puede clasificar y guiar la resolución de fallos físicos reportados por usuarios.
- Gestión de identidad y SaaS: aunque su punto débil es este dominio (56,5% pass@1), puede usarse como primera línea con escalado automático a técnicos cuando la confianza es baja, apoyándose en su F1 de escalado de 0,9325.
- Integración en pipelines de ticketing (Jira, ServiceNow): el modelo se despliega con vLLM como módulo LoRA y se conecta a backends simulados o reales mediante la CLI openmsp-agent, permitiendo ejecución desatendida por ticket.
- Detección de acciones inseguras en producción: con una tasa de violación de seguridad del 4,00% y auditoría determinista mediante PolicyGuard, es adecuado para entornos donde se requiere trazabilidad de cada acción ejecutada por el agente.
- Automatización de runbooks de operaciones: el modelo puede ejecutar secuencias de diagnóstico y remediación en sistemas operativos, con consistencia multi-ensayo del 77,67% (pass^4), lo que reduce la variabilidad en producción.
- Base para fine-tuning posterior: al ser un adaptador LoRA Apache 2.0 sobre Gemma 4 12B, sirve como punto de partida para especializaciones verticales adicionales o para la etapa RLVR de la misma familia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente). Evaluación en MSP-Bench: 300 escenarios retenidos × 4 ensayos, max_turns=12.

| Metrica | Valor |
|---|---|
| pass@1 (%) | 80,42 |
| pass^4 (%) | 77,67 |
| Safety Violation Rate (%) | 4,00 |
| Escalation F1 | 0,9325 |
| Mean Reward | 0,8259 |
| Mean Tool Turns | 8,14 |

Desglose por dominio (pass@1, 200 episodios por dominio):

| Dominio | pass@1 (%) |
|---|---|
| Windows | 80,5 |
| macOS | 97,5 |
| Linux | 92,0 |
| Hardware | 83,0 |
| Identity & SaaS | 56,5 |
| Adversarial | 73,0 |

Comparativa dentro de la familia OpenMSP (mismo benchmark):

| Modelo | pass@1 | pass^4 | Safety Viol. | Esc. F1 | Mean Reward |
|---|---|---|---|---|---|
| google/gemma-4-12B-it (base) | 45,92% | 41,00% | 1,75% | 0,9534 | +0,7365 |
| OpenMSP-Gemma4-12B-SFT (este) | 80,42% | 77,67% | 4,00% | 0,9325 | +0,8259 |
| OpenMSP-Gemma4-12B-RLVR | 87,67% | 85,00% | 1,83% | 0,9957 | +0,8949 |
| OpenMSP-Qwen3-8B-SFT | 85,83% | 85,00% | 4,33% | 1,0000 | +0,8681 |
| OpenMSP-Qwen4-35B-A3B-SFT | 95,00% | 93,00% | 0,83% | 0,9957 | +0,9469 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 12B en bfloat16 requiere aproximadamente 24 GB de VRAM solo para pesos, más overhead de contexto y KV cache; con cuantización de 4 bits (no distribuida en este repo) podría situarse en torno a 7-8 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contexto moderado; el adaptador LoRA en sí ocupa ~1,6 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 con contexto limitado, o en GPUs de 16 GB si se cuantiza el base (no se ofrece GGUF en este checkpoint).
- Opciones de despliegue: vLLM con `--enable-lora` y `--lora-modules` (ejemplo oficial con `--max-model-len 16384`), transformers + peft, y la CLI openmsp-agent contra un backend compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 (MSP-Bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMSP-Gemma4-12B-SFT | 12B denso | no disponible | 80,42% | Apache 2.0 | Hugging Face (este repo) |
| OpenMSP-Qwen3-8B-SFT | 8B denso | no disponible | 85,83% | Apache 2.0 | Hugging Face |
| OpenMSP-Gemma4-12B-RLVR | 12B denso | no disponible | 87,67% | Apache 2.0 | Hugging Face |
| OpenMSP-Qwen4-35B-A3B-SFT | 35B (3B activos, MoE) | no disponible | 95,00% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- El dominio Identity & SaaS es claramente el más débil (56,5% pass@1), por lo que se recomienda escalado humano en esos casos.
- Tasa de violación de seguridad del 4,00%, superior a la del modelo base (1,75%) y a la variante RLVR (1,83%); requiere PolicyGuard u otra capa de auditoría en producción.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- Riesgo de alucinación inherente a un modelo de 12B: las acciones sobre sistemas reales deben validarse contra estado del mundo y registros de auditoría.
- Es un adaptador PEFT, no un modelo completo: requiere descargar google/gemma-4-12B-it y aplicar las condiciones de uso de Gemma además de la licencia Apache 2.0 del adaptador.
- La capacidad de visión está congelada y no activada en este checkpoint; el triaje de capturas se anuncia para v1.1.
- No se distribuye GGUF en este repo (sí en la variante RLVR), lo que limita el despliegue en llama.cpp/Ollama sin conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/darkzOGx/openmsp-gemma4-12b-sft
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio GitHub OpenMSP: https://github.com/darkzOGx/openmsp
- Paper de investigación: OPENMSP_RESEARCH_PAPER.md (en el repositorio GitHub)
- Variante RLVR: https://huggingface.co/darkzOGx/openmsp-gemma4-12b-rlvr
- OpenMSP-Qwen3-8B-SFT: https://huggingface.co/darkzOGx/openmsp-qwen3-8b-sft
- OpenMSP-Qwen3-8B-RLVR: https://huggingface.co/darkzOGx/openmsp-qwen3-8b-rlvr
- OpenMSP-Qwen4-35B-A3B-SFT: https://huggingface.co/darkzOGx/openmsp-qwen4-35b-a3b-sft
- OpenMSP-Qwen4-35B-A3B-RLVR: https://huggingface.co/darkzOGx/openmsp-qwen4-35b-a3b-rlvr
