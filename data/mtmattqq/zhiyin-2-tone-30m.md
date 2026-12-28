# mtmattqq/Zhiyin-2-Tone-30M

## Resumen

Zhiyin 2 Tone 30M es un modelo de lenguaje de 30 millones de parámetros entrenado desde cero por el autor mtmattqq para una tarea muy concreta: el reranking de candidatos en un método de entrada (IME) de chino tradicional taiwanés basado en Zhuyin (Bopomofo) sin tonos. Forma parte de la familia Zhiyin 2, en su variante "Tone" y en el nivel ultraligero de 30M, pensada para ejecución en dispositivo (on-device) con latencia muy baja.

El modelo combina un tronco `Qwen3ForCausalLM` de 10 capas con un módulo de embeddings n-grama de capa 0 (PLE) con 262.144 cubetas hash y cabezas de bigramas y trigramas. El vocabulario es un BPE unificado de 32.768 tokens entrenado específicamente para chino tradicional de Taiwán con pre-segmentación léxica. Se distribuye en `bfloat16` sin cuantizar, en MLX 8-bit y en GGUF Q8_0, con licencia GPL-3.0-or-later.

Su relevancia radica en que demuestra que un modelo de 29,9 millones de parámetros activos puede superar en precisión a un modelo de 103M de la generación anterior en la tarea de reranking de candidatos de IME, reduciendo el uso de memoria y la latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`Qwen3ForCausalLM`) con módulo PLE (ngram embeddings) en capa 0 |
| Parametros totales | 29,9M activos + 33,6M en tablas PLE INT8 de capa 0 |
| Parametros activos | 29,9M (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (sin cuantizar), MLX 8-bit (group_size=64), GGUF Q8_0 |
| Idiomas soportados | zh (chino tradicional de Taiwán), en |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | safetensors, GGUF, MLX (npz para el sidecar PLE) |

Detalles arquitectónicos adicionales: 10 capas, `hidden_size=384`, `intermediate_size=1024`, 6 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `rope_theta=100000`, embeddings atados (tied embeddings). El módulo PLE usa 262.144 cubetas hash, 4 cabezas de bigramas y 4 de trigramas con `head_dim=16` y fusión condicionada por contexto.

## Arquitectura y entrenamiento

El tronco es un transformer causal de tipo Qwen3 con 10 capas y dimensión oculta de 384. Sobre la capa de entrada se añade un módulo PLE (probablemente "positional/ngram layer embeddings") que inyecta información de bigramas y trigramas mediante tablas hash de 262.144 cubetas, con fusión condicionada por el contexto. Este componente permite capturar dependencias locales de n-gramas sin aumentar el coste del tronco.

El entrenamiento se realizó desde cero sobre 3.000 millones de tokens de chino tradicional de Taiwán nativos con el token especial `<|commit|>` más un 10 % de tokens en inglés. Posteriormente se destiló sobre 60.000 pools multi-profesor libres de fugas (Qwen4-35B-A3B y Gemini Decision 2) y se fusionó mediante un model soup lineal 40/60 (`0.4 * 3.0B + 0.6 * 3.0B+60K`). El tokenizador BPE de 32.768 tokens se entrenó con pre-segmentación léxica, lo que según el autor reduce un 15,2 % los tokens por candidato y multiplica por 2,6 la tasa de pares de dos caracteres en un solo token respecto a Zhiyin 1. Los tokens especiales son `32765=<|key|>`, `32766=<|endoftext|>` y `32767=<|commit|>`.

## Capacidades

- Generación de texto y reranking de candidatos para IME Zhuyin sin tonos (modos `full` y `butlast`).
- Razonamiento de decisión sobre candidatos de entrada en chino tradicional de Taiwán.
- Soporte de tokens especiales de control de flujo (`<|key|>`, `<|commit|>`, `<|endoftext|>`).
- Capacidad multilingüe limitada a chino tradicional taiwanés e inglés (10 % del corpus de entrenamiento).
- Integración con `llama.cpp` mediante inyección `llama_batch.embd` sin forks del runtime.
- Ejecución en macOS Apple Silicon vía MLX 8-bit y en Linux/Windows vía GGUF Q8_0.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Reranking de candidatos en IME Zhuyin: el modelo recibe una secuencia de teclas Zhuyin sin tonos y puntúa candidatos de texto chino tradicional, eligiendo la mejor opción con latencia p50 de 29,2 ms en MLX 8-bit.
- Corrección de texto en aplicaciones de escritura en Taiwán: integrado en el flujo de entrada para desambiguar homófonos en chino tradicional con contexto de frase.
- Asistente de escritura en dispositivo: al ejecutarse en 69 MB de disco y con pico de GPU MLX de 183,7 MiB, puede desplegarse en portátiles Apple Silicon sin GPU dedicada.
- Autocompletado en editores y formularios: el modelo puntúa y ordena sugerencias de texto corto en chino tradicional con latencia inferior a 30 ms p50.
- Sistemas de búsqueda y ranking léxico: el módulo PLE de n-gramas y el tronco causal permiten puntuar pares consulta-documento en dominios taiwaneses.
- Pipeline de accesibilidad para entrada de texto: al ser ultraligero, puede ejecutarse en dispositivos de bajos recursos para usuarios con necesidades de entrada asistida.
- Evaluación de modelos de IME en investigación: el repo incluye pesos en tres formatos (bf16, MLX, GGUF) y código de exportación, útil como referencia reproducible para estudiar destilación y model soup en modelos de 30M.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 8.880 consultas en Python puro (Apple Silicon MLX 8-bit):

| Sistema | Disco | Error público 480 | Error personal 1.000 | Pooled NS (k/c) | RSS en reposo | Pico GPU MLX | Latencia p50 / p95 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Zhiyin-1 v0.3.0 (103M activos) | 106,3 MB | 21,49 pt | 18,56 pt | 1,596 | 362,4 MiB | 335,0 MiB | 39,2 / 75,6 ms |
| Zhiyin-2-Tone-30M (29,9M activos, MLX) | 69,0 MB | 23,46 pt | 18,44 pt | 1,617 | 339,1 MiB | 183,7 MiB | 29,2 / 61,7 ms |
| Zhiyin-2-Tone-30M (29,9M activos, GGUF CPU) | 67,8 MB | no disponible | no disponible | no disponible | 407,0 MiB | no disponible | 36,3 / 74,5 ms |

Según el autor, con 3,4 veces menos parámetros activos que Zhiyin-1-Motif-0.1B, el modelo supera a Zhiyin 1 en chat personal causal (18,44 frente a 18,56 pt), reduce un 45,2 % el pico de memoria GPU en MLX (183,7 frente a 335,0 MiB) y recorta un 25,5 % la latencia p50 (29,2 frente a 39,2 ms). La paridad numérica entre MLX 8-bit y `llama.cpp` Q8_0 con PLE de capa 0 es de 0,06-0,07 nats de deriva media absoluta, con 100 % de acuerdo en el tokenizador. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el pico de GPU MLX reportado es de 183,7 MiB y el RSS en reposo de 339,1 MiB (MLX) y 407,0 MiB (GGUF CPU).
- GPU recomendadas: no se especifican modelos concretos; el autor reporta ejecución en Apple Silicon (MLX) y en CPU con `llama.cpp` (`gpu_layers=0`).
- Cabe en cualquier GPU de consumo: con 69 MB de disco y menos de 200 MiB de pico de memoria, es viable en iGPU, CPU y GPU integradas.
- Opciones de despliegue: MLX 8-bit en macOS (`zhiyin/lm.py`), `llama.cpp` con GGUF Q8_0 en Linux y Windows (`zhiyin/llama_lm.py`), y `transformers` con los pesos `bfloat16` del directorio raíz.
- Latencia y throughput: p50 de 29,2 ms y p95 de 61,7 ms en MLX 8-bit; p50 de 36,3 ms y p95 de 74,5 ms en GGUF Q8_0 sobre CPU. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros activos | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Zhiyin-2-Tone-30M | 29,9M (+33,6M PLE INT8) | no disponible | 18,44 pt (personal 1.000), 23,46 pt (público 480) | GPL-3.0-or-later | Hugging Face, MLX, GGUF |
| Zhiyin-1 v0.3.0 / Motif-0.1B | 103M | no disponible | 18,56 pt (personal 1.000), 21,49 pt (público 480) | no disponible en esta ficha | Referencia del autor |
| Modelos de reranking genéricos de 30M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría (reranking de IME en chino tradicional) en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en reranking de candidatos de IME Zhuyin; no es un modelo de propósito general y su comportamiento fuera de esa tarea no está documentado.
- Capacidad multilingüe limitada: el entrenamiento solo cubre chino tradicional taiwanés e inglés (10 %), sin cobertura de chino simplificado ni otros idiomas.
- Longitud de contexto no disponible en la información proporcionada; no se recomienda su uso en tareas que requieran ventanas largas.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo de 30M, la coherencia en generación abierta será limitada.
- Licencia GPL-3.0-or-later: impone obligaciones de copyleft sobre el código derivado que distribuya el modelo; el código del IME Zhiyin está separado bajo MIT, pero los pesos y el tokenizador son GPL.
- Los benchmarks reportados son del autor, sobre conjuntos propios (480 público y 1.000 personal) y en Python puro; no hay validación independiente.
- El módulo PLE requiere inyección específica (`llama_batch.embd` en `llama.cpp` o sidecar `.npz` en MLX), por lo que no funciona con un `llama.cpp` estándar sin el sidecar.
- El recuento de parámetros está marcado como no verificado por Hugging Face; no se deben inferir tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/mtmattqq/Zhiyin-2-Tone-30M
- Repositorio del IME Zhiyin: https://github.com/mtmatt/zhiyin
- Código de arquitectura (v0.4.0): https://github.com/mtmatt/zhiyin/blob/v0.4.0/zhiyin/zhiyin2_arch.py
- Script de preentrenamiento: https://github.com/mtmatt/zhiyin/blob/v0.4.0/colab/pretrain_zhiyin2.py
- Script de destilación: https://github.com/mtmatt/zhiyin/blob/v0.4.0/colab/distill_zhiyin2.py
- Entrenamiento del tokenizador: https://github.com/mtmatt/zhiyin/blob/v0.4.0/tools/train_zhiyin2_tokenizer.py
- Exportación a MLX: https://github.com/mtmatt/zhiyin/blob/v0.4.0/tools/export_zhiyin2_mlx.py
- Exportación a GGUF: https://github.com/mtmatt/zhiyin/blob/v0.4.0/tools/export_zhiyin2_gguf.py
- Corpus de preentrenamiento (referenciados en la model card): `jed351/Traditional-Chinese-Common-Crawl-Filtered`, `erhwenkuo/wikipedia-zhtw`, `erhwenkuo/wikinews-zhtw`, `yentinglin/twllm-data`, `wikimedia/wikipedia`
