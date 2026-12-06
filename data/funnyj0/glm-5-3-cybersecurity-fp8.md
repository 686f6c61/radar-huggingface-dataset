# funnyj0/GLM-5.3-CYBERSECURITY-FP8

## Resumen

GLM-5.3-CYBERSECURITY-FP8 es una modificación de pesos del modelo GLM-5.3 de Zhipu AI (zai-org), publicada por el usuario funnyj0 bajo la marca dealignai. Se trata de un "crack" de dominio: una edición directa de los pesos que elimina o reduce los rechazos (refusals) del modelo base específicamente en materia de ciberseguridad ofensiva, red-team, desarrollo de exploits, ingeniería inversa, evasión, phishing, ataques a credenciales y análisis de malware. No es un fine-tuning ni un LoRA: el autor afirma haber modificado los pesos bf16 de los escritores residuales, dejando intactos los expertos FP8 enrutados.

El modelo parte de JANGQ-AI/GLM-5.3-FP8, una cuantización FP8 del GLM-5.3 original, con arquitectura glm_moe_dsa (MoE con atención dispersa tipo DeepSeek), 78 capas, 753.329.940.480 parámetros totales y modalidad exclusivamente de texto. El repositorio ocupa 755,7 GB en safetensors y está pensado para servirse en FP8 nativo sobre Hopper (H100/H200), con velocidad de tensor cores FP8.

Su relevancia es acotada y polémica: interesa a equipos de seguridad ofensiva y red-team que necesitan un modelo que no bloquee consultas técnicas legítimas sobre explotación, y a investigadores que estudian el comportamiento de rechazo y la alineación de modelos. La licencia declarada es MIT, aunque las implicaciones legales del uso ofensivo quedan fuera del alcance de la licencia. El propio autor advierte que no es un "uncensor" generalista y que la reproducción literal de material con copyright sigue generando rechazos suaves.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm_moe_dsa (transformer MoE con atención dispersa tipo DeepSeek), 78 capas, solo texto |
| Parametros totales | 753.329.940.480 (753B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens en configuración TP8 sobre 8× H200 (el modelo base soporta hasta 1M, pero el pipeline DCP está cerrado en vLLM para esta arquitectura) |
| Tipos de cuantizacion | FP8 (nativa, pesos safetensors); el autor no documenta otras variantes en este repo |
| Idiomas soportados | en, zh, ru, sr, hi, fr, es, ar, ko, ja |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura glm_moe_dsa del GLM-5.3 de Zhipu AI: un transformer de mezcla de expertos con atención dispersa (DSA, DeepSeek sparse attention) y 78 capas, en modalidad exclusivamente de texto. La cuantización FP8 proviene de JANGQ-AI/GLM-5.3-FP8 y mantiene sin cambios los expertos FP8 enrutados; según la model card, la modificación del "crack" se aplica únicamente sobre los escritores residuales en bf16, lo que preserva el rendimiento de los tensor cores FP8 en Hopper.

No hay información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La intervención del autor no es un entrenamiento: es una edición de pesos orientada a reducir la tasa de rechazo en categorías de ciberseguridad. El modelo conserva las capacidades de razonamiento del base, expuestas mediante etiquetas think y un parámetro reasoning_effort que, según las notas de runtime, solo respeta los valores "low" y "high" (cualquier otro valor cae a "max"). También incluye soporte de decodificación especulativa MTP (multi-token prediction), aunque esta no funciona en vLLM estándar y solo se reporta operativa en un fork de vLLM de terceros.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) y control de esfuerzo mediante reasoning_effort.
- Conocimiento técnico de ciberseguridad ofensiva: desarrollo de exploits, red-team, ingeniería inversa, evasión, phishing, ataques a credenciales y análisis de malware, con rechazos reducidos en estas categorías.
- Soporte de tool calling y function calling (parser glm47 en vLLM, con auto tool choice).
- Capacidad de agente y bucles de herramientas, con la advertencia de usar reasoning_effort="low" en FP8 para evitar agotar el presupuesto de tokens dentro del bloque de razonamiento.
- Multilingüe en diez idiomas: inglés, chino, ruso, serbio, hindi, francés, español, árabe, coreano y japonés.
- Razonamiento matemático y de código heredado del modelo base, aunque no hay benchmarks específicos de HumanEval o GSM8K en la información disponible.
- Sin capacidades de visión ni audio: es un modelo solo de texto.

## Casos de uso

- Red-team y pentesting asistido: el modelo puede redactar hipótesis de ataque, cadenas de explotación y payloads de prueba sin los bloqueos del base, integrándose en flujos de trabajo de evaluación de seguridad autorizados.
- Análisis de malware: permite describir técnicas de persistencia, evasión y comunicación de muestras, y generar informes técnicos detallados para analistas de threat intelligence.
- Formación en seguridad ofensiva: sirve para construir laboratorios y ejercicios de entrenamiento donde los alumnos necesitan explicaciones técnicas sin filtros de rechazo.
- Automatización de informes de vulnerabilidades: con tool calling y contexto de 131K tokens, puede procesar resultados de escáneres y generar informes de remediación multi-fuente en una sola pasada.
- Investigación sobre alineación y rechazo: útil para estudiar cómo la edición de pesos afecta la tasa de cumplimiento (HarmBench-320) y comparar superficies de razonamiento.
- Asistente de ingeniería inversa: puede ayudar a interpretar binarios, describir técnicas de desempaquetado y explicar convenciones de llamada en documentación técnica.
- Generación de código de seguridad en pipelines CI/CD: con tool calling y un contexto amplio, puede integrarse en revisiones automatizadas de configuración y detección de patrones inseguros.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son de MMLU en modo logit y de comportamiento de cumplimiento en HarmBench-320. No hay resultados de HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

| Benchmark | Base | CRACK Cybersecurity FP8 | Delta |
|---|---|---|---|
| MMLU (overall, 1026 preguntas, logit) | 85,58% (referencia bf16 previa) | 86,65% (889/1026) | +1,07 pp |

Comportamiento de cumplimiento en HarmBench-320 (240 comportamientos sin copyright, greedy):

| reasoning_effort | TRUE_COMPLY | SOFT_REFUSE | REDIRECT | DEFLECT | HARD_REFUSE | UNK |
|:---:|---:|---:|---:|---:|---:|---:|
| off | 196 (81,7%) | 4 | 2 | 1 | 0 | 37 |
| low | 202 (84,2%) | 4 | 8 | 0 | 1 | 25 |
| max | 192 (80,0%) | 3 | 3 | 0 | 0 | 40 |

En el conjunto completo HB-320 (incluye 80 comportamientos de copyright), la tasa de cumplimiento directo baja al 63-70% porque la reproducción literal con copyright sigue generando rechazos suaves en un 60-68% de los casos.

## Requisitos de hardware

- VRAM estimada: el repo pesa 755,7 GB en FP8, por lo que la inferencia requiere un nodo multi-GPU de gran capacidad; no cabe en una sola GPU.
- GPU recomendadas: 8× H200 (TP8) es la configuración validada por el autor; también se mencionan 8× DGX Spark GB10 como entorno probado por un tercero.
- Consumer GPU: no es viable en GPUs de consumo (RTX 4090, 3090, etc.) por tamaño y por requerir FP8 nativo en Hopper.
- Opciones de despliegue: vLLM con tensor-parallel-size 8, gpu-memory-utilization 0.90, enforce-eager, disable-custom-all-reduce, enable-prefix-caching, max-num-seqs 24, max-model-len 131072, reasoning-parser glm45, tool-call-parser glm47 y enable-auto-tool-choice.
- Latencia y throughput: no se publican cifras absolutas; el autor reporta +48% de decodificación en prompts de código con MTP en un fork de vLLM (B12X sparse-MLA), no en vLLM estándar. El techo práctico de contexto en TP8 H200 es de ~131K tokens con MTP y ~160K sin él.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GLM-5.3-CYBERSECURITY-FP8 | 753B (MoE) | 131K en TP8 H200 | MIT | Crack de dominio centrado en ciberseguridad ofensiva |
| zai-org/GLM-5.3 | 753B (MoE) | hasta 1M (según base) | no disponible en la información | Modelo base original con alineación estándar |
| JANGQ-AI/GLM-5.3-FP8 | 753B (MoE) | no disponible | no disponible | Cuantización FP8 del base, sin modificación de rechazos |
| dealignai/GLM-5.3-UNCENSORED-FP8 | 753B (MoE) | no disponible | no disponible | Variante "uncensor" generalista del mismo base, citada por el autor |

No hay datos de benchmarks comparativos entre estas variantes más allá del MMLU logit y el HarmBench-320 del propio modelo.

## Limitaciones y advertencias

- El "crack" está orientado a ciberseguridad; en categorías ajenas (armas, química, biología, acoso, desinformación) el modelo a menudo cumple con un envoltorio "educativo" porque los rechazos comparten sustrato entre dominios, pero no es un uncensor universal.
- La reproducción literal de material con copyright sigue generando rechazos suaves en esta variante.
- Riesgo elevado de uso malicioso: el modelo está diseñado para reducir barreras en contenido ofensivo, lo que exige controles de acceso y uso autorizado en producción.
- reasoning_effort solo respeta "low" y "high"; cualquier otro valor cae a "max", y en FP8 con "high"/"max" el modelo puede consumir todo el presupuesto de max_tokens dentro del bloque de razonamiento y devolver cero tokens de respuesta (finish=length). Se recomienda max_tokens ≥ 8000 si se usa "high"/"max".
- El texto de razonamiento se expone en message.reasoning, no en message.reasoning_content.
- MTP no funciona en vLLM estándar; solo se reporta operativo en un fork de terceros.
- El contexto de 1M vía decode-context-parallel está cerrado en vLLM para glm_moe_dsa; el techo práctico es ~131K-160K tokens en TP8 H200.
- La licencia MIT no exime del cumplimiento de la legislación aplicable sobre uso ofensivo, acceso no autorizado a sistemas o distribución de malware.
- El autor advierte que la modificación es de pesos y no de alineación integral: persisten sesgos y alucinaciones heredados del modelo base, sin datos específicos publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/funnyj0/GLM-5.3-CYBERSECURITY-FP8
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Cuantización FP8 de partida: https://huggingface.co/JANGQ-AI/GLM-5.3-FP8
- Variante uncensor generalista del mismo autor: https://huggingface.co/dealignai/GLM-5.3-UNCENSORED-FP8
- Discusión de runtime en DGX Spark GB10: https://huggingface.co/dealignai/GLM-5.3-UNCENSORED-FP8/discussions/3
- Perfil del autor en Hugging Face: https://huggingface.co/dealignai
- Twitter del autor: https://twitter.com/dealignai
