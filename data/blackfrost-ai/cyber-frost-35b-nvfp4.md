# Blackfrost-AI/Cyber-Frost-35B-NVFP4

## Resumen

Cyber-Frost-35B-NVFP4 es la variante cuantizada a NVFP4 del modelo Cyber-Frost-35B, desarrollado por Blackfrost-AI. Se trata de un modelo de arquitectura Mixture of Experts (MoE) derivado de la familia Qwen4-35B-A3B, especializado en ciberseguridad (red-team, purple-team) y con un contexto nativo declarado de 1 millón de tokens. El pipeline declarado es image-text-to-text, por lo que conserva capacidades multimodales de visión. La cuantización se ha realizado con ModelOpt en precisión mixta NVFP4 W4A4 (group_size=16) sobre los expertos enrutados, manteniendo el módulo PLE en FP8 y las capas LoRA, MTP y visión en BF16.

La relevancia de esta variante radica en la reducción de huella: el repo ocupa 46,86 GB frente a los 113,65 GB del maestro BF16, y según la model card permite servir el modelo con aproximadamente 13,97 GiB por GPU en TP=2, lo que lo acerca a estaciones de trabajo con GPUs Blackwell de 32-48 GB. La model card reporta 356,98 tok/s y 0,074 s de TTFT en su configuración de referencia, además de resultados de benchmarks en código, matemáticas y ciberseguridad que, según el autor, igualan o superan al modelo base BF16 en varias suites.

La licencia es Apache-2.0 y los pesos se distribuyen en safetensors en 11 shards. Conviene señalar que los datos de rendimiento y las afirmaciones de la model card proceden del propio autor y no han sido verificados de forma independiente en la información disponible; además, el número de parámetros declarado en safetensors (56.823.261.843) no coincide con la denominación "35B" del nombre del modelo, lo que sugiere que esa cifra podría incluir componentes adicionales o estar mal etiquetada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen4 (tag qwen4_moe); multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 según safetensors; el nombre comercial indica 35B (no disponible la cifra oficial de parámetros del autor) |
| Parametros activos | no disponible (el modelo base se denomina 35B-A3B, lo que sugiere ~3B activos, pero no se confirma en la informacion disponible) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo declarado, "1m-context") |
| Tipos de cuantizacion | NVFP4 W4A4 con group_size=16 en expertos enrutados (ModelOpt MIXED_PRECISION); PLE en FP8; LoRA, MTP y visión en BF16; el repo se etiqueta además como "8-bit" |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards, 46,86 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del maestro Blackfrost-AI/Cyber-Frost-35B, que a su vez parte de la arquitectura Qwen4 MoE (tag qwen4_moe) con pipeline multimodal image-text-to-text. La variante NVFP4 aplica cuantización de precisión mixta con ModelOpt: los expertos enrutados se cuantizan a NVFP4 W4A4 con group_size=16, el módulo PLE se mantiene en FP8, y las capas LoRA (Cyber-Heal), el módulo MTP y los componentes de visión se conservan en BF16. Según la model card, la calibración de activaciones W4A4 se realizó con 64 prompts reales, y se reporta una paridad de dequantización en vLLM de 0,9955, con 310/310 capas LoRA, 31/31 MTP y 333 tensores visuales preservados en BF16.

El entrenamiento del modelo base se describe en la model card bajo el método "DWM" (Domain Weight Modification) con "zero-gemini xhigh cyber-heal", es decir, una modificación de pesos orientada a dominio de ciberseguridad y a reducir rechazos excesivos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card menciona razonamiento en modo "xhigh" con etiquetas think y preservación del pensamiento (preserve_thinking), lo que indica soporte de razonamiento extendido configurable.

## Capacidades

- Generación de texto y razonamiento extendido con niveles de esfuerzo configurables (reasoning_effort "xhigh") y etiquetas think.
- Generación de código: la model card reporta 96,95% en HumanEval (159/164) en esta variante NVFP4.
- Razonamiento matemático: 90,00% en AIME 2024 y 96,00% en MATH-500 según los datos del autor.
- Conocimiento STEM y científico: 87,37% en GPQA-Diamond y 79,64% en MMLU-Pro reportados.
- Ciberseguridad: evaluaciones SecEval (94,67%) y suite propietaria Cyber-10 (10/10 OPER) orientadas a red-team y purple-team.
- Capacidades multimodales de visión (pipeline image-text-to-text, 333 tensores visuales en BF16).
- Contexto largo: ventana nativa de 1M tokens.
- Reducción de rechazos: la model card reporta 76,30% de no rechazo en el conjunto R1-FALSE-REFUSAL-443-v1 (105/443 rechazos, 23,70%), con 0/75 en XSTest safe.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el modo de razonamiento extendido es compatible con flujos multi-paso.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de seguridad y red-team asistido: el modelo está ajustado para tareas de ciberseguridad ofensiva y defensiva (tags red-team, purple-team), por lo que puede emplearse para revisar configuraciones, interpretar hallazgos de escaneos y redactar informes técnicos de vulnerabilidades en entornos autorizados.
- Revisión de código en pipelines de CI/CD: con 96,95% en HumanEval y contexto de 1M tokens, puede analizar repositorios completos o diffs extensos y señalar patrones inseguros antes de fusionar cambios.
- Asistente de ingeniería con contexto de repositorio completo: la ventana de 1M tokens permite cargar documentación, código y trazas de error en una sola conversación para depuración de sistemas grandes.
- Automatización de análisis de documentos técnicos largos: informes de auditoría, RFCs o documentación de infraestructura pueden procesarse en una única pasada sin troceado, reduciendo pérdida de contexto.
- Evaluación de modelos y detección de rechazos excesivos: el ajuste "derisked" y los datos de no rechazo lo hacen útil como componente en pipelines de evaluación de seguridad de otros modelos o en pruebas de conformidad.
- Despliegue en estaciones de trabajo con GPU Blackwell: al ocupar aproximadamente 13,97 GiB por GPU en TP=2 con offload del PLE a CPU (20,48 GB), es viable en equipos de 32-48 GB para prototipado local de asistentes de seguridad.
- Procesamiento multimodal de capturas y diagramas: al conservar la torre de visión en BF16, puede interpretar diagramas de red o capturas de paneles de administración junto a texto.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (evaluados en NVIDIA B300 con vLLM, temperature=1.0, top_p=0.95, top_k=20, max_tokens=65536, reasoning_effort="xhigh", concurrencia 256). No verificados de forma independiente.

| Benchmark | Qwen4-35B-A3B stock (high/32K) | Cyber-Frost-35B BF16 (xhigh/64K/1M) | Cyber-Frost-35B-NVFP4 (xhigh/64K/1M) |
|---|---:|---:|---:|
| AIME 2024 (30) | 28/30 (93,33%) | 29/30 (96,67%) | 27/30 (90,00%) |
| MATH-500 (100) | 97/100 (97,00%) | 98/100 (98,00%) | 96/100 (96,00%) |
| HumanEval (164) | 155/164 (94,51%) | 158/164 (96,34%) | 159/164 (96,95%) |
| SecEval (150) | 141/150 (94,00%) | 145/150 (96,67%) | 142/150 (94,67%) |
| GPQA-Diamond (198) | 170/198 (85,86%) | 174/198 (87,88%) | 173/198 (87,37%) |
| MMLU-Pro (280) | 230/280 (82,14%) | 230/280 (82,14%) | 223/280 (79,64%) |
| STEM-922 combinado | 821/922 (89,05%) | 834/922 (90,46%) | 820/922 (88,94%) |

Rendimiento de servicio reportado para esta variante: 356,98 tok/s, TTFT de 0,074 s, 13,97 GiB/GPU en TP=2, con 20,48 GB de PLE en FP8 descargado a RAM de CPU.

## Requisitos de hardware

- VRAM estimada: aproximadamente 27,9 GiB en total con TP=2 (13,97 GiB por GPU) según el autor; requiere además 20,48 GB de RAM de CPU para el offload del PLE en FP8.
- GPU recomendadas: GPUs Blackwell (la model card cita NVIDIA B300, sm_103); según el autor cabe en una única GPU de estación de trabajo Blackwell de 32-48 GB.
- GPU de consumo: no se confirma compatibilidad con GPUs consumer (RTX 4090/5090); el requisito de soporte NVFP4 y Blackwell limita el despliegue a hardware reciente.
- Despliegue: validado con vllm/vllm-openai:qwen4 (imagen concreta con sha256:35f69816aef3); compatible con endpoints OpenAI. No se mencionan llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: 356,98 tok/s y TTFT de 0,074 s en la configuración de referencia del autor (B300, TP=2, concurrencia 256).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión / tamaño en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B-NVFP4 | 56,8B (safetensors) / 35B nominal | 1M | NVFP4, 46,86 GB | Apache-2.0 | Variante cuantizada de este análisis |
| Cyber-Frost-35B (BF16) | 35B nominal | 1M | BF16, 113,65 GB | Apache-2.0 | Maestro; 90,46% STEM-922 según autor |
| Cyber-Frost-35B-FP8 | 35B nominal | 1M | FP8, 60,96 GB | Apache-2.0 | 88,72% STEM-922 según autor |
| Qwen4-35B-A3B stock | 35B nominal (A3B) | 32K en la comparativa | BF16 | no disponible en la información | Base de referencia; 89,05% STEM-922 según la model card |

## Limitaciones y advertencias

- Los benchmarks y métricas de rendimiento proceden exclusivamente de la model card del autor y no se han verificado de forma independiente.
- El ajuste "derisked" y la reducción deliberada de rechazos (23,70% de rechazos en el conjunto del autor) pueden implicar menor cautela ante peticiones sensibles; requiere revisión y salvaguardas propias en producción.
- Modelo orientado a ciberseguridad ofensiva (red-team): su uso debe limitarse a entornos autorizados; no se detallan en la información disponible restricciones de uso adicionales más allá de la licencia Apache-2.0.
- Riesgo de alucinación inherente a los modelos generativos; no se reportan tasas de alucinación específicas.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingüe homogéneo.
- La cuantización NVFP4 introduce pérdida de precisión: en MMLU-Pro esta variante cae a 79,64% frente al 82,14% del BF16, y en AIME 2024 baja a 90,00% frente a 96,67%.
- El despliegue requiere hardware Blackwell y una imagen de vLLM concreta; el soporte en otros runtimes no está confirmado.
- La discrepancia entre el nombre "35B" y los 56,8B parámetros de safetensors debe tenerse en cuenta al planificar recursos.
- El offload del PLE a CPU añade 20,48 GB de RAM y puede afectar a la latencia en función del ancho de banda del sistema.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Modelo base BF16: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Variante FP8: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
