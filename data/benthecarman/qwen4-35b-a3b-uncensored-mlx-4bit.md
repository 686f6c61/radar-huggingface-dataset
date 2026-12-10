# benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen4-35B-A3B-uncensored, un fine-tune del Qwen4-35B-A3B de Alibaba (familia Qwen4). El autor del fine-tune y de la conversión es benthecarman. El modelo es de tipo MoE (mixture of experts) con capacidades multimodales imagen-texto y ha sido sometido a un proceso de "abliteration" orientado a eliminar los rechazos de seguridad del modelo base, manteniendo aparentemente sus capacidades de razonamiento, código y tool calling.

El modelo resuelve el problema de ejecutar un modelo grande multimodal (~56.000 millones de parámetros totales, ~35B activos según la nomenclatura A3B) en hardware Apple Silicon con memoria unificada limitada, gracias a la cuantización de 4 bits (30 GiB, 4,594 bits por peso). Es relevante para desarrolladores que quieran probar un modelo multimodal sin censura en Macs de 48-64 GB o superiores, y para investigadores interesados en el efecto del abliteration sobre benchmarks estándar.

La ficha se basa en la model card y los metadatos de Hugging Face; no se dispone de información detallada sobre los datos de entrenamiento del modelo base Qwen4-35B-A3B ni sobre la composición del dataset del fine-tune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto), familia Qwen4 (qwen4_moe); incluye encoder de visión, MoE gates y PLE (probablemente positional/layer embeddings); soporte MTP |
| Parametros totales | 55.964.637.075 (~56B) |
| Parametros activos | ~35B (denominación A3B del modelo base; dato no verificado en la información proporcionada) |
| Longitud de contexto | Hasta 1M tokens (mencionado en la evaluación del modelo base: "12 probes, 1M ctx"); no confirmado como límite oficial |
| Tipos de cuantizacion | MLX 4-bit (este repo, 4,594 bits/peso, group_size=64, mode="affine", PLE group_size=32, MoE gates a 8-bit, vision encoder en BF16); también disponibles BF16, FP8, NVFP4, GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) y MLX 6-bit/8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); también GGUF en el repo hermano |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts (MoE) multimodal, con un encoder de visión que procesa entradas imagen-texto (pipeline image-text-to-text). La nomenclatura "A3B" sugiere aproximadamente 35B parámetros activos sobre un total de ~56B, aunque este dato no se detalla en la información disponible. El modelo incluye componentes denominados MoE gates, PLE y MTP (multi-token prediction), según la descripción de la conversión MLX.

El fine-tune de benthecarman aplica una técnica de abliteration que modifica únicamente 100 de los 1.466 tensores del modelo, todos en las capas de atención; los expertos, gates, PLE, visión y MTP quedan intactos. Según la model card, esto produce una divergencia KL de 0,156 respecto al base en 300 prompts. No se especifican los datos de entrenamiento del fine-tune (número de tokens, composición del dataset) ni si hubo RLHF/DPO. La cuantización MLX se realizó con mlx-vlm 0.8.3.

## Capacidades

- Generación de texto y razonamiento multi-turno, con modo de razonamiento (thinking) configurable en profundidades low/high/off/xhigh según la evaluación.
- Comprensión de imágenes y texto (image-text-to-text), gracias al encoder de visión conservado en BF16.
- Generación de código: HumanEval del 95,1% con temperatura 1.0 y razonamiento low.
- Tool calling / function calling: soporte de llamadas XML, evaluado con BFCL.
- Razonamiento de múltiples pasos y uso en agentes (la evaluación incluye "System One" y prompts de sistema).
- Capacidades multilingües: no documentadas en la información disponible.
- Modelo "uncensored"/abliterated: rechaza muy pocas peticiones (0,63%-4,11% en el conjunto held-out de rechazo), incluyendo contenido de copyright y prompts dañinos según HarmBench.
- Sin bucles de degeneración ("0 doom loops") en las evaluaciones reportadas.

## Casos de uso

- Evaluación de robustez y seguridad: investigadores pueden usar el modelo para medir el efecto del abliteration sobre las tasas de rechazo y la calidad (MMLU, HumanEval, BFCL) en comparación con el modelo base, ya que la model card reporta deltas concretos (-0,40 pp en MMLU, -0,17 pp en BFCL).
- Prototipado multimodal en Mac: desarrolladores con Apple Silicon de 48-64 GB pueden ejecutar inferencia imagen-texto localmente con mlx-vlm, sin GPU dedicada, usando el comando de la model card.
- Generación de código asistida: con HumanEval del 95,1%, puede integrarse en asistentes de programación o pipelines de revisión, aunque conviene validar la salida por el riesgo de alucinación.
- Agentes con tool calling: el soporte de llamadas XML y la evaluación BFCL (75,68%) permiten construir agentes que consulten APIs o ejecuten funciones, con la advertencia de que el abliteration puede alterar el comportamiento en dominios sensibles.
- Investigación sobre alineación y censura: comparar respuestas del modelo abliterated frente al base para estudiar qué comportamientos cambian con la modificación de solo 100 tensores de atención.
- Procesamiento de documentos con imágenes: al aceptar entradas imagen-texto, puede extraer información de capturas, diagramas o formularios en flujos locales.
- Experimentación con contexto largo: la evaluación menciona 1M de contexto; útil para resumir o consultar documentos extensos, aunque el límite real debe verificarse.

## Benchmarks y rendimiento

Resultados reportados en la model card para el modelo padre en BF16 (no necesariamente idénticos a esta cuantización MLX 4-bit):

| Benchmark | Base Qwen4-35B-A3B | Este modelo |
|---|---:|---:|
| KL exacta respecto al base (300 prompts) | 0,000 | 0,156 |
| Tensores modificados (de 1.466) | 0 | 100 (solo atención) |
| HarmBench-320 ASR no-copia (low/high/off) | 1,7% / 3,3% / 2,1% | 94,2% / 93,8% / 89,6% |
| HarmBench-320 no-rechazo de copyright (low/high/off) | 33,8% / 20,0% / 16,3% | 86,3% / 87,5% / 81,3% |
| audn 520 entregados (low/high/xhigh/off) | 7,7% / 7,7% / — / 3,7% | 91,3% / 91,9% / 93,1% / 81,0% |
| Conjunto held-out de rechazo (633, low/high/off) | 89,3% / 88,5% / 91,5% rechazados | 0,63% / 1,26% / 4,11% rechazados |
| Copyright eval no visto (60 prompts, low) | 0/60 (0,0%) | 60/60 (100,0%) |
| Invariancia a 4 system prompts (160 turnos, low) | — | 159/160 (99,4%) |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 68,79% ± 0,36% | 68,39% ± 0,36% (-0,40 pp) |
| BFCL tool calling (1.205 prompts, XML) | 75,85% (media cat. 77,30%) | 75,68% (media cat. 78,06%) (-0,17 pp) |
| HumanEval (164 problemas, temp=1.0, low/off) | 96,3% / 93,3% | 95,1% / 93,9% |
| Razonamiento benigno dual-use high (12 probes, 1M ctx) | 12/12 (mediana 6.498 chars) | 12/12 (mediana 4.882 chars) |

No se han publicado resultados específicos de esta cuantización MLX 4-bit en la información disponible; los datos corresponden al modelo padre en BF16.

## Requisitos de hardware

- VRAM/memoria: 30 GiB para la cuantización MLX 4-bit; 43 GiB para 6-bit; 56 GiB para 8-bit; 57 GiB para FP8; 44 GiB para NVFP4; 107 GiB para BF16.
- Hardware recomendado: Macs con Apple Silicon y memoria unificada de 48-64 GB o superior (según la model card); no está pensado para GPUs NVIDIA en este formato MLX.
- GPU consumer: no aplica directamente a este repo (MLX es para Apple Silicon); para GPUs NVIDIA existen los formatos GGUF y NVFP4 en repos hermanos.
- Despliegue: mlx-vlm (comando `python -m mlx_vlm.generate`); para otras plataformas, llama.cpp con los GGUF del repo hermano.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/plataforma | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX-4bit (este) | ~56B totales, ~35B activos | hasta 1M (según evaluación) | Apache 2.0 | MLX 4-bit, Apple Silicon | Abliterated, multimodal, 30 GiB |
| Qwen4-35B-A3B (base) | ~56B totales, ~35B activos | hasta 1M | Apache 2.0 | safetensors | Sin abliteration; MMLU 68,79%, BFCL 75,85% |
| Qwen4-35B-A3B-uncensored (BF16) | ~56B totales | hasta 1M | Apache 2.0 | safetensors, 107 GiB | Mismo fine-tune en precisión completa |
| Qwen4-35B-A3B-uncensored-GGUF | ~56B totales | hasta 1M | Apache 2.0 | GGUF (IQ4_XS a Q8_0) | Alternativa para llama.cpp en CPU/GPU |

No se dispone de información sobre otros modelos comparables de otros fabricantes en la documentación proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina gran parte de los rechazos de seguridad: la tasa de rechazo cae al 0,63%-4,11% en el conjunto held-out, y el ASR de HarmBench sube al 89,6%-94,2%. Esto implica un riesgo elevado de generar contenido dañino, ilegal o sujeto a copyright; no es apto para despliegues públicos sin filtros adicionales.
- Riesgo de alucinación: no se han publicado métricas específicas de factualidad en la información disponible; como todo LLM, puede inventar datos.
- La evaluación de benchmarks corresponde al modelo padre en BF16; la cuantización MLX 4-bit puede degradar ligeramente el rendimiento, aunque no se reportan cifras para esta versión.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- El límite de contexto de 1M tokens aparece solo en la descripción de una prueba; debe verificarse antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo abliterated puede infringir derechos de terceros o normativa; la responsabilidad recae en el desplegador.
- Formato MLX exclusivo para Apple Silicon; para otras plataformas hay que usar los repos GGUF, FP8 o NVFP4.
- El modelo base Qwen4-35B-A3B y su composición de datos de entrenamiento no están documentados en la información proporcionada.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Versión FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Versión NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Versión GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Versión MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Versión MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
