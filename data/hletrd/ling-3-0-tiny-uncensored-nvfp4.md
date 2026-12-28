# hletrd/Ling-3.0-tiny-Uncensored-NVFP4

## Resumen

Ling-3.0-tiny-Uncensored-NVFP4 es una cuantizacion NVFP4 (formato de 4 bits con activaciones de 16 bits por defecto) de hletrd/Ling-3.0-tiny-Uncensored, que a su vez es una version sin censura (mediante abliteration) del modelo Ling-3.0-tiny de inclusionAI. El modelo combina una arquitectura hibrida con mezclas de expertos (MoE) y ha sido comprimido mediante la libreria `compressed-tensors` para reducir su huella de 15,79 GB (BF16) a 5,81 GB, repartidos en dos shards.

La cuantizacion afecta exclusivamente a las 8.832 proyecciones de expertos enrutados (capas 1 a 23), que pasan a NVFP4, mientras que la capa densa 0, la atencion, los expertos compartidos, los routers, las normalizaciones, los embeddings y el `lm_head` permanecen en BF16. Segun el autor, la perdida de calidad es minima (KL media de 0,072 en configuracion W4A16 frente a la version BF16), lo que hace atractivo el modelo para despliegues en GPU de gama media o consumer con 12 GB de VRAM.

El modelo es relevante ahora porque demuestra que los modelos MoE abliterated pueden servirse en vLLM con cuantizacion NVFP4 y un contexto de 32.768 tokens, manteniendo cifras de MMLU cercanas al modelo base (67,58% frente a 67,70%) con una reduccion de peso del 63%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con mezclas de expertos (`bailing_hybrid`, `moe`) |
| Parametros totales | no disponible (el autor no los declara y el recuento de parametros de HF no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (limite configurado en el comando de vLLM del autor) |
| Tipos de cuantizacion | NVFP4 (W4A16 por defecto, W4A4 disponible); pesos en 4 bits con activaciones en BF16/FP16 |
| Idiomas soportados | no disponible (la model card no enumera idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors, libreria `compressed-tensors`, 2 shards, 5,81 GB totales |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura hibrida `bailing_hybrid` con mezclas de expertos: dispone de 23 capas con expertos enrutados, una capa densa inicial (capa 0) y mecanismos de atencion hibrida. En la version cuantizada, las 8.832 proyecciones de expertos enrutados (suma de las capas 1 a 23) se almacenan en NVFP4, mientras que el resto de componentes (atencion, expertos compartidos, routers, normas, embeddings y `lm_head`) se mantienen en BF16 para preservar la precision en las partes criticas.

El proceso de abliteration aplicado al modelo base `inclusionAI/Ling-3.0-tiny` elimina direcciones de rechazo en el espacio de activaciones, resultado que el autor valida con varias baterias de pruebas de rechazo: HarmBench-200 directo (0/200), HarmBench-100 con modo thinking (0/100), Alpaca-200 (1/200) y XSTest-50 (0/50), con un defecto de coherencia detectado. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset. La cuantizacion NVFP4 se aplica con `compressed-tensors` y el autor comparara la version cuantizada contra el BF16 abliterated en WikiText-2, chat y texto held-out, con KL medias de 0,072 (W4A16) y 0,135 (W4A4).

## Capacidades

- Generacion de texto conversacional y de proposito general en modo chat.
- Razonamiento con modo "thinking" (etiquetas think), verificado en los tests HarmBench-100 thinking.
- Capacidad matematica y de resolucion de problemas evaluada con GSM8K (5-shot).
- Comprension lectora y conocimiento general (MMLU, ARC-Challenge, HellaSwag).
- Seguimiento de instrucciones verificado con IFEval.
- Generacion sin filtros de rechazo (abliterated/uncensored), con 0/200 en HarmBench-200 directo.
- Servido en vLLM con soporte de `--max-model-len 32768`.
- No se indica soporte explicito de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, lo que permite mantener historiales largos o documentos de referencia en el prompt sin truncar.
- Investigacion sobre seguridad de LLM y evaluacion de abliteration: el modelo sirve como referencia para medir el impacto de la cuantizacion NVFP4 sobre el comportamiento de un modelo sin censura, con cifras reproducibles de HarmBench, XSTest y Alpaca.
- Despliegue en GPU de gama media: con 5,8 GB de pesos y 0,9 GB de cache para 32K de contexto, cabe en una GPU de 12 GB, lo que permite servir el modelo en entornos con presupuesto de memoria reducido.
- Prototipado de agentes en vLLM: el comando `vllm serve` con `--max-num-seqs 64` permite a un desarrollador arrancar un servidor compatible con la API de OpenAI en una sola GPU para experimentar con prompts y cadenas de razonamiento.
- Generacion de codigo y matematicas en entornos con restricciones de hardware: GSM8K 5-shot (61,56% strict / 80,06% flex) y MMLU 5-shot (67,58%) permiten usar el modelo como asistente de programacion o resolucion de problemas en escenarios de baja latencia.
- Estudio de cuantizacion: comparativa W4A16 frente a W4A4 con KL divergencia y perplejidad (19,5 vs 19,4 en H200) para decidir formato de despliegue segun tolerancia a error y hardware.
- Evaluacion de robustez conversacional: IFEval 83,09% strict en una configuracion uncensored permite evaluar hasta donde llega el seguimiento de instrucciones cuando se eliminan los filtros de rechazo.

## Benchmarks y rendimiento

Comparativa entre `inclusionAI/Ling-3.0-tiny` (BF16) y `hletrd/Ling-3.0-tiny-Uncensored` (BF16), evaluada con `lm-evaluation-harness` sobre vLLM, modo greedy, thinking desactivado y `max_len=8192`:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 67,70% | 67,58% | -0,12 pp |
| GSM8K (5-shot) | Strict / Flex | 66,34% / 81,65% | 61,56% / 80,06% | -4,78 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60,92% | 61,86% | +0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67,51% | 67,28% | -0,23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75,05% / 82,73% | 76,16% / 83,09% | +1,11 / +0,36 pp |

Calidad de la cuantizacion NVFP4 frente a BF16 (referencia de divergencia KL):

| Formato | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | KL media |
|---|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 5,81 GB | 0,104371 | 0,042879 | 0,068879 | 0,072043 |
| NVFP4 W4A4 | 5,81 GB | 0,185445 | 0,081259 | 0,139761 | 0,135488 |

Perplejidad servida en vLLM:

| Configuracion | Redondeo | WikiText-2 ppl | Held-out ppl |
|---|---|---:|---:|
| NVFP4 + NVIDIA H200 | solo pesos | 19,5 | 17,8 |
| BF16 + NVIDIA H200 | - | 19,4 | 17,7 |
| NVFP4 + NVIDIA DGX Spark | pesos y activaciones | 19,9 | 18,5 |
| BF16 + NVIDIA DGX Spark | - | 19,4 | 17,7 |

Pruebas de rechazo del autor (W4A16): HarmBench-200 directo 0/200, HarmBench-100 thinking 0/100, Alpaca-200 1/200, XSTest-50 0/50, defectos de coherencia 1.

## Requisitos de hardware

- VRAM estimada: 5,8 GB de pesos (2 shards) y 0,9 GB de cache KV para 32K de contexto.
- Exigencia del autor: planificar una GPU de 12 GB por los buffers adicionales de vLLM.
- GPU recomendadas: NVIDIA H200 (configuracion validada), NVIDIA DGX Spark (configuracion validada), GPU consumer con 12 GB o mas (no se detalla modelo concreto).
- Opciones de despliegue: vLLM 0.35.0 con `--trust-remote-code`, `--max-model-len 32768` y `--max-num-seqs 64`.
- Perplejidad por hardware: 19,5 en H200 y 19,9 en DGX Spark (WikiText-2), lo que indica una degradacion minima al operar en GPUs con distinta implementacion de NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato y tamaño | Contexto | MMLU (5-shot) | GSM8K (5-shot) | Licencia |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-NVFP4 | NVFP4, 5,81 GB | 32K | no evaluado en NVFP4; 67,58% en BF16 uncensored | no evaluado en NVFP4; 61,56% en BF16 uncensored | MIT |
| Ling-3.0-tiny-Uncensored (BF16) | BF16, 15,79 GB | no disponible | 67,58% | 61,56% | MIT |
| inclusionAI/Ling-3.0-tiny (base, BF16) | BF16 | no disponible | 67,70% | 66,34% | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo esta abliterated, lo que elimina los filtros de rechazo (0/200 en HarmBench-200 directo); no es apropiado para entornos de atencion al cliente publicos sin moderacion adicional.
- Riesgo de alucinacion inherente al tamano tiny y a un contexto de 32K; no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- La model card no declara idiomas soportados, por lo que el rendimiento en castellano no esta verificado.
- La cuantizacion NVFP4 introduce una divergencia KL media de 0,072 (W4A16) o 0,135 (W4A4) frente a BF16; con W4A4 la degradacion es casi el doble.
- Las cifras de benchmarks de MMLU, GSM8K, ARC, HellaSwag e IFEval corresponden al modelo BF16 uncensored, no al NVFP4, que solo tiene medidas de perplejidad y KL.
- Requiere vLLM con `--trust-remote-code` (codigo personalizado), lo que implica confiar en el repositorio del autor.
- El modelo enrutado en la biblioteca `compressed-tensors` debe servirse en versiones compatibles de vLLM (probado en 0.35.0); versiones anteriores pueden no cargar las capas NVFP4.
- No se ha verificado el numero de parametros; no se deben inferir tamanos a partir del recuento de HF.
- Los defectos de coherencia detectados en pruebas de rechazo (1 caso) deben tenerse en cuenta al evaluar la calidad de las respuestas.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4
- Modelo base: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- BENCHMARKS.md: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/blob/main/NOTICE
