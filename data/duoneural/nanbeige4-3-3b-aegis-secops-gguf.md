# DuoNeural/Nanbeige4.3-3B-Aegis-SecOps-GGUF

## Resumen

Nanbeige4.3-3B-Aegis-SecOps es un ajuste fino (fine-tune) de tipo LoRA sobre el modelo base Nanbeige4.3-3B, desarrollado por DuoNeural y publicado en formato GGUF para despliegue en el borde (edge). Está orientado a ciberseguridad defensiva (blue-team), respuesta a incidentes y análisis forense digital (DFIR), operaciones de SOC y administración de sistemas Linux, Windows y PowerShell, además de conservar capacidades generales de programación y uso como agente local.

El modelo hereda la arquitectura de Nanbeige4.3-3B, un transformer denso con bucle (looped transformer) de 22 capas físicas ejecutadas dos veces (44 pasos efectivos), con 4.170B parámetros almacenados, 3.149B no pertenecientes a embeddings y 7.319B parámetros activos por pasada. El contexto nativo del modelo base es de 512K tokens (rope_theta = 120.000.000), aunque el ajuste se entrenó a 16.384 tokens. La versión publicada en este repositorio es una release de vista previa (v1-preview) con cuantizaciones GGUF e imatrix, pensada para ejecutarse en portátiles, GPU de consumo y hardware móvil moderno.

Su relevancia actual radica en cubrir un hueco poco atendido: los ajustes abiertos suelen centrarse en chat general o en herramientas ofensivas, mientras que este modelo se calibra para trabajo defensivo autorizado (triaje de alertas, análisis de logs, autoría de reglas YARA/Sigma, endurecimiento de sistemas y resiliencia frente a inyección indirecta de prompts), con licencia Apache-2.0 y soporte de dos harness de agentes (Nous Hermes Agent y Claude Code).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con bucle (looped transformer), 22 capas físicas ejecutadas 2 veces (44 pasos efectivos), GQA con 48 cabezas de atención y 8 cabezas KV |
| Parametros totales | 4.170B almacenados (3.149B no-embedding; 7.319B activos por pasada) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512K nativo en el modelo base (rope_theta = 120.000.000); entrenado a 16.384 tokens |
| Tipos de cuantizacion | GGUF Q8_0, Q4_K_M; imatrix IQ4_XS, IQ3_XXS, IQ2_XXS, IQ2 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors BF16 y adaptador LoRA en el repositorio hermano |

Otros datos técnicos relevantes: hidden_size = 3072, intermediate_size = 10752, kv_channels = 128, tabla de embeddings y LM head sin atar (untied) de 166.144 tokens (1.021B parámetros). Huella KV con doble bucle: 176,0 KiB/token en FP16.

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer denso con bucle: 22 capas físicas que se ejecutan dos veces (num_loops = 2), lo que da 44 pasos efectivos de decodificador. Usa atención con query grouping (GQA) de 48 cabezas y 8 cabezas KV, con hidden_size 3072 e intermediate_size 10752. La tabla de embeddings y la LM head están sin atar y suman 166.144 tokens (1.021B parámetros). El contexto nativo es de 512K tokens con rope_theta = 120.000.000.

El ajuste se realizó mediante LoRA completo en BF16 (r=32, alpha=32, dropout=0.05, lr=4e-5, embeddings y lm_head congelados, pérdida CCE con num_items_in_batch exacto), sin truncamiento de trayectorias. Se entrenó 1 época (380 pasos de optimizador) en una única NVIDIA GeForce RTX 3090 de 24 GiB (pico asignado 18,78 GiB, media de 1.001,0 tok/s), durante 128,94 minutos, con un coste estimado de 0,56 USD de cómputo. El corpus se presupuestó por tokens de asistente con assistant_only_loss=True y firewall de fuga (holdout determinista IPI-v1 y deduplicación ARVO/CVE frente a evaluación): 36,9% parcheo de seguridad, C/Python y agentes cross-harness; 27,8% sysadmin Linux/Windows/PowerShell; 22,2% blue-team, SOC, DFIR y análisis de malware; 9,7% replay anti-olvido y de razonamiento híbrido. Fuentes principales: nvidia/Nemotron-SFT-Agentic-v4, liangzhidanta/claude-code-glm53-swesmith-trajectories, WhitzardAgent/ClaudeCode-Hermes, benjaminmacklin/IT_Support_V2, nvidia/Nemotron-Terminal-Corpus, trendmicro-ailab/Primus-Reasoning y k3nn3dy/blueteam-v10.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento híbrido: 86,8% de las respuestas usan etiquetas think y 13,2% operan en modo rápido con enable_thinking=False para triaje veloz.
- Ciberseguridad defensiva: triaje de alertas, análisis de logs, autoría de reglas YARA y Sigma, remediación de vulnerabilidades y endurecimiento de Linux, Windows y PowerShell.
- DFIR y análisis de malware, con datos de entrenamiento específicos de blue-team y SOC.
- Programación general y parcheo de seguridad en C y Python.
- Ejecución en terminal y soporte de tool calling en formato XML de Qwen3-Coder.
- Operación con dos harness de agentes: Nous Hermes Agent y Claude Code (adaptador de harness).
- Razonamiento multi-paso y uso como agente local.
- Resiliencia frente a inyección indirecta de prompts (holdout IPI-v1).
- Capacidades multilingües: limitadas al inglés según los metadatos del repositorio.

## Casos de uso

- Triaje de alertas en un SOC local: el modelo analiza eventos y logs de seguridad sin enviar artefactos sensibles a API de terceros, usando el modo rápido (enable_thinking=False) para clasificación inicial y el modo con etiquetas think para casos complejos.
- Autoría de detección: generación y revisión de reglas YARA y Sigma a partir de descripciones de incidentes o muestras, aprovechando el 22,2% del corpus dedicado a blue-team y DFIR.
- Respuesta a incidentes y análisis forense: interpretación de artefactos de DFIR y correlación de indicadores en entornos de homelab o equipos pequeños, con contexto entrenado de 16.384 tokens.
- Administración de sistemas y hardening: generación de comandos y scripts de PowerShell, bash y configuración de Windows/Linux para endurecimiento de servidores, con la advertencia de revisar toda salida antes de ejecutarla.
- Agente de programación local: integración en Claude Code o Nous Hermes Agent mediante tool calling en formato XML para tareas de parcheo en C/Python y ejecución en terminal.
- Asistente de ingeniería en el borde: despliegue en portátiles o GPU únicas con cuantizaciones Q4_K_M (2,4 GB) o IQ2_XXS (1,3 GB) para asistencia diaria de desarrollo y sysadmin sin conexión.
- Investigación sobre resiliencia a inyección de prompts: uso como artefacto de investigación para evaluar defensas frente a prompt injection indirecta en pipelines de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los benchmarks son no exhaustivos, que las suites basadas en Docker (Terminal-Bench 2.0 y SWE-bench Verified) están pendientes y que las ejecuciones de Tier 1 usaron subconjuntos en modo rápido sin razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,2 GB con Q8_0, 2,4 GB con Q4_K_M, 2,3 GB con IQ4_XS y 1,3 GB con IQ2_XXS (más la caché KV; con doble bucle la huella KV es de 176,0 KiB/token en FP16, por lo que se recomienda caché KV en Q8_0 en llama.cpp).
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM para cuantizaciones bajas; el entrenamiento se realizó en una RTX 3090 de 24 GiB (pico 18,78 GiB).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores con cuantizaciones Q4_K_M o inferiores; también en portátiles y hardware móvil moderno según el autor.
- Opciones de despliegue: llama.cpp (formatos GGUF e imatrix), Ollama y servidores compatibles con endpoints; el repositorio hermano en safetensors permite despliegue con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponible para inferencia; durante el entrenamiento en RTX 3090 se registró una media de 1.001,0 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Aegis-SecOps | 4.170B almacenados (7.319B activos por pasada) | 512K nativo, entrenado a 16K | Blue-team, DFIR, sysadmin y agente local | Apache-2.0 | GGUF en este repositorio; safetensors y LoRA en repositorio hermano |
| Nanbeige4.3-3B (base) | 4.170B almacenados | 512K nativo | Modelo general de texto | Apache-2.0 | Hugging Face |
| trendmicro-ailab/Primus-Reasoning | No disponible | No disponible | Razonamiento de ciberseguridad | No disponible | Hugging Face (fuente del corpus) |
| k3nn3dy/blueteam-v10 | No disponible | No disponible | Blue-team | No disponible | Hugging Face (fuente del corpus) |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Release de vista previa (v1-preview): el autor advierte de alucinaciones severas y recomienda usarlo solo como artefacto de investigación, no en producción.
- No se ha probado en despliegues autónomos de agentes a largo plazo; debe revisarse todo comando o regla generada antes de ejecutarla.
- Benchmarks incompletos: faltan Terminal-Bench 2.0 y SWE-bench Verified, y las pruebas de Tier 1 usaron subconjuntos en modo rápido.
- Idioma: solo inglés según los metadatos; no hay soporte declarado de castellano.
- Contexto de entrenamiento limitado a 16.384 tokens, aunque el modelo base soporta 512K; el rendimiento más allá de 16K no está validado.
- Huella KV elevada por el doble bucle (176,0 KiB/token en FP16), lo que penaliza contextos largos en hardware limitado.
- Licencia Apache-2.0: permite uso comercial, pero el estado experimental del checkpoint desaconseja su empleo en producción sin evaluación propia.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: alto según el propio autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DuoNeural/Nanbeige4.3-3B-Aegis-SecOps-GGUF
- Repositorio safetensors BF16 y LoRA: https://huggingface.co/DuoNeural/Nanbeige4.3-3B-Aegis-SecOps
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Fuentes del corpus citadas en la model card: https://huggingface.co/nvidia/Nemotron-SFT-Agentic-v4, https://huggingface.co/liangzhidanta/claude-code-glm53-swesmith-trajectories, https://huggingface.co/WhitzardAgent/ClaudeCode-Hermes, https://huggingface.co/benjaminmacklin/IT_Support_V2, https://huggingface.co/nvidia/Nemotron-Terminal-Corpus, https://huggingface.co/trendmicro-ailab/Primus-Reasoning, https://huggingface.co/k3nn3dy/blueteam-v10, https://huggingface.co/Vyber07/cyber-security
