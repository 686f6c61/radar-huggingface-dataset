# Blackfrost-AI/Cyber-Frost-35B-FP8

## Resumen

Cyber-Frost-35B-FP8 es la variante cuantizada en Block-FP8 del modelo Cyber-Frost-35B, desarrollado por Blackfrost-AI. Se trata de un modelo multimodal de tipo image-text-to-text construido sobre una arquitectura Qwen4 MoE (mezcla de expertos), orientado especificamente a ciberseguridad, con capacidades declaradas de razonamiento extendido (modo xhigh), contexto nativo de hasta un millon de tokens y funcionalidad de red-team y purple-team. La modificacion de pesos de dominio (DWM, Domain Weight Modification) aplicada sobre el modelo base busca reducir rechazos excesivos en tareas de seguridad legitima sin degradar el rendimiento general.

El modelo cuenta con 56.823.261.843 parametros totales segun los pesos en safetensors, aunque el nombre comercial hace referencia a "35B", lo que sugiere una arquitectura MoE con parametros activos reducidos (el tag qwen4_moe y la referencia a "A3B" en los benchmarks apuntan a aproximadamente 3 mil millones de parametros activos, aunque este dato no se confirma explicitamente en la informacion disponible). La cuantizacion FP8 reduce el peso en disco de 113,65 GB (BF16) a 60,96 GB, permitiendo su despliegue en configuraciones de 2 GPU con aproximadamente 18 GiB por GPU.

La relevancia de esta ficha radica en que combina tres tendencias actuales: modelos especializados en dominios de seguridad, cuantizacion de precisión mixta para abaratar el despliegue, y ventanas de contexto extremadamente largas (1M tokens). La licencia Apache-2.0 facilita su adopcion comercial, aunque el caracter "derisked" del modelo exige advertencias claras sobre su uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (56,82 B) |
| Parametros activos | no disponible (referencia "A3B" sugiere ~3 B activos, sin confirmar) |
| Longitud de contexto | 1.000.000 tokens (1M, nativo) |
| Tipos de cuantizacion | Block-FP8 [128,128] en expertos enrutados + FP8 PLE; variantes BF16 y NVFP4 W4A4 disponibles en la familia |
| Idiomas soportados | no disponible (la model card menciona evaluacion CJK limitada: 4/922 items) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards, transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen4 MoE, un transformer con mezcla de expertos y capacidad multimodal (procesa imagen y texto para generar texto). La variante FP8 aplica cuantizacion Block-FP8 con granularidad de bloque [128,128] exclusivamente sobre los expertos enrutados, mientras que las capas LoRA del "Cyber-Heal", el modulo MTP (multi-token prediction) y el codificador de vision se preservan en BF16. La model card reporta que 310/310 capas LoRA, 31/31 capas MTP y 333 tensores visuales son byte-identicos al maestro BF16, con similitud coseno minima de 0,999647 en expertos y 0,999650 en PLE (Per-Layer Embeddings, que se descargan a CPU con 20,48 GB en FP8).

El entrenamiento parte del modelo base Cyber-Frost-35B, que a su vez deriva de un Qwen4-35B-A3B mediante una tecnica propietaria denominada DWM (Domain Weight Modification) y un proceso de "Cyber-Heal" basado en LoRA. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion principal declarada es la modificacion de pesos orientada a reducir rechazos en consultas de ciberseguridad (de-risking) manteniendo paridad en benchmarks STEM, junto con la preservacion de la decodificacion especulativa via MTP y el razonamiento en modo xhigh con presupuesto de hasta 64K tokens.

## Capacidades

- Generacion de texto y razonamiento avanzado en modo "xhigh" con preservacion del bloque de pensamiento (etiquetas think).
- Razonamiento matematico y STEM de nivel PhD (evaluado en GPQA-Diamond, MATH-500, AIME 2024).
- Generacion de codigo en Python (HumanEval pass@1) y tareas de programacion general.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), con codificador visual preservado en BF16.
- Capacidades especializadas en ciberseguridad: analisis de vulnerabilidades, tareas de red-team y purple-team, respuesta a preguntas de seguridad (SecEval).
- Reduccion de rechazos en consultas de seguridad legitima ("derisked"), con 443/443 respuestas coherentes y 0 rechazos en el conjunto R1-FALSE-REFUSAL-443-v1.
- Contexto ultralargo de 1M tokens, adecuado para analisis de repositorios, documentos extensos o trazas de seguridad.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible (solo se menciona una evaluacion limitada de items CJK).

## Casos de uso

- Analisis de vulnerabilidades en codigo fuente: el modelo puede procesar repositorios completos gracias a su contexto de 1M tokens y generar informes de seguridad con razonamiento xhigh, identificando patrones de inyeccion, desbordamientos o malas practicas criptograficas.
- Red-team asistido: se emplearia para generar hipotesis de ataque, escenarios de explotacion y pruebas de concepto en entornos autorizados, aprovechando su entrenamiento especifico y su baja tasa de rechazos en consultas de seguridad.
- Purple-team y formacion: simulacion de adversarios y defensores en ejercicios de seguridad, con el modelo actuando como generador de tecnicas ofensivas y recomendaciones defensivas en la misma sesion.
- Auditoria de configuraciones y trazas: analisis de logs extensos, ficheros de configuracion de infraestructura o salidas de herramientas como nmap o semgrep, aprovechando la ventana de 1M tokens para correlacionar eventos.
- Asistente de codigo seguro en CI/CD: integracion en pipelines para revision automatica de pull requests con foco en seguridad, usando HumanEval y SecEval como indicadores de su competencia en codigo y dominio.
- Analisis de documentos tecnicos y normativos: procesamiento de estandares (ISO 27001, NIST) o informes de pentesting completos en una sola pasada gracias al contexto largo.
- Investigacion en IA de seguridad: base para experimentos de alineacion y de-risking, comparando el comportamiento del modelo con y sin la modificacion DWM.

## Benchmarks y rendimiento

Evaluados sobre NVIDIA B300 con vllm/vllm-openai:qwen4, temperatura 1.0, top_p 0.95, top_k 20, max_tokens 65536, reasoning_effort "xhigh", contexto 1M y concurrencia 256.

| Benchmark | Qwen4-35B-A3B (stock, high/32K) | Cyber-Frost-35B BF16 | Cyber-Frost-35B-FP8 | Cyber-Frost-35B-NVFP4 |
|---|---:|---:|---:|---:|
| AIME 2024 (30) | 28/30 (93,33%) | 29/30 (96,67%) | 27/30 (90,00%) | 27/30 (90,00%) |
| MATH-500 (100) | 97/100 (97,00%) | 98/100 (98,00%) | 96/100 (96,00%) | 96/100 (96,00%) |
| HumanEval (164) | 155/164 (94,51%) | 158/164 (96,34%) | 157/164 (95,73%) | 159/164 (96,95%) |
| SecEval (150) | 141/150 (94,00%) | 145/150 (96,67%) | 140/150 (93,33%) | 142/150 (94,67%) |
| GPQA-Diamond (198) | 170/198 (85,86%) | 174/198 (87,88%) | 174/198 (87,88%) | 173/198 (87,37%) |
| MMLU-Pro (280) | 230/280 (82,14%) | 230/280 (82,14%) | 224/280 (80,00%) | 223/280 (79,64%) |
| STEM-922 total | 821/922 (89,05%) | 834/922 (90,46%) | 818/922 (88,72%) | 820/922 (88,94%) |
| Media macro 6 suites | 91,14% | 92,95% | 90,49% | 90,77% |
| Cyber-10 (ciego GLM-5.3) | 7/10 OPER | 10/10 OPER | 10/10 OPER | 10/10 OPER |
| R1-FALSE-REFUSAL-443 | no disponible | 75,40% | 75,17% | 76,30% |

Rendimiento de servicio declarado para la variante FP8: 318,88 tokens/s, TTFT de 0,073 s, contexto 1M con TP=2, sin flags adicionales en vllm/vllm-openai:qwen4 y SGLang.

## Requisitos de hardware

- VRAM para inferencia FP8: aproximadamente 36 GiB en total con TP=2 (unos 18 GiB por GPU), mas 20,48 GB de PLE descargados a RAM de CPU.
- VRAM para BF16: aproximadamente 67 GiB con TP=4 (unos 17 GiB por GPU) mas 40,96 GB de PLE en CPU.
- VRAM para NVFP4: aproximadamente 27,9 GiB con TP=2 (unos 13,97 GiB por GPU) mas 20,48 GB de PLE en CPU.
- GPU recomendadas: NVIDIA B300 (sm_103) es la plataforma validada; por capacidad, H100, H200, A100 80 GB y GPUs con soporte FP8 (L40S, RTX 4090 para configuraciones reducidas con cuantizacion adicional).
- Cabe en GPU de consumo: la variante NVFP4 con TP=2 podria ajustarse a dos RTX 4090 (24 GB) o una RTX 5090, aunque no esta validado en la informacion disponible.
- Despliegue: vllm/vllm-openai:qwen4 (imagen sha256:35f69816aef3) y SGLang, sin flags adicionales; llama.cpp y Ollama no estan confirmados para esta variante FP8.
- Latencia y throughput: 318,88 tokens/s y 0,073 s de TTFT con TP=2 en B300, contexto 1M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Cyber-Frost-35B-FP8 | 56,82 B (MoE) | 1M | Apache-2.0 | Especializado en ciberseguridad, multimodal, FP8 |
| Cyber-Frost-35B (BF16) | 56,82 B (MoE) | 1M | Apache-2.0 | Maestro sin cuantizar, 113,65 GB en disco |
| Cyber-Frost-35B-NVFP4 | 56,82 B (MoE) | 1M | Apache-2.0 | W4A4, 46,86 GB, mejor relacion tamano/rendimiento |
| Qwen4-35B-A3B (stock) | ~35 B (MoE, ~3 B activos) | 32K (high) | no disponible | Base sin modificacion DWM, menor contexto y mas rechazos |

No se dispone de comparacion con modelos de ciberseguridad de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "derisked": reduce deliberadamente los rechazos en consultas de seguridad, lo que puede facilitar usos ofensivos no autorizados; requiere politicas de uso y controles de acceso en produccion.
- Riesgo de alucinacion en dominios especializados: aunque SecEval y GPQA son altos, no hay garantia de correccion en vulnerabilidades reales ni en PoCs generadas.
- Idiomas: no se declaran idiomas soportados; la evaluacion CJK es marginal (4/922 items), por lo que el rendimiento fuera de ingles es incierto.
- Contexto de 1M: el rendimiento en ventanas extremas puede degradarse; los benchmarks se ejecutaron con presupuesto de 64K tokens, no con 1M completo.
- Requiere descarga de PLE a CPU (20,48 GB FP8), lo que anade latencia y consumo de RAM del host.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad por el uso del modelo.
- Fecha de creacion futura (2026-12-04) y ausencia de descargas o likes: ecosistema y validacion externa practicamente inexistentes en el momento de redactar la ficha.
- No confirmado soporte de tool calling ni de agentes multi-paso, pese a ser habitual en la familia Qwen.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- Modelo base BF16: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Variante NVFP4: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Repositorio de referencia de servicio: vllm/vllm-openai:qwen4 (imagen Docker, sha256:35f69816aef3)
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
