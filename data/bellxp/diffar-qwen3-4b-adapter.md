# BellXP/DiffAR-Qwen3-4B-Adapter

## Resumen

DiffAR-Qwen3-4B-Adapter es un adaptador de tipo LoRA de 615,51 MiB en `bfloat16` que convierte el modelo base congelado Qwen/Qwen3-4B en un modelo de lenguaje de difusión por bloques (block-diffusion) con esquema `31/5` y tamano de bloque `S=16`. Lo desarrolla el usuario BellXP y se distribuye bajo licencia Apache 2.0. El adaptador anade 322.706.944 parametros entrenables (el 8,02 % del total del modelo base, que tiene 4.022.620.032 parametros) y mantiene una deriva nula respecto a la generacion autorregresiva limpia (Clean-AR) del Qwen3-4B original: 0,0 de diferencia maxima absoluta.

El objetivo es acelerar la inferencia mediante decodificacion por difusion de bloques con refresco parcial (strides `k ∈ {16, 8, 4, 1}`), manteniendo la calidad del modelo autorregresivo. La arquitectura resultante combina 31 capas de encoder con 5 capas de decoder causal `fuse+cs+ar`, con una ventana de contexto y un vocabulario valido de 151.669 tokens mas un token de mascara (`mask_token_id=151669`). El adaptador se entreno sobre 62.910 millones de tokens en dos fases (pre-adaptacion con FineWeb-Edu y annealing on-policy con rollouts del propio Qwen3-4B).

La relevancia actual radica en que propone una via de aceleracion de inferencia (hasta 7,94x frente a HF eager y 4,70x frente a `k=1` en el mejor caso) sin reentrenar el modelo base, con paridad exacta en generacion greedy con CUDAGraph y con resultados de benchmarks medidos frente al Qwen3-4B original en GSM8K, MATH-500 y HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion sobre transformer: 31 capas encoder + 5 capas decoder causales `fuse+cs+ar` (esquema `31/5`), tamano de bloque `S=16`, `rotary_base=1.000.000`, sin normalizacion final en encoder (`--diffar-no-encoder-final-norm`) |
| Parametros totales | 4.022.620.032 (modelo base Qwen3-4B congelado) + 322.706.944 parametros entrenables del adaptador (8,02 % del base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; los benchmarks con modo thinking usan `seq_length=8192` |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en `bfloat16`; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | no disponibles (heredados del modelo base Qwen3-4B, no documentados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 292 tensores `bf16`, 645.413.888 bytes) |

## Arquitectura y entrenamiento

El adaptador transforma el Qwen3-4B congelado en un modelo de difusion por bloques mediante un esquema `31/5`: 31 capas de encoder seguidas de 5 capas de decoder causal con flujo `fuse+cs+ar`. Emplea Stream-Routed Saddle-Free Gated LoRA con rango `r=128` y `alpha=256`, con `lora_clean_stream=off`. El tamano de bloque es `S=16` y el vocabulario valido es de 151.669 tokens, con `mask_token_id=151669` y `eod_token_id=151645` (`<|im_end|>`). La eleccion del reparto `31/5` se justifica mediante un analisis de lente Ridge sobre la norma RMS unitaria residual (`Residual Unit-RMS Ridge Lens`), que identifica una rodilla post-meseta en `L22` y una convergencia Instruct/Base en `L31` (KL calibrada de 1,21 nats en FineWeb y 0,58 nats en GSM8K).

El entrenamiento se realizo con KL directa de limpio a ruidoso (`KL=1.0, T=1.0, CE=0.0, TV=0.0`) sobre los 151.669 tokens validos, usando logits del profesor Clean-AR congelado obtenidos del mismo pase forward de doble flujo. El calendario de corrupcion `bc_full50` combina un 50 % de bloques totalmente enmascarados (`cut=0`) y un 50 % de prefijo causal uniforme (`cut ~ Uniform{0..S-1}`). El entrenamiento se dividio en dos fases: la fase 1 (iteraciones 0 a 30.000, 31,46B tokens) con 100 % FineWeb-Edu y warmup de 954 iteraciones hasta una meseta WSD de `2,5e-4`; y la fase 2 (iteraciones 30.000 a 60.000, 31,46B tokens) con annealing WSD on-policy dual-mode, usando un 60 % de rollouts de Qwen3-4B (46,96 % `no_thinking` + 53,04 % `thinking`, sin solapamiento de 32/64-gramas con el conjunto de validacion) y un 40 % de replay de FineWeb-Edu. El decaimiento coseno de LR en la fase 2 fue de `2,5e-4` a `2,0e-5` (decaimiento 10x), con una correccion posterior de un bug de herencia de `min_lr` en el planificador de Megatron-LM.

## Capacidades

- Generacion de texto autorregresiva equivalente al Qwen3-4B original (deriva Clean-AR de 0,0 en `bf16`).
- Decodificacion por difusion de bloques con refresco parcial configurable (`k ∈ {16, 8, 4, 1}`), permitiendo intercambiar calidad por velocidad.
- Razonamiento matematico (GSM8K, MATH-500) y generacion de codigo (HumanEval), heredados del modelo base.
- Modo `thinking` y modo `no_thinking` (el entrenamiento de la fase 2 cubre ambos con rollouts etiquetados).
- Paridad exacta con generacion greedy con CUDAGraph en todos los valores de `k` probados.
- Soporte de tool calling / function calling: no documentado en la model card (heredado potencialmente del base, pero no verificado).
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modo `thinking` y la longitud de contexto de 8.192 tokens en los benchmarks lo permiten de forma indirecta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Aceleracion de inferencia en produccion: el adaptador permite servir Qwen3-4B con decodificacion por bloques a `k=16`, alcanzando 418,11 tok/s con `Lp=256, B=1` (7,94x frente a HF eager y 4,70x frente a `k=1`), lo que reduce coste por token en entornos con GPU limitada.
- Generacion de codigo en pipelines de CI/CD: con `k=4` en HumanEval se obtiene un 72,56 % frente al 81,10 % del Clean-AR, una perdida de 8,54 puntos que puede ser aceptable en tareas de autocompletado o revision donde la latencia importa mas que la precision maxima.
- Razonamiento matematico en produccion: con `k=4` en GSM8K se alcanza un 89,84 % (solo 0,83 puntos por debajo del Clean-AR) y en MATH-500 un 66,60 % (-1,60), lo que permite usar el modelo en tutoria automatica o resolucion de problemas con una latencia menor.
- Despliegue en GPUs de consumo: al ser un adaptador de 615,51 MiB sobre un modelo de 4B en `bf16`, el conjunto completo cabe en GPUs de consumo con suficiente VRAM (ver seccion de hardware), permitiendo experimentacion local con decodificacion por difusion.
- Servicio por lotes de alta concurrencia: con `B=8` y `Lp=256` a `k=16` se alcanzan 1.911,38 tok/s y con `B=16` se superan los 2.643 tok/s, adecuado para procesamiento masivo de documentos o resumenes.
- Evaluacion comparativa de metodos de difusion: el adaptador sirve como referencia reproducible para investigar decodificacion por bloques sobre modelos autorregresivos existentes sin reentrenar el base, gracias a la paridad exacta con Clean-AR y a los checkpoints de evaluacion publicados.
- Prototipado de agentes con modo thinking: los benchmarks en modo `thinking` con `seq_length=8192` y `max_new_tokens=4096` muestran que el modelo puede sostener razonamientos largos, aunque con mayor tasa de respuestas sin cerrar (12,3 % en GSM8K a `k=8`).

## Benchmarks y rendimiento

### Likelihood en validacion retenida (`val.bin`, 64 filas, 130.048 tokens puntuados)

| Stride `k` | Noisy NLL | PPL | Clean-AR NLL | KL vs Clean | TV vs Clean |
|---|---:|---:|---:|---:|---:|
| `k=16` (refresco de bloque) | 2,9026 | 18,22 | 2,5349 | 0,5824 | 0,2987 |
| `k=8` (stride-8) | 2,7933 | 16,34 | — | — | — |
| `k=4` (stride-4) | 2,6899 | 14,73 | — | — | — |

### Downstream `no_thinking` (`eval_v12_suite.py`, `eod_token_id=151645`, mismos prompts y evaluadores)

| Tarea (`n`) | Qwen3-4B Clean-AR | DiffAR `k=4` (Δ) | DiffAR `k=8` (Δ) | DiffAR `k=16` (Δ) |
|---|---:|---:|---:|---:|
| GSM8K (1.319) | 90,67 % | 89,84 % (-0,83) | 86,66 % (-4,01) | 79,98 % (-10,69) |
| MATH-500 (500) | 68,20 % | 66,60 % (-1,60) | 62,60 % (-5,60) | 49,60 % (-18,60) |
| HumanEval (164) | 81,10 % | 72,56 % (-8,54) | 62,20 % (-18,90) | 42,68 % (-38,42) |

### Downstream `thinking` (`seq_length=8192`, `max_new_tokens=4096`, `eod_token_id=151645`)

| Tarea (`n`) | Qwen3-4B Clean-AR (vLLM 0.21.0) | DiffAR `k=8` (Δ, sin cerrar, tok medios, tok/s/GPU) | DiffAR `k=16` (Δ, sin cerrar, tok medios, tok/s/GPU) |
|---|---:|---:|---:|
| GSM8K (1.319) | 87,11 % (9,1 % sin cerrar) | 83,32 % (-3,79, 12,3 % sin cerrar, 2.198,4, 76,2) | 77,33 % (-9,78, 17,7 % sin cerrar, 2.445,8, 92,2) |
| MATH-500 (500) | 54,80 % (38,0 % sin cerrar) | 46,40 % (-8,40, 46,0 % sin cerrar, 3.366,4, 75,9) | 34,20 % (-20,60, 61,6 % sin cerrar, 3.611,5, 92,3) |
| HumanEval (164) | 70,73 % (25,6 % sin cerrar) | 50,61 % (-20,12, 43,9 % sin cerrar, 3.197,0, 75,9) | 29,88 % (-40,85, 63,4 % sin cerrar, 3.538,3, 92,2) |

### Throughput exclusivo L20X (`gen_len=256`, Tier 1-3 Static KV + CUDAGraph)

| Config (`Lp, B`) | `k=16` (tok/s) | `k=8` (tok/s) | `k=4` (tok/s) | `k=1` (tok/s) | Eager HF AR (tok/s) |
|---|---:|---:|---:|---:|---:|
| `Lp=256, B=1` | 418,11 (4,70x vs `k=1`, 7,94x vs HF) | 334,79 | 240,02 | 89,02 | 52,69 |
| `Lp=1024, B=1` | 350,97 | 279,71 | 198,65 | — | 53,47 |
| `Lp=256, B=8` | 1.911,38 | 1.517,30 | 1.075,28 | 391,01 | 422,95 |
| `Lp=256, B=16` | 2.643,34 | (dato truncado en la model card) | — | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 615,51 MiB en `bfloat16` y el modelo base Qwen3-4B tiene 4.022.620.032 parametros. En `bf16` el conjunto completo requiere aproximadamente 8-9 GB de VRAM (4B x 2 bytes + adaptador + overhead de KV cache), aunque la model card no proporciona una cifra oficial de VRAM.
- GPU recomendadas: los benchmarks de throughput se realizaron en una GPU L20X (mencionada como "Exclusive L20X Throughput"). No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no se confirma explicitamente compatibilidad con GPUs de consumo, pero por tamano (4B en `bf16` mas 0,6 GB de adaptador) deberia caber en GPUs con 12 GB o mas de VRAM; la model card no lo verifica.
- Opciones de despliegue: la libreria es `diffar` (no vLLM, llama.cpp, Ollama ni TGI). Los benchmarks comparan contra vLLM 0.21.0 para el Clean-AR de referencia y contra HF eager. El adaptador requiere el runtime `diffar` con soporte de CUDAGraph y Static KV (Tier 1-3).
- Latencia y throughput: 418,11 tok/s a `k=16` con `Lp=256, B=1`; 1.911,38 tok/s con `B=8`; 2.643,34 tok/s con `B=16` (dato parcial). En modo thinking, 76,2-92,3 tok/s por GPU con `k=8` y `k=16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K (no_thinking) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffAR-Qwen3-4B-Adapter (`k=4`) | 4,02B base + 0,32B adaptador | 8.192 (en benchmarks thinking) | 89,84 % | Apache 2.0 | Hugging Face (libreria `diffar`) |
| Qwen/Qwen3-4B (Clean-AR, referencia) | 4,02B | no disponible en la informacion | 90,67 % | Apache 2.0 | Hugging Face |
| DiffAR-Qwen3-4B-Adapter (`k=16`) | 4,02B base + 0,32B adaptador | 8.192 (en benchmarks thinking) | 79,98 % | Apache 2.0 | Hugging Face (libreria `diffar`) |

No se han proporcionado datos de otros modelos comparables de difusion de lenguaje en la informacion disponible. La comparativa se limita al modelo base Qwen3-4B y a las distintas configuraciones de stride del propio adaptador.

## Limitaciones y advertencias

- La calidad degrada de forma significativa al aumentar el stride: en HumanEval `no_thinking`, `k=16` pierde 38,42 puntos frente al Clean-AR (42,68 % vs 81,10 %), y en modo `thinking` la perdida llega a 40,85 puntos con un 63,4 % de respuestas sin cerrar.
- En modo `thinking` aumenta la proporcion de respuestas sin cerrar (unclosed) al subir `k`: de 9,1 % en Clean-AR a 17,7 % en `k=16` para GSM8K, y de 38,0 % a 61,6 % en MATH-500.
- El adaptador requiere la libreria `diffar` y no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, lo que limita su despliegue en infraestructuras estandar.
- La model card no documenta sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos; estos se heredan del modelo base Qwen3-4B y no se han evaluado en el adaptador.
- El checkpoint publicado corresponde a `iter_0060000`; la model card menciona un bug de herencia de `min_lr` en el planificador de Megatron-LM durante la fase 2 (ya corregido), lo que implica que el decaimiento de LR real fue de 10x en lugar del previsto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 23 de diciembre de 2026, por lo que no hay evidencia de uso en produccion ni validacion externa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B tiene su propia licencia (Apache 2.0 segun los tags), que debe respetarse conjuntamente.
- Los benchmarks de throughput se midieron en una GPU L20X con CUDAGraph y Static KV; los numeros pueden no ser reproducibles en otras GPU o configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/BellXP/DiffAR-Qwen3-4B-Adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
