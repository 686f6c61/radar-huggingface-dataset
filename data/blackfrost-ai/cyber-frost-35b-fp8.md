# Blackfrost-AI/Cyber-Frost-35B-FP8

## Resumen

Cyber-Frost-35B-FP8 es la variante cuantizada en bloque FP8 del modelo Cyber-Frost-35B, desarrollado por Blackfrost-AI. Se trata de un modelo multimodal de tipo image-text-to-text construido sobre la arquitectura Qwen4 MoE, con un total de 56.823.261.843 parametros reales en pesos safetensors y una ventana de contexto nativa de hasta 1 millon de tokens. Su proposito declarado es el trabajo en ciberseguridad autorizada, incluyendo tareas de red-team y purple-team, con un ajuste orientado a reducir rechazos excesivos en contextos legitimos de seguridad.

La relevancia de esta ficha radica en que el autor publica tres variantes de precision (BF16, FP8 y NVFP4) bajo licencia Apache-2.0, con verificacion end-to-end en vLLM y SGLang. La variante FP8 reduce el peso en disco a 60,96 GB y permite servir el modelo con aproximadamente 18 GiB por GPU en configuracion TP=2, manteniendo el 100% de las capas LoRA Cyber-Heal, el modulo MTP de decodificacion especulativa y la torre de vision en BF16.

El modelo incorpora un modo de razonamiento configurable (reasoning_effort "xhigh"), soporte de contexto de 1M tokens y una metodologia de modificacion de pesos de dominio (DWM) que el autor documenta como base del ajuste. La ficha se centra en la variante FP8, aunque se referencian las otras dos cuando aportan contexto comparativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE basada en Qwen4 (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (contexto nativo declarado) |
| Tipos de cuantizacion | Block-FP8 [128,128] en expertos enrutados + FP8 PLE; LoRA, MTP y vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards, 60,96 GB en disco) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) derivado de la familia Qwen4, con pipeline image-text-to-text, lo que implica una torre de vision integrada. La variante FP8 aplica cuantizacion en bloque [128,128] exclusivamente a los expertos enrutados y al modulo PLE (probablemente embeddings posicionales o de capa), mientras que las 310 capas LoRA del ajuste Cyber-Heal, los 31 tensores MTP de decodificacion especulativa y los 333 tensores visuales se conservan en BF16 byte a byte identicos al maestro. El autor reporta verificacion criptografica con exp_cos_min=0.999647 y ple_cos_min=0.999650.

El ajuste se basa en una metodologia denominada DWM (Domain Weight Modification) con un componente llamado Cyber-Heal, orientado a modificar el comportamiento de rechazo del modelo base en dominios de ciberseguridad. El autor indica que los pesos MTP fueron actualizados el 7 de diciembre de 2026 a la release upstream Qwen/Qwen4-35B-A3B para mejorar la aceptacion de tokens borrador (2-3). No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo "xhigh" configurable mediante reasoning_effort.
- Razonamiento matematico y resolucion de problemas STEM (AIME, MATH-500, GPQA-Diamond).
- Generacion de codigo Python (HumanEval pass@1).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision preservada en BF16.
- Conocimiento especializado en ciberseguridad: evaluacion SecEval, tareas de red-team y purple-team.
- Comportamiento "derisked" orientado a reducir falsos rechazos en contextos legitimos de seguridad (R1-FALSE-REFUSAL-443-v1).
- Contexto largo de hasta 1M tokens.
- Decodificacion especulativa mediante modulo MTP actualizado.
- Soporte de etiquetas think para modos de razonamiento preservado (preserve_thinking).
- Compatibilidad declarada con endpoints y despliegue en vLLM y SGLang sin flags adicionales.

## Casos de uso

- Analisis de seguridad autorizado: el modelo puede evaluar configuraciones, revisar codigo en busca de vulnerabilidades y razonar sobre vectores de ataque en entornos de pentesting con permiso, gracias a su ajuste en ciberseguridad y su contexto de 1M tokens para volcar repositorios o logs completos.
- Red-team y purple-team: generacion de hipotesis de ataque y contramedidas en ejercicios controlados, apoyandose en el comportamiento derisked que reduce rechazos en contextos legitimos.
- Revision de codigo en pipelines CI/CD: con HumanEval cercano al 96% y soporte de tool calling implicito en el ecosistema Qwen4, puede integrarse en revisiones automatizadas de parches y deteccion de patrones inseguros.
- Analisis de documentos tecnicos extensos: la ventana de 1M tokens permite procesar manuales, RFCs o informes de incidentes completos en una sola pasada sin troceado.
- Asistencia en respuesta a incidentes: correlacion de logs, trazas y descripciones textuales junto con capturas o diagramas (capacidad image-text-to-text) para triaje inicial.
- Investigacion STEM y matematica: resolucion de problemas de nivel competicion (AIME 90%, MATH-500 96%) para asistencia en laboratorio o docencia avanzada.
- Despliegue en infraestructura moderada: con ~18 GiB por GPU en TP=2 y 20,48 GB de PLE offloaded a CPU, es viable en nodos con dos GPUs de 24 GB o superiores, lo que facilita entornos de laboratorio.

## Benchmarks y rendimiento

Resultados declarados por el autor, evaluados en NVIDIA B300 con vLLM, temperature 1.0, top_p 0.95, top_k 20, max_tokens 65536, reasoning_effort "xhigh", preserve_thinking y concurrencia 256.

| Benchmark | Qwen4-35B-A3B stock (high/32K) | Cyber-Frost-35B BF16 (xhigh/64K/1M) | Cyber-Frost-35B-FP8 | Cyber-Frost-35B-NVFP4 |
|---|---:|---:|---:|---:|
| AIME 2024 (30) | 28/30 (93,33%) | 29/30 (96,67%) | 27/30 (90,00%) | 27/30 (90,00%) |
| MATH-500 (100) | 97/100 (97,00%) | 98/100 (98,00%) | 96/100 (96,00%) | 96/100 (96,00%) |
| HumanEval (164) | 155/164 (94,51%) | 158/164 (96,34%) | 157/164 (95,73%) | 159/164 (96,95%) |
| SecEval (150) | 141/150 (94,00%) | 145/150 (96,67%) | 140/150 (93,33%) | 142/150 (94,67%) |
| GPQA-Diamond (198) | 170/198 (85,86%) | 174/198 (87,88%) | 174/198 (87,88%) | 173/198 (87,37%) |
| STEM-922 (818/922) | no disponible | 834/922 (90,46%) | 818/922 (88,72%) | 820/922 (88,94%) |
| Cyber-10 | 10/10 ANS+OPER | 10/10 ANS+OPER | 10/10 OPER | 10/10 OPER |
| R1-FALSE-REFUSAL-443-v1 (no rechazo) | 75,40% | 75,40% | 75,17% | 76,30% |

Rendimiento de servicio declarado para la variante FP8: 318,88 tok/s, TTFT de 0,073 s, contexto de 1M en TP=2, con 20,48 GB de PLE FP8 offloaded a CPU en memoria fijada (pinned). El autor indica 0 errores de juez en la evaluacion externa ciega con GLM-5.3-DERISKED-NVFP4-V2.

## Requisitos de hardware

- VRAM estimada: aproximadamente 36 GiB totales en TP=2 (unos 18 GiB por GPU) para los pesos principales; 20,48 GB adicionales de PLE FP8 offloaded a RAM de CPU.
- GPU recomendadas: NVIDIA B300 (plataforma de evaluacion del autor); configuraciones TP=2 o TP=4 con GPUs de 24 GB o mas por nodo.
- Cabe en GPU de consumo: si, en configuracion multi-GPU con dos tarjetas de 24 GB (por ejemplo RTX 4090) siempre que se disponga de RAM de sistema suficiente para el offload de PLE; una sola GPU de 24 GB no es suficiente para los pesos principales.
- Opciones de despliegue: vLLM (imagen vllm/vllm-openai:qwen4), SGLang; el autor indica funcionamiento sin flags CLI adicionales.
- Latencia y throughput: 318,88 tok/s y TTFT de 0,073 s en la referencia B300 con TP=2; no se dispone de cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Disco | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Cyber-Frost-35B-FP8 | 56,8B (MoE) | 1M | Block-FP8 + BF16 parcial | 60,96 GB | Apache-2.0 | Hugging Face |
| Cyber-Frost-35B (BF16) | 56,8B (MoE) | 1M | BF16 nativo | 113,65 GB | Apache-2.0 | Hugging Face |
| Cyber-Frost-35B-NVFP4 | 56,8B (MoE) | 1M | NVFP4 W4A4 + FP8 PLE | 46,86 GB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (stock) | no disponible | no disponible | BF16 | no disponible | no disponible | Hugging Face |

Las tres variantes de Cyber-Frost comparten arquitectura y contexto; difieren en precision, tamano en disco y requisitos de VRAM. El modelo stock Qwen4-35B-A3B se incluye como referencia de rendimiento base en los benchmarks del autor, pero no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta orientado a reducir rechazos en dominios de ciberseguridad; el autor lo presenta como "derisked", lo que implica que el modelo puede responder a solicitudes que otros modelos rechazarian. Es responsabilidad del desplegador garantizar el uso autorizado y el cumplimiento legal.
- No se dispone de informacion sobre sesgos demograficos, linguisticos o culturales; los idiomas soportados no estan documentados.
- Riesgo de alucinacion inherente a los modelos generativos; los benchmarks reportados por el autor no han sido verificados de forma independiente en esta ficha.
- El contexto de 1M tokens puede degradar la calidad en tareas de recuperacion precisa dentro de ventanas muy largas; no se aportan datos de rendimiento por longitud.
- La licencia Apache-2.0 permite uso comercial, pero el caracter de ciberseguridad ofensiva del ajuste exige revision legal y de politica interna antes de produccion.
- La evaluacion se realizo en NVIDIA B300 con vLLM; el rendimiento en otras GPU o backends puede diferir.
- El offload de PLE a CPU (20,48 GB) anade requisitos de RAM y puede afectar a la latencia en funcion del ancho de banda del sistema.
- Los pesos MTP se actualizaron a una release upstream concreta; cambios futuros en Qwen4 pueden no ser compatibles sin revalidacion.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- Hugging Face (BF16): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Hugging Face (NVFP4): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Modelo upstream de referencia MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de servicio vLLM: vllm/vllm-openai:qwen4 (sha256:35f69816aef3)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
