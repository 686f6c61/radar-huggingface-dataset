# Jakevin/Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-16GB-MLX

## Resumen

Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-16GB-MLX es un empaquetado en formato MLX de un modelo Qwen4 MoE de 35.000 millones de parametros totales con 3.000 millones activos (A3B), modificado con una arquitectura de bucle de 8 capas Expert-Tied (L16..23) denominada MiMiMo (opcion B). Lo publica el usuario Jakevin en Hugging Face y deriva del checkpoint BF16 Jakevin/Qwen4-35B-A3B-loop-MiMiMo-BF16.

El problema que aborda es la ejecucion en Apple Silicon con un presupuesto de memoria de hasta 16 GB: el tronco cuantizado Speed-D3 v2 combina cuantizacion mixta de 4/3/2 bits con rotacion Hadamard por bloques de 128 (Block-128 RHT) en las capas L10..29, y la segunda pasada del bucle reutiliza los expertos enrutados congelados en 2 bits mientras ejecuta copias independientes en BF16 de router, experto compartido, gate, GDN/QSA, Hyper-Connections y RMSNorms. El repositorio ocupa 16,1 GB y la licencia es Apache 2.0.

Es relevante para desarrolladores que quieran prototipar modelos MoE de gran tamano en Mac con MLX, aunque se trata de un experimento de autor individual, con cero descargas y cero likes en el momento de la consulta, sin idiomas declarados y sin datos de entrenamiento publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con bucle de 8 capas Expert-Tied (L16..23), GDN/QSA y Hyper-Connections |
| Parametros totales | 35B segun la denominacion del modelo (recuento no verificado por el autor) |
| Parametros activos | 3B segun la denominacion del modelo (A3B); recuento no verificado |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta 4/3/2 bits con Block-128 Hadamard RHT (tronco, L10..29) y BF16 en el adaptador de segunda pasada; tabla PLE en BF16 con streaming |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de un trunk Qwen4 MoE con expertos enrutados (`switch_mlp`), experto compartido, gate, GDN/QSA, Hyper-Connections y RMSNorms. Sobre esa base se aplica un bucle Expert-Tied de 8 capas (L16..23) en el que la segunda pasada reutiliza de forma estricta los expertos enrutados congelados en 2 bits con RHT, pero ejecuta copias independientes de todos los demas parametros en BF16 (`mimimo_optB_mlx_bf16.safetensors`, 713,48 MB). Ademas, se aplica una cuantizacion mixta de 4/3/2 bits con rotacion Hadamard por bloques de 128 en las capas L10..29 para comprimir el tronco a 15,41 GB.

La inferencia requiere la tabla PLE (Parallel Layer Experts) en BF16 `Qwen4-35B-A3B-BF16-PLE`, transmitida mediante `ple_stream.py` con consumo cero de RAM adicional, de forma coherente con el esquema Speed-D3 v2. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de 35B totales y 3B activos.
- Razonamiento y conocimiento cientifico-tecnico: el autor reporta 71,00% en MMLU-STEM-200 y 89,00% en ARC-C-200.
- Multiples pasadas sobre un subconjunto de capas (bucle L16..23), lo que incrementa la profundidad efectiva sin anadir parametros al tronco cuantizado.
- Ejecucion nativa en Apple Silicon mediante MLX, con runtime autonomo incluido (`mimimo_full_mlx.py`, `load_v2.py`).
- Comparticion de expertos entre pasadas (Expert-Tied) para mantener el presupuesto de memoria.
- No hay informacion sobre soporte de tool calling, function calling, agentes, capacidades multilingues, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Prototipado de modelos MoE en Mac con memoria limitada: el empaquetado Speed-D3 v2 cabe en un presupuesto de 16 GB en Apple Silicon M4 Pro de 64 GB y permite ejecutar un MoE de 35B en local para experimentar con arquitecturas de bucle Expert-Tied.
- Investigacion sobre bucle de capas (looped LLM): el modelo mantiene expertos congelados en 2 bits entre pasadas y adaptadores BF16 independientes, lo que facilita estudiar el efecto de la segunda pasada frente a una unica pasada (PPL de 8,7787 con `stock_t1` frente a 7,7289 con `optB`, T=2).
- Evaluacion de cuantizacion mixta 4/3/2 bits con rotacion Hadamard: el autor compara calidad (MMLU-STEM-200: 70,50% frente a 71,00%; ARC-C-200: 87,00% frente a 89,00%) y rendimiento (decodificacion de 43,75 tok/s frente a 34,23 tok/s) para validar la tecnica Block-128 RHT en capas L10..29.
- Generacion offline en portatiles Apple: con el runtime MLX incluido y streaming de la tabla PLE en BF16 se puede lanzar inferencia local sin cargar el modelo completo en RAM.
- Benchmarking reproductible en hardware de consumo: el autor reporta metricas medibles (PPL WT-2 20c, MMLU-STEM-200, ARC-C-200, prefill y decode) que sirven como referencia para comparar configuraciones de cuantizacion.
- Base para fine-tuning experimental: al derivar de un checkpoint BF16, el reparto de pesos (trunk cuantizado + adaptador BF16) permite aislar los parametros de segunda pasada y adaptarlos por separado.

## Benchmarks y rendimiento

Datos reportados por el autor en Apple Silicon M4 Pro 64 GB:

| Modelo | WT-2 20c PPL | MMLU-STEM-200 | ARC-C-200 | Prefill | Decode |
|---|---|---|---|---|---|
| Speed-D3 v2 (`stock_t1`) | 8,7787 | 70,50% (141/200) | 87,00% (174/200) | 503,9 tok/s | 43,75 tok/s |
| Speed-D3 v2 16GB MLX (`optB`, T=2) | 7,7289 | 71,00% (142/200) | 89,00% (178/200) | 427,68 tok/s | 34,23 tok/s |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU completo, HumanEval o GSM8K) en la informacion disponible.

## Requisitos de hardware

- Presupuesto de memoria objetivo del empaquetado: hasta 16 GB para el tronco cuantizado (15,41 GB en safetensors), mas 713,48 MB del adaptador BF16 y la tabla PLE en BF16 transmitida con consumo cero de RAM adicional.
- Hardware de referencia medido: Apple Silicon M4 Pro con 64 GB de memoria unificada; no hay datos de otros chips Apple ni de GPU NVIDIA/AMD.
- Inferencia en GPU de consumo (RTX 4090, etc.): no disponible, ya que el formato publicado es MLX y el runtime no cubre CUDA.
- Opciones de despliegue: runtime MLX autonomo incluido (`mimimo_full_mlx.py`, `load_v2.py`, `ple_stream.py`, `abliteration_gate.py`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput en el hardware de referencia: prefill de 427,68 tok/s y decode de 34,23 tok/s en configuracion `optB` con T=2; 503,9 tok/s de prefill y 43,75 tok/s de decode en `stock_t1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-16GB-MLX | 35B totales / 3B activos (no verificado) | No disponible | MMLU-STEM-200 71,00%; ARC-C-200 89,00%; decode 34,23 tok/s en M4 Pro | Apache 2.0 | Hugging Face, 0 descargas |
| Speed-D3 v2 (`stock_t1`) | Base del mismo tronco | No disponible | MMLU-STEM-200 70,50%; ARC-C-200 87,00%; decode 43,75 tok/s | Apache 2.0 segun la ficha | Repositorio del autor |
| Qwen4-35B-A3B-loop-MiMiMo-BF16 | 35B totales / 3B activos (no verificado) | No disponible | No disponible | Apache 2.0 segun la ficha | Checkpoint base en Hugging Face con el mismo autor |

No hay datos disponibles de otros modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica que el recuento de parametros no esta verificado; no debe inferirse el tamano de los pesos ni la VRAM a partir de la denominacion 35B-A3B.
- Modelo experimental de autor individual: cero descargas y cero likes en el momento de la ficha, sin validacion independiente.
- Requiere un archivo PLE externo (`Qwen4-35B-A3B-BF16-PLE`) transmitido con `ple_stream.py`; sin el la inferencia no funciona correctamente.
- Restriccion de plataforma: el formato y el runtime son exclusivamente MLX, por lo que no hay ruta de despliegue documentada en CUDA ni en CPU.
- Cuantizacion agresiva (2 bits con RHT en expertos enrutados, mixta 4/3/2 en el tronco): riesgo de degradacion en tareas fuera de los benchmarks reportados (solo 200 muestras en MMLU-STEM y ARC-C).
- Papers, blogs y demos no disponibles.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Idiomas soportados no declarados; el rendimiento multilingue no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los checkpoints derivados deben verificarse individualmente.
- Longitud de contexto no disponible, lo que impide garantizar escenarios de conversacion o documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-16GB-MLX
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-BF16
- Tabla PLE BF16 requerida `Qwen4-35B-A3B-BF16-PLE`: enlace no disponible
- Papers, blogs y demos: no disponibles
