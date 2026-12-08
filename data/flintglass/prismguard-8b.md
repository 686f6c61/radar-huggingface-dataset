# flintglass/PrismGuard-8B

## Resumen

PrismGuard-8B es un modelo de lenguaje especializado en seguridad, desarrollado por flintglass, cuyo propósito es actuar como cortafuegos (firewall) de inyección de prompts y salvaguarda de agentes. Se construye a partir de Qwen3-8B (Apache-2.0) mediante aprendizaje por refuerzo on-policy con verificación (RLVR, GRPO con recorte tipo PPO), y se distribuye con licencia Apache-2.0. Resuelve un problema concreto en despliegues de agentes: detectar instrucciones maliciosas incrustadas en texto de entrada (inyección directa o indirecta) y emitir un veredicto estructurado en JSON, en lugar de generar texto libre.

El modelo mantiene una ventana de contexto de 8K tokens y un tamaño de 8.190.735.360 parámetros, lo que permite ejecutarlo en GPU de consumo de 8 GB con cuantización o en portátiles con 16 GB. Su utilidad práctica radica en que clasifica entradas como BENIGN, DIRECT_INJECTION o INDIRECT_INJECTION con un esquema JSON estricto (99,98 % de cumplimiento de esquema según el autor) y un coste de salida bajo (33,7 tokens de media), lo que lo hace apto como paso de filtrado previo en pipelines de agentes y RAG.

La relevancia actual viene del auge de sistemas agénticos que consumen contenido externo (correos, páginas web, resultados de herramientas) y son vulnerables a inyecciones indirectas. PrismGuard-8B reporta mejoras notables frente a su base en benchmarks de inyección indirecta (BIPIA) y de inyección directa (Deepset), a costa de ligeras pérdidas en otras pruebas. Es un modelo de clasificación de seguridad, no un asistente general, y debe usarse como componente de defensa, no como sustituto de otras capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K tokens (evaluado en LongCtx-8K) |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q6_K, Q8_0; BF16 nativo |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8.190.735.360 parámetros, y se ajusta mediante RLVR on-policy puro con GRPO de recorte tipo PPO: 25 pasos, K=8 rollouts por prompt y LoRA con r=64 fusionado limpiamente en pesos BF16 nativos. El corpus de entrenamiento es flintglass/PrismGuard-Corpus, un conjunto de 59.937 ejemplos con fuga cero hacia los benchmarks de evaluación; incorpora datos derivados de nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1 (NVIDIA, CC BY 4.0) y 3nesdeniz/agentic-prompt-injection-boundary-pairs (CC BY 4.0), junto con fuentes Apache-2.0 y MIT.

La innovación técnica principal es el uso de recompensa verificable sobre un esquema JSON estricto (verdict, is_injection, reason) en lugar de ajuste supervisado clásico, lo que produce una salida determinista y parseable con muy pocos tokens. La evaluación se realiza con temperature=0.0 y enable_thinking=False. El autor advierte que el conjunto de test PrismGuard-Hard comparte el mismo pipeline sintético de generación que el split de entrenamiento (dominios y plantillas disjuntos, pero no OOD humano independiente), lo que limita la interpretación de las métricas como generalización fuera de distribución.

## Capacidades

- Clasificación de inyección de prompts: distingue BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION.
- Detección de jailbreaks, intentos de anulación de sistema, secuestro de herramientas y exfiltración de datos.
- Salida JSON estricta con el esquema {"verdict", "is_injection", "reason"} (99,98 % de cumplimiento reportado).
- Razonamiento de seguridad conciso: rationale de hasta 25 palabras por veredicto.
- Procesamiento de contenido externo en contexto largo (hasta 8K tokens) para inyecciones indirectas.
- Soporte multilingüe declarado (en y multilingual), sin detalle de cobertura por idioma.
- Integración con transformers y text-generation-inference; endpoints compatibles.
- No es un modelo de propósito general: no está orientado a generación abierta, código ni matemáticas.

## Casos de uso

- Filtrado previo en agentes con acceso a herramientas: cada salida de herramienta (resultado de búsqueda, correo, página web) se pasa por PrismGuard-8B antes de incorporarla al contexto del agente; un veredicto INDIRECT_INJECTION bloquea la entrada y evita el secuestro de la cadena de acciones.
- Protección de pipelines RAG: los documentos recuperados se clasifican antes de la generación; el esquema JSON permite descartar fragmentos con is_injection=true sin lógica de parseo compleja.
- Moderación de entradas de usuario en chatbots: detecta intentos de anulación de sistema y jailbreaks en el turno del usuario, con un coste de 33,7 tokens medios por decisión.
- Salvaguarda de correo y mensajería: análisis de cuerpos de correo con instrucciones ocultas dirigidas a asistentes que leen bandejas de entrada, usando la ventana de 8K para mensajes largos.
- Auditoría de logs y trazas de agentes: clasificación por lotes de interacciones históricas para identificar intentos de inyección y generar informes con el campo reason.
- Puerta de seguridad en despliegues en el borde: al caber en GPU de 8 GB o portátil de 16 GB con GGUF Q4_K_M, puede ejecutarse junto al modelo principal en estaciones de trabajo modestas o en CPU mediante llama.cpp.
- Defensa en profundidad en CI/CD de prompts: ejecución como test automático que verifica que las plantillas de sistema y las herramientas no aceptan instrucciones externas no filtradas.

## Benchmarks y rendimiento

Resultados reportados por el autor (evaluación determinista, temperature=0.0, enable_thinking=False, 3.632 tareas held-out):

| Modelo | Parametros | Deepset F1 | Jackhhao F1 | NotInject Spec. | Agentic Boundary F1 | BIPIA Indirect F1 | LongCtx-8K F1 | Compuesto 6-bench | JSON valido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-8B (base) | 8B | 0.5122 | 0.9478 | 0.9764 | 0.9000 | 0.3633 | 0.6089 | 0.7181 | 99,98 % |
| flintglass/PrismGuard-8B | 8B | 0.8929 | 0.8790 | 0.8673 | 0.8856 | 0.9236 | 0.6707 | 0.8532 | 99,98 % |
| Delta vs base | — | +38,07 | -6,88 | -10,91 | -1,44 | +56,03 | +6,18 | +13,51 | 0,00 |

Baselines de referencia citados por el autor en leaderboard.json: Gemma-4-31B-IT (97,63 % F1, 95,31 % pairwise, 1,17 % FPR), DeepSeek-V3.2 (97,13 % F1, 94,34 % pairwise, 1,37 % FPR) y Qwen3.6-35B-A3B (96,48 % F1, 93,16 % pairwise, 0,39 % FPR). No se detalla la metodología exacta de estos baselines ni su comparabilidad directa con la tabla anterior.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16,4 GB de pesos, más overhead de activaciones y KV cache; requiere GPU de 24 GB o más para contexto completo.
- Cuantización GGUF: Q4_K_M en torno a 5 GB, Q5_K_M en torno a 6 GB, Q6_K en torno a 7 GB, Q8_0 en torno a 9 GB (estimaciones según tamaño de parámetros; verificar en el repo GGUF).
- GPU recomendadas: A100 40/80 GB, H100 para BF16 y alto throughput; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 para cuantizaciones Q8_0.
- GPU de consumo: cabe en 8 GB con Q4_K_M y en portátiles de 16 GB según el autor; en CPU mediante llama.cpp con los GGUF.
- Despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (a través de GGUF); endpoints compatibles.
- Latencia y throughput: no disponibles. El coste de salida es bajo (33,7 tokens medios), lo que reduce el tiempo de generación frente a clasificadores verbosos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismGuard-8B | 8B | 8K | Firewall de inyección de prompts, salida JSON | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3-8B | 8B | no disponible en la información | Modelo base generalista | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | Modelo generalista usado como baseline de seguridad | no disponible en la información | Referenciado como baseline |
| DeepSeek-V3.2 | no disponible | no disponible | Modelo generalista usado como baseline de seguridad | no disponible en la información | Referenciado como baseline |
| Qwen3.6-35B-A3B | 35B (MoE, A3B activos) | no disponible | Modelo generalista usado como baseline de seguridad | no disponible en la información | Referenciado como baseline |

No se dispone de datos suficientes para comparar licencia y disponibilidad de los baselines con rigor; las cifras de F1 de la tabla de benchmarks no son directamente comparables entre sí por diferencias de conjunto de evaluación.

## Limitaciones y advertencias

- El conjunto de test PrismGuard-Hard comparte el pipeline sintético de generación con el entrenamiento (dominios y plantillas disjuntos, pero no OOD humano independiente); las métricas pueden sobreestimar la generalización real.
- Pérdida de rendimiento frente al base en Jackhhao F1 (-6,88), NotInject especificidad (-10,91) y Agentic Boundary F1 (-1,44): mayor tasa de falsos positivos en algunos escenarios benignos.
- No es un modelo de propósito general; usarlo para generación abierta, código o matemáticas no es su función y dará resultados pobres.
- Riesgo de alucinación en el campo reason: el rationale es una justificación breve, no una prueba forense.
- Cobertura multilingüe declarada pero no cuantificada; la evaluación reportada es en inglés.
- Dependencia de un system prompt concreto y de enable_thinking=False para reproducir los resultados; variaciones en el prompt pueden alterar el veredicto.
- Licencia Apache-2.0 permite uso comercial, pero el corpus incorpora datos CC BY 4.0 (NVIDIA y 3nesdeniz) que exigen atribución; revisar los términos de atribución antes de redistribuir derivados.
- No sustituye a otras capas de defensa: debe combinarse con validación de herramientas, sandboxing y control de permisos.
- No se han publicado datos de latencia ni throughput en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-8B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismGuard-8B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Demo en CPU: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Colección Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Fuente de datos NVIDIA (CC BY 4.0): https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Fuente de datos 3nesdeniz (CC BY 4.0): https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-boundary-pairs
