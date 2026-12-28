# mtmattqq/Zhiyin-2-Motif-0.1B

## Resumen

Zhiyin 2 Motif 0.1B es un modelo de lenguaje de 103 millones de parámetros (más 50,3 millones en una tabla PLE cuantizada a INT8) desarrollado por mtmatt para el reordenamiento de candidatos en el método de entrada Zhuyin (Bopomofo) sin tonos en chino tradicional de Taiwán, integrado en el proyecto 知音 (Zhiyin). No es un modelo de propósito general: está entrenado desde cero para puntuar listas de candidatos en tiempo real dentro de un IME, con latencias p50 de 37,8 ms y p95 de 74,0 ms en Apple Silicon con MLX 8-bit.

El modelo combina un tronco Qwen3ForCausalLM de 12 capas con una tabla de embeddings n-grama (PLE, Layer-0) de 524.288 cubetas hash con 4 cabezas de bigramas y 4 de trigramas, fusionadas mediante una puerta dependiente del contexto. Se entrenó con 3.000 millones de tokens de chino tradicional taiwanés nativo más un 10 % de inglés, seguido de un cooldown de 120 millones de tokens y una destilación listwise de 60.000 ejemplos con anclaje MSE a partir de Qwen4-35B-A3B y Gemini Decision 2.

Su relevancia radica en que demuestra que un modelo de 0,1B entrenado específicamente para una tarea de reordenamiento puede superar a la generación anterior (Zhiyin-1 v0.3.0) con +58 puntos netos sobre 8.880 consultas reales, manteniendo un huella de disco de 159,5 MB en MLX 8-bit y 158,4 MB en GGUF Q8_0, lo que permite ejecución en dispositivo sin dependencias de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (12 capas, hidden_size=768, intermediate_size=1792, 8 cabezas de consulta, 4 cabezas KV, head_dim=128, rope_theta=100000, embeddings atados) + Layer-0 PLE (524.288 cubetas hash, 4 cabezas bigrama + 4 trigrama, head_dim=12, fusion con puerta contextual) |
| Parametros totales | 103.044.864 (tronco) + 50,3M en PLE INT8 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 (sin cuantizar), MLX 8-bit (group_size=64) con sidecar INT8 para PLE, GGUF Q8_0 con sidecar INT8 para PLE |
| Idiomas soportados | Chino tradicional (Taiwán) e inglés |
| Licencia | GPL-3.0-or-later (pesos y tokenizador); el código del IME Zhiyin es MIT |
| Formato de pesos | safetensors (bfloat16), MLX 8-bit (.npz), GGUF Q8_0 |

## Arquitectura y entrenamiento

El tronco es un transformer causal Qwen3 de 12 capas con 768 dimensiones ocultas, 1792 de dimensión intermedia, 8 cabezas de consulta y 4 cabezas KV (GQA), head_dim de 128 y rope_theta de 100000, con embeddings atados. A este tronco se le añade una tabla PLE (Probabilistic Layer-0 Embedding) en la capa 0 con 524.288 cubetas hash, 4 cabezas de bigramas y 4 de trigramas de dimensión 12, cuya salida se fusiona con la representación del token mediante una puerta dependiente del contexto. El tokenizador es un BPE unificado de 32.768 tokens para chino tradicional taiwanés, entrenado con pre-segmentación léxica, con tokens especiales `32765=<|key|>`, `32766=<|endoftext|>` y `32767=<|commit|>`; esta pre-segmentación reduce un 15,2 % los tokens por candidato y multiplica por 2,6 la tasa de caracteres individuales de dos caracteres frente a Zhiyin 1.

El entrenamiento consta de tres fases: preentrenamiento desde cero sobre 3.000 millones de tokens de chino tradicional taiwanés nativo con marcador `<|commit|>` más un 10 % de tokens en inglés; un cooldown de 120 millones de tokens con equilibrio coloquial; y destilación listwise de 60.000 ejemplos sin fugas con anclaje MSE a partir de dos profesores (Qwen4-35B-A3B y Gemini Decision 2). Los corpus públicos empleados incluyen `jed351/Traditional-Chinese-Common-Crawl-Filtered`, `erhwenkuo/wikipedia-zhtw`, `erhwenkuo/wikinews-zhtw`, `yentinglin/twllm-data`, cláusulas coloquiales filtradas de PTT de Taiwán (con test hold-out estricto, seed=20261223) y `wikimedia/wikipedia` para el 10 % de inglés técnico. No se usaron datos personales.

## Capacidades

- Reordenamiento de candidatos para IME Zhuyin (Bopomofo) sin tonos, en modos `full` y `butlast`.
- Generación de texto autorregresiva sobre el tronco Qwen3 (capacidad heredada del preentrenamiento, aunque el ajuste está orientado a la tarea de reranking).
- Puntuación de listas de candidatos mediante destilación listwise (comparación relativa entre candidatos, no solo puntuación absoluta).
- Manejo de contexto bilingüe chino tradicional de Taiwán e inglés, útil para cambio de código técnico.
- Integración con `llama.cpp` mediante inyección `llama_batch.embd` sin bifurcaciones del runtime.
- Ejecución en macOS Apple Silicon vía MLX 8-bit y en Linux/Windows vía GGUF Q8_0.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Reordenamiento de candidatos en un IME de escritorio en macOS: el modelo puntúa las listas de candidatos Zhuyin generadas por el motor de entrada y reordena según contexto, con latencia p50 de 37,8 ms y p95 de 74,0 ms en Apple Silicon MLX 8-bit, adecuado para interacción en tiempo real.
- Reordenamiento en IME para Linux y Windows: mediante el GGUF Q8_0 y la inyección `llama_batch.embd` en `llama.cpp` estándar, sin necesidad de bifurcar el runtime, con paridad numérica de 0,06-0,07 nats frente a MLX 8-bit.
- Escritura de chino tradicional taiwanés en entornos técnicos con cambio de código al inglés: el 10 % de inglés en el preentrenamiento permite puntuar candidatos que mezclan términos técnicos en inglés con texto en chino tradicional.
- Corrección contextual de frases coloquiales: el cooldown de 120 millones de tokens con equilibrio coloquial y las cláusulas de PTT filtradas mejoran el reranking en registros informales, donde Zhuyin sin tonos produce más ambigüedad.
- Despliegue en dispositivo con recursos limitados: 159,5 MB en disco y 431,6 MiB de RSS en reposo permiten ejecutar el modelo en portátiles Apple Silicon sin GPU dedicada.
- Evaluación comparativa de motores de IME: el modelo sirve como referencia reproducible (8.880 consultas, 480 públicas PTT+GSD y 1.000 personales causales por 6 estilos Zhuyin) para medir mejoras de un sistema de entrada frente a Zhiyin-1 v0.2.1 y v0.3.0.
- Investigación en reranking con embeddings n-grama: la arquitectura PLE con cubetas hash y puerta contextual es un caso de estudio para tareas de puntuación de listas cortas con presupuesto de parámetros muy reducido.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 8.880 consultas reales (480 públicas PTT+GSD y 1.000 personales causales × 6 estilos Zhuyin), en Apple Silicon con MLX 8-bit y Python puro:

| Sistema (MLX 8-bit) | Disco | Error público 480 | Error personal 1.000 | NS agrupado (k/c) | RSS en reposo | Latencia p50 / p95 | Neto vs. v0.2.1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Zhiyin-1 v0.2.1 (`V03=False`) | 106,3 MB | 21,83 pt | 18,56 pt | 1,601 | 362,2 MiB | 38,3 / 69,7 ms | Línea base |
| Zhiyin-1 v0.3.0 (`A0829` + `A0615`) | 106,3 MB | 21,49 pt | 18,56 pt | 1,596 | 362,4 MiB | 39,2 / 75,6 ms | +16 (p=0,18) |
| Zhiyin-2-Motif-0.1B (`3.0B + Anneal + 60K`) | 159,5 MB | 21,00 pt | 18,44 pt | 1,594 | 431,6 MiB | 37,8 / 74,0 ms | +58 (p=0,086) |

Frente a Zhiyin-1 v0.3.0 en las 8.880 consultas, Zhiyin-2-Motif-0.1B mejora +42 puntos (PTT +3, GSD +12, personal +27) y es más rápido tanto en p50 como en p95. La paridad numérica entre MLX 8-bit y `llama.cpp` Q8_0 (CPU, `gpu_layers=0`) con PLE en capa 0 es de 0,06-0,07 nats de deriva media absoluta con 100 % de acuerdo en el tokenizador. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 159,5 MB en disco en MLX 8-bit y 158,4 MB en GGUF Q8_0 (105,8 MB Q8_0 + 52,5 MB PLE INT8); RSS en reposo de 431,6 MiB en Apple Silicon.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en dispositivo. En Apple Silicon funciona vía MLX 8-bit; en Linux/Windows vía `llama.cpp` Q8_0 (se ha probado con `gpu_layers=0` en CPU).
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) por su tamaño inferior a 200 MB cuantizado, aunque el autor no publica pruebas con GPU dedicada.
- Opciones de despliegue: MLX (macOS), `llama.cpp` con inyección `llama_batch.embd` (Linux/Windows), GGUF Q8_0, transformers con safetensors en bfloat16; el tag de Hugging Face incluye `text-generation-inference` y `endpoints_compatible`.
- Latencia y throughput: p50 de 37,8 ms y p95 de 74,0 ms en Apple Silicon con MLX 8-bit sobre 8.880 consultas; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tarea Zhuyin) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyin-2-Motif-0.1B | 103,0M tronco + 50,3M PLE INT8 | No disponible | 21,00 pt público / 18,44 pt personal; NS 1,594 | GPL-3.0-or-later | Hugging Face, MLX 8-bit, GGUF Q8_0 |
| Zhiyin-1 v0.3.0 | No disponible (repo de 106,3 MB) | No disponible | 21,49 pt público / 18,56 pt personal; NS 1,596 | No disponible en la ficha | Repositorio del proyecto Zhiyin |
| Zhiyin-1 v0.2.1 | No disponible (repo de 106,3 MB) | No disponible | 21,83 pt público / 18,56 pt personal; NS 1,601 | No disponible en la ficha | Repositorio del proyecto Zhiyin |

No se dispone de comparativas con modelos de propósito general de tamaño similar (por ejemplo, Qwen3-0.6B u otros modelos de 0,1B) porque la tarea de reranking Zhuyin no está cubierta por benchmarks estándar.

## Limitaciones y advertencias

- El modelo está especializado en reranking de candidatos Zhuyin para chino tradicional taiwanés; su uso como modelo generativo general no está evaluado y probablemente sea pobre.
- La longitud de contexto no está documentada, lo que impide planificar usos con entradas largas.
- La licencia GPL-3.0-or-later sobre los pesos y el tokenizador impone obligaciones de copyleft en distribuciones derivadas; el código del IME Zhiyin es MIT, pero los pesos no.
- Riesgo de sesgo hacia el registro coloquial de PTT y Wikipedia taiwanesa, con cobertura limitada de otros registros del chino tradicional (Hong Kong, Macao) y del chino simplificado.
- Riesgo de alucinación en generación libre, aunque la tarea principal (puntuación de listas cerradas de candidatos) lo mitiga.
- Las mejoras frente a Zhiyin-1 v0.3.0 tienen significación estadística marginal (p=0,086 en el neto frente a v0.2.1); conviene validar en el dominio de despliegue concreto.
- No se documentan capacidades de tool calling, agentes ni modos de razonamiento; no asumir su disponibilidad.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que implica poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/mtmattqq/Zhiyin-2-Motif-0.1B
- Repositorio del IME Zhiyin: https://github.com/mtmatt/zhiyin
- Arquitectura y código de entrenamiento (v0.4.0): https://github.com/mtmatt/zhiyin/blob/v0.4.0/zhiyin/zhiyin2_arch.py
- Script de preentrenamiento: https://github.com/mtmatt/zhiyin/blob/v0.4.0/colab/pretrain_zhiyin2.py
- Script de destilación: https://github.com/mtmatt/zhiyin/blob/v0.4.0/colab/distill_zhiyin2.py
- Entrenamiento del tokenizador: https://github.com/mtmatt/zhiyin/blob/v0.4.0/tools/train_zhiyin2_tokenizer.py
- Exportación a MLX: https://github.com/mtmatt/zhiyin/blob/v0.4.0/tools/export_zhiyin2_mlx.py
- Exportación a GGUF: https://github.com/mtmatt/zhiyin/blob/v0.4.0/tools/export_zhiyin2_gguf.py
- Corpus de preentrenamiento citados: `jed351/Traditional-Chinese-Common-Crawl-Filtered`, `erhwenkuo/wikipedia-zhtw`, `erhwenkuo/wikinews-zhtw`, `yentinglin/twllm-data`, `wikimedia/wikipedia`
