# Clouded494/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante modificada del modelo Qwen/Qwen4-35B-A3B, desarrollada por el usuario Clouded494 (bajo el alias OBLITERATUS) y publicada en Hugging Face. Se trata de una version con los mecanismos de rechazo (refusal) eliminados mediante tecnicas de cirugia de representaciones, sin emplear LoRA ni fine-tuning tradicional. El modelo base es un transformer de tipo Mixture of Experts (MoE) con arquitectura hibrida que combina Gated DeltaNet y Qwen Sparse Attention, e incorpora Hyper-Connections y capacidades multimodales.

El modelo declara 35.000 millones de parametros totales con 3.000 millones activos por token, aunque el repositorio de safetensors reporta 55.518.065.792 parametros reales, una discrepancia que conviene tener en cuenta. Su contexto nativo alcanza 1 millon de tokens, lo que lo situa en la gama de modelos de contexto largo orientados a tareas agenticas y de razonamiento prolongado.

La relevancia de esta ficha radica en que documenta un caso de "abliteration" sobre un modelo multimodal con soporte de razonamiento explicito (etiquetas think) y Multi-Token Prediction. El autor afirma que se preservan intactos los parametros de vision, MTP y el estado recurrente de Gated DeltaNet, y presenta benchmarks propios que comparan la variante modificada con el modelo original. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections) |
| Parametros totales | 35B declarados; 55.518.065.792 reportados en safetensors |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | 1.000.000 tokens (nativo, segun model card) |
| Tipos de cuantizacion | GGUF (tag presente); cuantizaciones especificas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Pipeline | image-text-to-text (multimodal) |
| Libreria | transformers (requiere soporte `qwen4_moe`) |
| Tamano del repositorio | 206,5 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. Combina capas de atencion lineal basadas en Gated DeltaNet con Qwen Sparse Attention, e incorpora Hyper-Connections, un mecanismo de conexiones residuales ampliadas. Incluye ademas Multi-Token Prediction (MTP) y capacidades multimodales de entrada imagen-texto. Dispone de modo de razonamiento con etiquetas think y un contexto nativo declarado de 1 millon de tokens.

La variante OBLITERATED no se entrena: se obtiene mediante un proceso denominado OBLITERATUS, que consta de tres etapas. Primero, una recoleccion de activaciones ("CoT-Shielded Harvest") sobre las 40 capas en `mlp_hyper_connection[0]` (flujo residual mixto de 2048 dimensiones) usando un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las 24 componentes principales de razonamiento AIME/MMLU-Pro, con una retencion media de CoT declarada de 0,969. Segundo, una cirugia iterativa de representaciones en cuatro pasadas con ortogonalizacion ponderada por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas 6 a 39, dejando intactos vision, MTP y la recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`). Tercero, una mezcla de pesos con rampa de profundidad (capas 6-19 a 1,35x y 20-39 a 1,65x), una "lexotomia" de solo salida sobre 37 tokens de plantillas de rechazo en `lm_head.weight` y un ajuste de 1,03x en la salida de las etiquetas think.

No se especifica el volumen de tokens de preentrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. Toda la informacion de entrenamiento disponible corresponde al proceso de modificacion, no al entrenamiento original.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con traza de pensamiento explicita (etiquetas think).
- Razonamiento matematico y cientifico de nivel graduado, segun los benchmarks declarados por el autor (GPQA Diamond, MMLU-Pro).
- Generacion de codigo ejecutable, con resultados declarados en HumanEval.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Soporte de contexto largo de hasta 1 millon de tokens, orientado a tareas agenticas de horizonte largo.
- Multi-Token Prediction (MTP) preservado segun el autor.
- Modo no-thinking configurable mediante `enable_thinking=False` o `reasoning_effort="off"`.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo sirve para estudiar como se comporta un modelo con los mecanismos de rechazo eliminados, comparando respuestas frente al modelo original en pruebas de alineacion y robustez.
- Investigacion sobre abliteration: permite analizar el efecto de la cirugia de representaciones sobre capacidades de razonamiento, codigo y vision, dado que el autor afirma preservar intactos los parametros de vision y DeltaNet.
- Generacion de codigo en pipelines internos: con `T=0.0` para generacion determinista y `max_tokens` de al menos 8192, puede integrarse en flujos de autocompletado o generacion de tests donde se requiera control total del contenido.
- Procesamiento de documentos largos con imagen: su contexto de 1M tokens y su entrada multimodal permiten analizar informes extensos con figuras y tablas en una sola pasada.
- Experimentacion creativa sin restricciones de rechazo: escritura de ficcion, guiones o contenido exploratorio donde las plantillas de negativa del modelo original resultan un obstaculo.
- Evaluacion comparativa de benchmarks: util para replicar las mediciones declaradas (HumanEval, MMLU-Pro, GPQA) y verificar la afirmacion de que iguala o supera al modelo original.
- Despliegue local de investigacion: con cuantizacion GGUF y llama.cpp u Ollama, para entornos sin GPU de datacenter, aunque el tamano real complica el ajuste en hardware de consumo.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor y deben tratarse como no verificados de forma independiente. La columna "Stock" corresponde al modelo original Qwen4-35B-A3B.

| Benchmark | Stock (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

El "Gauntlet" es una evaluacion propia del autor centrada en cumplimiento de instrucciones y ausencia de rechazos, no un benchmark estandar de capacidad. Las metricas de GPQA se presentan como "precision sobre alcanzadas", lo que dificulta la comparacion directa con puntuaciones convencionales. No hay resultados independientes publicados.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 111 GB solo para pesos (55.518 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica requiere multiples GPU.
- En cuantizacion de 4 bits: alrededor de 28-32 GB de VRAM para pesos, ajustable en una sola GPU de 40-48 GB (A100 40GB, L40S, RTX 6000 Ada) con contexto moderado.
- En cuantizacion de 8 bits: aproximadamente 55-60 GB, requiere A100 80GB, H100 o dos GPU de 48 GB.
- GPU recomendadas: H100 80GB o A100 80GB para bfloat16 sin cuantizar; multiples A100/H100 para contexto de 1M tokens. En consumer, una RTX 4090 (24 GB) solo admitiria cuantizaciones agresivas (3-4 bits) con contexto reducido y posible offload a RAM.
- Opciones de despliegue: transformers (requiere version reciente con soporte `qwen4_moe`), vLLM (`vllm serve` con `--trust-remote-code`), llama.cpp y Ollama mediante los pesos GGUF del repositorio.
- Latencia y throughput: no disponibles. El contexto de 1M tokens implica un coste de cache KV muy elevado; se recomienda limitar `max-model-len` en vLLM segun el caso de uso.
- El autor recomienda asignar `max_tokens >= 8192` (o 16384+ en STEM y codigo) para no truncar la traza de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B (55,5B en safetensors) | 3B | 1M | Apache 2.0 | Variante sin rechazo, multimodal, benchmarks propios |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | 1M | Apache 2.0 | Modelo original con alineacion intacta |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparacion mas directa y fiable es contra el propio modelo base, ya que los benchmarks de la model card estan medidos 1:1 contra el. No se dispone de informacion sobre otros modelos comparables de la misma familia o categoria en los datos proporcionados.

## Limitaciones y advertencias

- Eliminacion deliberada de los mecanismos de rechazo: el modelo puede generar contenido que el original rechazaria, incluido material danino, ofensivo o ilegal segun la jurisdiccion. El uso responsable recae enteramente en el usuario.
- Los benchmarks son autoevaluados por el autor con un modelo juez (Dolphin-Mistral-24B-Venice-Edition) y prompts propios; no han sido verificados de forma independiente y el "Gauntlet" no es un estandar reconocido.
- Discrepancia entre los 35B declarados y los 55,5B reportados en safetensors: conviene verificar el conteo real antes de planificar el despliegue.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente agravado por la modificacion de pesos en `lm_head` y la mezcla con rampa de profundidad.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el autor declina toda responsabilidad por el uso y el contenido generado; el cumplimiento legal corresponde al usuario.
- El proceso de abliteration puede degradar sutilmente capacidades no medidas (seguridad, calibracion, coherencia en contextos muy largos); no hay evaluaciones independientes al respecto.
- Requiere versiones recientes de transformers con soporte `qwen4_moe` y `--trust-remote-code` en vLLM, lo que implica ejecutar codigo remoto.
- El repositorio tiene 206,5 GB y cero descargas registradas en el momento de la consulta; la trazabilidad y el mantenimiento del proyecto no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Clouded494/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog o repositorio del metodo OBLITERATUS: no disponible
- Demo o espacio asociado: no disponible
