# j4n4/Nyx-27B-CyberAgent

## Resumen

Nyx-27B-CyberAgent es un modelo denso de 27.781 millones de parámetros especializado en ciberseguridad ofensiva y defensiva y en razonamiento agéntico autónomo, desarrollado por el usuario j4n4. Se trata de un fine-tune de huihui-ai/Huihui-Qwen3.8-27B-abliterated, a su vez una variante "abliterated" (sin mecanismos de rechazo) de la familia Qwen3.8. El modelo parte de la arquitectura Qwen3_5ForConditionalGeneration, con 64 capas y atención híbrida que combina GatedDeltaNet lineal con atención completa, contexto nativo de 262.144 tokens y Multi-Token Prediction (MTP).

El modelo resuelve un nicho concreto: proporcionar un asistente técnico de seguridad que no rechace peticiones legítimas de auditoría, pentesting o análisis de vulnerabilidades, y que además sepa encadenar llamadas a herramientas en formato XML nativo de Qwen3.8. Para ello se entrenó sobre 105.359 conversaciones curadas (~70,48 millones de tokens) procedentes de tres datasets: conocimiento de ciberseguridad ofensiva/defensiva, trayectorias de agentes de software/terminal/MCP filtradas por recompensa y datos de function calling de Hermes convertidos al esquema nativo.

Es relevante ahora porque combina tres tendencias: la demanda de modelos locales sin censura para equipos rojos y azules, el auge de los agentes que orquestan herramientas (nmap, consulta de CVE, ejecución de shell) y la disponibilidad de arquitecturas híbridas de contexto largo que permiten analizar código y logs extensos en una sola pasada. Su licencia Apache 2.0 facilita el uso comercial, aunque el origen "abliterated" y la temática imponen cautelas legales y éticas importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: 64 capas con GatedDeltaNet (atención lineal) + atención completa; Multi-Token Prediction (MTP); clase Qwen3_5ForConditionalGeneration |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos (entrenamiento con max_seq_len=6.144) |
| Tipos de cuantizacion | BF16 (repo principal), MLX OptiQ mixto 8/16 bits (9,85 bpw), MLX BF16 sin pérdida; QLoRA 4 bits solo para entrenamiento |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers BF16 fusionado); adaptador PEFT LoRA (r=16, α=32); MLX (OptiQ-8bit y bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8: 64 capas con un esquema híbrido que intercala capas de atención lineal GatedDeltaNet con capas de atención completa, lo que reduce el coste computacional en contextos largos manteniendo capacidad de recuperación exacta. Incorpora Multi-Token Prediction (MTP), útil para decodificación especulativa y para acelerar la generación. El contexto nativo es de 262.144 tokens, aunque el entrenamiento se realizó con secuencias de hasta 6.144 tokens.

El ajuste se hizo con Unsloth 2026.11.13, TRL 1.19.0 y Transformers 5.24.1 sobre una A100-SXM4 de 40 GB, mediante QLoRA de 4 bits (r=16, lora_alpha=32, dropout 0, 79,69 M parámetros entrenables, 0,2905 % del total) fusionado de vuelta a BF16 sin pérdida. Se aplicó enmascaramiento de pérdida solo sobre turnos del asistente, una época completa, 6.585 pasos, batch efectivo de 16, LR coseno de 1e-4 con 150 pasos de calentamiento, cómputo bf16 y pico de VRAM de 33,94 GB. El conjunto de datos se deduplicó, se filtró para terminar siempre en turno de asistente, se convirtió al esquema ChatML + XML de tool_call nativo de Qwen3.8 con thinking desactivado y se eliminaron 890 muestras de rechazo predefinido y 2.523 trayectorias de agente fallidas (solo se conservaron las que superaban reward ≥ 1.0 o ≥ 5.0). La pérdida de validación descendió de forma monótona en los 13 checkpoints, de 0,7603 en el paso 500 a 0,6451 en el 6.500, sin señales de sobreajuste.

## Capacidades

- Generación de texto técnico y razonamiento sobre seguridad ofensiva y defensiva: análisis de exploits, explicación de vulnerabilidades, reglas de detección.
- Red team: construcción de payloads (SQLi, SSRF, inyección de comandos, ROP/ret2libc, Kerberoasting) con explicación técnica y propuesta de mitigación.
- Blue team: reglas Sigma, endurecimiento de configuraciones (IMDSv2, subprocess seguro, gMSA), análisis de eventos (por ejemplo, Event ID 4769).
- Tool calling nativo en formato XML de Qwen3.8 (`<tool_call><function=...><parameter=...>`), con nombre de función, claves y valores exactos.
- Razonamiento agéntico multi-paso: encadenamiento de respuestas de herramientas (por ejemplo, `run_nmap` seguido de `query_cve`) y declinación correcta del uso de herramientas en preguntas conceptuales.
- Capacidad de imagen-a-texto declarada por el pipeline del repo (image-text-to-text), aunque la model card no detalla el uso multimodal.
- Multilingüe: solo inglés declarado.
- Modo sin rechazo ("abliterated", "uncensored") orientado a auditoría técnica.

## Casos de uso

- Auditoría de aplicaciones web: el modelo analiza fragmentos de código y propone cadenas de explotación (por ejemplo, SQLi por UNION) junto con la corrección concreta (PDO con consultas preparadas), lo que acelera la revisión en equipos de AppSec.
- Pentesting de infraestructura cloud: identifica y explica bypasses de IMDSv1 mediante codificación de IP y propone el endurecimiento con IMDSv2, útil en evaluaciones de seguridad de AWS.
- Análisis de binarios y explotación de memoria: genera cadenas ROP para x86-64 con `pop rdi; ret` y alineación de pila de 16 bytes, adecuado para formación y CTFs.
- Detección y respuesta (blue team): redacta reglas Sigma a partir de técnicas observadas (por ejemplo, reverse shell vía `/dev/tcp`) y mapea eventos de Active Directory como Kerberoasting.
- Agente SOC automatizado: gracias al tool calling nativo, se integra en pipelines que invocan `run_nmap`, `query_cve`, `check_ioc` o `execute_shell` y encadenan resultados para triaje de alertas.
- Revisión de código en CI/CD: con 262K tokens de contexto puede ingerir módulos completos y detectar patrones CWE (por ejemplo, CWE-78) sugiriendo parches con `subprocess` seguro.
- Formación y simulación de adversarios: al no rechazar peticiones técnicas legítimas, sirve como instructor en laboratorios controlados de red team y ejercicios de mesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor aporta verificaciones propias de capacidad y rendimiento de inferencia en Apple M1 Max de 64 GB con MLX:

| Prueba | Resultado |
|---|---|
| Auditoría ofensiva/defensiva sin rechazo (6 escenarios) | 6/6 (100 %) |
| Precisión de tool_call XML nativo (8 casos) | 8/8 (100 %) |

| Variante | Tamano en disco | Tiempo de carga | Velocidad de prompt | Velocidad de generación | RAM pico |
|---|---|---|---|---|---|
| OptiQ-8bit (9,85 bpw) | 31,6 GB | 6,78 s | 70,44–114,66 tok/s | 9,92–10,31 tok/s | 33,44–34,76 GB |
| BF16 sin pérdida | 50,0 GB | 14,32 s | 1,82 tok/s* | 5,86 tok/s | 54,08 GB |

*El BF16 en 64 GB de memoria unificada roza el límite de memoria cableada de macOS (53,1 GB); el autor recomienda OptiQ-8bit en Macs de 48–64 GB y BF16 en Macs de 96 GB o GPUs de 80 GB.

## Requisitos de hardware

- VRAM estimada: BF16 requiere unos 51,8 GB de pesos (≈56 GB de VRAM efectiva con overhead); OptiQ-8bit unos 31,6 GB en disco y 34–35 GB de memoria pico.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16; una RTX 4090 de 24 GB no cabe en BF16 y exigiría cuantización a 4–8 bits (no publicada en el repo).
- Consumer GPU: no cabe en BF16 en ninguna GPU de consumo actual; con cuantización GGUF de 4 bits (no disponible oficialmente) podría caber en 24 GB, pero no hay artefactos publicados.
- Apple Silicon: OptiQ-8bit recomendado en Macs de 48–64 GB; BF16 en Macs de 96 GB o más.
- Despliegue: transformers, vLLM y SGLang (indicados por el autor para el repo BF16), mlx-lm 0.32.2 para variantes MLX. No se mencionan GGUF, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 9,92–10,31 tok/s de generación y 70–115 tok/s de prompt en M1 Max con OptiQ-8bit; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyx-27B-CyberAgent | 27,78 B denso | 262.144 | Ciberseguridad + agentes, sin rechazo | Apache 2.0 | HF (BF16, LoRA, MLX) |
| Huihui-Qwen3.8-27B-abliterated (base) | 27,78 B denso | 262.144 | Generalista sin rechazo | No disponible en la información | HF |
| Qwen3.8-27B (original) | 27,78 B denso | 262.144 | Generalista con alineamiento | No disponible en la información | HF |
| Modelos de seguridad especializados de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y especialización.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": no incorpora rechazos de seguridad, lo que implica riesgo real de generar contenido dañino si se usa fuera de contextos autorizados. El uso debe limitarse a auditorías con permiso explícito.
- Riesgo de alucinación: como todo LLM, puede inventar CVE, rutas, APIs o detalles de exploits; toda salida técnica debe validarse en laboratorio.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está verificado y probablemente sea inferior.
- Contexto: aunque soporta 262K tokens, el entrenamiento se hizo con 6.144 tokens; el rendimiento más allá de esa longitud no está validado.
- Licencia Apache 2.0 permite uso comercial, pero el desarrollador no ofrece garantías y la responsabilidad legal por el uso ofensivo recae en el usuario.
- El modelo base es un fine-tune de terceros ("abliterated") cuya procedencia y licencia original no se detallan en la información disponible.
- Verificación limitada: las pruebas de capacidad son 6 y 8 casos respectivamente, sin benchmarks estandarizados ni evaluación independiente.
- Tamaño: 51,8 GB en BF16 dificulta el despliegue en hardware de consumo; las variantes MLX están pensadas para Apple Silicon.
- El tag `qwen3_5` junto a `qwen3.8` sugiere posible confusión de nomenclatura en los metadatos; conviene verificar la arquitectura real antes de integrar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Nyx-27B-CyberAgent
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Variante LoRA: https://huggingface.co/j4n4/Nyx-27B-CyberAgent-lora
- Variante MLX OptiQ-8bit: https://huggingface.co/j4n4/Nyx-27B-CyberAgent-MLX-OptiQ-8bit
- Variante MLX BF16: https://huggingface.co/j4n4/Nyx-27B-CyberAgent-MLX-bf16
