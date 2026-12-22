# hletrd/Ling-3.0-tiny-Uncensored-NVFP4

## Resumen

Ling-3.0-tiny-Uncensored-NVFP4 es una cuantización en formato NVFP4 (4 bits, `compressed-tensors`) del modelo hletrd/Ling-3.0-tiny-Uncensored, a su vez una versión "abliterated" y sin censura del modelo base inclusionAI/Ling-3.0-tiny. El autor es hletrd, un usuario de Hugging Face, y la ficha se publica bajo licencia MIT. El modelo es un transformer híbrido con mezcla de expertos (arquitectura `bailing_hybrid`, etiquetada como MoE), orientado a generación de texto y conversación.

Su relevancia práctica reside en el empaquetado: reduce el checkpoint BF16 original de 15,79 GB a 5,81 GB (dos shards) cuantizando a NVFP4 las 8.832 proyecciones de expertos enrutados de las capas 1 a 23, mientras mantiene en BF16 la capa densa 0, la atención, los expertos compartidos, los routers, las normas, `word_embeddings` y `lm_head`. El autor reporta una divergencia KL media de 0,072 frente al BF16 abliterated, lo que permite servir el modelo en una sola GPU NVIDIA H200 con vLLM con una degradación de perplejidad muy pequeña (19,5 frente a 19,4 en WikiText-2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE (`bailing_hybrid`, `moe`) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el comando de ejemplo de vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4) en `compressed-tensors`; capas no expertas en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (2 shards, 5,81 GB), librería `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido con mezcla de expertos de la familia Ling 3.0 (arquitectura `bailing_hybrid`). La cuantización NVFP4 afecta exclusivamente a las 8.832 proyecciones de expertos enrutados de las capas 1 a 23; el resto de componentes (capa densa 0, atención, expertos compartidos, routers, normas, `word_embeddings` y `lm_head`) permanecen en BF16. El autor publica dos variantes de cuantización: W4A16 (pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits), ambas de 5,81 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El sufijo "abliterated" y "uncensored" indica que el modelo base hletrd/Ling-3.0-tiny-Uncensored ha sido sometido a una técnica de abliteración para eliminar la dirección de rechazo en el espacio de activaciones, partiendo de inclusionAI/Ling-3.0-tiny. El autor reporta métricas de rechazo muy bajas en la versión W4A16: HarmBench-200 directo 0/200, HarmBench-100 en modo thinking 0/100, Alpaca-200 1/200 y XSTest-50 0/50, con 1 defecto de coherencia.

## Capacidades

- Generación de texto y conversación multi-turno (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento y matemáticas: el modelo base obtiene 66,34% en GSM8K (5-shot, strict) y 67,70% en MMLU (5-shot), según los datos del autor.
- Modo thinking: la model card menciona evaluación con "thinking off" y "thinking" en HarmBench, lo que indica soporte de etiquetas think.
- Instrucciones: IFEval 0-shot con 75,05% prompt strict y 82,73% inst strict en el base.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo thinking sugiere razonamiento extendido.
- Visión o audio: no disponible.

## Casos de uso

- Servicio de chat en producción con vLLM: el modelo está pensado para servirse con `vllm serve ... --trust-remote-code --max-model-len 32768 --max-num-seqs 64` en una sola GPU H200, lo que permite atender hasta 64 secuencias concurrentes con contexto de 32K tokens.
- Despliegue en hardware con memoria limitada: al ocupar 5,81 GB en NVFP4 frente a 15,79 GB en BF16, cabe en GPUs con menos VRAM que el checkpoint original, facilitando inferencia local o en nodos con una sola GPU.
- Investigación sobre alineación y seguridad: el modelo está abliterated y sin censura, con métricas de rechazo casi nulas (0/200 en HarmBench directo), lo que lo hace adecuado para estudiar comportamientos sin filtros de rechazo en entornos controlados.
- Evaluación de cuantización: el autor publica divergencia KL (0,072 en W4A16, 0,135 en W4A4) y perplejidad en WikiText-2 (19,5 NVFP4 frente a 19,4 BF16 en H200), lo que permite usarlo como caso de estudio de pérdida de precisión en cuantización NVFP4.
- Generación de código y matemáticas: con GSM8K en torno al 61,56% (strict) y 80,06% (flex) en la versión uncensored, es utilizable para tareas de razonamiento matemático y resolución de problemas, aunque con una caída de 4,78 pp respecto al base en GSM8K strict.
- Asistentes conversacionales con instrucciones complejas: IFEval 0-shot con 76,16% prompt strict y 83,09% inst strict en la versión uncensored, adecuado para seguir instrucciones detalladas en conversaciones.
- Evaluación comparativa de modelos MoE: al ser un MoE híbrido con expertos enrutados cuantizados, sirve para estudiar el impacto de la cuantización selectiva (solo expertos en NVFP4) en modelos de mezcla de expertos.

## Benchmarks y rendimiento

Divergencia KL frente al BF16 abliterated (15,79 GB, 6/7 respuestas):

| Formato | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 5,81 GB | 0,104371 | 0,042879 | 0,068879 | 0,072043 | 6/7 |
| NVFP4 W4A4 | 5,81 GB | 0,185445 | 0,081259 | 0,139761 | 0,135488 | 6/7 |

Perplejidad servida en vLLM:

| Servido en vLLM | Redondeo | WikiText-2 perplejidad | Held-out perplejidad |
|---|---|---:|---:|
| hletrd NVFP4, NVIDIA H200 | solo pesos | 19,5 | 17,8 |
| BF16, NVIDIA H200 | - | 19,4 | 17,7 |
| hletrd NVFP4, NVIDIA DGX Spark | pesos y activaciones | 19,9 | 18,5 |
| BF16, NVIDIA DGX Spark | - | 19,4 | 17,7 |

Capacidad frente al base (lm-evaluation-harness, vLLM, greedy, thinking off, `max_len=8192`, checkpoints BF16):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 67,70% | 67,58% | -0,12 pp |
| GSM8K (5-shot) | Strict / Flex | 66,34% / 81,65% | 61,56% / 80,06% | -4,78 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60,92% | 61,86% | +0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67,51% | 67,28% | -0,23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75,05% / 82,73% | 76,16% / 83,09% | +1,11 / +0,36 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: 5,81 GB de pesos en NVFP4 (dos shards); el consumo real depende de la longitud de contexto y del número de secuencias concurrentes.
- GPU recomendadas: el autor valida el despliegue en una NVIDIA H200 (una sola GPU) y en NVIDIA DGX Spark.
- Cabe en consumer GPU: no disponible explícitamente; el tamaño de pesos (5,81 GB) sugiere que podría caber en GPUs de consumo con 8 GB o más, pero no hay confirmación del autor.
- Opciones de despliegue: vLLM 0.35.0 con `--trust-remote-code` (comando validado por el autor). No se mencionan llama.cpp, Ollama ni TGI; la librería `compressed-tensors` y el formato NVFP4 apuntan a vLLM como ruta principal.
- Latencia y throughput: no disponibles. El comando de ejemplo usa `--max-num-seqs 64`, pero no se reportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Ling-3.0-tiny-Uncensored-NVFP4 | No disponible | No disponible (ejemplo con 32K) | MMLU 67,58%, GSM8K 61,56% strict (base uncensored BF16) | MIT | Hugging Face, 355 descargas |
| hletrd/Ling-3.0-tiny-Uncensored (BF16) | No disponible | No disponible | Igual que el anterior; 15,79 GB | MIT | Hugging Face |
| inclusionAI/Ling-3.0-tiny (base) | No disponible | No disponible | MMLU 67,70%, GSM8K 66,34% strict | No disponible en la información | Hugging Face |

La comparativa se limita a las tres variantes de la misma familia Ling 3.0 tiny presentes en la información proporcionada; no se dispone de datos de modelos alternativos de otros autores.

## Limitaciones y advertencias

- El modelo está abliterated y sin censura: el autor reporta 0/200 rechazos en HarmBench directo y 1/200 en Alpaca-200, lo que implica que no aplica filtros de seguridad y puede generar contenido dañino o inapropiado.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad factual; MMLU en torno al 67% indica un conocimiento limitado en comparación con modelos de mayor tamaño.
- Caída de rendimiento en matemáticas: GSM8K strict baja 4,78 pp respecto al base (66,34% a 61,56%), la mayor degradación observada en la ablación.
- Idiomas soportados no disponibles: no se puede garantizar un buen rendimiento multilingüe.
- Contexto: no se especifica la longitud de contexto nativa; el ejemplo de vLLM usa 32.768 tokens, pero no se confirma que sea el máximo soportado.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base inclusionAI/Ling-3.0-tiny no tiene licencia especificada en la información proporcionada, lo que conviene verificar antes de un despliegue comercial.
- Requiere `--trust-remote-code` en vLLM y la librería `compressed-tensors`; el soporte de NVFP4 está validado en vLLM 0.35.0 y puede no funcionar en versiones anteriores.
- La cuantización W4A4 degrada más la precisión que W4A16 (Mean KL 0,135 frente a 0,072; perplejidad 19,9 frente a 19,5 en DGX Spark).
- El recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4
- Modelo base (BF16 uncensored): https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Modelo base original: inclusionAI/Ling-3.0-tiny (referenciado en la model card; no se proporciona URL directa en la información)
- BENCHMARKS.md: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Gráfica de divergencia KL media: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo top-1: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/blob/main/NOTICE
