# AarthShah/CyberQwen-14B-Security

## Resumen

CyberQwen-14B-Security es un ajuste fino (fine-tuning) de tipo LoRA fusionado sobre `Qwen/Qwen2.5-Coder-14B-Instruct`, desarrollado por AarthShah y orientado exclusivamente a tareas defensivas de ciberseguridad. El modelo se presenta como una version "V1 baseline" de pesos completos; el propio autor remite a una version V2 como modelo insignia. Resuelve cuatro problemas concretos: reparacion automatica de vulnerabilidades (CWEs) a partir de alertas SAST, triaje de falsos positivos en pipelines DevSecOps, analisis forense de amenazas en un SOC y sintesis de reglas Semgrep validas.

La base es un transformer decoder-only de la familia Qwen2 con 14.770.033.664 parametros (unos 14B), heredando las capacidades de generacion de codigo y tool calling del modelo Coder original. El ajuste se realizo sobre el dataset `AarthShah/cybersecurity-dataset-v3` y el modelo declara una puntuacion compuesta de 84,0% en un benchmark defensivo propio de 100 escenarios. Es relevante por su enfoque vertical: en lugar de un modelo generalista, ofrece especializacion en dominios donde los modelos frontier suelen fallar por falta de contexto operativo (formato de alertas SAST, esquemas Semgrep, logs de eventos).

La licencia Apache 2.0 y la disponibilidad de cuantizaciones GGUF desde 2-bit hasta 16-bit lo hacen desplegable en hardware consumer, algo poco habitual en modelos de seguridad especializados. No obstante, la validacion de los benchmarks es responsabilidad exclusiva del autor y no esta verificada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 14.770.033.664 (~14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, hasta 16-bit; safetensors BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-14B-Instruct`, un transformer decoder-only con atencion causal estandar de la familia Qwen2. Sobre esa base se aplico un ajuste fino supervisado (el autor publica un repositorio de adaptador LoRA separado, `AarthShah/cybersecurity-qwen-14b-v3`) usando el dataset `AarthShah/cybersecurity-dataset-v3`, orientado a tareas defensivas: reparacion de CWEs, triaje de falsos positivos, forense SOC y generacion de reglas Semgrep. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

Las innovaciones tecnicas destacables son las heredadas de Qwen2.5-Coder (soporte nativo de tool calling, plantilla de chat, capacidades de generacion de codigo) mas la especializacion vertical del ajuste. El autor menciona compatibilidad con `llama.cpp`, Ollama y LM Studio a traves de las cuantizaciones GGUF compiladas directamente desde los pesos BF16. No se detallan innovaciones arquitectonicas propias (no hay decodificacion especulativa, atencion lineal ni arquitecturas hibridas documentadas).

## Capacidades

- Generacion de codigo y reparacion de vulnerabilidades: produce parches de codigo refactorizado a partir de alertas SAST, orientado a CWEs.
- Triaje de falsos positivos en DevSecOps: distingue defectos reales de falsos positivos de escaneres con justificacion de cumplimiento.
- Forense de amenazas en SOC: analisis de logs de eventos de Windows, Sysmon, Auditd y PCAPs para identificar tacticas, tecnicas y procedimientos MITRE ATT&CK e IoCs.
- Sintesis de reglas Semgrep: genera reglas AST conformes a esquema para pipelines de seguridad automatizados.
- Tool calling / function calling: soportado (tags `tool-use`, `tools`, `function-calling`).
- Razonamiento multi-paso y uso como agente: soportado segun los tags del modelo.
- Generacion de texto general y conversacion multi-turno con plantilla de chat.
- Capacidades multilingues: limitadas al ingles (`language: en`).
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Reparacion automatica de vulnerabilidades en CI/CD: el modelo ingiere la salida de un escaner SAST y devuelve codigo refactorizado listo para aplicar como parche, reduciendo el tiempo de remediacion de CWEs en pipelines de integracion continua.
- Supresion de ruido en DevSecOps: integrado en el flujo de triaje, clasifica alertas de escaneres como verdaderas o falsas con justificacion, permitiendo priorizar el trabajo del equipo de seguridad y reducir la fatiga de alertas.
- Analisis forense en SOC: procesa logs de Windows Event, Sysmon, Auditd y capturas PCAP para mapear actividad a MITRE ATT&CK e identificar indicadores de compromiso, apoyando la respuesta a incidentes.
- Generacion de reglas Semgrep para pipelines: redacta reglas AST validas y conformes a esquema, automatizando la creacion de detecciones personalizadas en plataformas de analisis estatico.
- Asistente de revision de codigo seguro: durante la revision de pull requests, sugiere correcciones de seguridad concretas sobre el diff, con conocimiento del contexto del CWE implicado.
- Automatizacion de respuesta a incidentes: como agente con tool calling, puede encadenar consultas a APIs de SIEM/SOAR, correlacionar hallazgos y proponer acciones de contencion.
- Formacion y simulacion purple-team: genera escenarios defensivos y explicaciones de tecnicas ofensivas para ejercicios de concienciacion, dado el tag `purple-llama`.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente), sobre el "Cybersecurity Enterprise Benchmark" de 100 escenarios:

| Metrica | Valor |
|---|---|
| Overall Defensive Score | 84,0% |
| Vulnerability Repair (CWEs) | 84,0% |
| DevSecOps False Positive Triage | 88,0% |
| Semgrep AST Rule Synthesis | 96,0% |
| SOC Threat Forensics | 68,0% |

El autor afirma que supera a modelos frontier de proposito general en tareas defensivas especializadas, pero no se aportan las puntuaciones de esos modelos comparados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~9 GB en 4-bit (Q4_K_M, 8,99 GB de archivo), ~28 GB en BF16.
- Cuantizaciones y encaje: Q2_K (5,77 GB) y Q3_K_M (7,34 GB) caben en GPU de 8 GB como una RTX 4060; Q4_K_M (8,99 GB) requiere 12 GB+ de GPU o 16 GB de RAM; Q5_K_M (10,5 GB) y Q6_K (12,1 GB) requieren 16 GB+ de VRAM o RAM (Mac M-Series incluido).
- GPU recomendadas: RTX 4060 8 GB para Q2/Q3; RTX 4070/4080 o superior para Q4/Q5; A100/H100 para BF16 en produccion.
- Cabe en GPU consumer: si, en RTX 4060 8 GB con cuantizacion Q2_K o Q3_K_M.
- Opciones de despliegue: llama.cpp, Ollama (comando directo `ollama run hf.co/AarthShah/CyberQwen-14B-Security:Q4_K_M`), LM Studio, transformers, text-generation-inference (tag `text-generation-inference`), Hugging Face Spaces (ZeroGPU).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| CyberQwen-14B-Security | ~14B | no disponible | Ciberseguridad defensiva (CWE, SOC, Semgrep) | Apache 2.0 |
| Qwen2.5-Coder-14B-Instruct (base) | ~14B | no disponible | Codigo generalista | Apache 2.0 |
| CyberQwen-14B-Security-V2 | no disponible | no disponible | Version insignia del mismo autor (95,0% en CWE-Bench v1) | no disponible |

El modelo base Qwen2.5-Coder-14B-Instruct sirve como referencia de capacidades generales de codigo, mientras que la V2 del mismo autor se posiciona como la version superior segun sus propias metricas. No se dispone de datos de benchmarks comparativos directos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo en ingles, el rendimiento en otros idiomas puede degradarse notablemente.
- Riesgo de alucinacion: en tareas de seguridad, una regla Semgrep o un parche de codigo incorrecto puede introducir vulnerabilidades o falsos negativos; se recomienda validacion humana y ejecucion en entorno aislado.
- Limitaciones de contexto o idioma: contexto no especificado; soporte exclusivo de ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se presenta como "defensive" y su uso ofensivo no esta avalado por el autor.
- Caveat de produccion: los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`); el modelo es una "V1 baseline" con una V2 disponible que el propio autor recomienda.
- El modelo no sustituye a un analista de seguridad: debe usarse como asistente con supervision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AarthShah/CyberQwen-14B-Security
- Version V2: https://huggingface.co/AarthShah/CyberQwen-14B-Security-V2
- Repositorio del adaptador LoRA: https://huggingface.co/AarthShah/cybersecurity-qwen-14b-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/AarthShah/cybersecurity-dataset-v3
- Space interactivo (ZeroGPU): https://huggingface.co/spaces/AarthShah/CyberQwen-14B-Security
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
