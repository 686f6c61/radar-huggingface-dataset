# j4n4/Nyx-27B-CyberAgent-MLX-OptiQ-8bit

## Resumen

Nyx-27B-CyberAgent-MLX-OptiQ-8bit es una cuantizacion mixta de precision (8/16 bits) del modelo j4n4/Nyx-27B-CyberAgent, publicada por el mismo autor (j4n4) y optimizada especificamente para Apple Silicon mediante la herramienta mlx-optiq. El modelo base es un fine-tune orientado a ciberseguridad (red team, blue team, pentesting y auditoria de seguridad) construido sobre una arquitectura de la familia Qwen (etiquetada como qwen3_5/qwen3.8 en los tags), con 26.895.993.856 parametros totales. Esta version reduce el peso en disco de 50 GB (BF16) a 31,58 GB, lo que la convierte en una opcion viable como modelo de uso diario en Macs con 48-64 GB de memoria unificada.

La relevancia actual del modelo reside en dos factores. Primero, demuestra una estrategia de cuantizacion selectiva: 150 capas sensibles se preservan en BF16 sin perdida y 347 capas se cuantizan a 8 bits con group_size=64, logrando una precision efectiva de 9,85 bits por peso. Segundo, conserva el sidecar de Multi-Token Prediction (MTP) nativo de Qwen3.8 (15 tensores, 424,7 M de parametros) manteniendo compatibilidad total con mlx-lm estandar.

El modelo esta pensado para flujos de auditoria de seguridad y agentes autonomos que necesitan tool calling fiable y contexto de sistema, ejecutandose localmente en hardware Apple. La licencia es Apache-2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen (tags qwen3_5/qwen3.8), con MTP nativo; cuantizacion MLX OptiQ mixta |
| Parametros totales | 26.895.993.856 (~26,9 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX OptiQ mixta 8/16 bits (150 capas BF16 + 347 capas 8-bit, group_size=64); 9,850 bits/peso efectivos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards + optiq_vision.safetensors (879 MB BF16) + optiq/mtp.safetensors (299,7 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen (los tags citan qwen3_5 y qwen3.8) afinado con LoRA sobre un merge BF16; la model card no detalla el numero exacto de tokens de entrenamiento ni la composicion completa del dataset. Los datasets declarados son Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1, lo que sugiere un entrenamiento orientado a conocimiento de seguridad, trayectorias de agente y function calling. No se especifica si hubo RLHF o DPO.

La innovacion tecnica principal de esta publicacion es la cuantizacion OptiQ: se aplica un metodo estatico con target de 8,5 bits y candidatos de 8 y 16 bits, preservando en BF16 las 150 capas consideradas sensibles y cuantizando las 347 restantes a 8 bits. Ademas, se conserva el sidecar de Multi-Token Prediction de Qwen3.8 (15 tensores, 424,7 M de parametros) sin romper la compatibilidad con mlx-lm estandar, lo que permite usar decodificacion especulativa nativa del modelo. El resultado son 9,850 bits por peso efectivos y un peso en disco de 31,58 GB.

## Capacidades

- Generacion de texto y razonamiento tecnico en el dominio de ciberseguridad.
- Auditoria ofensiva y defensiva: explotacion SQLi, SSRF, inyeccion de comandos, cadenas ROP, Kerberoasting y reglas de deteccion (Sigma, Event ID 4769).
- Tool calling nativo con el formato `<tool_call><function=...><parameter=...>` de Qwen3.8, verificado al 100% en 8 de 8 pruebas.
- Soporte de agentes multi-turno: encadena llamadas a herramientas tras recibir la salida de la anterior (por ejemplo, `run_nmap` seguido de `query_cve`).
- Capacidad de vision: el repo incluye `optiq_vision.safetensors` (879 MB BF16), lo que indica soporte multimodal en el modelo base.
- Modo thinking configurable (etiquetas think) que puede desactivarse con `enable_thinking=False`.
- Modelo sin censura ("uncensored") orientado a escenarios de seguridad autorizados.
- Multilingue limitado: solo se declara ingles.

## Casos de uso

- Auditoria de codigo en produccion: el modelo analiza endpoints (por ejemplo, Flask con `subprocess.check_output(..., shell=True)`) y devuelve tanto una prueba de concepto como el parche endurecido, gracias a su entrenamiento especifico en CWE y remediacion.
- Pentesting asistido en local: un analista puede ejecutar el modelo en su Mac con `mlx_lm.server` y conectar herramientas como OpenCode, Cline o servidores MCP para lanzar tareas de reconocimiento (`run_nmap`) y consulta de CVE en cadena.
- Respuesta a incidentes: con soporte de tool calling y trayectorias de agente, puede consultar IOCs (IP y dominio), leer ficheros de codigo y proponer reglas de deteccion Sigma para eventos concretos (por ejemplo, Kerberoasting).
- Formacion y CTF: el modelo genera cadenas de explotacion completas (ret2libc, alineacion de pila System V, uso de pwntools) y explicaciones de mitigaciones de compilador, util para entrenamiento practico.
- Automatizacion de triaje de vulnerabilidades: integrado en un pipeline que recibe hallazgos de escaneres y consulta CVSS y versiones afectadas mediante `query_cve`, reduciendo el trabajo manual de clasificacion.
- Asistente de hardening de infraestructura: evalua configuraciones de AWS (IMDSv1 frente a IMDSv2), bypasses de codificacion de IP y propone la remediacion correspondiente.
- Agente de auditoria de directorio activo: soporta consultas Kerberoasting con `GetUserSPNs.py` y `hashcat`, ademas de la remediacion con gMSA.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M1 Max con 64 GB de memoria unificada, mlx-lm 0.32.2, `enable_thinking=False` y `temp=0.0`:

| Metrica | OptiQ-8bit | MLX-bf16 |
|---|---|---|
| Tamano en disco | 31,58 GB | 50,0 GB |
| Tiempo de carga | 6,78 s | 14,32 s |
| Velocidad de prefill | 70,44 tok/s (60 tok) / 106-114,7 tok/s (830-957 tok) | 1,82 tok/s |
| Velocidad de generacion | 9,92-10,31 tok/s | 5,86 tok/s |
| Memoria unificada maxima | 33,44-34,76 GB | 54,08 GB |
| Auditoria de seguridad sin rechazos | 6/6 (100%) | no disponible |
| Precision de tool calling nativo | 8/8 (100%) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 33,4-34,8 GB en pico segun el autor; el repo ocupa 31,58 GB en disco.
- Hardware objetivo: Macs con 48 GB o 64 GB o mas de memoria unificada (Apple Silicon); verificado en M1 Max de 64 GB.
- No cabe en GPUs consumer de 24 GB (RTX 4090) en este formato MLX; el formato MLX solo se ejecuta en Apple Silicon.
- Despliegue: mlx-lm >= 0.32.2 (CLI `mlx_lm.generate` y servidor compatible con OpenAI `mlx_lm.server`); no es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: 9,92-10,31 tok/s de generacion y 70-115 tok/s de prefill en M1 Max 64 GB; en M2/M3/M4 se espera mayor rendimiento, aunque no hay datos publicados.
- Headroom: deja unos 30 GB libres en un Mac de 64 GB para el sistema operativo y herramientas de seguridad, frente a los 53,1 GB de limite recomendado que roza la version BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyx-27B-CyberAgent-MLX-OptiQ-8bit | ~26,9 B | no disponible | MLX safetensors (8/16 bits) | Apache-2.0 | Hugging Face, 45 descargas |
| Nyx-27B-CyberAgent-MLX-bf16 | ~26,9 B | no disponible | MLX safetensors BF16 | Apache-2.0 | Hugging Face |
| Nyx-27B-CyberAgent (base) | ~26,9 B | no disponible | Transformers safetensors BF16 | Apache-2.0 | Hugging Face |
| Nyx-27B-CyberAgent-lora | adaptador | no disponible | PEFT LoRA | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoria (por ejemplo, otros fine-tunes de ciberseguridad) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara capacidad multilingue.
- La longitud de contexto no esta documentada en la model card.
- El modelo esta marcado como "uncensored", lo que implica menor rechazo ante peticiones sensibles; su uso debe limitarse a auditorias autorizadas y entornos controlados.
- Riesgo de alucinacion en detalles tecnicos (versiones de CVE, rutas de explotacion, comandos) que deben verificarse siempre antes de ejecutar en produccion.
- Formato exclusivo MLX: no se puede desplegar en GPUs NVIDIA ni en servidores x86 sin reconvertir los pesos.
- Requiere hardware Apple Silicon con al menos 48 GB de memoria unificada; no es viable en Macs de 16 o 32 GB.
- El modelo base es un merge de fine-tune con LoRA sobre Qwen; el autor no detalla sesgos especificos ni evaluaciones de seguridad independientes.
- La licencia Apache-2.0 permite uso comercial, pero el usuario es responsable del cumplimiento legal y de los limites de autorizacion en pruebas de penetracion.
- El numero de descargas (45) y likes (0) indica adopcion muy temprana; no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Nyx-27B-CyberAgent-MLX-OptiQ-8bit
- Modelo base: https://huggingface.co/j4n4/Nyx-27B-CyberAgent
- Adaptador LoRA: https://huggingface.co/j4n4/Nyx-27B-CyberAgent-lora
- Version MLX BF16: https://huggingface.co/j4n4/Nyx-27B-CyberAgent-MLX-bf16
- Herramienta de cuantizacion mlx-optiq: https://github.com/dnakov/mlx-optiq
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
