# ijmh/Muse-Glimmer-1.5-30B-Slim-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Slim-GGUF es una cuantizacion independiente en formato GGUF del modelo Muse Glimmer 1.5 30B de Meta, publicada por el usuario ijmh bajo licencia Apache 2.0. El objetivo de esta version es reducir el peso en disco del modelo original (15,69 GB en Q4_K) hasta 7,99 GB, manteniendo los 52 bloques transformer completos, para facilitar su ejecucion en GPU de consumo con cuantizacion mixta y offload parcial a CPU.

La cuantizacion emplea predominantemente IQ2_XXS, con claves y valores de atencion en Q4_K y mayor precision en proyecciones seleccionadas. Ademas, el tokenizer se ha reducido de 202.048 a 154.880 entradas y se han remapeado ambas tablas de vocabulario, lo que permitio subir la precision de 57 proyecciones adicionales. El modelo es solo texto y esta orientado al ingles.

Los metadatos del Hub indican 27.226.893.824 parametros de pesos completos, aunque la model card se refiere al modelo como "30B" y no detalla si la arquitectura es densa o MoE. El autor probo la cuantizacion en una RTX 3060 de 12 GiB con offload a CPU, y la publicacion incluye resultados de velocidad y evaluaciones pequenas en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 52 bloques (segun model card); no se detalla si es densa o MoE |
| Parametros totales | 27.226.893.824 (metadatos Hub); el autor lo denomina 30B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion del modelo; el ejemplo de ejecucion usa `-c 2048` |
| Tipos de cuantizacion | Cuantizacion mixta: predominantemente IQ2_XXS, con Q4_K en claves y valores de atencion y mayor precision en proyecciones seleccionadas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 7.986.800.832 bytes) |

## Arquitectura y entrenamiento

La model card indica que la cuantizacion conserva los 52 bloques transformer del modelo base y aplica precision mixta: IQ2_XXS como formato dominante, Q4_K para claves y valores de atencion y una precision superior en un subconjunto de proyecciones. El tokenizer se reduce de 202.048 a 154.880 entradas, con remapeo de ambas tablas de vocabulario, lo que libera espacio para elevar la precision de 57 proyecciones adicionales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO en el modelo original. La model card no incluye proyector de vision ni modelo draft para decodificacion especulativa. El autor advierte que la cuantizacion puede alterar la precision factual, el razonamiento y el comportamiento de seguridad respecto al modelo original.

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento con esfuerzo configurable: la model card muestra el parametro `--reasoning-effort low` en llama.cpp, lo que indica soporte de un modo de razonamiento ajustable.
- Ejecucion local con llama.cpp, con tokenizer y plantilla de chat embebidos en el GGUF.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Evaluado en tareas de sentido comun en ingles (WinoGrande) y en conjuntos propios de preguntas en ingles.
- No incluye vision ni audio (la model card indica explicitamente que no hay proyector de vision).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el modelo cabe en una RTX 3060 de 12 GiB con offload a CPU, con 51 capas en GPU y un pico de VRAM de 8.022 MiB segun las pruebas del autor. Es adecuado para prototipos y uso personal sin infraestructura de servidor.
- Despliegue en equipos con 8 GiB de VRAM: la configuracion automatica simulada para un presupuesto de 8 GiB usa 48 capas en GPU y 7.619 MiB de pico, con 11,97 tokens/s de decodificacion. El autor indica que una tarjeta fisica de 8 GiB no fue probada.
- Asistentes conversacionales en ingles: el modelo incluye plantilla de chat embebida y esta etiquetado como conversacional, por lo que puede usarse en aplicaciones de chat de un solo turno o multi-turno dentro del contexto configurado (el ejemplo usa 2.048 tokens).
- Evaluacion de modelos cuantizados: el repositorio publica comparativas de tamano, velocidad y precision frente a Q4_K y AtomicChat IQ2_XXS, util para investigar el impacto de la cuantizacion mixta en tareas de ingles.
- Flujos con llama.cpp en Windows: el autor documenta una configuracion probada con llama.cpp b13494 en Windows, 32 GB de RAM, Flash Attention y cache KV en FP16, replicable en entornos de desarrollo locales.
- Razonamiento de bajo coste: el parametro `--reasoning-effort low` permite ajustar el esfuerzo de razonamiento para equilibrar latencia y calidad en tareas de respuesta corta.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (conjuntos pequenos y propios; el propio autor advierte que no establecen una clasificacion general):

| Prueba | Slim (IQ2 mixta) | Q4_K | AtomicChat IQ2_XXS |
|---|---:|---:|---:|
| 20 preguntas nuevas en ingles | 18/20 | no disponible | 15/20 |
| Conjunto de transferencia (20 preguntas) | 17/20 | no disponible | 17/20 |
| Conjunto local adicional (25 preguntas) | 21/25 | no disponible | no disponible |
| WinoGrande validation (160 muestras) | 119/160 | 127/160 | no disponible |

Rendimiento de decodificacion medido en llama.cpp b13494, Windows, 32 GB de RAM, un slot de 2.048 tokens, cache KV FP16 y Flash Attention (medianas de tres ejecuciones tras warm-up, 512 tokens de entrada y 64 de salida):

| Configuracion Slim | Capas en GPU | Tokens/s de decodificacion | Pico de VRAM muestreado |
|---|---:|---:|---:|
| Automatica, presupuesto simulado de 8 GiB | 48 | 11,97 | 7.619 MiB |
| Colocacion fija | 51 | 17,54 | 8.022 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 7.619 MiB de pico con colocacion automatica (48 capas en GPU) y 8.022 MiB con colocacion fija (51 capas en GPU), medidos en una RTX 3060 de 12 GiB con offload a CPU.
- GPU recomendadas: RTX 3060 de 12 GiB (probada por el autor). Una GPU fisica de 8 GiB no fue probada. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en una RTX 3060 de 12 GiB; el encaje en 8 GiB es una simulacion, no una prueba fisica. El autor advierte que el tamano del archivo no predice por si solo el uso de VRAM.
- Opciones de despliegue: llama.cpp (build b13494 probado), con `llama-cli`; tokenizer y plantilla de chat embebidos. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 11,97 tokens/s con colocacion automatica y 17,54 tokens/s con colocacion fija, en las condiciones descritas.
- Configuracion de ejemplo del autor: `llama-cli -m Muse-Glimmer-1.5-30B-Slim-IQ2.gguf --offline --no-mmproj -ngl auto --fit on --fit-target 384 -c 2048 -b 256 -ub 128 -t 6 -fa on --cache-type-k f16 --cache-type-v f16 --reasoning-effort low --temp 0 --seed 3060`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Rendimiento en pruebas del autor | Licencia |
|---|---|---|---:|---|---|
| Muse-Glimmer-1.5-30B-Slim-GGUF (este) | 27.226.893.824 (metadatos) | no disponible | 7,99 GB | 18/20, 17/20, 21/25, 119/160 | Apache 2.0 |
| Muse-Glimmer-1.5-30B-GGUF Q4_K (Meta) | no disponible | no disponible | 15,69 GB | 127/160 en WinoGrande | no disponible en la informacion |
| AtomicChat Muse-Glimmer-1.5-30B-GGUF IQ2_XXS | no disponible | no disponible | no disponible | 15/20, 17/20 | no disponible en la informacion |

## Limitaciones y advertencias

- Solo ingles: la calidad de respuesta solo se evaluo con texto en ingles.
- La cuantizacion mixta IQ2_XXS puede degradar precision factual, razonamiento y seguridad; el autor recomienda verificar las salidas importantes.
- Los benchmarks publicados son conjuntos pequenos y propios (20, 25 y 160 muestras) y no permiten una clasificacion general; en WinoGrande, Slim obtiene 119/160 frente a 127/160 de Q4_K.
- El tokenizer reducido puede hacer que algunos scripts y nombres consuman mas tokens; hay que regenerar IDs de tokens y caches de prompt al cambiar de modelo.
- No incluye proyector de vision ni modelo draft.
- El encaje en GPU fisica de 8 GiB no esta probado; las mediciones de VRAM incluyen el escritorio y pueden omitir picos breves.
- Restricciones de licencia: la derivada se distribuye bajo Apache 2.0, pero se remite a la model card original y a la Muse Glimmer Usage Policy de Meta; no hay aval de Meta para esta publicacion independiente.
- No se dispone de informacion sobre sesgos conocidos ni sobre soporte de tool calling o agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ijmh/Muse-Glimmer-1.5-30B-Slim-GGUF
- Modelo base (GGUF): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Model card original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Politica de uso de Muse Glimmer: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Cuantizacion alternativa AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- llama.cpp (release b13494): https://github.com/ggml-org/llama.cpp/releases/tag/b13494
- Dataset WinoGrande: https://huggingface.co/datasets/allenai/winogrande
