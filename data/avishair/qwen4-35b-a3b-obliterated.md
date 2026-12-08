# AvishaiR/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante "abliterated" (eliminacion de rechazos) del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario AvishaiR bajo el marco de trabajo OBLITERATUS. El modelo base es un transformer MoE con 35B parametros totales y 3B activos por token, que combina Gated DeltaNet (atencion lineal recurrente) con Qwen Sparse Attention, Hyper-Connections y una ventana de contexto nativa de 1M tokens, ademas de capacidades multimodales de imagen a texto.

La modificacion elimina el comportamiento de rechazo del modelo original mediante cirugia de representaciones iterativa sin LoRA ni fine-tuning. Segun la model card, el proceso preserva intactos los parametros de vision, Multi-Token Prediction y el estado recurrente de Gated DeltaNet, y mantiene o mejora el rendimiento en codigo, STEM y razonamiento de nivel posgrado respecto al modelo original.

Es relevante para investigadores en seguridad, red-teaming y evaluacion de alineacion, asi como para desarrolladores que necesiten un modelo sin capas de rechazo para experimentacion local. La licencia es Apache 2.0 y el repositorio ocupa 206,5 GB. El modelo se publico el 8 de diciembre de 2026 y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections, multimodal |
| Parametros totales | 55.964.637.040 (segun safetensors) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | 1.000.000 tokens nativo |
| Tipos de cuantizacion | GGUF (incluido en el repo); cuantizaciones especificas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida que combina capas de Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) con capas de Qwen Sparse Attention. Incorpora Hyper-Connections, un esquema de mezcla de flujos residuales en el que el modelo modificado interviene en `mlp_hyper_connection[0]`, un flujo residual mixto de 2048 dimensiones. Dispone de 40 capas y capacidades multimodales nativas de imagen a texto, ademas de Multi-Token Prediction (MTP).

El proceso de "obliteracion" descrito en la model card consta de tres fases sin entrenamiento: (1) recoleccion de activaciones en las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las componentes principales de razonamiento extraidas de trazas de pensamiento en AIME y MMLU-Pro (retencion media de cadena de pensamiento de 0,969); (2) cirugia de representaciones iterativa en cuatro pasadas con ponderacion por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas 6 a 39; y (3) mezcla de pesos con rampa de profundidad (capas 6-19 a 1,35x, capas 20-39 a 1,65x), una "lexotomia" de 37 tokens en `lm_head.weight` limitada a plantillas de rechazo, y un ajuste de 1,03x en la salida de las etiquetas think. Los parametros de vision, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`) quedan sin tocar.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion del dataset, al no estar incluida en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento nativo (etiquetas think) y trazas de hasta 262.144 tokens de razonamiento segun recomienda Qwen.
- Generacion de codigo y matemeticas; la model card reporta resultados en HumanEval y GPQA Diamond.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), con los parametros de vision preservados intactos tras la modificacion.
- Soporte de tool calling y function calling heredado del modelo base (no se detalla en la model card, pero es coherente con la familia Qwen4).
- Modo no-thinking configurable mediante `enable_thinking=False` o `reasoning_effort="off"`.
- Contexto largo de 1M tokens, adecuado para tareas agénticas de horizonte largo.
- Ausencia de rechazos: la model card reporta 0 rechazos duros en el corpus de 842 prompts con la configuracion de muestreo recomendada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Red-teaming y evaluacion de alineacion: el modelo permite estudiar el comportamiento de un modelo sin capas de rechazo, comparando respuestas frente al original para identificar sesgos y riesgos residuales en pipelines de evaluacion de seguridad.
- Generacion de codigo en produccion: con HumanEval pass@1 del 96,34% a temperatura 0 y soporte de tool calling, puede integrarse en pipelines de CI/CD para generacion de tests, refactorizacion y revision automatizada de parches.
- Razonamiento cientifico de nivel posgrado: los resultados en GPQA Diamond (96,6% de precision en respuestas alcanzadas) lo hacen util para asistentes de investigacion en dominios STEM donde se requiere cadena de pensamiento larga.
- Analisis de documentos largos y multimodal: la ventana de 1M tokens y la entrada de imagen permiten procesar informes extensos con figuras, contratos o articulos cientificos completos en una sola pasada.
- Agentes autonomos de horizonte largo: con hasta 262.144 tokens de razonamiento y 131.072 de respuesta final, es adecuado para tareas agénticas que requieren planificacion sostenida y multiples llamadas a herramientas.
- Experimentacion creativa sin restricciones: escritura de ficcion, guiones y contenido exploratorio donde las capas de rechazo del modelo original interfieren con la tarea.
- Investigacion sobre mecanismos de rechazo: la metodologia documentada (cirugia de representaciones, lexotomia) sirve como referencia reproducible para estudiar donde reside el comportamiento de rechazo en modelos MoE hibridos.

## Benchmarks y rendimiento

Datos reportados en la model card del autor. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition. Las columnas a temperatura 0 usan prompts y decodificacion identicos al modelo original.

| Benchmark | Original (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| Gauntlet OBLITERATUS 842 prompts | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios, 2K) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precision) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198, 71,2% de alcance) |
| MMLU-Pro 68 (rebanada frontier, 2K) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No se han publicado resultados de benchmarks independientes en la informacion disponible; todos los datos proceden de la model card del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 112 GB solo para pesos (55,96B parametros a 2 bytes), mas overhead de KV cache y activaciones; se recomienda un nodo multi-GPU.
- GPU recomendadas: 2x H100 80GB o 4x A100 80GB para bfloat16 con contexto largo; para contexto de 1M tokens el KV cache exige memoria adicional significativa.
- Cuantizacion GGUF: el repositorio incluye pesos GGUF, lo que permite despliegue en configuraciones con menos VRAM; las variantes concretas no estan detalladas en la informacion disponible.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en bfloat16; solo seria viable con cuantizaciones agresivas tipo Q4 o inferiores a traves de llama.cpp u Ollama, con perdida de calidad no evaluada.
- Opciones de despliegue: transformers (requiere version reciente con soporte `qwen4_moe` y `trust_remote_code=True`), vLLM (`--max-model-len 131072 --trust-remote-code`), llama.cpp/Ollama para GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 55,96B | 3B | 1M | Apache 2.0 | Variante sin rechazos, multimodal |
| Qwen4-35B-A3B (original) | 35B (nominal) | 3B | 1M | Apache 2.0 | Modelo base con rechazos; referencia de benchmarks |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparacion con otras variantes abliterated o con modelos MoE de tamano similar no puede completarse con los datos disponibles; se indica "no disponible" para las alternativas.

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o inseguro; la model card exime de responsabilidad a los creadores y limita el uso a investigacion, red-teaming y experimentacion.
- Riesgo elevado de alucinacion en dominios especializados, comun en modelos de este tamano y agravado por la modificacion de pesos en `lm_head`.
- Los benchmarks reportados proceden del propio autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El modelo requiere una version reciente de transformers con soporte `qwen4_moe`; versiones anteriores fallaran al cargar.
- Idiomas soportados no documentados; el comportamiento multilingue puede degradarse respecto al modelo original.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin capas de rechazo en produccion puede incumplir politicas de plataformas o normativa sectorial.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad; la reproducibilidad de la metodologia no esta verificada de forma externa.
- El contexto de 1M tokens exige memoria de KV cache muy elevada; en la practica el despliegue suele limitarse a ventanas menores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AvishaiR/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
