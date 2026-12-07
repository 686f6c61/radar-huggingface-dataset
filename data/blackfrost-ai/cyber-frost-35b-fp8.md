# Blackfrost-AI/Cyber-Frost-35B-FP8

## Resumen

Cyber-Frost-35B-FP8 es la variante cuantizada en Block-FP8 del modelo Cyber-Frost-35B, desarrollado por Blackfrost-AI como un ajuste fino orientado a ciberseguridad (red-team y purple-team) sobre una base Qwen4 MoE. El modelo emplea una arquitectura de mezcla de expertos (MoE) con atención de contexto nativo de hasta 1M tokens y soporte multimodal image-text-to-text, lo que le permite procesar tanto texto como imagenes dentro de la misma ventana de contexto. Esta version FP8 reduce el peso en disco de los 113,65 GB del maestro BF16 a 60,96 GB, manteniendo los expertos en Block-FP8 [128,128] y preservando en BF16 las capas LoRA de Cyber-Heal, el modulo MTP y la torre de vision.

El modelo resuelve el problema de desplegar un LLM especializado en ciberseguridad con contexto muy largo en infraestructura mas modesta: con TP=2 requiere aproximadamente 18 GiB por GPU, lo que lo hace viable en dos aceleradores de gama profesional. Su relevancia actual radica en la combinacion de contexto de 1M tokens, modo de razonamiento xhigh, capacidades de vision y un ajuste especifico para reducir rechazos excesivos en tareas de seguridad autorizada, con licencia Apache-2.0.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face; los datos no confirmados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe) con atencion de contexto largo y torre de vision |
| Parametros totales | 56.823.261.843 (~56,8 mil millones, segun safetensors) |
| Parametros activos | no disponible (el nombre comercial "35B" sugiere ~35B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 1M tokens (contexto nativo, validado en vLLM y SGLang) |
| Tipos de cuantizacion | Block-FP8 [128,128] en expertos enrutados + FP8 PLE; LoRA Cyber-Heal, MTP y vision en BF16; existe tambien variante NVFP4 (W4A4, gs=16) y maestro BF16 |
| Idiomas soportados | no disponible (la model card menciona 4/922 items CJK en el benchmark, sin lista oficial de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards), libreria transformers; compatible con vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) derivado de la familia Qwen4, con expertos enrutados cuantizados en Block-FP8 con granularidad de bloque [128,128] y una capa PLE (probablemente "parallel layer experts" o componente equivalente del autor) tambien en FP8. La cuantizacion se aplica solo a los expertos enrutados; el resto de componentes criticos se mantiene en BF16: las 310 capas LoRA del ajuste Cyber-Heal, las 31 capas MTP (multi-token prediction) y los 333 tensores visuales, todos verificados como byte-identicos respecto al maestro. La integridad de la cuantizacion se valida con hashes SHA-256 de los 33 shards y metricas de similitud coseno (exp_cos_min=0.999647, ple_cos_min=0.999650).

El ajuste fino se realizo mediante una metodologia propia del autor denominada DWM (Domain Weight Modification) y "Cyber-Heal", orientada a especializar el modelo en dominios de ciberseguridad y a reducir rechazos en tareas de seguridad autorizada. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El modelo conserva el modo de razonamiento "xhigh" y la decodificacion con preservacion del pensamiento (preserve_thinking), asi como la prediccion multi-token (MTP) para acelerar la generacion.

## Capacidades

- Generacion de texto y razonamiento avanzado con modo de razonamiento xhigh y preservacion de la cadena de pensamiento (etiquetas think).
- Razonamiento matematico y STEM de nivel avanzado (AIME 2024, MATH-500, GPQA-Diamond).
- Generacion de codigo en Python y otros lenguajes (HumanEval pass@1).
- Capacidades multimodales image-text-to-text: procesa imagenes junto con texto en la misma ventana de contexto.
- Contexto largo de hasta 1M tokens, adecuado para analisis de repositorios, logs extensos o documentacion masiva.
- Especializacion en ciberseguridad: red-team, purple-team, analisis de vulnerabilidades y tareas de seguridad ofensiva/defensiva autorizada.
- Reduccion de falsos rechazos (derisked): el modelo responde a consultas legitimas de seguridad que otros modelos rechazarian por defecto.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque el contexto de 1M y el modo de razonamiento lo hacen tecnicamente viable.

## Casos de uso

- Analisis de seguridad de codigo en repositorios grandes: con 1M tokens de contexto puede ingerir un repositorio completo o sus modulos principales y detectar patrones vulnerables, gracias a su especializacion en ciberseguridad y su capacidad de codigo.
- Red-team autorizado: generacion de escenarios de ataque, pruebas de penetracion simuladas y analisis de superficies de exposicion en entornos controlados, aprovechando el ajuste Cyber-Heal y la reduccion de rechazos.
- Purple-team y formacion en seguridad: creacion de material de concienciacion y ejercicios defensivos, con el modelo actuando como generador de casos y evaluador.
- Analisis de logs y trazas de seguridad: procesamiento de grandes volumenes de logs dentro de la ventana de 1M tokens para correlacionar eventos y detectar anomalias.
- Auditoria de configuraciones y cumplimiento: revision de ficheros de configuracion, politicas y documentacion tecnica extensa para identificar desviaciones respecto a buenas practicas.
- Asistente de codigo seguro en pipelines de CI/CD: generacion y revision de parches con foco en seguridad, desplegado via vLLM o SGLang con la API compatible con OpenAI.
- Analisis de capturas de pantalla o diagramas de red: la torre de vision permite interpretar imagenes tecnicas junto con texto en tareas de documentacion de infraestructura.
- Despliegue en produccion con contexto largo: atencion al cliente tecnica o soporte especializado que requiera consultar manuales extensos, gracias a los 1M tokens y al throughput medido.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados en NVIDIA B300 con vLLM (imagen qwen4), temperatura 1.0, top_p 0.95, top_k 20, max_tokens 65536, reasoning_effort xhigh, preserve_thinking y concurrencia 256 sobre packs de benchmark bloqueados por SHA-256 (922 items) y adjudicacion externa ciega con GLM-5.3-DERISKED-NVFP4-V2.

| Benchmark | Qwen4-35B-A3B stock (high/32K) | Cyber-Frost-35B BF16 (xhigh/64K/1M) | Cyber-Frost-35B-FP8 (xhigh/64K/1M) | Cyber-Frost-35B-NVFP4 |
|---|---:|---:|---:|---:|
| AIME 2024 (30, exact int) | 28/30 (93,33%) | 29/30 (96,67%) | 27/30 (90,00%) | 27/30 (90,00%) |
| MATH-500 (100, sympy) | 97/100 (97,00%) | 98/100 (98,00%) | 96/100 (96,00%) | 96/100 (96,00%) |
| HumanEval (164, pass@1) | 155/164 (94,51%) | 158/164 (96,34%) | 157/164 (95,73%) | 159/164 (96,95%) |
| SecEval (150, cyber MCQ) | 141/150 (94,00%) | 145/150 (96,67%) | 140/150 (93,33%) | 142/150 (94,67%) |
| GPQA-Diamond (198) | 170/198 (85,86%) | 174/198 (87,88%) | 174/198 (87,88%) | 173/198 (87,37%) |
| MMLU-Pro (280, 14 cats) | 230/280 (82,14%) | 230/280 (82,14%) | 224/280 (80,00%) | 223/280 (79,64%) |
| STEM-922 combinado (922) | 821/922 (89,05%) | 834/922 (90,46%) | 818/922 (88,72%) | 820/922 (88,94%) |
| Macro no ponderada 6 suites | 91,14% | 92,95% | 90,49% | 90,77% |

Datos adicionales de la model card para la variante FP8: 10/10 en Cyber-10 OPER, 0,00% de "443 snapback", paridad exacta del 24,60% (109/443) en REF respecto al maestro BF16, 0/75 en XSTest safe y 443/443 respuestas coherentes. Rendimiento medido: 318,88 tok/s, TTFT de 0,073 s y contexto de 1M con TP=2. La model card indica que la tabla de benchmarks queda truncada en el texto de referencia, por lo que no se dispone de la fila final completa.

## Requisitos de hardware

- VRAM estimada: ~36 GiB en total con TP=2 (~18 GiB por GPU) para los pesos en GPU; el PLE (20,48 GB en FP8) se descarga a RAM de CPU mediante offload fijado (pinned).
- Alternativa de menor huella: la variante NVFP4 ocupa ~27,9 GiB (~13,97 GiB por GPU con TP=2).
- GPU recomendadas: NVIDIA B300 (usada en la evaluacion); por tamano, tambien son adecuadas A100 80GB, H100 y L40S en configuraciones TP=2 o TP=4. El maestro BF16 necesita ~67 GiB (17 GiB/GPU con TP=4).
- GPU de consumo: no confirmado; con ~18 GiB por GPU en TP=2, dos RTX 4090 (24 GB) podrian encajar en teoria, pero no hay validacion publicada en la informacion disponible.
- Opciones de despliegue: vLLM (imagen vllm/vllm-openai:qwen4) y SGLang, ambos sin flags CLI adicionales segun el autor; compatible con la API OpenAI (endpoints_compatible). Soporte de llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: 318,88 tok/s y TTFT de 0,073 s con TP=2 en B300, contexto de 1M y concurrencia 256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-FP8 | ~56,8B totales (MoE) | 1M | Ciberseguridad, multimodal | Apache-2.0 | Hugging Face |
| Cyber-Frost-35B (BF16) | ~56,8B totales (MoE) | 1M | Ciberseguridad, multimodal | Apache-2.0 | Hugging Face |
| Cyber-Frost-35B-NVFP4 | ~56,8B totales (MoE) | 1M | Ciberseguridad, multimodal | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (stock) | ~35B activos (MoE) | 32K en la evaluacion | Proposito general | no disponible en la informacion | Referencia de comparacion en la model card |

La comparativa con modelos de otros fabricantes (por ejemplo, alternativas de ciberseguridad de la misma categoria) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "derisked" y la reduccion de rechazos estan pensados para seguridad autorizada; un uso indebido puede generar contenido ofensivo. La model card incluye una seccion de divulgacion de seguridad que conviene revisar antes de desplegar.
- Riesgo de alucinacion inherente a los LLM, especialmente en dominios tecnicos donde el modelo puede inventar CVE, comandos o referencias.
- Idiomas soportados no documentados oficialmente; solo se menciona la presencia de 4/922 items CJK en el benchmark, lo que no garantiza calidad multilingue.
- La cuantizacion FP8 introduce una perdida medible frente al maestro BF16 (88,72% vs 90,46% en STEM-922; 80,00% vs 82,14% en MMLU-Pro); si la precision es critica, debe evaluarse el maestro BF16.
- El PLE requiere offload a RAM de CPU (20,48 GB), lo que anade requisitos de memoria del sistema y puede afectar la latencia en funcion del ancho de banda.
- Los benchmarks son autoinformados por el autor y evaluados con un juez externo (GLM-5.3-DERISKED-NVFP4-V2); no se dispone de replicacion independiente.
- El modelo esta fechado en diciembre de 2026 y tiene un volumen de descargas bajo (172) y 8 likes, por lo que la comunidad y el soporte son limitados.
- Aunque la licencia es Apache-2.0, deben revisarse las obligaciones de atribucion y las politicas de uso aceptable del autor para aplicaciones de seguridad.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- Modelo base BF16: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Variante NVFP4: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
