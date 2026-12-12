# DuoNeural/Nanbeige4.3-3B-Aegis-SecOps

## Resumen

Nanbeige4.3-3B-Aegis-SecOps es un ajuste fino (fine-tune) del modelo base Nanbeige/Nanbeige4.3-3B desarrollado por DuoNeural, orientado a ciberseguridad defensiva (blue-team), respuesta a incidentes y forense digital (DFIR), operaciones de centro de seguridad (SOC) y administración de sistemas local. El modelo se presenta como un asistente defensivo experimental que puede ejecutarse en el borde (edge), sin necesidad de enviar registros, configuraciones o artefactos sensibles a API de terceros.

El modelo base es un transformer denso con arquitectura "looped": 22 capas fisicas ejecutadas dos veces (44 pasadas efectivas), 3.149B parametros no de embedding y 4.170B parametros totales almacenados, con una ventana de contexto nativa de 512K tokens. El ajuste se realizo mediante LoRA completo en BF16 (r=32, alpha=32) sobre una unica RTX 3090, con un corpus presupuestado por tokens de asistente y proteccion contra fugas de datos de evaluacion.

La relevancia actual del modelo radica en su enfoque en despliegue local para defensa, su soporte de doble arnes (Nous Hermes Agent y Claude Code) y su calibracion para resiliencia frente a inyeccion indirecta de prompts. Se trata de una version preview (v1-preview) con benchmarks no exhaustivos y sin pruebas en despliegues autonomos de larga duracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con bucles (looped transformer), 22 capas fisicas ejecutadas 2 veces |
| Parametros totales | 4.169.800.704 (4.17B almacenados) |
| Parametros activos | 7.319B por pasada forward (3.149B no de embedding) |
| Longitud de contexto | Entrenado a 16.384 tokens; contexto nativo de 512K (rope_theta = 120.000.000) |
| Tipos de cuantizacion | BF16, GGUF Q8_0, Q4_K_M, imatrix IQ4_XS, IQ3_XXS, IQ2_XXS |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado), GGUF, adaptador LoRA |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer denso con arquitectura de bucles: 22 capas de decodificador fisicas que se ejecutan dos veces (num_loops = 2), dando 44 pasadas efectivas. Tiene hidden_size de 3072, intermediate_size de 10752, 48 cabezas de atencion y 8 cabezas KV con GQA (kv_channels = 128). La tabla de embeddings y el LM head estan desacoplados (untied) con 166.144 tokens, sumando 1.021B parametros. El modelo nativo soporta 512K de contexto mediante rope_theta de 120.000.000, con un consumo KV de 176.0 KiB por token en FP16.

El ajuste fino se realizo con LoRA completo en BF16 (r=32, alpha=32, dropout=0.05, learning rate 4e-5, embeddings y lm_head congelados, CCE exacto con num_items_in_batch) sobre una unica RTX 3090 de 24 GiB, con pico de 18.78 GiB y media de 1.001 tok/s. El entrenamiento duro 128.94 minutos (380 pasos de optimizador, 1.0 epoca). El corpus se presupuesto por tokens de asistente con assistant_only_loss=True y proteccion contra fugas (holdout IPI-v1 determinista y deduplicacion ARVO/CVE). La distribucion fue: parcheo de seguridad y agentes (36.9%), administracion Linux/Windows/PowerShell (27.8%), blue-team/SOC/DFIR (22.2%), replay anti-olvido (9.7%) y endurecimiento contra inyeccion indirecta de prompts (3.3%), con un total de 3.036 filas.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de seguridad defensiva.
- Analisis de registros (logs), triage de alertas y correlacion de eventos de seguridad.
- Redaccion de reglas YARA y Sigma, y analisis de malware.
- Respuesta a incidentes y forense digital (DFIR).
- Administracion de sistemas Linux, Windows y PowerShell, incluyendo endurecimiento (hardening).
- Generacion de codigo en C y Python, parcheo de vulnerabilidades y remediacion.
- Soporte de tool calling / function calling con formato XML `<tool_call>` nativo de Qwen3-Coder.
- Compatibilidad con doble arnes: Nous Hermes Agent y Claude Code.
- Modo de pensamiento hibrido: 86.8% con etiquetas think activadas y 13.2% en modo rapido (enable_thinking=False) para triage veloz.
- Capacidad de agente multi-paso y ejecucion en terminal.
- Resistencia a inyeccion indirecta de prompts (IPI).
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Triage de alertas en SOC: el modelo puede clasificar y priorizar alertas de seguridad a partir de registros y eventos, usando el modo rapido (enable_thinking=False) para triage veloz o el modo de pensamiento para analisis profundo, gracias a su entrenamiento especifico en blue-team y DFIR.
- Analisis forense digital (DFIR): permite examinar artefactos de incidentes, correlacionar evidencias y redactar informes de respuesta a incidentes sin enviar datos sensibles a API externas, al ejecutarse localmente.
- Redaccion de reglas de deteccion: genera reglas YARA y Sigma a partir de descripciones de amenazas o muestras de malware, adecuado por su entrenamiento en analisis de malware y blue-team.
- Endurecimiento de sistemas (hardening): produce y revisa configuraciones de seguridad para Linux, Windows y PowerShell, con recomendaciones de remediacion de vulnerabilidades, gracias a su corpus de administracion de sistemas.
- Asistente de codigo y terminal en local: se integra en flujos de Claude Code o Nous Hermes Agent para generar parches en C/Python, ejecutar comandos y resolver tareas de ingenieria, con soporte de tool calling y agente multi-paso.
- Despliegue en el borde para homelabs y equipos pequenos: sus cuantizaciones GGUF (desde Q8_0 hasta IQ2_XXS) permiten ejecutarlo en portatiles de consumo, una sola GPU o hardware movil moderno, ofreciendo asistencia defensiva sin dependencia de la nube.
- Resiliencia frente a inyeccion de prompts: puede usarse como componente defensivo en pipelines que procesan contenido no confiable, gracias a su entrenamiento especifico en inyeccion indirecta de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los benchmarks son no exhaustivos, que las suites basadas en Docker (Terminal-Bench 2.0 y SWE-bench Verified) estan pendientes y que las ejecuciones de Tier 1 usaron subconjuntos en modo rapido sin pensamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 fusionado ocupa 7.8 GB; GGUF Q8_0 4.2 GB; Q4_K_M 2.4 GB; IQ4_XS 2.3 GB; IQ2_XXS 1.3 GB. El consumo KV es de 176.0 KiB por token en FP16 (se recomienda cache KV en Q8_0 en llama.cpp para eficiencia en el borde).
- GPU recomendadas: RTX 3090 (24 GiB) para entrenamiento; para inferencia cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y similares segun cuantizacion.
- Cabe en GPU de consumo: si, especialmente con cuantizaciones Q4_K_M o inferiores; las versiones IQ2 permiten incluso hardware movil moderno.
- Opciones de despliegue: transformers, llama.cpp, Ollama, vLLM, TGI (segun formatos disponibles: safetensors y GGUF).
- Latencia y throughput estimados: durante el entrenamiento se alcanzo una media de 1.001 tok/s en una RTX 3090; no se proporcionan datos de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Aegis-SecOps | 4.17B (7.32B activos) | 512K nativo (entrenado a 16K) | Blue-team, DFIR, SOC, sysadmin, agente | Apache-2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-3B (base) | 4.17B (7.32B activos) | 512K nativo | Proposito general | Apache-2.0 | Hugging Face |
| Modelos de seguridad comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Version preview (v1-preview): puede no ser la version final; los benchmarks no son exhaustivos y faltan suites como Terminal-Bench 2.0 y SWE-bench Verified.
- No se ha probado en despliegues autonomos de arnes o agentes de larga duracion; debe tratarse como asistente defensivo experimental.
- Riesgo de alucinacion: se recomienda revisar todos los comandos y reglas generadas antes de ejecutarlos en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitacion de idioma: solo soporta ingles, lo que restringe su uso en castellano u otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el caracter experimental y la falta de validacion en produccion exigen cautela.
- Caveat de produccion: el consumo KV de 176.0 KiB por token en FP16 puede ser elevado para contextos largos; se recomienda cache KV cuantizada.
- Orientado exclusivamente a trabajo defensivo autorizado; el uso ofensivo no esta calibrado.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/Nanbeige4.3-3B-Aegis-SecOps
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset Nemotron-SFT-Agentic-v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v4
- Dataset Nemotron-Terminal-Corpus: https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus
- Dataset Nemotron-SFT-SWE-v3: https://huggingface.co/datasets/nvidia/Nemotron-SFT-SWE-v3
- Dataset Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Dataset Primus-Reasoning: https://huggingface.co/datasets/trendmicro-ailab/Primus-Reasoning
- Dataset phantom-dfir-evidence-grounding: https://huggingface.co/datasets/RomilCyber/phantom-dfir-evidence-grounding
