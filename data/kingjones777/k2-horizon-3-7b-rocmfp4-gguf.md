# kingjones777/K2-Horizon-3.7B-ROCmFP4-GGUF

## Resumen

K2-Horizon-3.7B-ROCmFP4-GGUF es un conjunto de cuantizaciones GGUF del modelo denso IFM/K2-Horizon-3.7B desarrolladas por kingjones777 para GPUs AMD con soporte ROCm, verificadas en hardware Strix Halo (gfx1151) con ROCm 7.2.4. El modelo base tiene una arquitectura decoder densa de 36 capas, 2560 dimensiones ocultas y 3,7 mil millones de parametros (5.058.255.360 bytes de pesos en el tipo de datos del checkpoint), con un contexto declarado de 524.288 tokens.

La relevancia de esta publicacion radica en que el modelo base no estaba soportado por el llama.cpp upstream (incidencia ggml-org/llama.cpp#28361), por lo que el autor implemento la arquitectura k2-horizon, el grafo de computo y el pre-tokenizer BPE. Ademas, introduce tipos de tensor ROCmFP4 y ROCmFPX, formatos de cuantizacion de 4 y 8 bits disenados especificamente para GPUs AMD, y publica una tabla de perplejidad medida con un BF16 de referencia de 15,777.

El repositorio ocupa 16,8 GB en total, aunque cada archivo individual pesa entre 2,98 y 5,32 GB, lo que lo hace desplegable en estaciones locales de AMD. La publicacion es utility para el ecosistema AMD, que sufre menos opciones de cuantizacion optimizada que el de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso, 36 capas, GQA 32 cabeceras / 8 KV, head_dim 128, SwiGLU, RoPE theta 1e7, normalizacion RMS agrupada en 2 grupos |
| Parametros totales | 5.058.255.360 (segun metadatos del Hub); el nombre indica 3,7B activos equivalentes |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens declarada; el autor recomienda servir con `-c 131072` (19,3 GB de KV) |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits), ROCmFPX 8-bit (8,25 bits), Q6_K (6,56 bits), Q5_K (5,5 bits), Q8_0 (8,5 bits); normas y escalas en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Archivos publicados:

| Archivo | Bits por peso (media) | Tamano | PPL |
|---|---:|---:|---:|
| K2-Horizon-3.7B-Q4_0_ROCMFP4_STRIX_LEAN.gguf | 4,71 | 2,99 GB | 17,857 |
| K2-Horizon-3.7B-Q4_0_ROCMFP4_COHERENT.gguf | 5,02 | 3,18 GB | 17,537 |
| K2-Horizon-3.7B-Q8_0_ROCMFPX_AGENT.gguf | 8,42 | 5,33 GB | 15,989 |
| K2-Horizon-3.7B-Q8_0_ROCMFPX.gguf | 8,31 | 5,26 GB | 16,590 |

## Arquitectura y entrenamiento

El modelo base es un decoder denso de 36 capas con atencion de grupo, 32 cabeceras y 8 cabeceras KV, head_dim 128, FFN de 10240 y dimension oculta 2560. El vocabulario es de 250.624 tokens y el contexto declarado alcanza 524.288 tokens. La particularidad arquitectonica es la normalizacion RMS agrupada: el calculo se agrupa en `attention.group_norm_groups = 2` regiones contiguas a lo largo de la dimension oculta, en lugar de sobre todo el vector, y esto se aplica en los tres puntos de normalizacion mas la normalizacion final. Los pesos de norma son de ancho completo, por lo que el agrupamiento no se ve en el checkpoint.

Las cuantizaciones utilizan tipos de tensor rotulados ROCmFP4 y ROCmFPX, disenados para GPUs AMD. ROCmFP4 ocupa 4,25 bits por peso con una escala por cada 32 pesos, o 4,5 bits con dos escalas por cada 32. El autor indica que las cabeceras de salida y las embeddings suelen mantenerse en precision mayor (Q6_K o Q5_K) para preservar la calidad. No se disponen de datos sobre los datos de entrenamiento del modelo base, el numero de tokens vistos ni si se emplearon tecnicas como RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, declarada por el pipeline `text-generation`.
- Razonamiento con niveles modificables mediante la entrada `reasoning_effort` de la plantilla (high, medium, low), mapeada a etiquetas think distintas.
- Uso de herramientas (tool calling) segun el autor, verificado 3/3 con `--jinja` en llama.cpp.
- Plantilla de chat embebida extraida del GGUF del proveedor para evitar el fallo de `sameas` en minja.
- Pre-tokenizer BPE propio (`tokenizer.ggml.pre = k2-horizon`) con diferencias respecto a llama3: contracciones sin distinguir mayusculas y inclusion de `\p{M}`, U+200C y U+200D en secuencias alfabeticas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue local en estaciones AMD Strix Halo: los archivos ROCmFP4 de 3 GB permiten ejecutar el modelo con offload completo en VRAM unificada de estos sistemas, lo que sirve para prototipar sin GPU NVIDIA.
- Inferencia conversacional con contexto medio: con `-c 131072` el modelo consume 19,3 GB de KV, lo que permite mantener conversaciones muy largas o procesar documentos extensos en una GPUs de gran VRAM.
- Automatizacion con tool calling en pipelines de agentes: la plantilla admite `reasoning_effort` ajustable, lo que permite alternar entre razonamiento profundo y rapido segun el paso del agente.
- Evaluacion comparativa de formatos cuantizados sobre hardware AMD: la tabla de perplejidad publica (de 15,777 a 17,857) facilita elegir entre modos LEAN, COHERENT, AGENT y Q8 en funcion de la memoria disponible.
- Prototipado de asistentes de codigo local: el modelo denso de 3,7B puede servir para autocompletado y generacion en editores sin salida a la nube, si el autor no indica capacidades especificas de codigo.
- Investigacion sobre cuantizacion hardware-aware: el repositorio incluye el proceso de reproduccion completo con cmake para gfx1151, lo que permite validar la reproducibilidad de los tipos ROCmFP4/ROCmFPX.
- Servicio via llama-server: el autor indica que sirve con `-c 131072` y `--jinja` para tool calling, compatible con endpoints OpenAI-like.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion proporcionada. Los unicos datos de calidad publicados son de perplejidad:

| Modelo / archivo | Precedencia | PPL |
|---|---:|---:|
| BF16 de referencia (modelo base) | 16 bits | 15,777 |
| Q8_0_ROCMFPX_AGENT | 8,42 bpw | 15,989 |
| Q8_0_ROCMFPX | 8,31 bpw | 16,590 |
| Q4_0_ROCMFP4_COHERENT | 5,02 bpw | 17,537 |
| Q4_0_ROCMFP4_STRIX_LEAN | 4,71 bpw | 17,857 |
| IFM/K2-Horizon-3.7B-GGUF BF16 (formato del proveedor) | 16 bits | 125,65 |

Metrica: 400 KB de prosa en ingles, `-c 512 --chunks 20`, offload completo en GPU, mismo binario y sesion. El autor destaca que el archivo AGENT supera al Q8_0_ROCMFPX estandar al mismo coste nominal de 8,25 bpw.

## Requisitos de hardware

- VRAM estimada para inferencia: los archivos van de 2,98 GB (Q4_0_ROCMFP4_STRIX_LEAN) a 5,32 GB (Q8_0_ROCMFPX_AGENT) solo en pesos. El contexto KV declarado de 524.288 requiere 72 GiB, inviable en muchas maquinas; `-c 131072` consume 19,3 GB de KV.
- GPUs recomendadas: orientado a AMD ROCm, con compilacion verificada para gfx1151 (Strix Halo, ROCm 7.2.4). No hay datos para NVIDIA.
- Cabe en GPUs consumer AMD con VRAM unificada de 128 GB (Strix Halo), aunque el autor indica que el contexto completo falla aun en 128 GiB.
- Opciones de despliegue: llama-server compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`, `--target llama-server llama-perplexity`. No se ha verificado con vLLM, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| K2-Horizon-3.7B-ROCmFP4-GGUF | 5,06B (nombre 3,7B) | 524.288 | GGUF ROCmFP4 / ROCmFPX | Apache 2.0 | Optimizado para ROCm gfx1151 |
| IFM/K2-Horizon-3.7B-GGUF | No disponible | No disponible | GGUF | No disponible | Formato del proveedor; el BF16 de este repo da PPL 125,65 frente a 15,777 del repositorio actual |

No se dispone de comparativas con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los archivos no son intercambiables con los GGUF del proveedor: este repositorio aplica la permutacion que espera `LLAMA_ROPE_TYPE_NORM` en llama.cpp.
- El contexto declarado de 524.288 consume 72 GiB de KV (77.309.411.328 bytes) y falla en hardware de 128 GiB; es obligatorio pasar `-c` explicitamente.
- La plantilla de chat original usa `spec is sameas true`, no soportado por minja; el repositorio embebe la plantilla del proveedor como solucion.
- La precision ROCmFP4/ROCmFPX no es reconocida por el Hub, por lo que la etiqueta automatica muestra un valor distinto al real.
- Diferencia de tokenizacion: 48/50 en una bateria de 50 casos frente a HF `tokenizers`, atribuible a normalizacion NFC en marcas combinantes.
- Riesgo de alucinacion: el autor no documenta evaluaciones de fiabilidad; el modelo es un base sin benchmarks publicados.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- La licencia Apache 2.0 del repositorio no aclara si cubre tambien el modelo base en todas las jurisdicciones; revisar la licencia de IFM/K2-Horizon-3.7B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/kingjones777/K2-Horizon-3.7B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- GGUF del proveedor: https://huggingface.co/IFM/K2-Horizon-3.7B-GGUF
- Fork de llama.cpp con implementacion k2-horizon: https://github.com/kingjones30/ROCmFPX (rama k2-horizon)
- Incidencia de soporte upstream: https://github.com/ggml-org/llama.cpp/issues/28361
