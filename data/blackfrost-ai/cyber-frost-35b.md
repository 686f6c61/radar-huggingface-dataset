# Blackfrost-AI/Cyber-Frost-35B

## Resumen

Cyber-Frost-35B es un ajuste fino (finetune) del modelo Qwen4-35B-A3B desarrollado por Blackfrost-AI, orientado a tareas de ciberseguridad ofensiva y defensiva (red-team y purple-team) con un enfoque declarado de "derisking" mediante modificacion de pesos por dominio (DWM). Se distribuye como un modelo multimodal image-text-to-text con arquitectura MoE de 35B parametros totales y 3B activos, contexto nativo de 1.048.576 tokens y capacidad de razonamiento extendido (modo "xhigh" con presupuesto de hasta 64K tokens).

El modelo parte de la base Qwen4-35B-A3B y aplica una fusion de 310 adaptadores LoRA sobre los pesos en BF16, preservando de forma byte a byte los tensores de vision (333), los de prediccion multi-token MTP (31) y los PLE (137). Se publica en tres variantes de precision: BF16 maestro, FP8 con cuantizacion por bloques [128,128] y NVFP4 W4A4 con group size 16, todas bajo licencia Apache-2.0.

Su relevancia actual radica en que combina una ventana de contexto de un millon de tokens con capacidades de razonamiento y vision en un modelo abierto, lo que lo hace util para analisis de grandes volumenes de artefactos (logs, trazas, codigo) en flujos de seguridad, aunque su naturaleza de modelo ajustado para ciberseguridad exige cautela en el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) derivado de Qwen4-35B-A3B, con vision y prediccion multi-token (MTP) |
| Parametros totales | 56.823.261.843 (segun safetensors); el autor declara 35B totales / 3B activos |
| Parametros activos | 3B (aproximado, segun model card) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | BF16 nativo, FP8 block [128,128] en expertos + FP8 PLE, NVFP4 W4A4 gs=16 + FP8 PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); 33 shards en BF16, 33 en FP8, 11 en NVFP4 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con aproximadamente 35B parametros totales y 3B activos por token, e incorpora componentes de vision (image-text-to-text) y de prediccion multi-token (MTP) para decodificacion especulativa. El ajuste se realizo mediante la tecnica que el autor denomina DWM (Domain Weight Modification): fusion de 310 LoRA sobre los pesos base en BF16, con verificacion de ortogonalidad maxima de 4,37e-17 y comprobacion SHA-256 de los 33 shards. Los tensores de vision, MTP y PLE se mantienen identicos byte a byte respecto al modelo base.

El autor describe el proceso como "Zero-Gemini xhigh cyber-heal", sin detallar la composicion exacta del dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO. En diciembre de 2026 se actualizaron los 31 tensores `mtp.*` a la version upstream de Qwen4-35B-A3B (commit e45bb95) para mejorar la aceptacion de tokens draft en decodificacion especulativa, manteniendo intactos el resto de pesos.

## Capacidades

- Generacion de texto y razonamiento extendido con modo "xhigh" y presupuesto de hasta 64K tokens de pensamiento.
- Razonamiento matematico (AIME, MATH-500) y resolucion de problemas STEM de nivel doctorado (GPQA-Diamond).
- Generacion de codigo en Python con evaluacion pass@1 (HumanEval).
- Vision: procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Conocimiento y razonamiento en ciberseguridad (evaluado en SecEval y en el conjunto propio Cyber-10).
- Soporte declarado de tool calling y parsers de razonamiento en vLLM (qwen4 reasoning + tool parsers).
- Contexto largo de hasta 1M tokens para analisis de documentos extensos.
- Capacidad de reduccion de rechazos ante consultas de seguridad (conjunto R1-FALSE-REFUSAL-443).
- Decodificacion especulativa mediante tensores MTP actualizados.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de trazas y logs de seguridad: con 1M tokens de contexto, el modelo puede ingerir volcados completos de logs, alertas SIEM y artefactos forenses en una sola pasada para correlacionar eventos y detectar patrones de intrusion.
- Red-team asistido: genera y razona sobre tecnicas de ataque, vectores y escenarios de prueba en entornos autorizados, apoyandose en su ajuste especifico en ciberseguridad y su capacidad de razonamiento extendido.
- Purple-team y formacion: produce explicaciones detalladas de tecnicas ofensivas y defensivas para ejercicios internos y programas de concienciacion, con contexto suficiente para incluir politicas y procedimientos completos.
- Revision de codigo con foco en seguridad: evalua repositorios o fragmentos extensos (gracias al contexto de 1M tokens) buscando vulnerabilidades, apoyandose en su rendimiento en HumanEval y en conocimiento de patrones de explotacion.
- Analisis de documentos tecnicos y normativos: procesa normativas, informes de auditoria y documentacion de cumplimiento de gran volumen para extraer requisitos y mapearlos a controles.
- Automatizacion de triaje de incidentes: integrado via vLLM con tool calling, puede clasificar alertas, resumir evidencias y proponer pasos de contencion en pipelines automatizados.
- Evaluacion de riesgos de modelos: su conjunto de pruebas de rechazo (443) y su comportamiento calibrado lo hacen util para estudiar falsos rechazos y sesgos de seguridad en asistentes.

## Benchmarks y rendimiento

Resultados declarados por el autor, evaluados en NVIDIA B300 con vLLM, temperatura 1.0, top_p 0.95, top_k 20, max_tokens 65536, reasoning_effort "xhigh" y concurrencia 256.

| Benchmark | Qwen4-35B-A3B base (high/32K) | Cyber-Frost-35B BF16 | FP8 | NVFP4 |
|---|---:|---:|---:|---:|
| AIME 2024 (30) | 28/30 (93,33%) | 29/30 (96,67%) | 27/30 (90,00%) | 27/30 (90,00%) |
| MATH-500 (100) | 97/100 (97,00%) | 98/100 (98,00%) | 96/100 (96,00%) | 96/100 (96,00%) |
| HumanEval (164) | 155/164 (94,51%) | 158/164 (96,34%) | 157/164 (95,73%) | 159/164 (96,95%) |
| SecEval (150) | 141/150 (94,00%) | 145/150 (96,67%) | 140/150 (93,33%) | 142/150 (94,67%) |
| GPQA-Diamond (198) | 170/198 (85,86%) | 174/198 (87,88%) | 174/198 (87,88%) | 173/198 (87,37%) |
| MMLU-Pro (280) | 230/280 (82,14%) | 230/280 (82,14%) | no disponible | no disponible |

El autor declara ademas 90,46% en el agregado STEM-922 (834/922), 10/10 en Cyber-10 y 75,40% en el conjunto de no rechazo de 443 items. Estos resultados proceden de la model card y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM para BF16: aproximadamente 67 GiB en total (unos 17 GiB por GPU con TP=4); requiere offload de PLE a CPU (40,96 GB en BF16).
- VRAM para FP8: aproximadamente 36 GiB (18 GiB por GPU con TP=2); offload de PLE de 20,48 GB.
- VRAM para NVFP4: aproximadamente 27,9 GiB (13,97 GiB por GPU con TP=2); offload de PLE de 20,48 GB.
- GPU recomendadas: NVIDIA B300 (sm_103) validada por el autor; por tamano, A100 80GB o H100 en configuraciones multi-GPU son adecuadas para BF16 y FP8.
- GPU de consumo: la variante NVFP4 con TP=2 y offload de PLE podria caber en dos GPU de consumo de gama alta, aunque no esta validado por el autor; en una sola GPU consumer es poco probable por el offload requerido.
- Despliegue: vLLM (imagen vllm/vllm-openai:qwen4, con parsers de razonamiento y tool calling), transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Rendimiento declarado: 332,7 tokens/s con TP=4 sobre la configuracion validada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Cyber-Frost-35B | 35B totales / 3B activos | 1M | Apache-2.0 | Ajuste de ciberseguridad con vision y MTP; benchmarks declarados por el autor |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M (segun model card) | Apache-2.0 | Modelo base sin ajuste de dominio; referencia directa en los benchmarks |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente de la model card del autor; no hay verificacion independiente y el conjunto "STEM-922", "Cyber-10" y "R1-FALSE-REFUSAL-443" son de elaboracion propia.
- El ajuste esta orientado a reducir rechazos en consultas de ciberseguridad, lo que puede aumentar el riesgo de generar contenido ofensivo o peligroso si se usa sin controles; el autor lo presenta como "derisked" pero no detalla el proceso de mitigacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en dominios tecnicos especializados y con contextos muy largos.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue.
- El offload de PLE a CPU (20-41 GB) anade latencia y complejidad al despliegue.
- La discrepancia entre los 56.823.261.843 parametros de safetensors y los 35B declarados en la model card debe tenerse en cuenta al planificar recursos.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal del uso en ciberseguridad ofensiva recae en el desplegador.
- No se documenta la composicion del dataset de entrenamiento ni posibles sesgos introducidos por los LoRA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Variante FP8: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- Variante NVFP4: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de despliegue vLLM: vllm/vllm-openai:qwen4 (sha256:35f69816aef3)
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada
