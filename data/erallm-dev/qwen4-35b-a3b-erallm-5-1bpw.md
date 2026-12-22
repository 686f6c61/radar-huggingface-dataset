# erallm-dev/Qwen4-35B-A3B-EraLLM-5.1bpw

## Resumen

Qwen4-35B-A3B-EraLLM-5.1bpw es una cuantizacion de 5,0988 bits por peso (bpw) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por erallm-dev. El checkpoint ocupa 33,48 GiB en disco y se distribuye en un formato propio del runtime `erallm` (no legible por `transformers`), con shards no-PLE de 21,39 GiB y un contenedor PLE de 12,07 GiB en 5 bits (`Q4PLES1`). La cuantizacion emplea codificacion trellis (`trellis-w15`) y normas RMS centradas en cero (`norm_convention = "zero_centred"`).

El objetivo de esta variante es maximizar la fidelidad respecto al modelo base manteniendo la inferencia sin offload en una unica GPU de 24 GB: el autor reporta 22,61 GiB de VRAM pico con 512 tokens de contexto y 22,94 GiB con 4k en una RTX 4090, con 146,0 tok/s de decodificacion y entre 8,3k y 10,0k tok/s de prefill. Frente a alternativas de tamano similar en disco, el autor declara reducciones de KL del 32,6 % en Public 530k y del 25,4 % en Chat macro KL respecto a Unsloth UD-Q4_K_XL (33,75 GiB), y del 40,3 % y 35,3 % respectivamente frente a ExLlamaV3 4.17bpw (38,28 GiB).

Es relevante ahora porque permite ejecutar un modelo MoE de 35B parametros totales en hardware de consumo con una perdida de fidelidad medida y documentada, aunque a costa de depender de un runtime concreto y de una version minima (`erallm >= v0.1.5`, recomendada v0.2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen/Qwen4-35B-A3B); detalles internos del base no disponibles en la informacion proporcionada |
| Parametros totales | 35B (segun el identificador del modelo base; desglose no disponible) |
| Parametros activos | 3B (segun el identificador A3B del modelo base; confirmacion no disponible) |
| Longitud de contexto | No disponible (se reportan mediciones de VRAM a 512 y 4k tokens, sin especificar el maximo soportado) |
| Tipos de cuantizacion | 5,0988 bpw medidos; codificacion trellis `trellis-w15`; contenedor PLE de 5 bits `Q4PLES1`; proyecciones densas/trunk en BF16 |
| Idiomas soportados | Multilingue (etiqueta `multilingual`; lista concreta de idiomas no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato nativo `erallm` (shards no-PLE + contenedor PLE); no compatible con `transformers` |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos con 35B parametros totales y 3B activos segun su nomenclatura. La cuantizacion aplica codificacion trellis con ventana de 15 (`trellis-w15`) a 5,0988 bpw medidos, separa los pesos en shards no-PLE (21,39 GiB) y un contenedor PLE de 5 bits (12,07 GiB), y conserva las proyecciones densas y del trunk en BF16. Los checkpoints v2 almacenan los pesos de RMSNorm centrados en cero, lo que exige `erallm >= v0.1.5`.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones de arquitectura mas alla de la propia cuantizacion. El autor documenta la metodologia de evaluacion de la cuantizacion: KL medida contra un profesor BF16 evaluado en FP32 (`base_fp32`, `TF32=off`), reduccion de vocabulario completo en FP64 y enrutamiento Hard Top-8.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Soporte multilingue segun la etiqueta `multilingual` del modelo base; el conjunto exacto de idiomas no esta disponible.
- Capacidad de razonamiento, codigo y matematicas: no confirmada en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (etiquetas think), vision o audio: no disponible.
- Inferencia nativa en CUDA (Linux NVIDIA) y Metal (Apple Silicon) mediante el runtime `erallm`.
- Servidor HTTP compatible con la API de OpenAI (`/v1/chat/completions`) mediante `erallm serve`.

## Casos de uso

- Inferencia local en una RTX 4090 de 24 GB: el checkpoint cabe sin offload (22,61 GiB pico a 512 tokens, 22,94 GiB a 4k) y ofrece 146,0 tok/s de decodificacion, adecuado para asistentes locales interactivos con un unico usuario.
- Servicio de chat compatible con OpenAI: `erallm serve` expone `/v1/chat/completions`, lo que permite sustituir llamadas a APIs externas en herramientas internas sin reescribir el cliente.
- Procesamiento por lotes con contexto medio: el prefill de 8,3k-10,0k tok/s permite clasificar, resumir o extraer informacion de documentos de varios miles de tokens en entornos con una sola GPU.
- Despliegue en Apple Silicon: en equipos con 48 GB o mas de memoria unificada se puede ejecutar la variante 5.1bpw con backend Metal (las mediciones de rendimiento en Metal estan pendientes segun el autor).
- Evaluacion de tecnicas de cuantizacion: las metricas KL publicadas (Public 530k KL 0,033720 y Chat macro KL 0,024894) sirven como referencia reproducible para comparar esquemas de cuantizacion sobre el mismo modelo base.
- Entornos con restricciones de red o datos: el runtime admite resolucion de referencias desde la cache local de Hugging Face con `--offline`, util para despliegues aislados.
- Seleccion por compromiso fidelidad/velocidad: la coleccion del autor incluye variantes 3.3bpw (216,0 tok/s, 15,62 GiB) y 4.2bpw (213,7 tok/s, 19,11 GiB) para escenarios donde prima el throughput o el margen de KV.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas de fidelidad de cuantizacion (KL) y de rendimiento en RTX 4090:

| Metrica | 3.3bpw | 4.2bpw | 5.1bpw (este repo) | 6.1bpw |
|---|---:|---:|---:|---:|
| Tasa medida | 3,3030 bpw | 4,2401 bpw | 5,0988 bpw | 6,1430 bpw |
| Tamano en disco | 21,70 GiB | 27,85 GiB | 33,48 GiB | 40,33 GiB |
| Shards no-PLE + PLE | 14,38 + 7,30 GiB | 18,14 + 9,69 GiB | 21,39 + 12,07 GiB | 25,86 + 14,45 GiB |
| Public 530k KL | 0,082364 | 0,047462 | 0,033720 | 0,026333 |
| Chat 152i macro KL | 0,069777 | 0,035512 | 0,024894 | 0,017965 |
| RTX 4090 CUDA (Hard) | 216,0 tok/s · 15,62 GiB | 213,7 tok/s · 19,11 GiB | 146,0 tok/s · 22,61 GiB | >24 GiB VRAM |

Condiciones declaradas por el autor: `erallm v0.2.0` (`3bac096`), ejecucion nativa de 40 capas sin offload, `--speculative off`, media de 2 repeticiones en caliente, 128 tokens generados y VRAM pico total segun `nvidia-smi`. Para el 5.1bpw se indica ademas 142,5 tok/s a 4k y prefill de 8,3k-10,0k tok/s.

Comparaciones de KL declaradas por el autor: -32,6 % en Public 530k KL y -25,4 % en Chat macro KL frente a Unsloth UD-Q4_K_XL (33,75 GiB); -40,3 % y -35,3 % frente a ExLlamaV3 4.17bpw (38,28 GiB), con 4,80 GiB menos de disco.

## Requisitos de hardware

- VRAM estimada: 22,61 GiB pico a 512 tokens y 22,94 GiB a 4k en una RTX 4090 de 24 GB, sin offload; 21,39 GiB de shards no-PLE residentes en GPU.
- GPU recomendadas: RTX 4090 (24 GB) como objetivo principal; para la variante 6.1bpw se indica GPU de 32 GB o mas.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB; las variantes 3.3bpw y 4.2bpw dejan mas margen (15,62 y 19,11 GiB respectivamente).
- Apple Silicon: requiere 48 GB o mas de memoria unificada para 5.1bpw; 64 GB o mas para 6.1bpw; 32 GB Macs deben usar 3.3bpw; 24 GB Macs no son suficientes para ninguna variante.
- Opciones de despliegue: runtime `erallm` (instalable via `cargo install --locked erallm --features cuda` o binarios precompilados de GitHub Releases), con `erallm run` y `erallm serve` (API compatible con OpenAI). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y los archivos no son legibles por `transformers`.
- Latencia y throughput: 146,0 tok/s de decodificacion (142,5 tok/s a 4k) y 8,3k-10,0k tok/s de prefill en RTX 4090 con `erallm v0.2.0`; tiempos en Metal pendientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EraLLM-5.1bpw (este) | 35B totales / 3B activos (segun base) | No disponible | Public 530k KL 0,033720; Chat macro KL 0,024894; 146,0 tok/s en RTX 4090 | Apache-2.0 | Hugging Face, requiere `erallm >= v0.1.5` |
| Qwen4-35B-A3B-EraLLM-4.2bpw | 35B totales / 3B activos (segun base) | No disponible | KL 0,047462 / 0,035512; 213,7 tok/s; 19,11 GiB VRAM | Apache-2.0 | Hugging Face, requiere `erallm` |
| Qwen4-35B-A3B-EraLLM-3.3bpw | 35B totales / 3B activos (segun base) | No disponible | KL 0,082364 / 0,069777; 216,0 tok/s; 15,62 GiB VRAM | Apache-2.0 | Hugging Face, requiere `erallm` |
| Unsloth UD-Q4_K_XL (referencia del autor) | 35B totales / 3B activos (segun base) | No disponible | KL un 32,6 % / 25,4 % peor que 5.1bpw; 33,75 GiB en disco | No disponible en la informacion | No disponible en la informacion |
| ExLlamaV3 4.17bpw (referencia del autor) | 35B totales / 3B activos (segun base) | No disponible | KL un 40,3 % / 35,3 % peor que 5.1bpw; 38,28 GiB en disco | No disponible en la informacion | No disponible en la informacion |

## Limitaciones y advertencias

- Dependencia de runtime: los archivos solo cargan con `erallm >= v0.1.5` (recomendada v0.2.0); versiones anteriores no pueden leer checkpoints v2 por las normas centradas en cero y el contenedor PLE de 5 bits. `transformers` no puede leerlos directamente.
- Ecosistema limitado: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que restringe la integracion en infraestructuras habituales.
- Compromiso de rendimiento: 146,0 tok/s frente a 213,7 tok/s de la variante 4.2bpw; el margen de VRAM en 24 GB es estrecho (22,94 GiB pico a 4k sobre 24 GiB).
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion, hereda los del modelo base Qwen/Qwen4-35B-A3B, no documentados aqui.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion a 5,0988 bpw introduce una perdida de fidelidad medible (KL 0,033720 en Public 530k y 0,024894 en Chat macro) respecto al profesor BF16.
- Contexto e idiomas: la longitud maxima de contexto y la lista concreta de idiomas no estan disponibles; las mediciones de VRAM solo cubren hasta 4k tokens.
- Licencia: Apache-2.0, permisiva para uso comercial, pero el modelo base y las dependencias del runtime deben verificarse por separado.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las mediciones de Metal y RSS en Apple Silicon estan pendientes segun el autor.
- Descarga nativa del Hub: la resolucion de referencias `<org>/<repo>[:rev]` depende de la cache local de Hugging Face o del CLI `hf` en `PATH`; la descarga nativa integrada esta planificada (ADR-0004).

## Enlaces

- Hugging Face: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-5.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3.3bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-3.3bpw
- Variante 4.2bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-4.2bpw
- Variante 6.1bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-6.1bpw
- Coleccion: https://huggingface.co/collections/erallm-dev/qwen4-35b-a3b-erallm-6b18bc2590b458908b93f589
- Sitio del proyecto: https://erallm.dev
- GitHub: https://github.com/erallm/erallm
- Releases (v0.2.0): https://github.com/erallm/erallm/releases
- ADR-0004: https://github.com/erallm/erallm/blob/main/docs/adr/0004-single-brand-public-surface.md
- crates.io: https://crates.io/crates/erallm
- PyPI: https://pypi.org/project/erallm/
