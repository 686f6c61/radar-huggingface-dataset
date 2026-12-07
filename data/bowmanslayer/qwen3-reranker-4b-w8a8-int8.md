# bowmanslayer/Qwen3-Reranker-4B-W8A8-INT8

## Resumen

Qwen3-Reranker-4B-W8A8-INT8 es una cuantizacion W8A8 INT8 del modelo Qwen/Qwen3-Reranker-4B, un cross-encoder de reranking de 4.021 millones de parametros desarrollado originalmente por el equipo Qwen (Alibaba). La version cuantizada la publica el usuario bowmanslayer y aplica la receta SmoothQuant con alpha = 0.5 en formato nativo `compressed-tensors` (`int-quantized`) de vLLM, con el objetivo explicito de activar los Tensor Cores INT8 nativos (`CutlassInt8ScaledMMLinearKernel`) en GPUs NVIDIA Turing, Ampere y Ada (SM75-SM89).

El problema que resuelve es concreto: el reranking cross-encoder es una carga 100% prefill y compute-bound, sin fase de decodificacion autorregresiva. En GPUs sin Tensor Cores FP8 nativos, ni W4A16 ni el FP8 online (Marlin) aprovechan el hardware, porque siguen ejecutando las matematicas en Tensor Cores de 16 bits. Esta cuantizacion cuantiza pesos y activaciones a INT8 simetrico y desbloquea los TOPS INT8 del silicio, con una fidelidad de ranking casi identica al BF16 original.

Es relevante ahora porque permite servir un reranker de 4B en GPUs de consumo y de gama media (RTX 3080, 3090, A10, L4, T4) con el doble de throughput que FP8 y un tiempo de carga 7,6 veces menor, manteniendo una correlacion de Pearson de 0,999985 frente a BF16 en pares multilingues consulta-documento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3) adaptado a clasificacion de secuencias para reranking (cross-encoder) |
| Parametros totales | 4.021.784.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `--max-model-len 5120` |
| Tipos de cuantizacion | W8A8 INT8 (SmoothQuant alpha = 0.5); pesos INT8 simetricos por canal, activaciones INT8 dinamicas simetricas por token |
| Idiomas soportados | en, zh, multilingual (calibrado en ZH, EN, ES, RU) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato `compressed-tensors` `int-quantized` (un unico checkpoint de 4,11 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-Reranker-4B, un Transformer decoder de Qwen3 reutilizado como cross-encoder de ranking mediante una cabeza de clasificacion de secuencias. La puntuacion se obtiene con la estrategia `classifier_from_token` sobre los tokens "no" y "yes" del vocabulario, segun la configuracion `Qwen3ForSequenceClassification` que indica la model card. La cuantizacion cubre las 252 capas lineales del Transformer (`q/k/v/o_proj` y `gate/up/down_proj` en 36 capas); se mantienen en BF16 `embed_tokens` (atado con `lm_head`) y todas las normas (`RMSNorm`, `q_norm`, `k_norm`).

El proceso de cuantizacion aplica SmoothQuant con alpha = 0.5, calibrado sobre pares consulta-documento multilingues (ZH, EN, ES, RU) usando la plantilla de chat oficial. El plegado matematico se aplica en `input_layernorm` hacia `q_proj`, `k_proj` y `v_proj`; en `post_attention_layernorm` hacia `gate_proj` y `up_proj`; y de `up_proj` hacia `down_proj`, con una diferencia maxima de probabilidad identidad de 0,000063. No se especifican en la informacion disponible los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF o DPO). La innovacion tecnica destacable es el uso de INT8 nativo para una carga puramente prefill, evitando el coste de dequantizacion de W4A16 y el fallback a BF16 de FP8 Marlin en GPUs sin FP8 nativo.

## Capacidades

- Reranking de documentos: puntua pares consulta-documento como cross-encoder y devuelve una puntuacion de relevancia.
- Ranking multilingue: soporta consultas y documentos en ingles, chino y otros idiomas, con calibracion explicita en ZH, EN, ES y RU.
- Integracion con vLLM: expone el endpoint `/v1/rerank` y se sirve con `--runner pooling --convert classify`.
- Carga de contexto larga: el ejemplo de despliegue configura `--max-model-len 5120` y `--max-num-batched-tokens 4096`.
- Procesamiento por lotes de alta concurrencia: disenado para prefill saturado con multiples documentos por consulta.
- No soporta generacion de texto, tool calling, agentes ni vision: es un modelo especializado exclusivamente en ranking.

## Casos de uso

- Reranking en pipelines RAG: tras la recuperacion inicial con un retriever vectorial, el modelo reordena los candidatos por relevancia real consulta-documento; su naturaleza cross-encoder y su ventana de contexto de hasta 5120 tokens permiten evaluar fragmentos largos con precision.
- Busqueda empresarial multilingue: en corpus con documentos en espanol, ingles y chino, el modelo puntua resultados de forma consistente gracias a su calibracion multilingue y a la fidelidad de ranking frente a BF16.
- Servicio en GPUs de consumo: desplegado en una RTX 3080 o 3090 con vLLM, ofrece entre 16.034 y 18.431 tok/s de throughput de prefill, adecuado para equipos pequenos o despliegues on-premise.
- Atencion al cliente con recuperacion de conocimiento: el modelo reordena articulos de ayuda y respuestas de FAQ antes de pasarlos a un LLM generador, reduciendo el contexto irrelevante y el coste de tokens.
- Filtrado de resultados en motores de busqueda internos: con 0,55 QPS a concurrencia 4 en RTX 3080 y latencias de 2,3 a 7,3 segundos segun carga, es viable para busquedas documentales de volumen moderado.
- Evaluacion de calidad de recuperacion: la alta correlacion con BF16 (Pearson 0,999985, MAE 0,00098) permite usarlo como juez de relevancia en experimentos de evaluacion sin introducir sesgo apreciable de cuantizacion.
- Despliegue en infraestructura legacy: al funcionar en SM75-SM89 (T4, L4, A10, A100), permite modernizar servicios de ranking en hardware que no dispone de Tensor Cores FP8.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en NVIDIA RTX 3080 20 GB con vLLM 0.20.2:

| Carga de trabajo | FP8 online (Marlin) | W8A8 INT8 (CutlassInt8) | Mejora |
|---|---:|---:|---:|
| Throughput de prefill saturado | 7.077-7.882 tok/s | 16.034-18.431 tok/s | 2,3x |
| c=1, 48 docs x ~1.100 caracteres (~56K tok) | 7.947 ms | 3.507 ms | 2,27x |
| c=1, 45 docs x ~650 caracteres (~33K tok) | 4.404 ms | 1.889 ms | 2,33x |
| c=1, 20 docs x ~450 caracteres (~10,5K tok) | 1.395 ms | 587 ms | 2,38x |
| c=4, 45 docs x ~650 caracteres | ~18-20 s (timeouts) | 7.308 ms (0,55 QPS) | ~2,5x |
| c=4, 20 docs x ~450 caracteres | 5.338 ms (0,75 QPS) | 2.281 ms (1,75 QPS) | 2,34x |
| Memoria de pesos / carga en frio | 4,14 GiB / 19,8 s | 4,18 GiB / 2,1-2,6 s | 7,6x mas rapida |

Fidelidad de ranking frente a BF16:

| Metrica | Valor |
|---|---|
| Correlacion de Pearson (20 pares ZH/EN/ES/RU) | 0,999985 |
| MAE | 0,00098 |
| Media de puntuaciones positivas (INT8 vs BF16) | 0,9994 vs 0,9996 |
| Media de puntuaciones negativas (INT8 vs BF16) | 0,1042 vs 0,1028 |
| Benchmark de 50 preguntas reales (7 dimensiones) | 50/50 (100,0%) de acierto, igual que BF16/FP8 |
| Latencia extremo a extremo de recuperacion | 2.086 ms frente a 4.097 ms del baseline |

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,18 GiB para los pesos en INT8, mas memoria para cache KV y buffers de activacion; el despliegue real necesita algo mas, pero cabe holgadamente en GPUs de 8-10 GB.
- GPUs objetivo: NVIDIA Turing, Ampere y Ada (SM75-SM89), incluidas RTX 3080, RTX 3090, A100, A10, L4 y T4.
- Cabe en GPU de consumo: si, en RTX 3080, RTX 3090 y cualquier GPU Ampere o Ada con al menos 8 GB de VRAM.
- Opciones de despliegue: vLLM >= 0.20.2 con deteccion automatica de `compressed-tensors` W8A8 INT8; no debe pasarse `--quantization fp8`. Es necesario usar `--runner pooling --convert classify`, los `--hf-overrides` indicados en la model card y la plantilla de chat oficial.
- Latencia y throughput: en RTX 3080 20 GB, 16.034-18.431 tok/s de prefill saturado; latencias de 587 ms a 7.308 ms en las cargas medidas; carga en frio de 2,1-2,6 s.
- No se indica soporte para llama.cpp, Ollama ni TGI en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-Reranker-4B-W8A8-INT8 (este) | 4.021 M | hasta 5.120 en el ejemplo de servicio | compressed-tensors W8A8 INT8 | apache-2.0 | Optimizado para Tensor Cores INT8 en SM75-SM89 |
| Qwen/Qwen3-Reranker-4B (base) | 4.021 M | no disponible | BF16 safetensors | apache-2.0 | Referencia de fidelidad; mas lento en prefill en Ampere/Turing |
| Qwen3-Reranker-4B en FP8 online (Marlin) | 4.021 M | no disponible | FP8 | apache-2.0 | 2,3x menos throughput que INT8 en RTX 3080 |
| Qwen3-Reranker-4B en W4A16 (GPTQ/AWQ) | 4.021 M | no disponible | INT4 peso-only | apache-2.0 | Acelera decode, no prefill; no aprovecha INT8 nativo |

No se dispone en la informacion proporcionada de comparativas con rerankers de otros fabricantes (por ejemplo, de la familia BGE o Cohere); se indica como no disponible.

## Limitaciones y advertencias

- Es un modelo exclusivamente de ranking: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- La cuantizacion introduce un error pequeno pero no nulo (MAE 0,00098); en dominios muy sensibles conviene validar contra BF16.
- La calibracion de SmoothQuant se hizo en ZH, EN, ES y RU; el comportamiento en otros idiomas no esta verificado en la informacion disponible.
- El ejemplo de servicio limita el contexto a 5.120 tokens; documentos mas largos requeriran truncado o ajuste de configuracion.
- Requiere vLLM >= 0.20.2 y una configuracion especifica (`--hf-overrides`, plantilla de chat); un despliegue incorrecto puede degradar resultados.
- No hay soporte documentado para llama.cpp, Ollama o TGI.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; es una publicacion reciente sin validacion comunitaria amplia.
- Licencia apache-2.0: permite uso comercial, pero conviene conservar los avisos de licencia y verificar las condiciones del modelo base Qwen3-Reranker-4B.
- Riesgo de sesgo heredado del modelo base y de los datos de entrenamiento originales, no documentado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bowmanslayer/Qwen3-Reranker-4B-W8A8-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Documentacion de compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Paper de SmoothQuant: https://arxiv.org/abs/2211.10438
