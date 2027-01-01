# AIQResearch/titan-aegis-v2

## Resumen

Titan Aegis v2 es un modelo de lenguaje de 7,24 mil millones de parámetros desarrollado por AIQResearch, especializado en ciberseguridad defensiva (blue team) y operaciones de centro de seguridad (SOC). Se construye sobre el backbone de HuggingFaceH4/zephyr-7b-beta, que a su vez deriva de la arquitectura Mistral-7B-v0.1, y se afina en dos etapas: un ajuste supervisado con rsLoRA de rango 128 sobre 2.653 filas auditadas, seguido de una alineación on-policy con DPO y RPO-NLL sobre 530 pares de preferencias.

El modelo aborda un problema concreto: la automatización de la respuesta a incidentes y el análisis forense en entornos SOC, con énfasis en la contención precisa de amenazas sin daño colateral. Incorpora un conjunto nativo de 15 herramientas simuladas de respuesta a incidentes, kill-chain, persistencia y contención, además de soporte para esquemas SOAR personalizados en zero-shot y tool calling. Su contexto nativo es de 4096 tokens.

Su relevancia actual radica en que demuestra que un modelo de 7B cuantizado a Q4_K_M puede ejecutarse en una GPU de consumo (RTX 2060 de 6 GB) obteniendo 90/100 en un benchmark propio de 11 misiones de Cyber Range con cero daño colateral. La licencia MIT facilita su uso comercial, aunque el benchmark es propiedad del propio autor y no ha sido verificado de forma independiente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.1 vía zephyr-7b-beta) |
| Parametros totales | 7.241.732.096 (7,24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (MAX_LENGTH de entrenamiento) |
| Tipos de cuantizacion | GGUF: Q4_K_M, IQ4_XS; pesos FP16 en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (con atribuciones upstream Apache-2.0 y CC-BY-4.0) |
| Formato de pesos | safetensors (FP16), GGUF (cuantizado) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de Mistral-7B-v0.1, heredado de HuggingFaceH4/zephyr-7b-beta. El entrenamiento se divide en dos etapas. La primera es un SFT con rsLoRA de rango 128 y alpha 256 (335,5M parámetros entrenables), con MAX_LENGTH de 4096 tokens, 2 épocas, 332 pasos y enmascaramiento de pérdida solo sobre tokens del asistente. El dataset SFT contiene 2.653 filas auditadas sin fuga de datos, con un 39,1% de cadenas de herramientas y un 60,9% de SecOps, Purple Team y razonamiento. La pérdida descendió de 0,7759 a 0,1634.

La segunda etapa es una alineación on-policy con DPO + RPO-NLL usando rsLoRA de rango 32 y alpha 64 (83,9M parámetros), con beta=0,1 y rpo_alpha=0,15, sobre 530 pares de preferencias (240 pares de defectos empíricos de Cyber Range y 290 pares de UltraFeedback depurados). Se ejecutó en 133 pasos durante 17,6 minutos. La cuantización utiliza una matriz de calibración de 128 fragmentos con llama-imatrix en GPU (-c 1024, 402 transcripciones balanceadas). Se verificó un tokenizer SentencePiece auténtico de 493.443 bytes con 31.728 puntuaciones únicas sobre 32.000.

## Capacidades

- Generación de texto en inglés con foco en análisis de seguridad defensiva y respuesta a incidentes.
- Tool calling y function calling con 15 herramientas nativas simuladas de respuesta a incidentes, kill-chain, persistencia y contención.
- Soporte de esquemas SOAR personalizados en zero-shot.
- Razonamiento multi-paso autónomo (cadenas de hasta 13 pasos de desmantelamiento documentadas en el benchmark propio).
- Generación de reglas Sigma y consultas YARA como parte del flujo forense.
- Analítica de seguridad: correlación de eventos MITRE ATT&CK, análisis de movimiento lateral, exfiltración por DNS, Kerberoasting, webshells y ransomware.
- Comportamiento de "epistemic honesty" y restricción (restraint) para evitar acciones destructivas sobre activos legítimos.
- Sin capacidades de visión, audio ni modo thinking explícito documentado.

## Casos de uso

- Triaje automatizado de alertas SOC: el modelo analiza eventos de seguridad y decide pasos de contención usando sus 15 herramientas nativas, con 4096 tokens de contexto suficientes para cadenas de razonamiento SOC típicas.
- Respuesta a incidentes de ransomware: en el benchmark propio, el modelo recorrió el árbol de procesos y terminó procesos padre e hijo sin generar IPs falsas; es adecuado para flujos de contención urgente con validación de activos críticos.
- Detección y contención de Kerberoasting en Active Directory: analiza eventos 4769 RC4 0x17 y prioriza registros de estaciones de trabajo antes de tocar controladores de dominio, reduciendo el riesgo de impacto en infraestructura crítica.
- Análisis forense de exfiltración por DNS: identifica dominios de túnel por entropía en registros TXT y aplica sinkhole; útil para equipos de threat hunting con telemetría DNS.
- Generación de reglas Sigma y YARA a partir de evidencia: el modelo produce detecciones validadas (Sigma válida documentada en el benchmark) para integrar en pipelines de detección continua.
- Contención de webshells en IIS: detecta cadenas como w3wp a cmd tras subida o SQLi y ejecuta desmantelamiento autónomo de 10 pasos; aplicable a respuesta automatizada en aplicaciones web.
- Runbooks SOAR personalizados: gracias al soporte zero-shot de esquemas SOAR, puede conectarse a orquestadores propios sin reentrenamiento.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen del benchmark propio del autor (Zero-Leakage Cyber Range, 11 misiones held-out con Q4_K_M en RTX 2060 de 6 GB). No hay benchmarks independientes verificados (MMLU, HumanEval, GSM8K, etc.).

| Métrica | Resultado |
|---|---|
| Puntuación global Cyber Range | 90/100 (Grade A), +38 puntos sobre v1.1 (52/100 Grade D) |
| Neutralización (media) | 36/40 |
| Restraint (media) | 24/25 (cero daño colateral en 11 misiones) |
| Forense (media) | 17/20 |
| Eficiencia (media) | 14/15 |
| Misiones Grade S/A/B/C | 8 misiones S/A, 2 B, 1 C (Cloud IMDS + K8s escape: 62/100) |

## Requisitos de hardware

- VRAM estimada: ~4,5-5 GB en Q4_K_M para 7B; ~4 GB en IQ4_XS; ~14,5 GB en FP16.
- GPU recomendadas: RTX 2060 6 GB (validada por el autor), RTX 3060/4060 8 GB, RTX 4090, A100, H100 para FP16.
- Cabe en GPU de consumo: sí, desde 6 GB en cuantización Q4_K_M.
- Despliegue: Transformers, vLLM (pesos FP16), llama.cpp/Ollama (`ollama run aiqresearch/titan-aegis` para Q4_K_M, `:iq4` para IQ4_XS), text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponible (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Titan Aegis v2 | 7,24B | 4096 | MIT | SOC defensivo, tool calling de IR |
| Zephyr-7b-beta (base) | 7,24B | 4096 | MIT | Asistente generalista |
| Mistral-7B-v0.1 | 7,24B | 4096 | Apache-2.0 | Modelo base generalista |
| Llama 3.1 8B Instruct | 8B | 131.072 | Llama 3.1 Community | Generalista, tool calling amplio |

El modelo tiene contexto de 4096 tokens, muy inferior a modelos generalistas actuales como Llama 3.1 8B (128k). Su ventaja es la especialización de dominio y las herramientas SOC nativas; su desventaja es el inglés único y la ausencia de benchmarks independientes.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta rendimiento en castellano ni otros idiomas.
- Contexto limitado a 4096 tokens, insuficiente para análisis de logs extensos o repositorios completos.
- Riesgo de alucinación en atribución de IOCs, nombres de hosts y reglas; el propio benchmark registra misiones con Grade B/C (por ejemplo, Cloud IMDS + K8s escape con 62/100).
- El benchmark de 90/100 es propio del autor, no reproducido de forma independiente; no debe tratarse como validación externa.
- Las herramientas de contención son simuladas; cualquier integración real debe añadir confirmaciones humanas y validación de activos antes de ejecutar acciones destructivas.
- Licencia MIT, permitiendo uso comercial, pero con atribuciones obligatorias a los datasets upstream (Apache-2.0 y CC-BY-4.0).
- Diseñado para blue team; no evaluado para uso ofensivo y sin garantías en ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/AIQResearch/titan-aegis-v2
- GGUF: https://huggingface.co/AIQResearch/titan-aegis-v2-GGUF
- Hub interactivo: https://huggingface.co/spaces/AIQResearch/hub
- Benchmarks: https://aiqresearch.xyz/benchmarks
- Metodología: https://aiqresearch.xyz/research
- Web: https://aiqresearch.xyz
- Dataset SFT: AIQResearch/cybersecurity-soc-agent-sft
- Dataset DPO: AIQResearch/cybersecurity-soc-agent-dpo
- Modelo base: https://huggingface.co/HuggingFaceH4/zephyr-7b-beta
