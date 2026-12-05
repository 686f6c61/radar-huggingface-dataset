# Cheblan/Qwen4-35B-A3B-faf

## Resumen

Qwen4-35B-A3B-faf es una distribucion pre-cuantizada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Cheblan bajo el identificador Cheblan/Qwen4-35B-A3B-faf. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado originalmente por el equipo Qwen y adaptado aqui mediante una cuantizacion GPTQ calibrada con ActOrder en formato binario propio `.faf`.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una compilacion de inferencia optimizada para hardware AMD Strix Halo (GPU integrada gfx1151, arquitectura RDNA 3.5, memoria unificada LPDDR5X-8533 de 128 GB) mediante el motor de inferencia fastasfuck, tambien desarrollado por el mismo autor. El objetivo declarado es ofrecer un despliegue de produccion con cuantizacion mixta q5g64/q6g64/q8g64 que reduzca la divergencia KL respecto a BF16 en un 12 % frente a la cuantizacion RTN, manteniendo velocidades de hasta 97,7 tok/s en un solo slot y 157,9 tok/s agregados en cuatro slots concurrentes.

El modelo base emplea una arquitectura hibrida de 40 capas (30 capas GDN y 10 capas QSA), 256 expertos enrutados con top-8 mas un experto compartido, contexto nativo de 1 millon de tokens y soporte multimodal image-text-to-text. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas (30 GDN + 10 QSA), 256 expertos enrutados top-8 + 1 experto compartido, MTP (multi-token prediction) |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.000.000 tokens (contexto nativo declarado) |
| Tipos de cuantizacion | GPTQ ActOrder q5g64 (expertos enrutados gu/down), RTN q5g64 (gdn_in), RTN q6g64 (gdn_out, attn_qkv), RTN q8g64 (sh_gu, sh_down, attn_o, hc_down, hc_up, ple_kv, lm_head, mtp_fc), embed en bf16 |
| Idiomas soportados | No disponible (la model card no detalla la lista; el corpus de calibracion incluye dominios en ingles, ruso y multilingue CJK) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.faf` (formato binario propietario del motor fastasfuck, `weights.faf` de 25.858.129.920 B / 24,08 GiB); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B presenta una arquitectura MoE hibrida con 40 capas: 30 capas GDN (probablemente Gated DeltaNet u operador de atencion lineal equivalente) y 10 capas QSA (atencion con compuerta). Cada capa MoE contiene 256 expertos enrutados con activacion top-8 mas un experto compartido, lo que resulta en aproximadamente 3.000 millones de parametros activos por token sobre un total de 35.000 millones. Incluye una capa MTP (`mtp.layers.0`) para decodificacion especulativa nativa y soporta entrada image-text-to-text, lo que indica un codificador visual integrado.

Sobre el entrenamiento del modelo base no se proporciona informacion en la model card (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card si detalla el proceso de cuantizacion: se calibraron los 256 expertos enrutados con GPTQ ActOrder de rango completo sobre 258.048 tokens (168 lotes de 1536 tokens) distribuidos en 8 dominios (code_swebench, agentic_think_tools, math_stem, en_prose_wiki, russian, fiction_dialogue, multilingual_cjk, raw_structured), con acumulacion de Hessianas en FP64 estricto (`.double()`, damp = 0.05) y Cholesky en CPU. Para `exp_down` se aplico shrinkage Empirical Bayes normalizado combinando la covarianza SwiGLU por token de cada experto con la covarianza media del bloque de capa (tau = 384,0). El layout `static_groups=True` mantiene rejillas de cuantizacion contiguas sin `g_idx`, evitando sobrecoste de gather en tiempo de ejecucion. El resultado es una reduccion del 12,0 % en divergencia KL retenida frente a RTN (0,040585 → 0,035700).

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1 millon de tokens.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), lo que sugiere capacidades de vision-lenguaje.
- Razonamiento agentico: la model card incluye el tag `agentic` y el corpus de calibracion contiene un dominio `agentic_think_tools`, lo que indica soporte para uso con herramientas y planificacion multi-paso.
- Decodificacion especulativa nativa mediante MTP (multi-token prediction) y drafting n-gram con PLE en q8.
- Capacidades multilingues parciales: el corpus de calibracion cubre ingles, ruso y lenguas CJK, aunque no se detalla la lista oficial de idiomas del modelo base.
- Generacion de codigo y matematicas: los dominios de calibracion incluyen code_swebench y math_stem, lo que sugiere competencia en estas areas, aunque no se aportan benchmarks.
- No se documenta explicitamente soporte de tool calling o function calling en la informacion disponible, mas alla del tag `agentic`.

## Casos de uso

- Despliegue en estaciones de trabajo AMD Strix Halo: el modelo esta empaquetado especificamente para el motor fastasfuck sobre gfx1151 con 128 GB de memoria unificada, por lo que es adecuado para entornos de desarrollo local con Ryzen AI Max+ 395 donde se requiera un LLM de 35B con contexto largo sin GPU discreta.
- Atencion al cliente automatizada: con 1 millon de tokens de contexto, el modelo puede mantener conversaciones multi-turno con historiales extensos, documentacion de producto y bases de conocimiento integradas en el prompt sin truncamiento.
- Analisis de documentos largos y multimodal: al soportar image-text-to-text y contexto de 1M, puede procesar informes con graficos, capturas o diagramas junto a texto extenso en una sola pasada.
- Asistencia de codigo en pipelines de CI/CD: los dominios de calibracion incluyen code_swebench y el tag `agentic` sugiere uso en tareas de reparacion de codigo y generacion asistida, aunque la integracion con herramientas no esta documentada explicitamente.
- Razonamiento agentico con decodificacion especulativa: el soporte MTP y el drafting n-gram permiten acelerar bucles de agente con multiples pasos donde la latencia por token es critica, alcanzando hasta 97,7 tok/s en un solo slot.
- Servicio multi-usuario en produccion: con 157,9 tok/s agregados en 4 slots concurrentes, el modelo es adecuado para servir a varios usuarios simultaneos en un unico nodo Strix Halo, por ejemplo en un entorno de prototipado interno o laboratorio.
- Experimentacion en investigacion de cuantizacion: el repositorio incluye scripts de calibracion, telemetria JSON y barridos de ablacion, lo que lo convierte en una referencia util para estudiar el impacto de GPTQ ActOrder en arquitecturas MoE con enrutamiento discreto.

## Benchmarks y rendimiento

La model card incluye datos de calidad de cuantizacion (divergencia KL frente a BF16) y de velocidad, pero no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Mean KLD vs BF16 (modelo completo) | 0,035700 |
| Reduccion de KLD vs RTN | -12,0 % (0,040585 → 0,035700) |
| Top-1 vs BF16 | 95,3 % |
| Top-5 vs BF16 | 99,7 % |
| PPL (BF16 referencia) | 3,428 |
| PPL (variante cuantizada) | 3,446 (delta +0,015 en la fila All-Q8_G64; la variante calibrada mejora PPL de 3,473 a 3,446 en el ablacionado de gdn/attn) |
| Throughput mono-slot | hasta 97,7 tok/s |
| Throughput agregado 4 slots | hasta 157,9 tok/s |
| Ancho de banda efectivo en linear_q5_experts | 192,2 GB/s |
| Tamano de pesos | 25.858.129.920 B (24,08 GiB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el modelo cuantizado ocupa 24,08 GiB en pesos `.faf`; el repo completo pesa 47,6 GB (incluye calibracion y artefactos). Se requiere memoria unificada o VRAM suficiente para alojar los pesos mas el cache KV para contexto largo; con 1M de tokens de contexto el cache KV crece de forma significativa y no se especifica su tamano.
- GPU objetivo: AMD Strix Halo (gfx1151, RDNA 3.5, Ryzen AI Max+ 395) con 128 GB de memoria unificada LPDDR5X-8533. El motor fastasfuck esta optimizado para esta plataforma.
- Compatibilidad con GPU de consumo: no se documenta soporte para GPUs NVIDIA (RTX 4090, A100, H100) ni para otras arquitecturas; el formato `.faf` y los kernels `linear_q5.hip`, `linear_q6.hip` y `linear_q8.hip` son especificos de HIP/AMD.
- Opciones de despliegue: exclusivamente el motor fastasfuck (`fastasfuck_server`), con soporte de prompt cache (`.pcache`) y `mtp_calib_cache.json`. No hay soporte declarado para vLLM, llama.cpp, Ollama o TGI, ya que el formato de pesos no es safetensors ni GGUF.
- Latencia y throughput: hasta 97,7 tok/s en un solo slot y 157,9 tok/s agregados en 4 slots concurrentes sobre Strix Halo, con 192,2 GB/s de ancho de banda efectivo en las capas de expertos q5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-faf (este) | 35B totales / ~3B activos | 1M | `.faf`, Apache 2.0 | Hugging Face, motor fastasfuck |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1M | safetensors, Apache 2.0 | Hugging Face |
| Unsloth UD-Q5_K_XL (GGUF de Qwen4-35B-A3B) | 35B totales / ~3B activos | 1M | GGUF, Apache 2.0 | Hugging Face, llama.cpp |
| All-Q8_G64 (ablacion del autor) | 35B totales / ~3B activos | 1M | `.faf`, Apache 2.0 | Solo referencia interna de calibracion |

La comparativa se limita al ecosistema del propio modelo base, ya que no se proporcionan datos de modelos alternativos de otros fabricantes. El modelo base sin cuantizar y la variante GGUF de Unsloth son las alternativas directas; la variante `.faf` se distingue por su calibracion GPTQ ActOrder y su optimizacion para Strix Halo, mientras que la GGUF es mas portable pero con peor KLD segun los datos del autor.

## Limitaciones y advertencias

- El formato `.faf` es propietario y solo funciona con el motor fastasfuck; no es compatible con ecosistemas estandar como transformers, vLLM, llama.cpp u Ollama, lo que limita gravemente la portabilidad.
- El modelo esta optimizado exclusivamente para AMD Strix Halo (gfx1151); no hay soporte documentado para NVIDIA ni para otras GPUs AMD.
- La cuantizacion introduce una divergencia KL de 0,0357 frente a BF16 y una caida de Top-1 al 95,3 %, lo que puede degradar tareas sensibles a la precision numerica.
- El suelo de sensibilidad arquitectonica medido por el autor (0,020-0,024 Mean KLD incluso con todo en Q8_G64) indica que la arquitectura MoE con 256 expertos y enrutamiento discreto impone una perdida irreducible de calidad tras la cuantizacion.
- No se detalla la lista oficial de idiomas soportados; el corpus de calibracion incluye ruso y CJK, pero la cobertura multilingue real del modelo base no esta documentada en esta ficha.
- No hay benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K) publicados en la informacion disponible, por lo que no es posible evaluar el rendimiento cognitivo del modelo frente a alternativas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la model card.
- El soporte de tool calling y function calling no se documenta explicitamente; el tag `agentic` sugiere uso en agentes pero sin garantias contractuales.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado en produccion.
- El modelo tiene solo 33 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Cheblan/Qwen4-35B-A3B-faf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor fastasfuck: https://github.com/Cheblan/fastasfuck
- Coleccion de cuantizaciones fastasfuck: https://huggingface.co/collections/Cheblan/fastasfuck-quantizations
- Scripts de cuantizacion: `tools/quantize_qwen4moe_gptq.py`, `tools/sim_qwen4moe_quant.py`, `tools/sim_qwen4moe_gptq.py` (dentro del repositorio de GitHub)
- Telemetria de calibracion: carpeta `calibration/` del repositorio de Hugging Face
