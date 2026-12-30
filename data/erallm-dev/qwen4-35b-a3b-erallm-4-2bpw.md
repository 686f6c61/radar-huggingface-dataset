# erallm-dev/Qwen4-35B-A3B-EraLLM-4.2bpw

## Resumen

Qwen4-35B-A3B-EraLLM-4.2bpw es un checkpoint cuantizado del modelo MoE Qwen/Qwen4-35B-A3B publicado por el usuario erallm-dev. Aplica una cuantizacion propietaria de tipo trellis (trellis-w15) con un regimen medido de 4.2401 bits por peso, lo que reduce el modelo a 27,85 GiB en disco y permite ejecutarlo de forma nativa en una unica RTX 4090 (18,18 GiB de VRAM pico) o en Apple Silicon con Metal.

El checkpoint no se carga con `transformers`: requiere el runtime especifico `erallm` (version minima v0.1.5; se recomienda v0.3.0) y se distribuye bajo licencia Apache-2.0. La propuesta relevante es el equilibrio fidelidad-tamano: el autor reporta un KL de 0,047462 frente al profesor BF16 en el conjunto Public 530k, un 16,0 % mejor que ExLlamaV3 4.17bpw con 10,43 GiB menos, y 5,2 % mejor que Unsloth UD-Q4_K_XL con 5,91 GiB menos (aunque queda un 6,5 % por detras de este ultimo en KL macro de chat).

Al tratarse de una cuantizacion de un modelo base ya existente, su arquitectura, capacidades y limitaciones son las de Qwen4-35B-A3B; la ficha se centra en los datos verificables aportados por el autor sobre el checkpoint cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE heredada de Qwen/Qwen4-35B-A3B (el checkpoint es una cuantizacion trellis-w15 del modelo base) |
| Parametros totales | 35B (segun el identificador del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun el identificador del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Trellis-w15 a 4.2401 bpw medidos (27,85 GiB en disco); variantes del mismo autor a 3.3030, 5.0988 y 6.1430 bpw |
| Idiomas soportados | Multilingue (etiqueta `multilingual`; lista concreta de idiomas no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propio del runtime `erallm` (no compatible con `transformers`); requiere `erallm >= v0.1.5` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B de parametros totales y 3B activos segun el identificador del repositorio. El autor no detalla en la model card la composicion del conjunto de entrenamiento original, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no aparecen en la informacion disponible.

La innovacion tecnica del checkpoint es la cuantizacion trellis-w15 con normalizacion RMSNorm de convencion zero-centred (`architecture.topology.norm_convention = "zero_centred"`). El esquema se evalua con KL frente a un profesor BF16 evaluado en FP32 (`base_fp32`, TF32 desactivado), reduccion FP64 de vocabulario completo y enrutado Top-8 en el conjunto "Hard". El runtime `erallm` v0.3.0 incorpora coalescing de slabs MoE, que reduce el pico de VRAM en 0,93 GiB frente a v0.2.0 con paridad bit a bit en 9 de 9 checks. El checkpoint esta separado en shards no-PLE (18,14 GiB) y shards PLE (9,69 GiB).

## Capacidades

- Generacion de texto y conversacion multilingue, heredadas del modelo base Qwen4-35B-A3B.
- Enrutado MoE con Top-8 expertos activos durante la inferencia, con 3B de parametros activos por token.
- Ejecucion nativa en CUDA (NVIDIA) y Metal (Apple Silicon) mediante el runtime `erallm`.
- Servidor HTTP compatible con la API de OpenAI (`/v1/chat/completions`) mediante `erallm serve`.
- Decodificacion especulativa disponible en el runtime, aunque las mediciones publicadas se hicieron con `--speculative off`.
- Soporte de modo conversacional (`conversational`) y de generacion de texto (`text-generation`) segun las etiquetas del repositorio.
- Tool calling, function calling, agentes, vision, audio y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en una unica RTX 4090: con 18,18 GiB de VRAM pico a 512 tokens y 18,51 GiB a 4k, el modelo cabe en una GPU consumer de 24 GB y permite servir una API OpenAI-compatible local con `erallm serve`.
- Prototipado en estaciones de trabajo Apple Silicon: en equipos con mas de 32 GB unificados el checkpoint se ejecuta con backend Metal; el autor observo unos 29,0 GiB de RSS pico en la version v1 del mismo tamano, lo que lo hace adecuado para desarrollo local en Mac.
- Evaluacion rapida de modelos MoE de 35B sin acceso a nodos H100: al no requerir GPU de datacenter, sirve para experimentos academicos e industriales de comparacion de cuantizaciones en un solo equipo.
- Servicio de generacion de texto en entornos con restricciones de memoria: los 27,85 GiB en disco y 18,18 GiB de VRAM dejan margen para la cache KV en ventanas cortas y medias.
- Uso como alternativa de alto rendimiento cuando el presupuesto de memoria es fijo: con 213,2 tok/s de decodificacion y 11,0k-12,5k tok/s de prefill en RTX 4090, resulta adecuado para cargas interactivas de un usuario o pocos usuarios concurrentes.
- Integracion en pipelines locales con requisito de licencia permisiva: la licencia Apache-2.0 permite uso comercial y redistribucion del checkpoint dentro de los terminos de la licencia.

## Benchmarks y rendimiento

| Metrica | 3.3bpw | 4.2bpw (este repo) | 5.1bpw | 6.1bpw |
|---|---:|---:|---:|---:|
| Tasa medida (bpw) | 3.3030 | 4.2401 | 5.0988 | 6.1430 |
| Tamano en disco (GiB) | 21.70 | 27.85 | 33.48 | 40.33 |
| Shards no-PLE + PLE (GiB) | 14.38 + 7.30 | 18.14 + 9.69 | 21.39 + 12.07 | 25.86 + 14.45 |
| Public 530k KL | 0.082364 | 0.047462 | 0.033720 | 0.026333 |
| Chat 152i macro KL | 0.069777 | 0.035512 | 0.024894 | 0.017965 |
| RTX 4090 CUDA (Hard) | 215.6 tok/s, 14.51 GiB VRAM | 213.2 tok/s, 18.18 GiB VRAM | 147.3 tok/s, 21.50 GiB VRAM | >24 GiB VRAM |

Comparaciones reportadas por el autor para el checkpoint 4.2bpw: -16,0 % de KL en Public 530k y -7,6 % de KL macro de chat frente a ExLlamaV3 4.17bpw siendo 10,43 GiB mas pequeno; -5,2 % de KL en Public 530k frente a Unsloth UD-Q4_K_XL siendo 5,91 GiB mas pequeno; y +6,5 % de KL macro de chat frente a UD-Q4_K_XL (95 % CI [1,0233, 1,1116]).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) en la informacion disponible; los unicos datos numericos son las metricas de fidelidad KL y las mediciones de velocidad descritas.

## Requisitos de hardware

- VRAM pico en RTX 4090 (erallm v0.3.0, sin especulacion, 128 tokens generados): 18,18 GiB a 512 tokens y 18,51 GiB a 4k de contexto.
- GPU recomendadas: RTX 4090 (24 GB) como objetivo principal del checkpoint; el autor recomienda 6.1bpw para GPUs de 32 GB o mas.
- Apple Silicon: este checkpoint es la opcion del autor para equipos con mas de 32 GB; los Mac de 32 GB deben usar 3.3bpw y los de 24 GB no son suficientes para ninguna variante.
- Rendimiento en RTX 4090: 213,2 tok/s de decodificacion y 11,0k-12,5k tok/s de prefill, medias de 2 repeticiones en caliente.
- Opciones de despliegue: `erallm` (CLI `erallm run` y API `erallm serve` compatible con OpenAI); no es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers` segun la documentacion del autor.
- Latencia y throughput en Metal: el autor indica que las mediciones v2 en Metal aun no se han repetido.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Public 530k KL | Chat 152i macro KL | Formato / runtime | Notas |
|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-EraLLM-4.2bpw (este) | 27,85 GiB | 0,047462 | 0,035512 | erallm | 18,18 GiB VRAM en RTX 4090 |
| Qwen4-35B-A3B-EraLLM-3.3bpw | 21,70 GiB | 0,082364 | 0,069777 | erallm | 14,51 GiB VRAM, 215,6 tok/s |
| ExLlamaV3 4.17bpw | no disponible | +16,0 % KL frente a este | no disponible | ExLlamaV3 | 10,43 GiB mas grande segun el autor |
| Unsloth UD-Q4_K_XL | no disponible | +5,2 % KL frente a este | 0,033355 (-6,5 % frente a este) | GGUF (Unsloth) | 5,91 GiB mas grande segun el autor |

Los valores de ExLlamaV3 y Unsloth se expresan como diferencias relativas respecto a este checkpoint segun los datos del autor; sus KL absolutos y sus tamanos exactos no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Requiere `erallm >= v0.1.5` por el almacenamiento de pesos RMSNorm con convencion zero-centred; las versiones anteriores no pueden cargar checkpoints v2. Se recomienda v0.3.0.
- Los pesos no se pueden leer con `transformers`; cualquier pipeline que dependa de esa libreria no servira.
- El checkpoint queda un 6,5 % por detras de Unsloth UD-Q4_K_XL en KL macro de chat (95 % CI [1,0233, 1,1116]), aunque sea 5,91 GiB mas pequeno.
- No se han publicado resultados de benchmarks de tareas (razonamiento, codigo, matematicas) para este checkpoint; la unica evidencia de calidad es la fidelidad KL frente al modelo base.
- El modelo es una cuantizacion: hereda los sesgos y riesgos de alucinacion del modelo base Qwen4-35B-A3B, que no se documentan en la informacion proporcionada.
- Los datos de rendimiento en Metal para la version v2 estan pendientes de volver a medirse; los valores de RSS citados (unos 29,0 GiB) provienen de la version v1.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la cuantizacion deben cumplirse en los terminos de la propia licencia; no se indican restricciones adicionales en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-4.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3.3bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-3.3bpw
- Variante 5.1bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-5.1bpw
- Variante 6.1bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-6.1bpw
- Coleccion del autor: https://huggingface.co/collections/erallm-dev/qwen4-35b-a3b-erallm-6b18bc2590b458908b93f589
- Web del proyecto: https://erallm.dev
- GitHub: https://github.com/erallm/erallm
- Releases: https://github.com/erallm/erallm/releases
- ADR-0004 (superficie publica de marca unica): https://github.com/erallm/erallm/blob/main/docs/adr/0004-single-brand-public-surface.md
- Paquete Rust: https://crates.io/crates/erallm
- Paquete Python: https://pypi.org/project/erallm/
