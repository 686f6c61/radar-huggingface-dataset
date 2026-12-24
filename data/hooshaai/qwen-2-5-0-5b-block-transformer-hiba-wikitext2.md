# Hooshaai/qwen-2.5-0.5b-block-transformer-hiba-wikitext2

## Resumen

Este checkpoint es una variante experimental de `Qwen/Qwen2.5-0.5B` publicada por Hooshaai dentro de su proyecto NeuralOps Attention Surgery Zoo, un banco de pruebas controlado para comparar arquitecturas de atencion. El autor sustituye 18 de las 24 capas de atencion del modelo original por el operador `block_transformer_hiba` (BlockTransformerHIBA) y mantiene las 6 restantes con la atencion GQA original, configurando una topologia hibrida 3:1 que busca reducir la complejidad cuadratica sin perder del todo la capacidad de recuperacion global de contexto.

Tras el transplante, el modelo se somete a una destilacion de conocimiento en dos etapas sobre WikiText-2, partiendo de un modelo base de 494 millones de parametros (535.364.224 pesos contabilizados en el Hub), 24 capas, dimension oculta 896, 14 cabezas de consulta y 2 cabezas KV. Su interes practico hoy no es la calidad final, sino servir como experimento reproducible y auditable: pasa de una perplejidad de 114.801,79 justo despues de la cirugia a 399,26 tras la destilacion, frente a los 15,38 del profesor original.

El modelo se distribuye bajo licencia MIT, con pesos en safetensors y la libreria `neuralops`, y esta orientado a generacion de texto causal en ingles. Es una pieza de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con cirugia de atencion: 18/24 capas con `block_transformer_hiba` y 6/24 con GQA nativa; proporcion hibrida 3:1 |
| Parametros totales | 535.364.224 (metadatos del Hub); el base Qwen2.5-0.5B declara 494M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; los artefactos publicados son pesos completos en FP16 (1021,18 MB) mas un adaptador |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (neuralops) |

Especificaciones adicionales del operador y del modelo base:

| Parametro | Valor |
|---|---|
| Clase y familia NeuralOps | `BlockTransformerHIBA` (familia `adaptive`) |
| Clave de registro | `block_transformer_hiba` |
| Capas base | 24; D=896; Hq=14; Hkv=2; dh=64 |
| Soporte autoregresivo causal | Si |
| Manejo de GQA | Si |
| RoPE | Gestionado por adaptador (theta = 1.000.000) |
| Despacho de kernels | Tres niveles: CUDA / Triton / PyTorch |
| Capas transplantadas | Indices 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22 |
| Capas GQA nativas | Indices 3, 7, 11, 15, 19, 23 |

## Arquitectura y entrenamiento

BlockTransformerHIBA es una atencion jerarquica por bloques: aplica atencion densa dentro de cada bloque (intra-bloque), atencion dispersa top-k hacia bloques no locales (inter-bloque) y combina ambas puntuaciones en un unico softmax sobre `[intra_scores | inter_scores]`. Sobre el modelo base se aplica una sustitucion determinista de 18 de las 24 capas de decoder, envolviendo el operador en `QwenAttentionAdapter`, mientras que las capas 3, 7, 11, 15, 19 y 23 conservan la atencion GQA original como anclas de enrutamiento contextual y recuperacion. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con una unica `o_proj` (sin duplicar proyecciones de salida) y expansion de cabezas KV de 2 a 14.

El entrenamiento consiste en una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`) con longitud de secuencia 512. La etapa 1 es una alineacion de subespacio con backbone congelado (presupuesto del 30 %, 124 pasos), en la que solo se entrenan los modulos `self_attn` y las `layernorm`, manteniendo congelados embeddings, MLPs y `lm_head`, con pesos maestros en FP32 y AMP. La destilacion se ejecuto mediante la arquitectura de cacheado offline de representaciones de NeuralOps (seccion 21.1) sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM ocupada por el profesor. El autor no detalla en la informacion disponible la composicion exacta del dataset ni los hiperparametros completos de la segunda etapa.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Conversacion multi-turno (etiquetado `conversational` en el Hub), heredada del modelo base.
- Atencion hibrida subcuadratica con recuperacion global parcial gracias a las capas GQA ancla.
- Soporte de GQA y RoPE (theta = 1.000.000) a traves del adaptador `QwenAttentionAdapter`.
- Despacho de kernels en tres niveles (CUDA, Triton, PyTorch) para el operador transplantado.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion comparativa de arquitecturas de atencion: el checkpoint es una de las variantes del Attention Surgery Zoo y su proposito directo es medir en igualdad de condiciones el impacto de `block_transformer_hiba` frente a otras topologias sobre el mismo modelo base.
- Validacion de pipelines de destilacion: sirve como caso reproducible de destilacion en dos etapas con cacheado offline de representaciones, ejecutable en una unica RTX 3090 de 24 GB y sin mantener al profesor en VRAM.
- Pruebas de sustitucion modular de capas de atencion: los indices de las capas transplantadas y ancla estan documentados de forma determinista, lo que permite estudiar el efecto de distintas relaciones hibridas (por ejemplo 2:1 o 4:1) manteniendo el resto del stack intacto.
- Desarrollo y depuracion del operador `BlockTransformerHIBA`: validar el despacho CUDA/Triton/PyTorch y el adaptador de GQA en un modelo pequeno antes de escalar a tamanos mayores.
- Benchmarking de perplejidad en WikiText-2: punto de referencia para medir recuperacion tras cirugia (de 114.801,79 a 399,26) y comparar contra el profesor (15,38) en pipelines internos de evaluacion.
- Generacion de texto exploratoria en ingles sobre hardware domestico: con ~0,5B de parametros y pesos FP16 de 1021,18 MB, cabe en GPUs consumer para experimentos de prototipado, siempre que no se esperen resultados de calidad de produccion.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente) sobre el split de validacion de WikiText-2 (`wikitext-2-raw-v1`), secuencia 512, `batch_size=8`, `grad_accum=4`, en una RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Profesor: `Qwen/Qwen2.5-0.5B` | 15,38 | Perplejidad causal de referencia con GQA softmax exacta |
| Estudiante antes de KD | 114.801,79 | Inmediatamente tras el transplante de 18/24 capas |
| Estudiante tras KD | 399,26 | Perplejidad WikiText-2 post-destilacion ("WikiText-2 Post-KD Perplexity") |
| Delta absoluto | -114.402,54 | Cambio bruto de perplejidad logrado con la destilacion |
| Reduccion relativa | 99,65 % | Recuperacion respecto al pico posterior a la cirugia |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible. El autor marca la metrica de perplejidad como `verified: false` en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,0 GB solo de pesos (1021,18 MB declarados), mas KV cache y activaciones; con contexto corto y lote pequeno, encaja comodamente por debajo de 2 GB.
- El proceso de destilacion completo se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM destinada al profesor.
- Cabe en cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 3060, RTX 4060, RTX 4090); tambien es viable en CPU para pruebas puntuales, aunque sin cifras de latencia publicadas.
- El modelo se distribuye en la libreria `neuralops`; no consta en la informacion disponible que tenga soporte nativo en vLLM, llama.cpp, Ollama o TGI. El operador `BlockTransformerHIBA` ofrece despacho CUDA, Triton y PyTorch, de modo que la inferencia requiere el runtime de NeuralOps y el adaptador GQA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-block-transformer-hiba-wikitext2` | 535.364.224 (Hub) / 494M declarados en el base | No disponible | 399,26 (post-KD, autor) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | No disponible en la informacion | 15,38 | No disponible en la informacion | Hugging Face |
| Otras variantes del Attention Surgery Zoo | 0,5B (mismo base) | No disponible | No disponible | MIT | Leaderboard de Hooshaai |
| Alternativas de 0,5B de otros autores | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa cuantitativa con modelos de terceros no esta disponible en la informacion proporcionada; la unica referencia directa es el profesor `Qwen/Qwen2.5-0.5B`, cuyo valor de perplejidad (15,38) es veintiseis veces menor que el del estudiante destilado (399,26).

## Limitaciones y advertencias

- Perplejidad muy degradada: 399,26 frente a 15,38 del profesor, una diferencia de mas de un orden de magnitud que invalida su uso en tareas de calidad.
- Sesgos: no hay documentacion sobre sesgos en la informacion disponible; al derivar de Qwen2.5-0.5B, hereda los del modelo base y los acentuados por una destilacion sobre un corpus unico (WikiText-2).
- Riesgo elevado de alucinacion y de degradacion gramatical dado el nivel de perplejidad tras la cirugia.
- Solo ingles; cualquier uso en castellano queda fuera del alcance declarado.
- Longitud de contexto no documentada en la ficha; no asumir la ventana del modelo base.
- Restriccion practica de despliegue: la inferencia depende de la libreria `neuralops` y del adaptador `QwenAttentionAdapter`; la compatibilidad con ecosistemas estandar (vLLM, llama.cpp, Ollama, TGI) no esta verificada.
- La metrica de perplejidad esta marcada como no verificada (`verified: false`) por el propio autor; no hay evaluacion independiente.
- Aunque la licencia MIT permite uso comercial, el checkpoint es un artefacto de investigacion sin garantias de estabilidad.
- El modelo se actualizo por ultima vez el 2026-12-23 y lleva 307 descargas y 3 likes: comunidad muy pequena, sin soporte ni issues documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-block-transformer-hiba-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/block_transformer_hiba.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Leaderboard del Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de metricas brutas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de evaluacion: https://huggingface.co/datasets/Salesforce/wikitext
