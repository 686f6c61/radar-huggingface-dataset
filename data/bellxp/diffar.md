# BellXP/DiffAR

## Resumen

DiffAR es una familia de modelos de lenguaje de tipo *diffusion language model* con decodificacion autoregresiva intra-bloque, desarrollada por BellXP y publicada bajo licencia MIT. El modelo divide una pila autoregresiva en un codificador bidireccional con enmascaramiento tipo difusion (capas E) y un decodificador estrictamente causal intra-bloque (capas D), entrenados con un objetivo de doble flujo con pesos `w_c : w_n = 2 : 1`. Un unico checkpoint permite recorrer una frontera velocidad-calidad en tiempo de inferencia variando el paso de refresco del codificador `k ∈ {1, ..., S}`, donde `S` es el tamano de bloque.

La release `v1.0` incluye checkpoints de 1B (9 capas de codificador y 10 de decodificador, `S=128`, entrenado con 100B tokens de FineWeb-Edu) y de 16B (13 enc / 14 dec, `S=64`, MLA + MoE con 64 expertos, entrenado con 1.2T tokens de Dolma3 y 83.9B adicionales de Dolmino en midtraining), junto con lineas base autoregresivas GPT-1B y AR-16B para comparacion en igualdad de tokens. Es relevante porque propone una alternativa practica a la decodificacion difusiva clasica: mantiene la calidad de un modelo autoregresivo mientras acelera la inferencia hasta 1.97x en `B=1` con el modo de refresco por bloque (`k=128`), segun los resultados del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: codificador bidireccional con enmascaramiento tipo difusion (E capas) + decodificador causal intra-bloque (D capas); MLA y MoE en la variante de 16B |
| Parametros totales | 1B (DiffAR-1B) y 16B (DiffAR-16B); no se detalla el desglose exacto de parametros activos en la informacion disponible |
| Parametros activos | No disponible (la variante 16B usa MoE con 64 expertos, pero no se indica cuantos se activan por token) |
| Longitud de contexto | No disponible (el tamano de bloque es `S=128` en 1B y `S=64` en 16B, pero no se especifica la ventana de contexto total) |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en bf16; los sesgos del router MoE de 16B en fp32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors en bf16 con layout Megatron `torch_dist` (`latest_checkpointed_iteration.txt` + `iter_XXXXXXXX/`, `model.safetensors.index.json`, `metadata.json`, `diffar_metadata.json` v2) |

## Arquitectura y entrenamiento

DiffAR separa la pila autoregresiva en dos componentes: un codificador bidireccional de `E` capas que aplica enmascaramiento tipo difusion sobre el bloque, y un decodificador causal de `D` capas que genera el bloque de manera autoregresiva internamente. El entrenamiento usa un objetivo de doble flujo con pesos `w_c : w_n = 2 : 1`. En la variante de 16B se anaden *Multi-head Latent Attention* (MLA) y *Mixture of Experts* con 64 expertos, y el tamano de bloque es `S=64` (frente a `S=128` en la de 1B). El paso de refresco del codificador `k` actua como control en tiempo de inferencia: `k=S` refresca una vez por bloque (maxima velocidad), `k=1` refresca en cada token (maxima calidad).

El preentrenamiento de 1B usa 100B tokens de FineWeb-Edu (47 684 pasos). El de 16B usa 1.2T tokens de Dolma3 (143 052 pasos) seguido de un midtraining con 83.9B tokens adicionales de Dolmino (10 000 pasos). Se publican lineas base autoregresivas equivalentes en tokens (GPT-1B y AR-16B) para comparar en igualdad de tokens, no de FLOPs. No se indica en la informacion disponible si hubo RLHF, DPO u otras fases de alineacion.

## Capacidades

- Generacion de texto autoregresiva en ingles con calidad comparable a lineas base AR en igualdad de tokens.
- Razonamiento y conocimientos generales evaluados en MMLU, TriviaQA, MMLU-gen, HellaSwag, PIQA, WinoGrande, ARC-Easy, ARC-Challenge y OpenBookQA.
- Generacion de codigo y resolucion de problemas matematicos evaluados en GSM8K y MBPP.
- Control de la relacion velocidad-calidad en tiempo de inferencia mediante el parametro `k` (refresco del codificador) sin cambiar de checkpoint.
- Modo de decodificacion codiciosa (*greedy*) con cache KV para `k > 1`.
- Capacidades de *tool calling*, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo de texto.
- Modo de pensamiento (*thinking*): no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de texto interactivo de baja latencia: con `k=128` en DiffAR-1B se alcanzan 81.78 tok/s en `B=1` (1.97x frente a la linea base AR de 41.51 tok/s), lo que lo hace adecuado para chat en tiempo real con requisitos estrictos de latencia.
- Despliegue en produccion con restricciones de VRAM: el checkpoint de 1B ocupa 2.05 GB en bf16, por lo que cabe en GPU de consumo y permite servir generacion de texto en entornos con presupuesto de memoria reducido.
- Evaluacion comparativa de arquitecturas difusivas frente a autoregresivas: los pares DiffAR-1B/GPT-1B y DiffAR-16B/AR-16B comparten datos y presupuesto de tokens, lo que permite estudiar el efecto del paradigma sin confundir variables.
- Investigacion sobre decodificacion difusiva eficiente: el parametro `k` permite trazar la frontera velocidad-calidad con un solo checkpoint y medir el coste real del refresco del codificador en distintos tamanos de lote (`B=1`, `B=8`, `B=16`).
- Generacion de codigo y resolucion de problemas matematicos en pipelines de evaluacion: DiffAR-16B en modo `k=1` obtiene 68.84 en GSM8K (8-shot) y 49.40 en MBPP (3-shot) tras midtraining, por encima de la linea base AR-16B (63.76 y 47.80) en igualdad de tokens.
- Extraccion de conocimiento y respuesta a preguntas: TriviaQA 5-shot de 65.03 en DiffAR-16B midtraining (`k=1`), util para sistemas de QA sobre corpus en ingles.
- Fine-tuning e investigacion academica: la licencia MIT y la publicacion de checkpoints intermedios (pretrain y midtrain) permiten adaptar el modelo y reproducir los resultados del paper.

## Benchmarks y rendimiento

Resultados de la comparativa de 1B en igualdad de tokens (100B FineWeb-Edu):

| Modo | Media 0-shot de seis tareas | tok/s (`B=1`) | Speedup (`B=1`) | Speedup (`B=8`) | Speedup (`B=16`) |
|---|---:|---:|---:|---:|---:|
| GPT-1B (linea base AR) | 51.79 | 41.51 | 1.00x | 1.00x | 1.00x |
| DiffAR refresco por bloque (`k=128`) | 51.74 | 81.78 | 1.97x | 1.97x | 1.84x |
| DiffAR refresco por paso (`k=8`) | 52.50 | 71.00* | 1.71x* | 1.72x | 1.62x |
| DiffAR refresco por token (`k=1`) | 53.48 | 43.31* | 1.05x* | 0.40x | 0.20x |

Las entradas con `*` se midieron en la suite de 4 GPU (GPT-1B a 41.43 tok/s y `k=128` a 84.34 tok/s, 2.04x). Decodificacion codiciosa con prompt de 4 tokens y 2 048 tokens generados; cache KV salvo en `k=1`.

Resultados de 16B en igualdad de tokens (1.2T Dolma3 + 83.9B Dolmino):

| Etapa | Modelo / refresco | Media seis tareas | MMLU (0-shot) | GSM8K (8-shot) | MBPP (3-shot) | TriviaQA (5-shot) | MMLU-gen (5-shot) |
|---|---|---:|---:|---:|---:|---:|---:|
| Pretrain (1.2T) | AR-16B | 66.62 | 56.66 | 31.24 | 39.00 | 62.54 | 59.65 |
| Pretrain (1.2T) | DiffAR-16B (`k=1`) | 68.04 | 54.82 | 36.77 | 43.00 | 62.81 | 57.08 |
| Midtrain (+83.9B) | AR-16B | 68.52 | 62.18 | 63.76 | 47.80 | 65.50 | 64.34 |
| Midtrain (+83.9B) | DiffAR-16B (`k=1`) | 71.18 | 62.14 | 68.84 | 49.40 | 65.03 | 63.65 |
| Midtrain (+83.9B) | DiffAR-16B (`k=8`) | 69.19 | 62.14 | 64.29 | 44.20 | 64.65 | 63.67 |
| Midtrain (+83.9B) | DiffAR-16B (`k=64`) | 68.51 | 62.14 | 49.20 | 38.60 | 64.65 | 63.67 |

La media de seis tareas 0-shot agrupa HellaSwag, PIQA, WinoGrande, ARC-Easy, ARC-Challenge y OpenBookQA (IC 95% de ±1.5 puntos; puntuacion coarse-to-fine stride-k, CTF-k). Las comparaciones igualan tokens de entrenamiento, no FLOPs.

## Requisitos de hardware

- VRAM estimada para 1B en bf16: aproximadamente 2.05 GB de pesos, mas cache KV; cabe en GPU de consumo desde 8 GB.
- VRAM estimada para 16B: los shards suman 32.16 GB en bf16 (7 shards), por lo que se requiere al menos ~40 GB efectivos incluyendo cache KV y activaciones; distribuido en varias GPU si el lote lo exige.
- GPU recomendadas: para 1B, cualquier GPU consumer (RTX 3060, RTX 4090) o una T4/A10; para 16B, A100 80 GB, H100 o multiples GPU con paralelismo de tensores y pipeline (el layout Megatron `torch_dist` esta pensado para ello).
- Opciones de despliegue: scripts de `github.com/BellXP/DiffAR` con Megatron-LM (`import megatron_diffar` registra el lector `safetensors_dist`); el checkpoint conserva nombres de tensor Megatron, no nombres de `transformers`, por lo que no es cargable directamente en vLLM, llama.cpp, Ollama o TGI sin conversion previa.
- Latencia y throughput: 81.78 tok/s en `B=1` con `k=128` (DiffAR-1B, decodificacion codiciosa, ideal en GPU); 43.31 tok/s con `k=1`. En `B=8` y `B=16` el speedup de `k=128` es 1.97x y 1.84x; en `k=1` el rendimiento cae a 0.40x y 0.20x por la falta de cache KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 6 tareas, igualdad de tokens) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| DiffAR-1B / 16B | 1B / 16B (MoE 64 expertos en 16B) | No disponible | 51.74-53.48 (1B) / 68.51-71.18 (16B midtrain) | MIT | Hugging Face, checkpoints Megatron |
| GPT-1B (AR baseline del mismo trabajo) | 1B, 19 capas causales | No disponible | 51.79 | MIT | Incluido en la misma release |
| AR-16B (baseline del mismo trabajo) | 16B, 27 capas MLA+MoE | No disponible | 68.52 (midtrain) | MIT | Incluido en la misma release |

No se dispone de comparaciones con modelos difusivos externos (por ejemplo, familias de diffusion LMs publicas) en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay datos sobre capacidades multilingues.
- Sesgos conocidos: el modelo se entrena sobre FineWeb-Edu, Dolma3 y Dolmino, por lo que hereda los sesgos de esos corpus; no se documenta ningun analisis de seguridad ni filtrado de contenido.
- Riesgo de alucinacion: como todo modelo de generacion de texto, puede producir contenido plausible pero incorrecto; los resultados de MMLU-gen (57.08-63.67) indican tasas no despreciables de error factual.
- La longitud de contexto no se especifica; solo se conoce el tamano de bloque (`S=128` en 1B, `S=64` en 16B), lo que limita el uso en tareas de contexto largo sin mas informacion.
- Los checkpoints conservan nombres de tensor Megatron-LM y un layout `torch_dist`, no nombres de `transformers`; requiere scripts propios de BellXP/DiffAR para cargarlos y no son compatibles directamente con herramientas como vLLM, llama.cpp, Ollama o TGI sin conversion.
- El rendimiento depende fuertemente de `k`: con `k=1` el throughput en lotes grandes cae a 0.40x (`B=8`) y 0.20x (`B=16`) por la ausencia de cache KV; con `k=64` la calidad en GSM8K cae de 68.84 a 49.20.
- No se ha publicado informacion sobre fases de alineacion (RLHF/DPO), por lo que el comportamiento en produccion frente a instrucciones o contenido sensible es incierto.
- La licencia MIT cubre el codigo y los pesos, pero los corpus de entrenamiento (FineWeb-Edu, Dolma3, Dolmino) no se redistribuyen y tienen sus propias condiciones.
- El modelo tiene 0 descargas y 0 likes en el momento de la observacion; es un lanzamiento muy reciente y con poca validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BellXP/DiffAR
- Paper: https://arxiv.org/abs/2612.30417
- Codigo: https://github.com/BellXP/DiffAR
- Coleccion de checkpoints: https://huggingface.co/collections/BellXP/diffar-6b28a4a224f388f487232ed1
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Dolma3/Dolmino: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1125
