# erallm-dev/Qwen4-35B-A3B-EraLLM-3.3bpw

## Resumen

Qwen4-35B-A3B-EraLLM-3.3bpw es una cuantizacion de baja precision del modelo base Qwen/Qwen4-35B-A3B, publicada por erallm-dev dentro de la coleccion EraLLM. Se trata de un checkpoint de 3,3030 bits por peso (bpw medidos) en el formato nativo `erallm-checkpoint` v1, disenado para ejecutarse directamente tanto en NVIDIA CUDA como en Apple Metal sin necesidad de reconvertir los pesos. El modelo base es un transformer de tipo MoE (mezcla de expertos) con 35B parametros totales y 3B activos por token, segun la nomenclatura A3B del identificador.

La relevancia de esta publicacion es fundamentalmente practica: consigue un checkpoint de 21,70 GiB de disco que cabe con holgura en una RTX 4090 de 24 GB (15,16 GiB de VRAM pico con 512 tokens de contexto) y en Macs con 32 GB o mas de memoria unificada (23,1 GiB de RSS pico), manteniendo una divergencia KL media de 0,079905 frente a la referencia BF16 sobre 530k tokens de evaluacion. Frente a ggml Q4_K_M reduce el KL un 12,01 % ocupando 13,04 GiB menos de disco.

El punto critico es que no es un GGUF ni un safetensors estandar: requiere el runtime `erallm` (Rust), que debe compilarse desde el codigo fuente porque el paquete de crates.io aun no esta publicado. La licencia es Apache-2.0 y el modelo base se distribuye bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun tags del repo y nomenclatura del modelo base |
| Parametros totales | 35B (segun identificador Qwen4-35B-A3B) |
| Parametros activos | 3B por token (segun identificador A3B) |
| Longitud de contexto | no disponible (la model card menciona retrieval a 128K en la variante Apple, pero no se especifica el maximo oficial) |
| Tipos de cuantizacion | 3,3030 bpw medidos (trellis-w15, codec nativo EraLLM); variante hermana a 4,2401 bpw |
| Idiomas soportados | multilingue (sin listado explicito de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | erallm-checkpoint v1 (4 shards safetensors codificados + `ple_table.bin` en contenedor `Q4PLES1` + `manifest.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos de 35B parametros totales y 3B activos, segun la convencion de nombres de Qwen. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base, que no se ha proporcionado.

La innovacion tecnica de esta publicacion es el esquema de compresion: cuantizacion con codigos trellis (`trellis-w15`) declarada por tensor en `manifest.json`, junto con una tabla de embeddings por capa (PLE, per-layer embedding) almacenada por separado en un contenedor propio de 7,30 GiB. El resultado son 14,38 GiB en shards no-PLE mas 7,30 GiB de tabla PLE, totalizando 21,70 GiB. El manifest incluye el digest del codebook y el SHA-256 de la tabla PLE, y fija los `eos_token_ids` de generacion. No hay `config.json` ni indice de safetensors: `transformers` no puede cargar estos ficheros directamente.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, segun el pipeline declarado (`text-generation`).
- Razonamiento y codigo: la model card reporta paridad de salida greedy con la referencia en texto y codigo, y benchmarks de decodificacion sobre prompts de codigo de 512 tokens.
- Soporte multilingue (tag `multilingual`), con evaluacion FLORES sobre 7 idiomas y metrica especifica para chino.
- Contexto largo: la variante Apple reporta recuperacion tipo needle a 128K con 12/12 aciertos, lo que sugiere soporte de ventanas extensas en el modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el pipeline es solo de texto.

## Casos de uso

- Despliegue en estacion de trabajo con una RTX 4090: el checkpoint ocupa 15,16 GiB de VRAM pico a 512 tokens, dejando margen para contexto largo y para el servidor HTTP integrado (`erallm serve`), lo que permite montar un endpoint local de generacion sin infraestructura de datacenter.
- Asistente de codigo en local: con 216,2 tok/s de decodificacion en texto y 217,5 tok/s en codigo sobre RTX 4090, es viable como autocompletado o chat de programacion en un IDE, manteniendo los datos en la maquina.
- Procesamiento por lotes en Apple Silicon: en un Mac con 32 GB o mas de memoria unificada (23,1 GiB de RSS pico) se puede ejecutar el modelo de forma nativa por Metal, util para pipelines de resumen, clasificacion o extraccion sobre documentos sin GPU dedicada.
- Evaluacion de calidad de cuantizaciones: investigadores que comparan esquemas de compresion pueden usar las metricas KL publicadas (0,079905 global, 0,078892 en WikiText-2, 0,081187 en FLORES 7 idiomas, 0,105849 en FLORES chino) como referencia reproducible sobre 530k tokens.
- Prototipado de aplicaciones multilingues: la evaluacion FLORES sobre 7 idiomas y la licencia Apache-2.0 permiten usar el modelo en productos comerciales de traduccion o atencion al cliente sin restricciones de licencia adicionales.
- Contexto largo en local: la recuperacion needle 12/12 a 128K reportada en la variante Apple lo hace adecuado para preguntas sobre documentos extensos (manuales, expedientes, bases de codigo) ejecutadas en hardware de sobremesa.
- Servicio interno de inferencia: `erallm serve --backend cuda --port 8080` expone un servidor compatible con el runtime, util para desplegar un microservicio de generacion en una unica GPU consumer.

## Benchmarks y rendimiento

Fidelidad frente a la referencia BF16 (530k tokens, 1.038 secuencias de 512 tokens, KL media sobre el top 256 de tokens):

| Checkpoint | Disco (GiB) | KL media | WikiText-2 | FLORES 7 idiomas | FLORES zh | Top-1 (%) |
|---|---:|---:|---:|---:|---:|---:|
| EraLLM 4.2bpw | 27,85 | 0,049016 | 0,047759 | 0,050609 | 0,056433 | 90,30 |
| EraLLM 3.3bpw (este) | 21,70 | 0,079905 | 0,078892 | 0,081187 | 0,105849 | 87,84 |
| Unsloth UD-Q4_K_XL | 35,62 | 0,051801 | 0,051065 | 0,052732 | 0,056638 | 89,78 |
| ggml Q4_K_M | 34,74 | 0,090807 | no disponible | no disponible | no disponible | 86,53 |
| ExLlamaV3 4.17bpw | 38,28 | 0,057604 | 0,057362 | 0,057911 | 0,062704 | 89,05 |

Rendimiento en RTX 4090 (exports congelados, MTP desactivado, media de 2 ejecuciones en caliente, 128 tokens generados):

| Checkpoint | Texto 512 tok (tok/s) | Codigo 512 tok (tok/s) | Texto 4K (tok/s) | VRAM pico 512 (GiB) |
|---|---:|---:|---:|---:|
| EraLLM 4.2bpw | 214,0 | 214,5 | 204,8 | 18,62 |
| EraLLM 3.3bpw (este) | 216,2 | 217,5 | 207,2 | 15,16 |
| ExLlamaV3 4.17bpw | 172,1 | 172,0 | 167,0 | 20,79 |
| llama.cpp UD-Q4_K_XL (`-ncmoe 4`) | 126,2 | no disponible | no disponible | 21,88 |

En Apple M4 Max (checkpoints previos de la misma clase, ejecuciones ABBA intercaladas de 12 brazos): decodificacion 1,82x llama.cpp y 1,68x mlx con MTP activado, 1,19x llama.cpp con MTP desactivado; extremo a extremo a 4K 1,27x llama.cpp y 1,08x mlx; mlx lidera el prefill puro en un 16-25 %.

## Requisitos de hardware

- VRAM estimada: 15,16 GiB pico en RTX 4090 con 512 tokens de contexto; margen amplio para contexto largo dentro de los 24 GB.
- GPU recomendadas: RTX 4090 (24 GB) como objetivo principal en CUDA; el rendimiento se ha medido en esta tarjeta. Para mayor fidelidad, la variante 4.2bpw requiere 18,62 GiB pico y tambien cabe en 24 GB.
- Consumer GPU: si, cabe en RTX 4090 de 24 GB. En GPUs de 16 GB no hay datos publicados; el pico medido de 15,16 GiB deja poco margen para contexto.
- Apple Silicon: Mac con 32 GB o mas de memoria unificada (23,1 GiB de RSS pico). Los Mac de 24 GB son demasiado justos segun el autor.
- Despliegue: exclusivamente mediante el runtime `erallm` (Rust), compilado desde fuente con `--features cuda` para NVIDIA o con el binario por defecto para Metal. No es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers`.
- Latencia y throughput: 216,2 tok/s en texto a 512 tokens, 217,5 tok/s en codigo y 207,2 tok/s a 4K en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KL media vs BF16 | Disco (GiB) | Licencia | Runtime |
|---|---|---|---|---|---|---|
| EraLLM 3.3bpw (este) | 35B totales / 3B activos | no disponible | 0,079905 | 21,70 | Apache-2.0 | erallm |
| EraLLM 4.2bpw | 35B totales / 3B activos | no disponible | 0,049016 | 27,85 | Apache-2.0 | erallm |
| Unsloth UD-Q4_K_XL | 35B totales / 3B activos | no disponible | 0,051801 | 35,62 | Apache-2.0 | llama.cpp |
| ggml Q4_K_M | 35B totales / 3B activos | no disponible | 0,090807 | 34,74 | Apache-2.0 | llama.cpp |
| ExLlamaV3 4.17bpw | 35B totales / 3B activos | no disponible | 0,057604 | 38,28 | Apache-2.0 | ExLlamaV3 |

Todas las alternativas comparten el mismo modelo base Qwen4-35B-A3B y la misma licencia; la diferencia esta en el esquema de cuantizacion, el tamano en disco y el runtime necesario.

## Limitaciones y advertencias

- Requiere el runtime propietario `erallm`, sin publicacion en crates.io en el momento de la model card: hay que compilar desde el repositorio de GitHub.
- Incompatible con `transformers`, vLLM, llama.cpp, Ollama y TGI; no hay `config.json` ni indice de safetensors.
- La cuantizacion a 3,3 bpw degrada la fidelidad frente a BF16: KL media de 0,079905 y top-1 del 87,84 %, frente a 0,049016 y 90,30 % de la variante 4.2bpw. El deterioro es mas acusado en chino (FLORES zh 0,105849).
- El autor advierte de que los Mac de 24 GB son demasiado justos; el minimo practico en Apple Silicon es 32 GB.
- Las metricas de Apple M4 Max corresponden a checkpoints previos de la misma clase y no se han re-medido sobre los exports finales, segun la propia model card.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; son inherentes al modelo base y deben evaluarse con el modelo original.
- La lista de idiomas no se detalla mas alla de `multilingual`; la evaluacion cubre FLORES en 7 idiomas y chino.
- No hay datos publicados sobre tool calling, modo thinking, vision ni audio.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de un despliegue comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-3.3bpw
- Variante 4.2bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-4.2bpw
- Coleccion EraLLM para Qwen4-35B-A3B: https://huggingface.co/collections/erallm-dev/qwen4-35b-a3b-erallm-6b18bc2590b458908b93f589
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime: https://github.com/erallm/erallm
- ADR-0004 sobre la superficie publica: https://github.com/erallm/erallm/blob/main/docs/adr/0004-single-brand-public-surface.md
- Grafico de frontera de Pareto: https://erallm.dev/fig/pareto-frontier-1600.webp
