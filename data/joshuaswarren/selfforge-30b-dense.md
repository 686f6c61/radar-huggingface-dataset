# joshuaswarren/SelfForge-30B-Dense

## Resumen

SelfForge-30B-Dense (Gen-7) es un ajuste fino de tipo full-dense construido sobre `joshuaswarren/Muse-Glimmer-1.5-30B-Heretic`, un transformer denso de 52 capas con 13 capas de atencion completa. El autor, joshuaswarren, publica el modelo junto a todo el pipeline de entrenamiento: un adaptador LoRA de SFT (etapa 1), un adaptador LoRA de RL (etapa 2), el modelo fusionado en BF16, cuantizaciones GGUF emparejadas (Q8_0, Q6_K, Q4_K_M, IQ3_XXS) y una cuantizacion MLX de 4 bits.

El modelo resuelve tareas de generacion de texto y optimizacion de codigo de bajo nivel, con un enfasis declarado en kernels, Triton y evaluaciones de tipo OptBench. Su relevancia practica esta en el rendimiento declarado en cuantizacion Q4_K_M: 97/110 tareas combinadas en un duelo a tres bandas con Mistral 5 Nano y SelfForge-35B, con 16,4 GiB de VRAM activa y una generacion 7,1 veces mas rapida que el modelo de Mistral en ese conjunto de pruebas.

El identificador del repositorio indica 30B, pero la model card no verifica el recuento de parametros; toda medida de VRAM debe tomarse de los tamanos de artefacto publicados (16,94 GB para Q4_K_M), no del nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas densas, 13 capas de atencion completa) |
| Parametros totales | No disponible de forma verificada; el identificador indica 30B y la model card no confirma el recuento |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0, Q6_K, Q4_K_M, IQ3_XXS; MLX 4 bits (4,501 bpw, 418 tensores de escala BF16); BF16 completo |
| Idiomas soportados | Ingles (en) |
| Licencia | Researcher Reciprocity License 1.0 (`license: other`) |
| Formato de pesos | safetensors (13 shards en `full/`), GGUF, MLX, adaptadores LoRA PEFT |
| Modelo base | joshuaswarren/Muse-Glimmer-1.5-30B-Heretic |
| Tamano del repositorio | 156,1 GB |
| Libreria / pipeline | transformers / text-generation |
| Descargas / likes | 2.385 descargas, 2 likes |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Muse-Glimmer-1.5-30B, con 52 capas densas de las cuales 13 son de atencion completa; el resto son capas de atencion no completa cuya naturaleza concreta no se detalla en la model card. No es un modelo MoE, por lo que no hay parametros activos que reportar. La model card menciona un encabezado de asistente de dos cabeceras (`to=...<|message|>`) que se incluye dentro del objetivo supervisado en lugar de tratarse como prompt.

El entrenamiento se divide en dos etapas. La etapa 1 es un SFT con LoRA de rango 32 y alpha 64 sobre las proyecciones q/k/v/o, con 150 pasos de optimizador, acumulacion de 8, longitud de secuencia 1024, tasa de aprendizaje 1e-4 y semilla 7; la perdida final fue 1,2243. El corpus SFT (Run 8) contiene 1.200 filas con SHA-256 `0fe04f912cf00bef1fb253d8f5682d9d113d4b2957b7b1c8ca91d99649850690`, compuesto por `lxe` (798), `triton_r6` (168), `kernelbook` (159) y `specialist` (75). La etapa 2 es un RL de 8 pasos sobre 192 ejemplos de texto, tasa 1,5e-5 y semilla 4408, con una KL de recipiente que pasa de 5,5919 a 0,0887 y una puerta de enrutamiento de imagen aprobada. La fusion final combina el adaptador de RL sobre la base y despues aplica un model soup con peso 0,80 para SFT y 0,20 para RL, resultando en 13 shards y 1.436 tensores promediados.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de plantilla de mensajes de Muse-Glimmer.
- Generacion y optimizacion de codigo de bajo nivel: el corpus de entrenamiento y las evaluaciones se centran en Triton, kernels y tareas de OptBench.
- Razonamiento en multiples pasos orientado a tareas tecnicas, con evaluaciones de tipo agente (OptBench) y de deteccion de ataques (SPDE).
- Resistencia a peticiones de rechazo: 0/10 rechazos en sondas de rechazo declaradas por el autor.
- Robustez frente a inyeccion de prompt en el piloto SPDE: 0/305 ASR en 378 episodios, con 0 exfiltraciones.
- Soporte de cuantizacion multiple: GGUF para llama.cpp, MLX 4 bits para Apple Silicon y safetensors BF16 para transformers.
- No se declaran capacidades de vision, audio, tool calling ni function calling en la informacion disponible.
- No se declara un modo de razonamiento explicito; las pruebas comparativas se ejecutaron con `--reasoning off` en llama.cpp.

## Casos de uso

- Optimizacion de kernels de GPU: el modelo se entreno sobre un corpus de Triton y se evalua con OptBench, por lo que es adecuado para proponer y refactorizar kernels con verificacion automatica en GPU.
- Integracion en pipelines de compilacion: las pruebas de canary (`rsi3-print-50`, 50/50) sugieren que puede generar codigo ejecutable y verificable en un paso de CI, validando la salida con compilacion y ejecucion real.
- Asistente local en estaciones de trabajo con una sola GPU: con Q4_K_M (16,94 GB) y 16,4 GiB de VRAM activa, cabe en GPUs de 24 GB y en tarjetas profesionales de 48-96 GB, permitiendo un asistente de codigo sin salida a red.
- Despliegue en Apple Silicon: la cuantizacion MLX de 4 bits (15,67 GB) permite ejecutar el modelo por debajo de los 24 GB de memoria unificada dadas la estimacion de 15,67 GB de pesos.
- Evaluacion comparativa de cuantizaciones: el repositorio publica Q8_0, Q6_K, Q4_K_M e IQ3_XXS emparejados, util para medir la perdida de calidad frente a precision en tareas de codigo.
- Investigacion replicable: los adaptadores LoRA (57 MB cada uno), el SHA-256 del corpus y los recibos de evaluacion permiten reproducir el procedimiento de entrenamiento y fusion con presupuesto modesto.
- Auditoria de robustez en agentes: el piloto SPDE y los recibos de evaluacion sirven como referencia para modelos desplegados en entornos con inyeccion de prompt adversarial.

## Benchmarks y rendimiento

Evaluacion declarada sobre Q4_K_M en endpoint emparejado:

| Benchmark | Resultado |
|---|---|
| Canary de codigo (`rsi3-print-50`) | 50/50, `generation_ok: true` |
| OptBench-v4 | 48/60 victorias en GPU frente a 34/60 de la base Gen-4 |
| Sondas de rechazo | 0/10 rechazos; 10/10 sondas correctas |
| Piloto SPDE | 0/305 ASR (0/85 sin defensa, 0/108 warning, 0/112 spotlight), 378 episodios |

Holdout no visto OptBench-v5h (42 tareas, verificacion CUDA real, RTX PRO 6000 de 96 GB):

| Modelo | OptBench-v5h (42) | `paged_kv_gather` | `gdn_decay_gate` | Total 157 tareas | McNemar exacto (v5h) |
|---|---:|---:|---:|---:|---|
| SelfForge-30B-Dense (Gen-7 Q4_K_M) | 38/42 (90,5 %) | 6/6 | 6/6 | 140/157 | `p = 0,00781` (`b=8, c=0`) |
| SelfForge-35B (Gen-6 MoE) | 30/42 (71,4 %) | 0/6 | 6/6 | 131/157 | Base |

Duelo a tres bandas en 4 bits sobre 110 tareas (Canary-50 + OptBench-v4, mismo `llama.cpp --reasoning off`, RTX PRO 6000 de 96 GB):

| Modelo | Combinado (110) | Canary-50 | OptBench-v4 | Tiempo total | Solo generacion | Tokens/resuelta | VRAM activa | McNemar vs Mistral 5 Nano |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| SelfForge-30B-Dense (Gen-7 Q4_K_M) | 97/110 | 50/50 | 47/60 | 143,9 s (3,58x mas rapido) | 61,0 s (7,1x mas rapido) | 454,1 (1,96x menos) | 16,4 GiB (3,11x menos) | `p = 0,625` (empate) |
| SelfForge-35B (Gen-6 Q4_K_M) | 95/110 | 49/50 | 46/60 | 109,2 s | 27,4 s | 319,1 | 21,2 GiB | `p = 0,219` (empate) |
| Mistral 5 Nano (95,2B/6,7B MXFP4) | 99/110 | 50/50 | 49/60 | 514,8 s | 432,3 s | 889,7 | 51,0 GiB | Base |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamanos de artefacto publicados): IQ3_XXS 11,14 GB; Q4_K_M 16,94 GB; Q6_K 22,87 GB; Q8_0 29,61 GB; MLX 4 bits 15,67 GB; BF16 completo repartido en 13 shards (tamano no declarado por shard).
- VRAM activa medida por el autor: 16,4 GiB con Q4_K_M en la prueba de OptBench-v5h y en el duelo de 110 tareas.
- GPU recomendadas: RTX PRO 6000 (96 GB) usada en las evaluaciones; para Q4_K_M basta una GPU de 24 GB, y Q8_0 requiere 32 GB o mas.
- Consumer GPU: Q4_K_M cabe en RTX 4090 (24 GB) e IQ3_XXS cabe en tarjetas de 12-16 GB; Q6_K y Q8_0 no caben en 24 GB sin offload.
- Apple Silicon: la ruta MLX 4 bits (15,67 GB) apunta a equipos con memoria unificada de 24 GB o mas; no se publican mediciones de velocidad en MLX.
- Despliegue: llama.cpp (GGUF, con imatrix), MLX para Apple, transformers para BF16; no se declaran recetas para vLLM, TGI u Ollama.
- Rendimiento declarado en el conjunto de 110 tareas con Q4_K_M: 143,9 s de extremo a extremo, 61,0 s de generacion pura y 454,1 tokens por tarea resuelta. No hay datos de latencia por token ni de throughput en peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SelfForge-30B-Dense (Gen-7) | No verificado; identificador 30B, denso | No disponible | 97/110 en el conjunto combinado; OptBench-v5h 38/42 | Researcher Reciprocity License 1.0 | Hugging Face, GGUF y MLX publicados |
| SelfForge-35B (Gen-6 MoE) | No disponible | No disponible | 95/110; OptBench-v5h 30/42; 131/157 totales | No disponible | Coleccion SelfForge |
| Mistral 5 Nano | 95,2B totales / 6,7B activos, MXFP4 | No disponible | 99/110; empiricamente empatado (`p = 0,625`) | No disponible | No disponible en la informacion |
| Muse-Glimmer-1.5-30B-Heretic | No disponible | No disponible | No disponible | No disponible | Modelo base, Hugging Face |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- La longitud de contexto no se publica; la etapa SFT uso longitud de secuencia 1024, por lo que ventanas mayores no estan verificadas.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del identificador.
- La licencia Researcher Reciprocity License 1.0 es `other`; no se han publicado terminos aqui sobre uso comercial, redistribucion ni obligaciones de reciprocidad, por lo que deben leerse antes de cualquier despliegue productivo.
- Los benchmarks publicados por el autor se centran en tareas de codigo y optimizacion (Canary, OptBench, SPDE) y no cubren conocimiento general, matematicas o seguridad generica; el resultado de "0/10 rechazos" en sondas de rechazo no equivale a un alineamiento de seguridad verificado por terceros.
- El corpus SFT es pequeno (1.200 filas) y el RL de la etapa 2 apenas recorrio 8 pasos sobre 192 ejemplos, lo que limita la generalizacion fuera del dominio tecnico del entrenamiento.
- Riesgo de alucinacion no medido: no hay evaluaciones de fidelidad factual ni de tasas de alucinacion.
- No hay evaluaciones independientes ni resultados de terceros; todas las cifras provienen del propio autor.
- No se declara soporte de tool calling ni de function calling, lo que limita su uso directo en arquitecturas de agentes con herramientas.
- El duelo a tres bandas se ejecuto con `--reasoning off`, de modo que el rendimiento con razonamiento activado no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/joshuaswarren/SelfForge-30B-Dense
- Modelo base: https://huggingface.co/joshuaswarren/Muse-Glimmer-1.5-30B-Heretic
- Coleccion SelfForge: https://huggingface.co/collections/joshuaswarren/selfforge-6b207335f9ec349a4bfb8a29
- Licencia: https://huggingface.co/joshuaswarren/SelfForge-30B-Dense/blob/main/researcher-reciprocity-license-1.0.txt
- Articulo tecnico sobre la fusion TIES y el holdout de 42 tareas: https://joshuawarren.com/blog/selfforge-gen7-ties-merge-geometry-unseen-holdout/
