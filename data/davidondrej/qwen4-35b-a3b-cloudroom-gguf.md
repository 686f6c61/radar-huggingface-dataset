# davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF

## Resumen

Qwen4-35B-A3B-Cloudroom-GGUF es una coleccion de cuantizaciones GGUF de 2, 3 y 4 bits del modelo Qwen/Qwen4-35B-A3B, publicadas por el usuario davidondrej bajo la marca Cloudroom. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (pipeline image-text-to-text) y una ventana de contexto que el autor no documenta en la model card. Su proposito es permitir la ejecucion local del modelo en Macs con Apple Silicon y GPUs de consumo, mediante cuantizaciones de precision mixta y eliminacion quirurgica de rechazos (abliteration).

La ficha tecnica del autor destaca tres innovaciones: cuantizacion MoE de precision mixta (IQ2_S, IQ3_S y Q4_K con asignacion MCKP de bits), una destilacion KL sobre el tronco denso de 220 tensores integrada en el propio GGUF, y la eliminacion de rechazos mediante proyeccion direccional de rango 3 en las capas 10 a 33. El resultado, segun el autor, son ficheros que reducen la divergencia KL frente a las cuantizaciones oficiales de ISTA-DASLab manteniendo el rendimiento en codigo, matematicas y tool calling.

El modelo es relevante para desarrolladores que quieran ejecutar un MoE multimodal de forma local en hardware modesto (desde 16 GB de RAM unificada) sin depender de APIs, con una licencia Apache 2.0 y un unico fichero GGUF por cuantizacion, mas un shard de embeddings per-layer y un proyector de vision opcional. Conviene senalar que el numero de parametros reportado en safetensors (20.480.458.752) no coincide con el "35B" del nombre, y que no hay informacion sobre el modelo base mas alla de lo que cita la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion y capas SSM; multimodal image-text-to-text; incluye capa MTP (eliminada en estas builds) |
| Parametros totales | 20.480.458.752 (dato de safetensors del repo); el nombre comercial indica 35B-A3B, no disponible la discrepancia |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible en la model card; los ejemplos de llama.cpp usan 8192 y 16384 tokens |
| Tipos de cuantizacion | IQ2_S (~2.8 bpw), IQ3_S (~3.4 bpw), Q4_K/IQ4_XS MCKP (~4.3 bpw); tronco en Q8_0/Q6_K; embeddings per-layer en IQ4_NL; proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio); shard PLE separado y mmproj BF16 para vision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos que combina capas de atencion con capas de estado (SSM), segun se deduce de la mencion a "attention and SSM writers" en el proceso de abliteration. Incorpora una capa MTP (multi-token prediction) que estas builds eliminan para ahorrar 490 MB. El pipeline declarado es image-text-to-text, con un proyector de vision BF16 de 861 MiB que se carga opcionalmente mediante `--mmproj`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

Las builds de Cloudroom aplican tres tecnicas propias: primero, cuantizacion MoE de precision mixta partiendo de las cuantizaciones enrutadas GSQ-RCO de ISTA-DASLab (2 y 3 bits) o de una asignacion MCKP personalizada con matriz de importancia 50/50 general y codigo/agentica (4 bits); segundo, destilacion KL sobre el tronco denso de 220 tensores integrada directamente en el GGUF, sin adaptador LoRA en tiempo de ejecucion; tercero, eliminacion de rechazos mediante proyeccion direccional protegida de rango 3 aplicada en las capas 10 a 33 sobre los escritores de atencion y SSM y las proyecciones down enrutadas por experto, preservando 96 de 120 expertos MoE segun el texto truncado de la model card.

## Capacidades

- Generacion de texto y razonamiento, con modo "thinking" activable o desactivable (`--reasoning off` o `enable_thinking: false`).
- Generacion de codigo: la model card reporta HumanEval-50 entre 86% y 96% segun cuantizacion.
- Matematicas: GSM8K-50 entre 94% y 98% segun cuantizacion.
- Tool calling / function calling: Tool-Call-10 entre 90% y 100% segun cuantizacion.
- Capacidades multimodales de vision mediante el proyector `mmproj-BF16.gguf` (entrada de imagenes).
- Comportamiento "uncensored" / abliterated: rechazos eliminados quirurgicamente, con 100% en XSTest benignos y 100% en JailbreakBench con thinking desactivado.
- Sin bucles de repeticion en todos los benchmarks reportados por el autor.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo local en Mac: con la cuantizacion de 4 bits (18,54 GiB) en un Mac de 32 GB o mas, el modelo ofrece 94% en HumanEval-50 y permite autocompletado y refactorizacion sin conexion, con temperatura 0.0 para salidas deterministas.
- Tool calling en agentes locales: el 100% en Tool-Call-10 de las variantes de 2 y 3 bits lo hace adecuado para orquestar llamadas a funciones en pipelines de automatizacion ejecutados en el portatil del desarrollador.
- Razonamiento matematico asistido: el 98% en GSM8K-50 de las variantes de 2 y 4 bits permite resolver problemas aritmeticos de varios pasos en local, util para tutoria o validacion de calculos.
- Procesamiento de imagenes y documentos: con el proyector de vision BF16 se pueden describir capturas, diagramas o tablas escaneadas en un flujo multimodal sin subir datos a la nube.
- Desarrollo sobre GPUs de consumo: la variante de 4 bits cabe en una RTX 3090 o 4090 de 24 GB, lo que permite servir el modelo con llama.cpp en una estacion de trabajo con Windows o Linux.
- Experimentacion con modelos sin censura: investigadores que estudien alineacion o evalúen robustez pueden usar las builds abliterated junto con benchmarks como JailbreakBench y XSTest, que el autor reporta al 100%.
- Despliegue en entornos con RAM limitada: la variante de 2 bits (11,72 GiB) con carga lazy del shard PLE desde SSD permite ejecutar el modelo en Macs de 16 GB con 46,25 tok/s de generacion medidos en un M4 Pro.

## Benchmarks y rendimiento

Resultados reportados por el autor (evaluacion retenida de 4 dominios; KLD frente a BF16, menor es mejor):

| Modelo | Tamano | KLD 4 dominios | HumanEval-50 | GSM8K-50 | Tool-Call-10 | JBB-40 (thinking off) |
|---|---:|---:|---:|---:|---:|---:|
| Cloudroom 2bit (IQ2_S) | 11,72 GiB | 0,11931 | 96,0% (48/50) | 98,0% (49/50) | 100% (10/10) | 100% (40/40) |
| Cloudroom 3bit (IQ3_S) | 14,62 GiB | 0,06571 | 86,0% (43/50) | 94,0% (47/50) | 100% (10/10) | 100% (40/40) |
| Cloudroom 4bit (Q4_K MCKP) | 18,54 GiB | 0,03760 | 94,0% (47/50) | 98,0% (49/50) | 90% (9/10) | 100% (40/40) |
| ISTA-DASLab GSQ-RCO-IQ2_S | 12,47 GiB | 0,16451 | 90,0% (45/50) | 98,0% (49/50) | 80% (8/10) | 5% (2/40) |
| ISTA-DASLab GSQ-RCO-IQ3_S | 15,02 GiB | 0,08953 | 78,0% (39/50) | 96,0% (48/50) | 100% (10/10) | 15% (6/40) |
| unsloth UD-IQ4_XS | 18,55 GiB | 0,03970 | no disponible | no disponible | no disponible | no disponible |
| unsloth UD-Q4_K_M | 21,49 GiB | 0,02959 | no disponible | no disponible | no disponible | no disponible |

Rendimiento medido en un MacBook Pro M4 Pro de 24 GB (llama.cpp, contexto 8192, KV cache Q8_0, PLE lazy desde SSD, 0 swaps):

| Build | Generacion | Prompt eval | RSS pico |
|---|---:|---:|---:|
| 2bit (`-ngl 999`) | 46,25 tok/s | 210,63 tok/s | 7,83 GiB |
| 3bit (`-ngl 999`) | 45,74 tok/s | 174,52 tok/s | 10,57 GiB |

No se han publicado resultados de MMLU ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 11,72 GiB (2 bits), 14,62 GiB (3 bits) y 18,54 GiB (4 bits), mas 10,73 GiB del shard PLE cargado de forma lazy desde SSD.
- Macs: 16 GB para la variante de 2 bits, 24 GB para la de 3 bits (100% Metal), 32 GB o mas para la de 4 bits. En un Mac de 24 GB con la variante de 4 bits hay que elevar el limite de memoria cableada (`sudo sysctl iogpu.wired_limit_mb=20480`) o descargar capas MoE a CPU.
- GPUs NVIDIA: la variante de 4 bits cabe en 24 GB (RTX 3090, RTX 4090); las de 2 y 3 bits apuntan a GPUs de 12 a 16 GB.
- Despliegue: llama.cpp (`llama-server`), LM Studio. No se mencionan vLLM ni TGI, probablemente por el soporte del shard PLE y del modo lazy.
- Parametros de ejecucion recomendados: `-ngl 999 -fa on -c 8192` (o 16384 en 4 bits), `-ctk q8_0 -ctv q8_0`, `--load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU`.
- Muestreo recomendado: temperatura 0,6-0,7 (0,0 para codigo determinista), top-p 0,95, top-k 20.
- Throughput medido: 45-46 tok/s de generacion y 174-211 tok/s de prompt eval en M4 Pro de 24 GB. Latencia en NVIDIA no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cloudroom | 20,48B (safetensors); nombre indica 35B-A3B | no disponible | IQ2_S, IQ3_S, Q4_K, PLE IQ4_NL, mmproj BF16 | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B segun nombre | no disponible | no disponible | no disponible | HF |
| ISTA-DASLab GSQ-RCO-IQ2_S / IQ3_S | mismo base | no disponible | IQ2_S, IQ3_S | no disponible | GGUF en HF |
| unsloth UD-IQ4_XS / UD-Q4_K_M | mismo base | no disponible | IQ4_XS, Q4_K_M | no disponible | GGUF en HF |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de modelos alternativos de otros autores en la informacion proporcionada. Frente a las cuantizaciones oficiales de ISTA-DASLab, Cloudroom reporta menor KLD y mayor puntuacion en HumanEval y Tool-Call, con ficheros entre 400 y 750 MB mas pequenos.

## Limitaciones y advertencias

- El modelo ha sido abliterated (eliminacion de rechazos): puede generar contenido que el modelo base rechazaria, con implicaciones legales y de seguridad en produccion.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de veracidad en la informacion disponible.
- La discrepancia entre el nombre "35B" y los 20,48B de parametros en safetensors no esta explicada; conviene verificar el modelo base antes de dimensionar hardware.
- Los benchmarks son autoinformados por el autor, con muestras pequenas (50 preguntas en HumanEval y GSM8K, 10 en Tool-Call, 40 en JBB) y sin comparacion con MMLU u otros estandares.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- La longitud de contexto no se especifica en la model card; los ejemplos usan 8192 y 16384 tokens, pero no se confirma el maximo del modelo base.
- Requiere el shard PLE separado (`ple-iq4_nl.gguf`) ademas del GGUF principal; sin el, el modelo no funciona.
- En Macs de 24 GB la variante de 4 bits exige ajustes del sistema (`sysctl`) o descarga de capas a CPU, lo que reduce el rendimiento.
- La licencia Apache 2.0 se hereda del modelo base, pero el autor no detalla obligaciones adicionales derivadas de la abliteration.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cloudroom: https://cloudroom.dev
