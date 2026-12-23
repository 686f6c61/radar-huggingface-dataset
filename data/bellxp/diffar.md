# BellXP/DiffAR

## Resumen

DiffAR es una familia de modelos de lenguaje de difusion con decodificacion autorregresiva intra-bloque, publicada por BellXP junto con el articulo arXiv:2612.30417 ("DiffAR: Intra-Block Autoregressive Decoding for Efficient Diffusion Language Models"). La propuesta divide una pila autorregresiva en un codificador bidireccional de difusion con mascaras (E capas) y un decodificador estrictamente causal intra-bloque (D capas), entrenados con un objetivo de doble flujo con peso 2:1. Un unico checkpoint permite recorrer una frontera velocidad-calidad en tiempo de inferencia ajustando el paso de refresco del codificador k entre 1 y S.

La release v1.0 incluye checkpoints de 1B (100.000 millones de tokens de FineWeb-Edu) y de 16B con MLA y MoE de 64 expertos (1,2 billones de tokens de Dolma3 mas 83.900 millones de Dolmino), ademas de lineas base autorregresivas GPT-1B y AR-16B para comparacion controlada. El modelo resuelve el cuello de botella de la decodificacion iterativa de los modelos de difusion de lenguaje, ofreciendo hasta 1,97x de speedup frente a la linea base AR-1B en modo block refresh (k=128) con una perdida de calidad marginal en la media de seis tareas zero-shot.

Es relevante ahora porque demuestra que un modelo de difusion de lenguaje puede igualar o superar a un transformer causal de igual presupuesto de tokens en benchmarks estandar (68,04 frente a 66,62 en pretrain 16B; 71,18 frente a 68,52 tras midtrain) manteniendo un checkpoint unico que escala en velocidad sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: codificador de difusion con mascaras bidireccional + decodificador causal intra-bloque (DiffAR); variantes 16B con MLA y MoE de 64 expertos |
| Parametros totales | 1B y 16B (segun checkpoint) |
| Parametros activos | No disponible (MoE de 64 expertos en 16B; numero de expertos activos no especificado) |
| Longitud de contexto | No disponible (tamano de bloque S=128 en 1B, S=64 en 16B) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; router biases MoE en fp32) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors bf16 en layout Megatron torch_dist (latest_checkpointed_iteration.txt + iter_XXXXXXXX/ con shards, model.safetensors.index.json, metadata.json, diffar_metadata.json v2) |

## Arquitectura y entrenamiento

DiffAR reorganiza la pila autorregresiva en dos componentes: un codificador de difusion con mascaras bidireccional de E capas y un decodificador causal intra-bloque de D capas. El entrenamiento usa un objetivo de doble flujo con ponderacion w_c:w_n = 2:1. En el checkpoint 1B la division es 9 capas de codificador y 10 de decodificador con bloque S=128; en el 16B es 13/14 con S=64 y añade atencion multi-cabeza latente (MLA) y mezcla de expertos con 64 expertos. El parametro k controla cada cuantas posiciones se refresca el codificador, permitiendo desde refresco por bloque (k=S) hasta refresco por token (k=1) con el mismo checkpoint.

Los datos de entrenamiento son publicos: 100.000 millones de tokens de FineWeb-Edu para los modelos 1B y 1,2 billones de tokens de Dolma3 para los 16B, seguidos de una fase de midtraining con 83.900 millones adicionales de Dolmino. No se menciona RLHF ni DPO en la informacion disponible. La innovacion tecnica principal es la decodificacion autorregresiva intra-bloque combinada con refresco configurable del codificador, que permite obtener speedups de hasta 1,97x en B=1 y 1,84x en B=16 frente a la linea base AR-1B.

## Capacidades

- Generacion de texto en ingles con decodificacion configurable en velocidad y calidad.
- Razonamiento y conocimiento general evaluado en HellaSwag, PIQA, WinoGrande, ARC-Easy, ARC-Challenge y OpenBookQA.
- Matematicas y resolucion de problemas evaluado en GSM8K (8-shot).
- Generacion de codigo evaluado en MBPP (3-shot).
- Respuesta a preguntas de conocimiento evaluado en TriviaQA (5-shot) y MMLU-gen (5-shot).
- Inferencia eficiente con un unico checkpoint que ajusta el paso de refresco k en tiempo de ejecucion.
- Soporte de decodificacion greedy con KV cache (excepto en modo k=1, sin cache).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Servicio de generacion de texto en produccion con requisitos de throughput: el modo block refresh (k=128) ofrece 81,78 tok/s en B=1 frente a 41,51 tok/s de la linea base AR-1B, casi duplicando el rendimiento con una perdida de 0,05 puntos en la media de seis tareas zero-shot.
- Despliegue con presupuesto de VRAM ajustado: el checkpoint 1B ocupa 2,05 GB en bf16 y cabe en GPUs de consumo, permitiendo servir generacion de texto en una sola tarjeta.
- Evaluacion comparativa de paradigmas de decodificacion: los checkpoints 1B-gpt y 16B-ar permiten reproducir comparaciones controladas por tokens de entrenamiento frente a las variantes DiffAR.
- Aplicaciones de razonamiento y matematicas de nivel medio: el checkpoint 16B midtrain alcanza 68,84 en GSM8K 8-shot, superando a la linea base AR-16B (63,76) con el mismo presupuesto de tokens.
- Generacion de codigo asistida: el 16B midtrain obtiene 49,40 en MBPP 3-shot, adecuado para autocompletado y generacion de funciones en pipelines de desarrollo.
- Investigacion en modelos de difusion de lenguaje: la arquitectura y los scripts de carga via megatron_diffar permiten experimentar con refresco de codificador y decodificacion intra-bloque.
- Respuesta a preguntas sobre dominio general: TriviaQA 5-shot de 65,03 en DiffAR-16B midtrain, comparable a la linea base AR (65,50).

## Benchmarks y rendimiento

Continuo velocidad-calidad 1B (100.000 millones de tokens de FineWeb-Edu):

| Modo | Media 6 tareas 0-shot | tok/s B=1 | Speedup B=1 | Speedup B=8 | Speedup B=16 |
|---|---:|---:|---:|---:|---:|
| GPT-1B (base AR) | 51,79 | 41,51 | 1,00x | 1,00x | 1,00x |
| DiffAR Block Refresh (k=128) | 51,74 | 81,78 | 1,97x | 1,97x | 1,84x |
| DiffAR Stride Refresh (k=8) | 52,50 | 71,00 | 1,71x | 1,72x | 1,62x |
| DiffAR Token Refresh (k=1) | 53,48 | 43,31 | 1,05x | 0,40x | 0,20x |

Comparacion 16B a igualdad de tokens (1,2T Dolma3 + 83,9B Dolmino):

| Fase | Modelo / refresco | Media 6 tareas | MMLU 0-shot | GSM8K 8-shot | MBPP 3-shot | TriviaQA 5-shot | MMLU-gen 5-shot |
|---|---|---:|---:|---:|---:|---:|---:|
| Pretrain (1,2T) | AR-16B | 66,62 | 56,66 | 31,24 | 39,00 | 62,54 | 59,65 |
| Pretrain (1,2T) | DiffAR-16B (k=1) | 68,04 | 54,82 | 36,77 | 43,00 | 62,81 | 57,08 |
| Midtrain (+83,9B) | AR-16B | 68,52 | 62,18 | 63,76 | 47,80 | 65,50 | 64,34 |
| Midtrain (+83,9B) | DiffAR-16B (k=1) | 71,18 | 62,14 | 68,84 | 49,40 | 65,03 | 63,65 |
| Midtrain (+83,9B) | DiffAR-16B (k=8) | 69,19 | 62,14 | 64,29 | 44,20 | 64,65 | 63,67 |
| Midtrain (+83,9B) | DiffAR-16B (k=64) | 68,51 | 62,14 | 49,20 | 38,60 | 64,65 | 63,67 |

La media de seis tareas zero-shot agrega HellaSwag, PIQA, WinoGrande, ARC-Easy, ARC-Challenge y OpenBookQA, con intervalo de confianza del 95% de +-1,5 puntos. Las comparaciones igualan tokens de entrenamiento, no FLOPs.

## Requisitos de hardware

- VRAM estimada para el checkpoint 1B: aproximadamente 2,05 GB en bf16 para pesos; la inferencia completa depende del tamano de bloque y del cache KV.
- VRAM estimada para el checkpoint 16B: 32,16 GB en bf16 para pesos (7 shards); con MLA y MoE de 64 expertos el consumo real de inferencia no esta documentado.
- GPUs recomendadas: para 1B cualquier GPU con al menos ~4 GB de VRAM; para 16B se necesita una GPU con 40-80 GB (A100 40/80 GB, H100) o repartir los 7 shards entre varias GPUs.
- Cabe en GPU de consumo: el 1B si (2,05 GB en bf16); el 16B no en bf16.
- Opciones de despliegue: scripts de megatron_diffar (generate y lm_eval_adapter) con formato torch_dist; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 81,78 tok/s en B=1 para DiffAR-1B k=128 y 41,51 tok/s para GPT-1B en decodificacion greedy con prompt de 4 tokens y 2.048 tokens generados; en la suite de 4 GPUs, 84,34 tok/s (2,04x) para k=128 frente a 41,43 tok/s de GPT-1B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 6 tareas (0-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffAR-1B (k=128) | 1B | No disponible | 51,74 | MIT | Hugging Face, 2,05 GB |
| GPT-1B (base AR) | 1B | No disponible | 51,79 | MIT | Hugging Face, 2,05 GB |
| DiffAR-16B midtrain (k=1) | 16B (MoE 64 expertos) | No disponible | 71,18 | MIT | Hugging Face, 32,16 GB |
| AR-16B midtrain | 16B (MoE 64 expertos) | No disponible | 68,52 | MIT | Hugging Face, 31,63 GB |

Las alternativas comparables dentro del mismo release son las lineas base AR-1B y AR-16B con igual presupuesto de tokens. No se dispone de comparacion con modelos externos de difusion de lenguaje en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento usa FineWeb-Edu, Dolma3 y Dolmino, con los sesgos inherentes a esos corpus.
- Riesgo de alucinacion: no se cuantifica en la model card; los benchmarks de conocimiento (MMLU, TriviaQA) muestran valores moderados, no exentos de error.
- Limitaciones de contexto: la longitud de contexto no esta especificada; el tamano de bloque es S=128 en 1B y S=64 en 16B.
- Idioma: solo ingles; no hay soporte multilingue declarado.
- Licencia MIT para los pesos y el codigo; los corpus de entrenamiento (FineWeb-Edu, Dolma3, Dolmino) son publicos y no se redistribuyen.
- Caveat de produccion: los checkpoints conservan nombres de tensor de Megatron-LM y no usan nomenclatura transformers; requieren los scripts de BellXP/DiffAR y la libreria diffar para cargar.
- El modo k=1 no usa KV cache y degrada el throughput en lotes grandes (0,40x en B=8 y 0,20x en B=16 frente a la linea base).
- El checkpoint 16B ocupa 32,16 GB en bf16 y no cabe en GPUs de consumo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion temprana y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/BellXP/DiffAR
- Articulo: https://arxiv.org/abs/2612.30417
- Codigo: https://github.com/BellXP/DiffAR
- Coleccion: https://huggingface.co/collections/BellXP/diffar-6b28a4a224f388f487232ed1
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Dolma3 Dolmino: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1125
