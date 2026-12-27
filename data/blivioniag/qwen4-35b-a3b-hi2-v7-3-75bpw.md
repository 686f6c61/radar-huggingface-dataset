# BlivionIaG/Qwen4-35B-A3B-HI2-v7-3.75bpw

## Resumen

Qwen4-35B-A3B-HI2-v7-3.75bpw es una cuantizacion mixta de 3,75 bits por peso (bpw) del modelo multimodal y MoE Qwen4-35B-A3B de Qwen, publicada por el desarrollador independiente BlivionIaG. El checkpoint reduce el modelo base de 105,84 GiB en safetensors a 39,917 GiB, manteniendo en BF16 las capas densas, la torre de vision y la cabeza de borrador MTP, y comprimiendo unicamente los tensores MoE enrutados (20.480 tensores: 40 capas x 256 expertos x {w13, w2}, con 8 expertos activos por token).

La relevancia practica reside en que permite ejecutar un modelo de arquitectura MoE multimodal de gran escala en hardware muy inferior al requerido por el original, con una degradacion medida de la perplejidad del 0,674 % (PPL 3,8676 -> 3,8937) y una divergencia KL media de 0,049157 nats/token frente al profesor BF16. El codigo de cuantizacion HI2 v7.0, el informe de QAD por capas y el manifiesto de digests SHA-256 de los 93.675 tensores estan incluidos en el repositorio.

El modelo se distribuye bajo licencia apache-2.0, en formato safetensors y con metadatos para su carga en vLLM, si bien la descodificacion del formato HI2 requiere el deserializador `hi2_v7.zig` o el motor `hix2` del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe); 40 capas, 256 expertos enrutados por capa, 8 activos por token |
| Parametros totales | 113.646.722.552 parametros (cifra de safetensors del modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | No disponible de forma explicita; el identificador del modelo base indica ~3B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HI2 v7.0 mixta: codices u24_tri_f1_k3_d3 (36,78 % de bytes), u24_tri_f2_k4_d2 (29,05 %), u24_p3sum_k3p5 (10,27 %), u24_p3sum_k3p75 (10,17 %), u24_p3sum_k3p25 (8,41 %) y plain8 (5,32 %); activaciones pertok_sym_int8; tablas int8row; capas densas, vision y MTP en BF16 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (44 shards, 93.675 tensores indexados); no se incluye paquete .hix2pack |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE multimodal con 105,84 GiB de pesos en safetensors. La capa de mezcla de expertos enrutados comprende 20.480 tensores lineales (40 capas x 256 expertos x {w13, w2}), de los que se activan 8 expertos por token y que ocupan 13,316 GiB cuantizados con un promedio de 3,5195 bpw por capa. Ademas, el modelo incorpora una torre de vision (333 tensores BF16, 851,80 MiB), un modulo de embeddings n-gram PLE (128 shards de forma [1.250.028, 128] en int8row) y una cabeza de borrador MTP para decodificacion especulativa (31 tensores BF16, 1.637,70 MiB).

La cuantizacion HI2 v7.0 aplica eliminacion de valores atipicos Tier-1 con K_out = 4 antes de la transformada FWHT sobre los 10.240 tensores w13, y OUTER_SVH con rot_out = 128 sobre los tensores w2. La entrada se transforma con FWHT-128 1D (col_seed = 0x12345678) en mosaicos input_major de 16x16. El calibrado y el ajuste por destilacion cuantizada (QAD) se realizaron sobre el conjunto `hi2-v7-curated-real-v1` (1.048.576 tokens de entrenamiento y 16.384 de evaluacion, 15 categorias, 0 tokens sinteticos, con separacion verificada) durante 200 pasos con batch 4 y secuencia de 2048. 37 de las 40 capas mejoraron (reduccion media de val-MSE del 8,30 %); las capas L6, L25 y L30 se mantuvieron en cuantizacion post-entrenamiento. Una fase opcional de refinado por KL final no mejoro la KL de validacion y no se aplico.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text).
- Procesamiento de imagenes: la torre de vision se conserva en BF16, por lo que mantiene las capacidades de entrada multimodal del modelo base.
- Razonamiento y generacion de codigo: el benchmark propio incluye ventanas de chat_reasoning y agentic_coding.
- Uso de herramientas: se evalúa sobre ventanas de tool_use, con KL media de 0,032469 nats/token.
- Investigacion profunda y recuperacion de informacion sobre contexto largo (ventanas deep_research, KL media 0,063340).
- Decodificacion especulativa mediante la cabeza MTP en BF16, lo que permite aceptacion esperada del 93,082 % de los tokens a nivel agregado frente al modelo BF16.
- Idiomas soportados: no disponible.

## Casos de uso

- Despliegue de un MoE multimodal en un servidor unico: el checkpoint ocupa 39,917 GiB, lo que permite cargarlo en una A100 80 GB o H100 80 GB con margen para la cache KV, a diferencia del original de 105,84 GiB.
- Atencion al cliente multimodal: el modelo acepta texto e imagenes y mantiene ventanas de conversacion; la divergencia frente al BF16 en ventanas de chat_reasoning es de 0,025 nats/token con PPL casi identica (3,8800 -> 3,8861), por lo que la calidad conversacional se conserva con menos memoria.
- Agentes de programacion en produccion: soporta tool_use y agentic_coding con una tasa de acuerdo top-5 del 99,674 % y 99,886 % respectivamente frente al BF16, adequate para pipelines que requieren llamadas encadenadas a herramientas.
- Investigacion documental y analisis de imagenes tecnicas: las ventanas de investigacion profunda muestran KL de 0,063340 y acuerdo top-5 del 99,609 %, aceptable para tareas de resumen y extraccion sobre documentos largos.
- Prototipado en portatiles con GPU integrada: el motor `hix2` con Metal 4 y TP = 1 arroja una KL media de 0,052925 y PPL 3,8733 (ratio 1,00148), suficiente para desarrollo local de prompts y evaluacion rapida sin GPU dedicada.
- Evaluacion de estrategias de cuantizacion: el repositorio incluye `qad.json`, `hi2v7_report.json` y `tensor_sha256_manifest.json`, utiles como referencia reproducible para comparar HI2 frente a otras tecnicas (GGUF, GPTQ, AWQ) sobre un MoE de 256 expertos.
- Servicio con vLLM: el modelo se registra con `library_name: vllm` y pesos safetensors, aunque la decodificacion del codec HI2 debe resolverse mediante el deserializador del autor.

## Benchmarks y rendimiento

Evaluacion end-to-end frente al profesor BF16 Qwen/Qwen4-35B-A3B (transformers 5.27.1, PPL 3,8676) sobre 18 ventanas congeladas de 2.048 tokens (36.846 tokens predichos, vocabulario de 248.320).

| Split | Ventanas | KLD vs BF16 (nats/tok) | Med KLD | JSD | Top-1 Disagreement | Top-5 Agreement | Expected Acceptance | PPL BF16 -> HI2 | PPL Ratio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| wikitext2 | 3 | 0,086330 | 0,027975 | 0,018104 | 11,431 % (702) | 99,284 % | 89,961 % | 7,4833 -> 7,6442 | 1,02150 |
| chat_reasoning | 3 | 0,025025 | 0,011692 | 0,006006 | 6,172 % (379) | 99,951 % | 94,161 % | 3,8800 -> 3,8861 | 1,00157 |
| agentic_coding | 3 | 0,052318 | 0,000325 | 0,010241 | 5,081 % (312) | 99,674 % | 95,422 % | 2,0731 -> 2,0817 | 1,00417 |
| tool_use | 3 | 0,032469 | 0,007346 | 0,007425 | 5,911 % (363) | 99,886 % | 94,339 % | 3,1353 -> 3,1335 | 0,99945 |
| deep_research | 3 | 0,063340 | 0,018712 | 0,014209 | 8,956 % (550) | 99,609 % | 91,527 % | 4,5685 -> 4,6000 | 1,00688 |
| long_tail | 3 | 0,035464 | 0,014736 | 0,008405 | 7,605 % (467) | 99,902 % | 93,084 % | 3,8821 -> 3,9094 | 1,00702 |
| Pooled | 18 | 0,049157 | 0,011775 | 0,010732 | 7,526 % (2.773) | 99,718 % | 93,082 % | 3,8676 -> 3,8937 | 1,00674 |

| Checkpoint / modo | Motor | Mean KLD | Med KLD | JSD | Top-1 Dis | Top-5 Agree | ExpAcc | PPL (ratio) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| HI2 v7.0 3,75 bpw (W-only) | PyTorch (hi2_v7.zig) | 0,048828 | 0,011920 | 0,010675 | 7,455 % | 99,718 % | 93,096 % | 3,8942 (1,00686) |
| HI2 v7.0 3,75 bpw (W+A8) | PyTorch (hi2_v7.zig) | 0,049157 | 0,011775 | 0,010732 | 7,526 % | 99,718 % | 93,082 % | 3,8937 (1,00674) |
| HI2 v7.0 3,75 bpw (live) | hix2 Metal 4 TP=1 | 0,052925 | 0,012564 | 0,011508 | 7,911 % | 99,658 % | 92,829 % | 3,8733 (1,00148) |
| HI2 v7.0 3,50 bpw (W-only) | PyTorch (hi2_v7.zig) | 0,060364 | 0,014867 | 0,013083 | 8,587 % | 99,623 % | 92,261 % | 3,8777 (1,00260) |
| HI2 v7.0 3,50 bpw (W+A8) | PyTorch (hi2_v7.zig) | 0,059694 | 0,014832 | 0,012982 | 8,500 % | 99,658 % | 92,279 % | 3,8750 (1,00191) |
| HI2 v7.0 3,50 bpw (live) | hix2 Metal 4 TP=1 | 0,064691 | 0,015524 | 0,013905 | 8,848 % | 99,585 % | 92,038 % | 3,8666 (0,99973) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; todos los datos anteriores son de divergencia distribucional y perplejidad frente al profesor BF16.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 39,917 GiB en disco (37,486 GiB de texto, 0,832 GiB de vision, 1,599 GiB de MTP), por lo que la carga en memoria ronda los 40 GB mas el espacio de cache KV y activaciones. No se dispone de cifras de VRAM medidas.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para carga completa con margen; RTX 6000 Ada (48 GB) es el minimo consumer/prosumer viable.
- GPU de consumo: no cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) ni RTX 4080 (16 GB) sin tecnicas adicionales; el autor reporta ejecucion en `hix2` con Metal 4 en hardware Apple, aunque no especifica el modelo ni la memoria unificada utilizada.
- Opciones de despliegue: vLLM (libreria declarada en el modelo), motor `hix2` propio del autor (metal) y el deserializador `hi2_v7.zig` para inferencia en PyTorch. No se indica compatibilidad directa con llama.cpp, Ollama ni TGI, ya que el codec HI2 no es un formato GGUF.
- Latencia y throughput: no disponibles. El unico dato de rendimiento reportado es la tasa de aceptacion esperada de la decodificacion especulativa (93,082 % pooled frente al BF16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (BF16) | 113.646.722.552 | No disponible | PPL pooled 3,8676 (profesor) | no disponible | safetensors (105,84 GiB) |
| BlivionIaG/Qwen4-35B-A3B-HI2-v7-3.75bpw | 113.646.722.552 | No disponible | KLD 0,049157; PPL 3,8937 (ratio 1,00674) | apache-2.0 | safetensors (39,917 GiB) |
| HI2 v7.0 3,50 bpw (mismo autor) | 113.646.722.552 | No disponible | KLD 0,059694; PPL 3,8750 (ratio 1,00191) | apache-2.0 | safetensors |
| HI2 v6.0 4b (referencia parcial en la model card) | No disponible | No disponible | Informacion truncada en la model card | no disponible | no disponible |

No se dispone de comparativas publicadas frente a cuantizaciones GGUF o AWQ del mismo modelo en la informacion proporcionada.

## Limitaciones y advertencias

- La decodificacion de los pesos requiere el deserializador `hi2_v7.zig` o el motor `hix2` del autor; cargar el repositorio con vLLM o transformers sin ese codigo puede fallar o producir resultados incorrectos pese a estar etiquetado `library_name: vllm`.
- La model card es parcial: falta el apartado de idiomas, la longitud de contexto y los resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).
- La divergencia frente al BF16 es mayor en texto general (wikitext2: KLD 0,086330, 11,431 % de desacuerdo top-1, PPL ratio 1,02150), por lo que tareas de generacion libre sin plantilla presentan mas deriva que conversacion, codigo o tool use.
- El ajuste QAD solo se aplico a 37 de las 40 capas (L6, L25 y L30 quedaron en PTQ) y el refinado por KL fue descartado por no mejorar la validacion.
- Licencia apache-2.0 declarada en este repositorio, pero la licencia del modelo base Qwen/Qwen4-35B-A3B no aparece en la informacion disponible; en produccion conviene verificarla por separado, ya que las condiciones del modelo original pueden imponer restricciones adicionales sobre el derivado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la captura, y la creacion y actualizacion distan tres minutos; no hay validacion de terceros de los digests ni del comportamiento en produccion.
- Los datos de calibracion son ingleses y de texto real (15 categorias, 0 tokens sinteticos); el comportamiento multilingue y en dominios no cubiertos por esas categorias no esta verificado.
- Sesgos conocidos: no disponibles explicitamente; al proceder del modelo base, hereda sus sesgos y su riesgo de alucinacion, acentuados por la perdida de 3,5 bits por peso en los expertos enrutados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BlivionIaG/Qwen4-35B-A3B-HI2-v7-3.75bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio HI2: https://github.com/BlivionIaG/hi2
- Ficheros de verificacion incluidos en el repo: `config.json`, `model.safetensors.index.json`, `qad.json`, `hi2v7_report.json`, `tensor_sha256_manifest.json`
