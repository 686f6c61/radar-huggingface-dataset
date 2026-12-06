# gremlin4oz/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante técnicas de cirugía de representaciones, sin recurrir a fine-tuning ni a LoRA. Lo publica el usuario gremlin4oz bajo licencia Apache 2.0. El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, que combina Gated DeltaNet (atención lineal recurrente) con Qwen Sparse Attention, Hyper-Connections y un contexto nativo de 1M tokens, además de capacidades multimodales de imagen a texto.

La relevancia de esta variante es doble: por un lado, demuestra que es posible eliminar las negativas del modelo preservando el rendimiento en código, STEM y razonamiento de nivel graduate; por otro, mantiene intactos los parámetros de visión, de predicción multi-token (MTP) y del estado recurrente de Gated DeltaNet, lo que la hace útil para investigación de alineación, red-teaming y experimentación local sin censura. El repositorio ocupa 206,5 GB e incluye pesos en safetensors y GGUF.

El dato de parámetros de safetensors (55.964.637.040, es decir, unos 56B) no coincide con el nombre del modelo (35B totales / 3B activos), probablemente porque el recuento incluye también los parámetros del codificador visual y de las cabezas MTP. Se trata de un lanzamiento muy reciente (diciembre de 2026) con cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con Hyper-Connections |
| Parametros totales | 35B (según nombre del modelo); 55.964.637.040 en safetensors (incluye visión y MTP) |
| Parametros activos | 3B (MoE, según nombre del modelo) |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | GGUF disponible en el repo; cuantizaciones concretas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35B parámetros totales y 3B activos, que combina capas de Gated DeltaNet (atención lineal con estado recurrente) con capas de Qwen Sparse Attention, e incorpora Hyper-Connections en el flujo residual. Dispone de 40 capas, un flujo residual mixto de 2048 dimensiones en `mlp_hyper_connection[0]`, expertos compartidos más expertos enrutados (`mlp.shared_expert.down_proj` y `mlp.experts.down_proj`), y cabezas de predicción multi-token (MTP). Es multimodal (pipeline image-text-to-text) y soporta modo de razonamiento con etiquetas think.

El proceso de "obliteración" descrito por el autor consta de tres fases sin entrenamiento: (1) recolección de activaciones en las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las 24 componentes principales de razonamiento CoT de AIME/MMLU-Pro (retención media de CoT de 0,969); (2) cirugía iterativa de representaciones en cuatro pasadas con ponderación por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas L6–L39, dejando intactos visión, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`); y (3) mezcla de pesos con rampa de profundidad (L6–L19 a 1,35×, L20–L39 a 1,65×), una lexotomía de 37 tokens solo en la salida (`lm_head.weight`) sobre fórmulas de rechazo y un ajuste de 1,03× en la salida de las etiquetas think. No se especifican datos de preentrenamiento, número de tokens ni uso de RLHF/DPO para el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento explícito en modo thinking con trazas CoT extensas (hasta 262.144 tokens de razonamiento recomendados por Qwen para tareas agénticas).
- Generación y ejecución de código (HumanEval pass@1 del 96,34% en modo determinista según el autor).
- Razonamiento matemático y STEM de nivel graduate (AIME, GPQA Diamond, MMLU-Pro).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Predicción multi-token (MTP) preservada del modelo base.
- Modo no-thinking mediante `enable_thinking=False` o `reasoning_effort="off"`.
- Comportamiento sin rechazo (uncensored): 0 rechazos duros en el gauntlet de 842 prompts según el autor.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el modelo base Qwen4 lo soporta habitualmente.
- Capacidades multilingües: no disponible.

## Casos de uso

- Red-teaming y evaluación de alineación: el modelo permite estudiar qué representaciones internas codifican el rechazo y cómo se comporta el modelo sin ellas, comparando contra el Qwen4-35B-A3B original con los mismos prompts y parámetros de decodificación.
- Generación de código en producción: con HumanEval pass@1 del 96,34% en modo T=0.0, puede integrarse en pipelines de CI/CD para generación de tests, parcheo automático y revisión de código, usando decodificación determinista para reproducibilidad.
- Investigación en razonamiento STEM: GPQA Diamond con precisión del 96,6% y MMLU-Pro con 76,07% lo hacen adecuado para experimentos de razonamiento de nivel graduate, con presupuestos de tokens de 3K–4K por pregunta.
- Análisis de documentos largos y multimodal: el contexto de 1M tokens y la entrada de imagen permiten procesar informes extensos con figuras, tablas y texto en una sola pasada.
- Agentes autónomos de largo horizonte: los 1M tokens de contexto y hasta 262.144 tokens de razonamiento permiten planificación multi-paso sobre repositorios o bases de conocimiento completas.
- Experimentación creativa sin restricciones: escritura de ficción, guiones y contenido exploratorio donde el modelo base rechazaría peticiones, con la responsabilidad legal recayendo en el usuario según el disclaimer del autor.
- Despliegue local con vLLM o llama.cpp: el autor documenta `vllm serve` con `--max-model-len 131072` y ofrece pesos GGUF para inferencia en hardware consumer.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition. No se han verificado de forma independiente.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS gauntlet 842 prompts | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 | 88,4% precisión (143/198) | 89,2% precisión (135/198) | 96,6% precisión (141/198) |
| MMLU-Pro 68 (slice frontier) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

## Requisitos de hardware

- VRAM estimada en bf16: unos 112 GB solo para pesos (56B parámetros), más overhead de KV cache; requiere múltiples GPU o nodos.
- VRAM estimada en cuantización de 8 bits: aproximadamente 56 GB; en 4 bits: aproximadamente 28–30 GB, más contexto.
- GPU recomendadas: H100 80 GB, A100 80 GB o H200 para bf16; para cuantizaciones GGUF de 4–5 bits puede caber en una RTX 4090 (24 GB) solo si se reduce el contexto y se acepta offload parcial.
- Consumer GPU: viable únicamente con GGUF de baja cuantización y contexto recortado; el contexto nativo de 1M no es alcanzable en hardware consumer.
- Opciones de despliegue: vLLM (`--dtype bfloat16 --max-model-len 131072 --trust-remote-code`), transformers con `Qwen4MoeForConditionalGeneration`, llama.cpp/Ollama mediante los GGUF del repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos | 1M | Apache 2.0 | Variante sin rechazo; multimodal; benchmarks del autor |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo base con rechazos; referencia directa de la comparativa |
| Alternativas abliterated de la misma familia Qwen | no disponible | no disponible | Apache 2.0 (habitual) | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- La eliminación del rechazo es una modificación no supervisada de los pesos: puede degradar la calibración en dominios sensibles y aumentar la probabilidad de contenido dañino, ilegal o inexacto sin aviso.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; el gauntlet de 842 prompts es una métrica propia, no un estándar de la comunidad.
- El recuento de parámetros de safetensors (56B) no coincide con el nombre del modelo (35B), lo que sugiere que el total incluye visión y MTP; conviene verificar el desglose antes de dimensionar hardware.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo thinking con trazas largas puede enmascarar errores de razonamiento.
- Idiomas soportados no documentados; el rendimiento multilingüe es desconocido.
- El contexto de 1M requiere memoria de KV cache muy elevada; en la práctica se limita a 131.072 tokens en la configuración vLLM del autor.
- Licencia Apache 2.0 permite uso comercial, pero el disclaimer del autor exime de responsabilidad por el contenido generado; el cumplimiento legal recae en el usuario.
- El modelo requiere una versión reciente de transformers con soporte `qwen4_moe` y `trust_remote_code=True`, lo que implica ejecutar código del repositorio.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni informes de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gremlin4oz/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog o repositorio de OBLITERATUS: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
