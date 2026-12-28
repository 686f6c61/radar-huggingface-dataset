# Gavin-chen/Qwen4-35B-A3B-Q3_8-Q2_8-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura MoE (mixture of experts) con un módulo adicional denominado "Engram", distribuido en formato GGUF por el usuario Gavin-chen como cuantizaciones nativas Q3_8, Q3_16, Q2_8 y Q2_16. El repositorio parte de los pesos BF16 de `unsloth/Qwen4-35B-A3B-GGUF` (105,06 GiB) y aplica cuantización directa desde BF16 con la matriz de importancia de Unsloth (`imatrix_unsloth.gguf_file`), evitando una recuantización intermedia desde 4 bits.

El principal problema que resuelve es la huella de memoria: los checkpoints en dos shards reducen el modelo a entre 22,20 GiB (Q2_16) y 26,91 GiB (Q3_8), de modo que las variantes Q2_8 y Q2_16 caben en GPUs de 24 GB de VRAM. Los metadatos del Hub declaran 56.376.690.560 parámetros totales, y el cuerpo MoE se cuantiza con tipos propios (`QK = 256`, `2x SoA`, alineación de 2 bytes) que no dependen de kernels `IQ`.

Requiere un fork específico de llama.cpp (`Gavin0725/llama.cpp-q3_8`) para cargar los tipos Q3_8/Q3_16/Q2_8/Q2_16. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia declarada es Apache 2.0. La segunda shard contiene la tabla Engram (`per_layer_token_embd.weight`, 38,15 GiB en BF16, ancho de fila 128), cuantizada a `IQ4_NL` (10,73 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con modulo Engram (transformer + tabla de embeddings por capa) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); el nombre del modelo indica 35B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_8, Q3_16, Q2_8, Q2_16 (cuerpo MoE, nativos, QK = 256); IQ4_NL (tabla Engram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en 2 shards (`00001-of-00002.gguf`, `00002-of-00002.gguf`) |

Detalle de variantes publicadas:

| Carpeta | Cuerpo MoE (shard 1) | Engram IQ4_NL (shard 2) | Tamano total | BPW efectivo del cuerpo | Prueba de humo |
|---|---:|---:|---:|---:|---|
| Q3_8 | 16,18 GiB | 10,73 GiB | 26,91 GiB | 3,8683 | PASS |
| Q3_16 | 14,41 GiB | 10,73 GiB | 25,14 GiB | 3,4462 | PASS |
| Q2_8 | 12,22 GiB | 10,73 GiB | 22,95 GiB | 2,9213 | PASS (cabe en 24 GB) |
| Q2_16 | 11,47 GiB | 10,73 GiB | 22,20 GiB | 2,7432 | PASS (cabe en 24 GB) |

## Arquitectura y entrenamiento

La arquitectura combina una capa troncal de tipo transformer con mezcla de expertos (MoE) y un componente Engram implementado como una tabla de embeddings por capa (`per_layer_token_embd.weight`, ancho de fila 128, 38,15 GiB en BF16). La shard 1 agrupa 911 tensores con los pesos del transformer y de los expertos MoE; la shard 2 contiene un único tensor de Engram.

La cuantizacion se realizo directamente desde BF16 con la matriz de importancia de Unsloth, lo que segun el autor evita la perdida de una recuantizacion previa en 4 bits. El cuerpo MoE emplea formatos nativos Q3_8/Q3_16/Q2_8/Q2_16 con bloque QK = 256, disposicion `2x SoA` y alineacion de 2 bytes, sin dependencias de kernels `IQ`; el Engram usa `IQ4_NL`, que el autor describe como mas preciso que `Q4_0` a igual tamano. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO. El autor incluye un informe de benchmarks de los formatos Q3_8 en modelos de 230M, 1,8B, 9B y 12B.

## Capacidades

- Generacion de texto conversacional: los tags del repositorio incluyen `conversational` y la instruccion de ejecucion usa `llama-cli -cnv`.
- Compatibilidad con endpoints: tag `endpoints_compatible`.
- Ejecucion en llama.cpp: los cuatro checkpoints se validaron con pruebas de carga determinista de dos shards y generacion con `llama-completion -ngl 10 --temp 0`.
- Capacidades de razonamiento, codigo, matematicas, vision y tool calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en GPU de consumo con 24 GB de VRAM: las variantes Q2_16 (22,20 GiB) y Q2_8 (22,95 GiB) permiten ejecutar el modelo completo en tarjetas como la RTX 4090, ofreciendo la mayor cuantizacion que cabe en ese presupuesto de memoria.
- Estaciones de trabajo CPU-first: el autor publica un PR de llama.cpp orientado a CPU (PR #35964) y los tipos Q3_8/Q3_16 no dependen de kernels `IQ`, lo que facilita la ejecucion sobre CPU y GPU sin CUDA avanzado.
- Inferencia en servidor con llama-server: el formato GGUF de dos shards se carga de forma automatica pasando la shard 1 a `llama-server`, lo que simplifica el empaquetado en contenedores.
- Evaluacion comparativa de cuantizaciones: al publicar cuatro niveles (Q3_8, Q3_16, Q2_8, Q2_16) del mismo modelo base, permite medir el compromiso entre BPW (2,7432 a 3,8683 en el cuerpo) y calidad.
- Investigacion sobre arquitecturas MoE con modulos Engram: la separacion en dos shards aisla la tabla Engram, facilitando su analisis y su sustitucion por otros formatos de cuantizacion.
- Pipelines de generacion de codigo y asistentes: no verificable, ya que la informacion disponible no documenta capacidades de codigo ni tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para el modelo Qwen4-35B-A3B en estas cuantizaciones. El autor enlaza un informe de benchmarks de los formatos Q3_8 con modelos de 230M, 1,8B, 9B y 12B, pero los valores numericos no se incluyen en la informacion proporcionada.

| Benchmark | Qwen4-35B-A3B Q3_8/Q3_16/Q2_8/Q2_16 |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 22,20 GiB (Q2_16) y 26,91 GiB (Q3_8) para los pesos; hay que anadir el espacio de contexto y de activaciones.
- GPU recomendadas: las variantes Q2_16 y Q2_8 caben en GPUs de 24 GB (el autor indica explicitamente "fits 24 GB VRAM"), como la RTX 4090; Q3_16 (25,14 GiB) y Q3_8 (26,91 GiB) exigen GPUs de 32 GB o superiores, o repartir capas entre GPU y CPU.
- Opciones de despliegue: exclusivamente el fork `Gavin0725/llama.cpp-q3_8` mediante `llama-cli` o `llama-server`; no hay soporte documentado en vLLM, TGI, Ollama ni en llama.cpp upstream para los tipos Q3_8/Q3_16/Q2_8/Q2_16.
- Comando de referencia: `./build/bin/llama-cli -m Q2_8/Qwen4-35B-A3B-Q2_8-00001-of-00002.gguf -ngl 99 -cnv`.
- Flujo de offload parcial: las pruebas de humo se ejecutaron con `-ngl 10`, lo que indica que el modelo puede funcionar con solo parte de las capas en GPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este repo, Gavin-chen) | 56.376.690.560 totales | no disponible | GGUF 2 shards, Q3_8/Q3_16/Q2_8/Q2_16 + IQ4_NL Engram | Apache 2.0 | Creado el 2026-12-28, 0 descargas, 0 likes |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | 56.376.690.560 totales | no disponible | GGUF BF16, 105,06 GiB | no disponible en esta ficha | Repositorio de origen referenciado por el autor |
| Otras cuantizaciones de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre alternativas de la misma categoria ni de resultados comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un fork de llama.cpp: los tipos Q3_8, Q3_16, Q2_8 y Q2_16 no cargan en llama.cpp upstream, por lo que hay que compilar `Gavin0725/llama.cpp-q3_8` y el despliegue queda fuera del soporte estandar.
- Los niveles Q2_8 y Q2_16 implican un BPW efectivo en el cuerpo MoE de 2,9213 y 2,7432 respectivamente; en estos rangos es previsible una degradacion de calidad respecto a Q3_8/Q3_16, aunque no se publican cifras que lo cuantifiquen.
- La tabla Engram se cuantiza de forma agresiva (BF16 38,15 GiB a IQ4_NL 10,73 GiB), con una perdida de precision fija e igual en las cuatro variantes.
- Las dos shards deben descargarse completas: el directorio Q2_16 es de 22,20 GiB y el repo completo, 69,8 GB.
- Riesgo de alucinacion, sesgos conocidos y comportamiento multilingue: no documentados en la informacion disponible.
- Licencia Apache 2.0 declarada, que permite uso comercial; no obstante, las condiciones del modelo base `unsloth/Qwen4-35B-A3B-GGUF` no aparecen detalladas en esta ficha y conviene verificarlas antes de produccion.
- Repositorio sin adopcion registrada (0 descargas, 0 likes) y creado el mismo dia de consulta, sin validacion independiente.
- No hay resultados de benchmarks publicados para estas cuantizaciones concretas.
- La etiqueta `base_model` y los datos del Hub presentan ligeras diferencias sobre el origen de los pesos (se cita BF16 nativo y tambien `imatrix_unsloth.gguf_file`); no se aclara en la informacion disponible si la matriz de importancia se aplico sobre los pesos BF16 completos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gavin-chen/Qwen4-35B-A3B-Q3_8-Q2_8-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fork de llama.cpp: https://github.com/Gavin0725/llama.cpp-q3_8
- Informe de benchmarks: https://github.com/Gavin0725/llama.cpp-q3_8/blob/master/BENCHMARK_REPORT.md
- Discusion upstream (RFC): https://github.com/ggml-org/llama.cpp/discussions/35883
- Pull request CPU-first: https://github.com/ggml-org/llama.cpp/pull/35964
