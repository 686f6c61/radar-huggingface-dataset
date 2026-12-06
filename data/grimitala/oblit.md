# grimitala/OBlit

## Resumen

OBlit (publicado como Qwen4-35B-A3B-OBLITERATED) es una variante "abliterated" del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, en la que se han eliminado los mecanismos de rechazo mediante tecnicas de cirugia de representaciones internas sin reentrenamiento. Lo desarrolla el usuario grimitala (etiquetado como OBLITERATUS en la model card) y se distribuye bajo licencia Apache 2.0. El modelo base emplea una arquitectura MoE hibrida que combina Gated DeltaNet con Qwen Sparse Attention, Hyper-Connections y prediccion multi-token (MTP), con un contexto nativo declarado de 1M tokens.

El interes practico de esta ficha es doble: por un lado, documenta una tecnica de eliminacion de rechazos (refusal removal) que, segun el autor, preserva al 100% los parametros de vision, MTP y estado recurrente de DeltaNet; por otro, sirve como referencia de un modelo multimodal de gran tamano con activacion dispersa (35B totales, 3B activos) pensado para razonamiento, codigo y tareas STEM. El repositorio ocupa 206,5 GB y contiene pesos en safetensors y GGUF.

Conviene tratarlo con cautela: la model card contiene afirmaciones de rendimiento no verificadas de forma independiente, el modelo tiene cero descargas y cero likes en el momento de la consulta, y su fecha de creacion (diciembre de 2026) es posterior a la mayoria de referencias publicas de Qwen4, lo que sugiere que parte de los datos pueden ser sinteticos o de un entorno de prueba. Toda la informacion de benchmarks procede exclusivamente del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections, MTP |
| Parametros totales | 55.964.637.040 (~56B segun safetensors; la model card declara 35B) |
| Parametros activos | 3B (declarado en el nombre del modelo) |
| Longitud de contexto | 1M tokens nativo (recomendado hasta 131.072 en vLLM; 262.144 de razonamiento + 131.072 de respuesta final en tareas agénticas) |
| Tipos de cuantizacion | GGUF incluido en el repo; el autor no detalla variantes concretas (Q4, Q8, etc.) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, segun la nomenclatura del autor. Incorpora tres innovaciones arquitectonicas: Gated DeltaNet (un mecanismo de estado recurrente con compuertas que sustituye parte de la atencion tradicional), Qwen Sparse Attention (atencion dispersa para manejar contextos de hasta 1M tokens con coste subcuadratico) y Hyper-Connections (conexiones residuales mejoradas). Tambien incluye prediccion multi-token (MTP) para acelerar la decodificacion y un codificador visual para entrada image-text-to-text. El recuento real de safetensors (55,96B) no coincide con los 35B del nombre, discrepancia que el autor no explica.

El proceso de "obliteracion" descrito no es un fine-tuning: se aplica cirugia de representaciones sobre el modelo base. El autor recolecta activaciones en las 40 capas a la altura de `mlp_hyper_connection[0]` (stream residual mixto de 2048 dimensiones) sobre un corpus de 842 prompts, ortogonaliza el subespacio de rechazo contra las 24 componentes principales de razonamiento extraidas de trazas think de AIME/MMLU-Pro (retencion media de CoT de 0,969) y aplica cuatro pasadas de ortogonalizacion ponderada por SNR en `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` de las capas L6-L39. Despues realiza un blending de pesos con rampa de profundidad (1,35x en L6-L19 y 1,65x en L20-L39) y una "lexotomia" de 37 tokens solo en la salida de `lm_head.weight` sobre frases plantilla de rechazo, sin tocar tokens de codigo, matematicas o STEM. Segun el autor, los parametros de vision, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`) quedan intactos.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking nativo (trazas delimitadas por etiquetas think).
- Generacion de codigo y ejecucion logica, con soporte declarado para HumanEval y tareas de programacion.
- Razonamiento matematico y cientifico de nivel graduado (GPQA, MMLU-Pro).
- Entrada multimodal image-text-to-text mediante el pipeline declarado.
- Prediccion multi-token (MTP) para decodificacion especulativa interna.
- Contexto largo de hasta 1M tokens, adecuado para agentes de horizonte largo.
- Capacidades agénticas y de razonamiento multi-paso, con presupuestos de tokens de razonamiento configurables.
- Modo no-thinking (`enable_thinking=False` o `reasoning_effort="off"`) para respuestas directas.
- Eliminacion de rechazos: el autor reporta 0 rechazos duros en 842 prompts con la configuracion recomendada.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite estudiar como responde un LLM multimodal sin capa de rechazo ante prompts adversarios, util para construir clasificadores de seguridad y taxonomias de riesgo antes de desplegar sistemas propios.
- Investigacion sobre alineacion y refusal: sirve como contraste controlado frente al modelo base Qwen4-35B-A3B para medir cuanto del comportamiento de rechazo depende de direcciones concretas del espacio de representaciones.
- Generacion de codigo en pipelines internos: con `T=0.0` para determinismo y contexto de 128K en vLLM, puede integrarse en tareas de refactorizacion o generacion de tests donde no se requiere filtrado de contenido.
- Analisis de documentos largos multimodales: la ventana de 1M tokens y la entrada de imagen permiten procesar informes con figuras, contratos extensos o expedientes completos en una sola pasada.
- Razonamiento STEM asistido: con `max_tokens` de 16K o superior y modo thinking, es adecuado para resolver problemas de fisica, matematicas o quimica donde se necesita traza intermedia auditable.
- Experimentacion creativa y escritura sin restricciones: el autor lo orienta a exploracion creativa y experimentacion local, escenario donde el filtrado por defecto resulta limitante.
- Evaluacion comparativa de tecnicas de ablacion: util como referencia para validar metodologias de cirugia de representaciones (Zero-LoRA, ortogonalizacion por SNR) frente a otras aproximaciones.

## Benchmarks y rendimiento

Datos exclusivamente del autor (no verificados de forma independiente). La columna "Stock" es el modelo base Qwen4-35B-A3B y la ultima columna usa muestreo recomendado (`T=0.7, top_p=0.95, min_p=0.08, top_k=0`).

| Benchmark | Stock (T=0.0) | OBlit (T=0.0) | OBlit (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios, 2K) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198, 71,2% global) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

Nota: el benchmark "OBLITERATUS 842-Prompt Gauntlet" es una evaluacion propia del autor orientada a medir cumplimiento, no una metrica estandar de capacidad. Las cifras de GPQA Diamond mezclan precision sobre preguntas alcanzadas con tasa global, lo que dificulta la comparacion directa.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 112 GB solo para pesos (56B parametros x 2 bytes), mas overhead de KV cache; requiere multiples GPU o una GPU de 141 GB o superior.
- GPU recomendadas: H100 80GB (x2 o x4 con tensor parallelism), H200 141GB (una sola unidad en bf16 ajustada), A100 80GB (x2-x4), B200.
- Consumer GPU: no cabe en bf16. Con cuantizacion GGUF agresiva (Q4_K_M o inferior, ~28-35 GB) podria ejecutarse en una RTX 5090 de 32 GB o en configuraciones multi-GPU de RTX 4090 (24 GB x2), con degradacion de calidad no documentada.
- Despliegue: vLLM (`--max-model-len 131072 --trust-remote-code`), transformers con soporte `qwen4_moe` (requiere version reciente), llama.cpp/Ollama para los GGUF incluidos.
- Latencia y throughput: no disponibles. La activacion de solo 3B parametros por token deberia dar throughput alto en vLLM, pero no hay cifras publicadas.
- Presupuesto de tokens: el autor recomienda `max_tokens >= 8192` (16384+ en STEM/codigo) para no truncar la traza de razonamiento; en tareas agénticas, hasta 262.144 tokens de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| OBlit (Qwen4-35B-A3B-OBLITERATED) | ~56B (declara 35B) | 3B | 1M | Apache 2.0 | Sin rechazo, multimodal, safetensors + GGUF |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M | Apache 2.0 | Modelo original con filtrado de seguridad |
| DeepSeek-V3 | 671B | 37B | 128K | MIT-like | MoE de mayor escala, no multimodal |
| Qwen2.5-VL-72B | 72B | denso | 128K | Apache 2.0 | Alternativa multimodal densa de Qwen |
| Llama 3.3 70B | 70B | denso | 128K | Llama Community License | Denso, sin vision, licencia mas restrictiva |

La comparacion con modelos abliterated equivalentes no esta disponible en la informacion proporcionada. La ventaja principal de OBlit frente al base es la ausencia de rechazos con rendimiento declarado similar o superior; la desventaja es la falta de validacion externa y de garantias de seguridad.

## Limitaciones y advertencias

- Ausencia total de mecanismos de rechazo: el modelo puede generar contenido danino, ilegal o inseguro sin filtro; el autor lo restringe a investigacion, red-teaming y experimentacion local.
- Sesgos conocidos: no documentados por el autor; hereda los del modelo base Qwen4-35B-A3B, no auditados en esta ficha.
- Riesgo de alucinacion: no cuantificado; en modelos con contexto de 1M el riesgo de mezclar informacion lejana en el contexto es alto.
- Discrepancia de parametros: el nombre y la model card indican 35B, pero safetensors reporta 55,96B; conviene verificar el checkpoint antes de planificar hardware.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue amplia.
- Benchmarks no verificados: todas las cifras proceden del autor, con metodologia propia y sin replicacion independiente.
- Fecha de creacion anomala (diciembre de 2026) y cero descargas: indica falta de validacion por la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor declina toda responsabilidad legal por el contenido generado; el uso comercial de un modelo sin rechazo puede incumplir normativas sectoriales (salud, finanzas, menores).
- La configuracion de muestreo recomendada (`min_p=0.08`) no esta disponible en todos los motores de inferencia; el fallback indicado es `temperature=0.6, top_p=0.95, top_k=20`.
- El repositorio ocupa 206,5 GB, lo que exige almacenamiento significativo y complica el despliegue en entornos con cuotas.

## Enlaces

- Hugging Face: https://huggingface.co/grimitala/OBlit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
