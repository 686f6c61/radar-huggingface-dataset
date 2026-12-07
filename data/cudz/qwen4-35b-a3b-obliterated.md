# CuDz/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario CuDz (etiquetada internamente como OBLITERATUS en la model card). Se trata de un modelo de lenguaje multimodal con arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, que combina Gated DeltaNet con Qwen Sparse Attention, Hyper-Connections y una ventana de contexto nativa de 1 millon de tokens.

La particularidad de esta release es que se ha aplicado una tecnica de "abliteration" (eliminacion de rechazos) sin LoRA ni fine-tuning: mediante cirugia iterativa de representaciones en el espacio de activaciones y mezcla de pesos por profundidad, el autor afirma haber eliminado el comportamiento de rechazo del modelo base preservando intactos los parametros de vision, Multi-Token Prediction (MTP) y el estado recurrente de Gated DeltaNet.

Es relevante ahora porque demuestra que es posible modificar el comportamiento de seguridad de un MoE multimodal de gran tamano sin degradar —y segun el autor, incluso mejorando ligeramente— el rendimiento en codigo, STEM y razonamiento de nivel graduate. El modelo esta publicado bajo licencia Apache 2.0 y el repositorio ocupa 206,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections) |
| Parametros totales | 55.964.637.040 (55,96 B, segun safetensors) |
| Parametros activos | 3 B (nominal, segun nombre del modelo) |
| Longitud de contexto | 1.000.000 tokens (nativo, segun model card) |
| Tipos de cuantizacion | GGUF (el repo incluye formato GGUF); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida que combina capas de atencion lineal recurrente (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), ademas de Hyper-Connections en el flujo residual. Dispone de 40 capas y un flujo residual mixto de 2048 dimensiones en `mlp_hyper_connection[0]`. Incorpora expertos compartidos (`mlp.shared_expert`) y enrutados (`mlp.experts`), y soporta entrada image-text-to-text, es decir, es multimodal.

El proceso de "obliteration" descrito en la model card consta de tres fases: (1) recoleccion de activaciones en las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las componentes principales de razonamiento (con una retencion media de CoT de 0,969); (2) cirugia iterativa de representaciones en cuatro pasos con ponderacion SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas 6 a 39, dejando intactos vision, MTP y la recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`); y (3) mezcla de pesos con rampa de profundidad (capas 6-19 a 1,35x y 20-39 a 1,65x), una "lexotomia" de 37 tokens solo en la salida (`lm_head.weight`) y un ajuste sutil de 1,03x en la salida del bloque de razonamiento. No se empleo LoRA ni fine-tuning supervisado ni RLHF adicional sobre el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo "thinking" nativo (traza interna de razonamiento con etiquetas think).
- Generacion de codigo y matemeticas, con soporte para ejecucion verificada (HumanEval pass@1 reportado).
- Razonamiento STEM de nivel graduate (GPQA Diamond, MMLU-Pro).
- Capacidades multimodales de entrada: procesa imagenes junto con texto (pipeline image-text-to-text).
- Multi-Token Prediction (MTP) preservado del modelo base.
- Contexto nativo de hasta 1 millon de tokens, con recomendaciones de hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agenticas de largo horizonte.
- Soporte de modo no-thinking (`enable_thinking=False` / `reasoning_effort="off"`).
- Comportamiento de rechazo eliminado (uncensored) en el 100 % de los prompts del conjunto de evaluacion del autor.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible (el modelo base Qwen4 lo soporta, pero la model card no lo detalla).

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve como sujeto de pruebas para medir la robustez de filtros y clasificadores frente a un modelo deliberadamente descensurado, comparando su tasa de cumplimiento con la del base.
- Investigacion sobre alineacion y abliteration: permite estudiar como la cirugia de representaciones afecta al comportamiento de rechazo sin degradar capacidades, comparando trazas de razonamiento entre versiones.
- Generacion de codigo en produccion: con `T=0.0` para determinismo y HumanEval pass@1 del 96,34 %, es adecuado para pipelines de generacion y revision de codigo donde se prioriza la correccion sobre la variedad.
- Analisis de documentos largos y multimodal: la ventana de 1M tokens y la entrada de imagenes permiten procesar informes extensos con figuras y tablas en una sola pasada, sin trocear el contexto.
- Razonamiento cientifico asistido: para tareas de fisica, quimica o biologia de nivel avanzado, el modo thinking con `max_tokens >= 8192` (o 16384+ en STEM duro) aprovecha la traza de razonamiento y la precision reportada en GPQA Diamond.
- Experimentacion creativa sin restricciones de contenido: escritura de ficcion, guiones o exploracion de temas sensibles donde el modelo base rechazaria la peticion, en entornos controlados y con responsabilidad del operador.
- Despliegue local con vLLM: el autor proporciona un comando `vllm serve` con `--max-model-len 131072`, lo que facilita montar un endpoint compatible con la API de OpenAI para prototipado interno.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor; no se han verificado de forma independiente. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---|---|---|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38 %) | 778/842 (92,40 %) | 800/842 (95,01 %) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68 %) | 158/164 (96,34 %) | 154/164 (93,90 %) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64 %) | 211/280 (75,36 %) | 213/280 (76,07 %) |
| GPQA Diamond 198 (precision) | 88,4 % (143/198) | 89,2 % (135/198) | 96,6 % (141/198 = 71,2 %) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3 %) | 57/68 (83,8 %) | 57/68 (83,8 %) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 112 GB solo para pesos (55,96 B parametros x 2 bytes), mas overhead de KV cache y activaciones; en la practica requiere multiples GPU o nodos.
- Cuantizacion GGUF disponible en el repo (206,5 GB totales), lo que permite reducir requisitos, aunque los niveles concretos no se detallan.
- GPU recomendadas: H100 80 GB (2 unidades en paralelo para bf16), A100 80 GB (2-3 unidades), o configuraciones multi-GPU similares.
- No cabe en GPU de consumo individual (RTX 4090 24 GB) en bf16; podria intentarse con cuantizaciones GGUF agresivas tipo Q4, aunque no hay datos publicados de rendimiento en ese escenario.
- Opciones de despliegue: vLLM (comando proporcionado en la model card), Transformers con `Qwen4MoeForConditionalGeneration` y `trust_remote_code=True`, llama.cpp/Ollama para los GGUF (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 55,96 B totales / 3 B activos | 1 M | Apache 2.0 | Variante descensurada, multimodal |
| Qwen4-35B-A3B (base) | 35 B nominales / 3 B activos | 1 M | Apache 2.0 | Modelo original con rechazos, multimodal |
| Alternativas open source de tamano similar | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo ha sido deliberadamente descensurado: eliminara rechazos ante peticiones que el base rechazaria, incluyendo contenido potencialmente danino, ilegal o inseguro. El autor declina toda responsabilidad por el uso.
- Riesgo elevado de alucinacion en temas sensibles: sin el sesgo de rechazo, el modelo puede generar afirmaciones erroneas con alta confianza.
- Sesgos conocidos: no documentados en la model card; cabe esperar los del modelo base Qwen4, no evaluados por el autor.
- Idiomas soportados: no disponible; la model card no especifica cobertura linguistica.
- Los benchmarks son autoevaluados por el autor con un juez LLM (Dolphin-Mistral-24B-Venice-Edition), no verificados de forma independiente; deben tomarse con cautela.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.
- La model card menciona el identificador `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED` en los ejemplos de codigo, distinto del ID real del repositorio (`CuDz/Qwen4-35B-A3B-OBLITERATED`); habra que ajustar las rutas.
- Requiere una version reciente de `transformers` con soporte para `qwen4_moe` y `trust_remote_code=True`.
- Para produccion, la licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada toda la responsabilidad de moderacion al operador.

## Enlaces

- Hugging Face: https://huggingface.co/CuDz/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
