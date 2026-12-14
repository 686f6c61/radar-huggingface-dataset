# existentialbirds/Inkling-2-Mini-mlx-vlm-4bit

## Resumen

Inkling-2-Mini-mlx-vlm-4bit es una cuantizacion de precision mixta del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario existentialbirds para su uso con la libreria mlx-vlm en Apple Silicon. El modelo original, desarrollado por Thinking Machines Lab, es un transformer de tipo mixture-of-experts (MoE) con vision integrada, 26.4B parametros totales y una arquitectura de capas recurrentes ("looped layer visits") que aplica 48 visitas de capa por token. Esta version 4-bit reduce el checkpoint a 17.27 GB (5.24 bits por peso) manteniendo los expertos enrutados en sus formatos originales nvfp4 y mxfp8.

El interes de esta publicacion es practico: permite ejecutar un VLM de 26B en un unico Mac con GPU unificada, con decodificacion especulativa opcional mediante un drafter companero y soporte nativo en Merlin, un runtime en Rust + Metal para inferencia solo texto. El checkpoint incluye el tower de vision en BF16 y el tokenizador tiktoken, y esta pensado para servir via mlx_vlm.server con hasta cuatro secuencias concurrentes.

La licencia es Apache 2.0, aunque el uso aceptable queda sujeto a la politica de Thinking Machines Lab. El modelo solo declara soporte para ingles y esta orientado a tareas image-text-to-text conversacionales con tool calling y modo de razonamiento configurable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision tower y capas recurrentes (48 visitas de capa por token) |
| Parametros totales | 26.4B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 131K tokens (validado hasta 132.8K en needle retrieval) |
| Tipos de cuantizacion | 4-bit afinado (group_size=64) en capas densas; expertos MoE en nvfp4 (group_size=16) y mxfp8 (group_size=32); vision tower en BF16; router/loop state en FP32 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout mlx-vlm), tokenizador tiktoken |

## Arquitectura y entrenamiento

El modelo base es un VLM MoE con un tower de vision denominado inkling2_vision y un language model con atencion y capas densas mas expertos enrutados. La innovacion estructural principal es el bucle de capas: cada token atraviesa 48 visitas de capa, lo que incrementa el computo efectivo sin aumentar el numero de parametros. Esta version cuantizada conserva los expertos enrutados en sus formatos originales (nvfp4 para las capas 0 a 19, mxfp8 para las capas 20 a 23) para que el kernel inkling2_grouped_expert_qmv opere sin recuantizar, mientras que las capas densas de texto (atencion, embed_tokens y lm_head) se convierten a 4-bit afinado con group_size=64, reduciendo la lectura de decodificacion de 6.30 a 3.03 GB por token.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo original en la informacion proporcionada. La model card menciona un modo de razonamiento controlado mediante el parametro reasoning_effort con niveles none, low, medium y high (valor por defecto 0.9), y un drafter companero DSpark para decodificacion especulativa con draft-block-size 5.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento configurable mediante reasoning_effort (none, low, medium, high).
- Procesamiento de imagen y texto (pipeline image-text-to-text) con entrada via image_url.
- Tool calling con formato propio denominado inkling, validado en las pruebas del autor.
- Decodificacion especulativa opcional para generacion de codigo mediante el drafter DSpark (54.3 tok/s a T=0.6).
- Retrieval de contexto largo: needle retrieval exacto 3/3 a 33.2K y 3/3 a 132.8K tokens.
- Soporte de multiples secuencias concurrentes (hasta 4 con max-num-seqs 4) y soaking concurrente validado con 2 streams de 67.3K tokens.
- Inferencia solo texto acelerada en Merlin (Rust + Metal) con paridad greedy exacta 128/128 frente a MLX FP32 usando --kv-f32.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo acepta imagenes y texto en un unico endpoint mlx_vlm.server, adecuado para prototipos de asistencia sobre documentos escaneados o capturas en un Mac de 48 GB.
- Analisis de documentos largos: con 131K tokens de contexto y needle retrieval validado a 132.8K, permite resumir o consultar informes extensos sin trocear el texto.
- Generacion de codigo asistida: la decodificacion especulativa con DSpark alcanza 54.3 tok/s a temperatura 0.6, lo que lo hace viable para autocompletado en editores sobre Apple Silicon.
- Agentes con tool calling: el formato inkling permite encadenar llamadas a funciones en flujos multi-paso, con reasoning_effort ajustable para equilibrar latencia y profundidad.
- Extraccion de informacion de imagenes: el tower de vision en BF16 sin cuantizar procesa image_url y devuelve texto estructurado, util para pipelines de digitalizacion.
- Servicio multi-usuario ligero: con max-num-seqs 4 y cache-limit de 4 GiB, un unico M4 Max 48 GB puede atender varias sesiones concurrentes con 93.3 tok/s agregados en c4.
- Evaluacion de modelos en investigacion: al ser una cuantizacion reproducible con paridad KL de 0.00000 nats frente al base NVFP4, sirve para comparar tecnicas de cuantizacion sin reentrenar.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M4 Max 40c GPU, 48 GB, macOS 26.6.1, a T=0.6 y reasoning_effort="none":

| Metrica | Base NVFP4 | mlx-vlm stock 4-bit | perf/inkling2-serving + flags |
|---|---:|---:|---:|
| Decode c1 (mediana de 6) | 33.1 tok/s | 44.1 tok/s | 46.5 tok/s |
| Decode agregado c4 | 16.2-34.7 tok/s (swap) | 79.4 tok/s | 93.3 tok/s |
| Prefill en frio (3.3K / 25.6K) | 333 / 307 tok/s | 551 / 524 tok/s | 591 / 547 tok/s |
| TTFT corto / arranque | 245 ms / 9.2 s | 198 ms / 7.3 s | 196 ms / 5.3 s |
| Memoria pico (<= 33K ctx) | 34.3 GiB | 29.9 GiB | 23.9 GiB |

Validacion adicional a T=0: coseno de logits del primer token 0.9986-0.9996 frente al base NVFP4, KL de softmax 0.00000 nats, needle retrieval 3/3 a 33.2K (23.9 GiB) y 3/3 a 132.8K (22.7 tok/s de decode, 30.1 GiB). En Merlin solo texto: 98-103 tok/s en c1 y 100.5-101.0 tok/s con --kv-f32. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 17.27 GB de pesos; pico medido de 23.9 GiB con contexto de hasta 33K y 30.1 GiB a 132.8K.
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 48 GB (medido en M4 Max 40c). No hay datos para GPU NVIDIA ni CUDA.
- Cabe en consumer GPU de Apple: si, en equipos con 48 GB o mas de memoria unificada; con 32 GB el contexto largo queda limitado.
- Despliegue: mlx_vlm.server (fork perf/inkling2-serving) con prefill-step-size 512, cache-limit 4 GiB y max-num-seqs 4; Merlin (Rust + Metal, solo texto) con --chain 8.
- Latencia y throughput: TTFT de 196 ms, arranque de 5.3 s, 46.5 tok/s en c1 y 93.3 tok/s agregados en c4; prefill de 591 tok/s a 3.3K.
- Requisitos de software: macOS en Apple Silicon, mlx 0.32.5, Rust 1.92+ y Xcode/Metal Toolchain para Merlin.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-mlx-vlm-4bit (esta ficha) | 26.4B totales | 131K | Apache 2.0 | Hugging Face, mlx-vlm, Merlin | Cuantizado 4-bit, solo Apple Silicon |
| thinkingmachines/Inkling-2-Mini (base) | 26.4B totales | 131K | Apache 2.0 | Hugging Face | Pesos originales NVFP4/MXFP8, mayor huella de memoria |
| Inkling-2-Mini-DSpark-mlx-vlm-4bit | no disponible | no disponible | no disponible | Hugging Face | Drafter para decodificacion especulativa, no es un modelo autonomo |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Exclusivo de Apple Silicon y de la libreria mlx-vlm; no hay soporte CUDA, vLLM, llama.cpp ni Ollama documentado.
- El uso comercial esta sujeto a la Model Acceptable Use Policy de Thinking Machines Lab ademas de la licencia Apache 2.0.
- La cuantizacion 4-bit puede degradar tareas de razonamiento y codigo; la validacion reportada se limita a paridad de logits y needle retrieval, no a benchmarks academicos.
- Riesgo de alucinacion inherente a modelos generativos; no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- El modo de razonamiento se controla con reasoning_effort, no con enable_thinking; usar la etiqueta incorrecta puede alterar el comportamiento.
- La decodificacion especulativa con DSpark no debe activarse para prosa muestreada ni para lotes c4 segun el autor.
- El contexto de 131K requiere ajustar prefill-step-size a 512 para evitar asignaciones de mascara de atencion de 24.3 GiB.
- Los parametros activos del MoE no estan publicados; no se debe inferir el tamano a partir del recuento sin verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/existentialbirds/Inkling-2-Mini-mlx-vlm-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DSpark: https://huggingface.co/existentialbirds/Inkling-2-Mini-DSpark-mlx-vlm-4bit
- Repositorio Peregrine (benchmarks): https://github.com/existential-birds/peregrine
- Repositorio Merlin (Rust + Metal): https://github.com/existential-birds/merlin
- Fork de mlx-vlm usado: https://github.com/existential-birds/mlx-vlm/tree/perf/inkling2-serving
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Documentacion de datos de entrenamiento: https://thinkingmachines.ai/training-data-documentation/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
