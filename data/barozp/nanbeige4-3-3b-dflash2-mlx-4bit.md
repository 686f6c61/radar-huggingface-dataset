# barozp/Nanbeige4.3-3B-Dflash2-MLX-4bit

## Resumen

Nanbeige4.3-3B-Dflash2-MLX-4bit es una conversion a 4 bits en formato MLX del modelo borrador (draft model) oficial Nanbeige/Nanbeige4.3-3B-Dflash2, publicado por el usuario barozp. No es un modelo generativo autonomo: se trata de un draft model de decodificacion especulativa basado en difusion por bloques (DFlash2) que debe emparejarse con el modelo objetivo Nanbeige/Nanbeige4.3-3B para acelerar la inferencia en Apple Silicon. El archivo pesa 683,0 MiB y se distribuye en safetensors con cuantizacion afina de 4 bits.

Su relevancia radica en que el draft oficial solo se publica en BF16 para SGLang y vLLM, por lo que esta build cubre el hueco de los runtimes MLX en macOS. Segun las mediciones del autor en un Apple M5 Pro con 24 GB de memoria unificada, el emparejamiento con el objetivo tambien cuantizado a 4 bits eleva la decodificacion de 50,28 a 85,00 tokens/s (1,69x) con 2,91 tokens por paso y un coste adicional de 0,669 GiB de memoria Metal en pico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 block-diffusion draft model (config declara `model_type: qwen3`, arquitectura `DFlash2DraftModel`, 5 capas de draft) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine con `group_size=64` en 35 proyecciones lineales; 46 tensores restantes en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 683,0 MiB; existe variante MLX 8-bit y builds GGUF de terceros |

## Arquitectura y entrenamiento

El modelo es un draft model de decodificacion especulativa que emplea difusion por bloques DFlash2 sobre un objetivo con arquitectura de capas desenrolladas (22 capas x 2 bucles = 44 capas). La configuracion conservada en `config.json` incluye `block_size=8`, `target_layer_ids=[1, 10, 22, 32, 40]`, `mask_token_id=166143`, `selector_rank=256` y `selector_top_k=16`. El draft consta de 5 capas con proyecciones de atencion y MLP, un proyector de fusion `fc` bidimensional, convoluciones causales agrupadas y un selector de candidatos de bajo rango.

La conversion se realizo el 9 de diciembre de 2026 en Google Colab con una A100 usando `mlx 0.32.5`. Se aplico cuantizacion afina round-to-nearest de MLX a las 35 proyecciones lineales (`q/k/v/o_proj`, `gate/up/down_proj`), mientras que normas, proyector `fc`, kernels de convolucion y proyecciones del selector se copiaron sin cambios en BF16. No se uso datos de calibracion. No se dispone de informacion sobre el entrenamiento original del draft (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- No genera texto de forma autonoma: actua exclusivamente como borrador para decodificacion especulativa junto a un objetivo Nanbeige4.3-3B.
- Propone bloques de hasta 8 tokens por paso que el modelo objetivo verifica en paralelo.
- Soporte de tool calling: no disponible (depende del modelo objetivo).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad propia; heredada del objetivo.
- Capacidades multilingues: limitadas a ingles y chino segun los metadatos del modelo.
- Capacidad especial: decodificacion especulativa por difusion de bloques (DFlash2), con captura de estados ocultos a traves de ambos bucles del objetivo.

## Casos de uso

- Aceleracion de inferencia local en Mac: emparejado con barozp/Nanbeige4.3-3B-MLX-4bit en un Apple M5 Pro, reduce el tiempo de decodificacion de 50,28 a 85,00 tokens/s en tres prompts, lo que hace viable la generacion interactiva en equipos de consumo con memoria unificada.
- Asistentes de codigo en local para Apple Silicon: en el prompt de programacion en Python medido, la decodificacion pasa de 50,55 a 86,05 tokens/s con 2,94 tokens por paso, adecuado para autocompletado y generacion de scripts sin conexion.
- Razonamiento matematico interactivo: el prompt de razonamiento matematico alcanza 115,39 tokens/s frente a 49,36 sin draft (4,10 tokens por paso), util para tutoria o resolucion de problemas paso a paso en local.
- Generacion de prosa tecnica en lotes: con 66,63 tokens/s frente a 50,96 en prosa tecnica, sirve para redactar documentacion o resumenes en entornos sin GPU dedicada.
- Evaluacion y prototipado de decodificacion especulativa: permite a investigadores medir tasas de aceptacion y tokens por paso con distintos objetivos MLX (4-bit, 8-bit) antes de desplegar en produccion.
- Despliegue en portatiles con memoria limitada: el coste adicional de 0,669 GiB de memoria Metal en pico (3,989 GiB totales con el objetivo 4-bit) encaja en equipos de 16-24 GB de memoria unificada.

## Benchmarks y rendimiento

Mediciones del autor en Apple M5 Pro (24 GB de memoria unificada), macOS 27.2.1, oMLX 0.8.6rc1 con parche local para DFlash2, `mlx 0.32.5`, objetivo barozp/Nanbeige4.3-3B-MLX-4bit, `block_size=8`, greedy (`temperature=0.0`), 512 tokens nuevos por prompt, sin cache de prefijo:

| Prompt | Tokens de prompt | Tokens nuevos | Decode tok/s sin draft | Decode tok/s con DFlash2 | Tokens por paso | TTFT ms (sin draft → DFlash2) |
|---|---:|---:|---:|---:|---:|---:|
| Razonamiento matematico | 105 | 512 | 49,36 | 115,39 | 4,10 | 99,2 → 93,3 |
| Programacion Python | 62 | 512 | 50,55 | 86,05 | 2,94 | 75,0 → 69,2 |
| Prosa tecnica | 66 | 512 | 50,96 | 66,63 | 2,24 | 89,5 → 82,3 |
| **Los tres** | 233 | 1.536 | 50,28 | 85,00 | 2,91 | 87,9 → 81,6 |

Memoria Metal en pico: 3,320 GiB sin el draft y 3,989 GiB con el. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 683,0 MiB de pesos en disco; 0,669 GiB adicionales de memoria Metal en pico respecto al objetivo solo (3,989 GiB totales con el objetivo 4-bit).
- GPU recomendadas: Apple Silicon con memoria unificada; el autor midio en Apple M5 Pro con 24 GB. No hay datos para A100, H100 ni RTX 4090, ya que el formato MLX es especifico de Apple Silicon.
- Cabe en GPU de consumo: si, en Mac con chip Apple Silicon; no es ejecutable en GPU NVIDIA/AMD con MLX.
- Opciones de despliegue: oMLX 0.8.6rc1 con parche local para DFlash2 en objetivos `nanbeige` (no incluido en upstream a 14 de diciembre de 2026). El objetivo solo funciona con mlx-lm. mlx-lm y LM Studio no han sido probados con este draft. Existen builds GGUF de terceros para llama.cpp (aj9o9/Nanbeige4.3-3B-Dflash2-GGUF), no comparadas.
- Latencia y throughput: 85,00 tokens/s de decodificacion agregados (1,69x sobre 50,28), TTFT de 81,6 ms frente a 87,9 ms, 2,91 tokens por paso.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| barozp/Nanbeige4.3-3B-Dflash2-MLX-4bit | MLX 4-bit | 683,0 MiB | apache-2.0 | Hugging Face | Medido: 85,00 tok/s con objetivo 4-bit en M5 Pro |
| barozp/Nanbeige4.3-3B-Dflash2-MLX-8bit | MLX 8-bit | no disponible | apache-2.0 | Hugging Face | No medido |
| Nanbeige/Nanbeige4.3-3B-Dflash2 (oficial) | BF16 | no disponible | no disponible | Hugging Face | Para SGLang y vLLM; fidelidad del 4-bit frente a este no medida |
| aj9o9/Nanbeige4.3-3B-Dflash2-GGUF | GGUF | no disponible | no disponible | Hugging Face | Para llama.cpp; no comparado |

No se encontro otra build MLX de Nanbeige4.3-3B-Dflash2 en Hugging Face a 14 de diciembre de 2026.

## Limitaciones y advertencias

- No genera texto por si solo: requiere un runtime con soporte DFlash2 para objetivos `nanbeige` con estados ocultos capturados en ambos bucles.
- El parche de oMLX necesario no esta en upstream (v0.8.6rc2 ni main a 14 de diciembre de 2026), por lo que no existe un comando publico para ejecutar el par.
- Fidelidad no medida: no se evaluo la KLD ni la longitud de aceptacion de este draft 4-bit frente al draft BF16.
- Las salidas greedy con draft no son identicas a la decodificacion simple: los hashes difieren en los tres prompts y la salida matematica diverge ya en las primeras frases; el efecto sobre la calidad no se midio.
- Aceptacion desconocida en objetivos abliterated (Uncensored-MLX-4bit/8bit), ya que el draft se entreno para el modelo original.
- Idiomas limitados a ingles y chino segun los metadatos; el rendimiento en castellano no esta documentado.
- La revision concreta del modelo fuente BF16 utilizada en la conversion no quedo registrada.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de soporte upstream en oMLX limita el despliegue en produccion.

## Enlaces

- Repo Hugging Face: https://huggingface.co/barozp/Nanbeige4.3-3B-Dflash2-MLX-4bit
- Draft oficial BF16: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Modelo objetivo: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Objetivo MLX 4-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-4bit
- Objetivo MLX 8-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-8bit
- Hermano MLX 8-bit del draft: https://huggingface.co/barozp/Nanbeige4.3-3B-Dflash2-MLX-8bit
- Objetivos Uncensored MLX 4-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-4bit
- Objetivos Uncensored MLX 8-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-8bit
- Build GGUF de terceros: https://huggingface.co/aj9o9/Nanbeige4.3-3B-Dflash2-GGUF
- mlx-lm: https://github.com/ml-explore/mlx-lm
