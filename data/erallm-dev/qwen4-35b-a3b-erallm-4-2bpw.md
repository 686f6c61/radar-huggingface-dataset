# erallm-dev/Qwen4-35B-A3B-EraLLM-4.2bpw

## Resumen

Qwen4-35B-A3B-EraLLM-4.2bpw es una cuantizacion de 4,24 bits por peso (bpw) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por erallm-dev el 9 de diciembre de 2026. El checkpoint ocupa 27,85 GiB en disco (18,14 GiB de pesos no-PLE en safetensors mas 9,69 GiB de tabla PLE en formato binario propio) y esta disenado para ejecutarse sin offload en una unica RTX 4090 de 24 GB, con 18,83 GiB de VRAM pico y 215,9 tokens por segundo medidos en tareas duras.

La relevancia de esta variante reside en su metodo de cuantizacion, denominado trellis-w15 (cuantizacion codificada en trellis con ventana de 15), y en sus metricas de divergencia frente al profesor BF16: 0,047462 de KL en el conjunto Public 530k y 0,035512 de KL macro en Chat 152i. Segun el autor, mejora un 16,0 % el KL de Public 530k y un 7,6 % el KL macro de Chat respecto a EXL3 4.17 ocupando 10,43 GiB menos, y un 5,2 % en Public 530k respecto a Unsloth UD-Q4_K_XL ocupando 5,91 GiB menos, aunque queda un 6,5 % por detras de este ultimo en Chat macro.

El modelo solo puede cargarse con el runtime `erallm` en version 0.1.5 o superior, ya que los checkpoints v2 almacenan pesos de normalizacion RMSNorm centrados en cero (`norm_convention = "zero_centred"`). No es compatible con `transformers` ni con formatos GGUF convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con capa de embeddings por capa (PLE) |
| Parametros totales | 35B (segun el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun el nombre del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis-w15 a 4,2401 bpw medidos (variantes hermanas a 3,3030 bpw y 6,1430 bpw) |
| Idiomas soportados | Multilingue (sin listado detallado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors para pesos no-PLE (18,14 GiB) y `ple_table.bin` con formato `Q4PLES1` para la tabla PLE (9,69 GiB); solo legible por `erallm` |
| Tamano en disco | 27,85 GiB (repo de 49,4 GB) |
| Runtime minimo | `erallm >= v0.1.5` |
| Backends | CUDA (NVIDIA, sm_89 por defecto) y Metal (Apple Silicon) |
| Manifest | `fc16d853` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamano equivalente. Esta variante es una cuantizacion post-entrenamiento del modelo base, no un modelo entrenado desde cero: no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

La innovacion tecnica de esta ficha es el esquema trellis-w15, una cuantizacion codificada en trellis con ventana de 15 que alcanza 4,2401 bpw medidos. El checkpoint separa los pesos no-PLE (18,14 GiB, residentes en GPU en CUDA) de la tabla de embeddings por capa PLE (9,69 GiB, almacenada en `ple_table.bin` y decodificada desde host o mmap). Los pesos de RMSNorm se guardan con convencion centrada en cero, lo que exige `erallm >= v0.1.5`. Las mediciones de KL se realizaron contra un profesor BF16 evaluado en FP32 (`base_fp32`, TF32 desactivado), con reduccion de vocabulario completo en FP64 y enrutamiento Hard Top-8.

## Capacidades

- Generacion de texto conversacional y multilingue, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y generacion de codigo, segun las capacidades del modelo base (no se publican evaluaciones de tareas especificas para esta cuantizacion).
- Soporte de conversaciones multi-turno mediante la API HTTP compatible con OpenAI (`/v1/chat/completions`) que expone `erallm serve`.
- Ejecucion nativa en CUDA y Metal con el runtime `erallm`.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito; deben considerarse no verificadas en esta cuantizacion.

## Casos de uso

- Inferencia local en estacion de trabajo con una RTX 4090: el checkpoint cabe sin offload en 24 GB de VRAM (18,83 GiB pico) y ofrece 215,9 tokens por segundo, lo que permite servir un asistente conversacional en local sin depender de la nube.
- Desarrollo y depuracion de aplicaciones de IA en Apple Silicon: con mas de 32 GB de memoria unificada, el modelo se ejecuta por backend Metal, adecuado para prototipado en portatiles y equipos de escritorio Mac.
- Servicio de chat con API compatible con OpenAI: `erallm serve` expone `/v1/chat/completions`, de modo que se puede integrar como backend de aplicaciones existentes que ya consumen la API de OpenAI sin reescribir el cliente.
- Evaluacion de tecnicas de cuantizacion: al publicar metricas de KL frente a EXL3 4.17 y Unsloth UD-Q4_K_XL, la ficha sirve como referencia para investigadores que comparan esquemas de compresion trellis frente a cuantizacion de bloque.
- Escenarios con presupuesto de memoria ajustado: para contextos largos con KV cache grande, la variante hermana de 3,3 bpw (15,34 GiB de VRAM pico) deja mas margen en GPUs de 24 GB.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 permite uso comercial y modificacion, siempre que se respete el runtime `erallm` obligatorio.
- Pipelines de generacion de texto por lotes en GPU unica: el rendimiento medido de 215,9 tokens por segundo en una RTX 4090 permite procesar volumenes moderados de texto sin infraestructura multi-GPU.

## Benchmarks y rendimiento

| Metrica | 4.2bpw (este repo) | 3.3bpw | 6.1bpw | EXL3 4.17 | Unsloth UD-Q4_K_XL |
|---|---:|---:|---:|---:|---:|
| Tasa medida (bpw) | 4,2401 | 3,3030 | 6,1430 | 4,17 | no disponible |
| Disco (GiB) | 27,85 | 21,70 | 40,33 | 38,28 | 33,75 |
| Public 530k KL | 0,047462 | 0,082364 | 0,026333 | no disponible (16,0 % peor) | no disponible (5,2 % peor) |
| Chat 152i macro KL | 0,035512 | 0,069777 | 0,017965 | no disponible (7,6 % peor) | 0,033355 (+6,5 % mejor) |
| RTX 4090 CUDA (Hard) | 215,9 tok/s, 18,83 GiB VRAM | 218,8 tok/s, 15,34 GiB VRAM | >24 GiB VRAM | no disponible | no disponible |

Las cifras de KL se midieron contra un profesor BF16 evaluado en FP32, con reduccion de vocabulario completo en FP64 y enrutamiento Hard Top-8. Las cifras de rendimiento en RTX 4090 corresponden a ejecuciones nativas de 40 capas sin offload y con decodificacion especulativa desactivada (`--speculative off`). No se han publicado resultados de benchmarks de precision en tareas (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion v2.

## Requisitos de hardware

- VRAM estimada en inferencia: 18,83 GiB pico en RTX 4090 con CUDA (pesos no-PLE de 18,14 GiB residentes en GPU mas overhead de ejecucion); la tabla PLE de 9,69 GiB se decodifica desde host o mmap.
- GPU recomendadas: RTX 4090 de 24 GB es el objetivo principal y la unica GPU con mediciones publicadas; cualquier GPU NVIDIA con 24 GB o mas y soporte sm_89 deberia poder ejecutarlo, aunque no hay mediciones en A100, H100 ni otras.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB sin offload. Para GPUs de 24 GB con necesidad de contexto largo se recomienda la variante de 3,3 bpw (15,34 GiB pico).
- Apple Silicon: requiere mas de 32 GB de memoria unificada; en Macs de 32 GB se recomienda la variante de 3,3 bpw; los Mac de 24 GB no son suficientes para ninguna variante. Las mediciones Metal de la v2 aun no se han repetido (mediciones previas de la misma clase de tamano observaron unos 29,0 GiB de RSS pico).
- Opciones de despliegue: exclusivamente el runtime `erallm` (v0.1.5 o superior), instalable via `cargo install --locked erallm --features cuda` en Linux NVIDIA o `cargo install --locked erallm` en Apple Silicon Metal; tambien hay binarios precompilados en GitHub Releases y herramientas Python en PyPI. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 215,9 tokens por segundo en una RTX 4090 con CUDA en tareas duras y decodificacion especulativa desactivada; no se publican cifras de latencia ni de throughput en Metal para la v2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EraLLM-4.2bpw | 35B totales / 3B activos | no disponible | 0,047462 KL Public 530k; 215,9 tok/s en RTX 4090 | Apache-2.0 | Hugging Face, solo runtime `erallm` |
| Qwen4-35B-A3B-EraLLM-3.3bpw | 35B totales / 3B activos | no disponible | 0,082364 KL Public 530k; 218,8 tok/s; 15,34 GiB VRAM | Apache-2.0 | Hugging Face, solo runtime `erallm` |
| Qwen4-35B-A3B-EraLLM-6.1bpw | 35B totales / 3B activos | no disponible | 0,026333 KL Public 530k; requiere mas de 24 GiB VRAM | Apache-2.0 | Hugging Face, solo runtime `erallm` |
| EXL3 4.17 (cuantizacion del mismo base) | 35B totales / 3B activos | no disponible | 16,0 % peor en Public 530k y 7,6 % peor en Chat macro; 38,28 GiB en disco | no disponible | no disponible |
| Unsloth UD-Q4_K_XL (cuantizacion del mismo base) | 35B totales / 3B activos | no disponible | 5,2 % peor en Public 530k y 6,5 % mejor en Chat macro; 33,75 GiB en disco | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere `erallm >= v0.1.5`: versiones anteriores no pueden cargar checkpoints v2 por la convencion de RMSNorm centrada en cero.
- Los archivos solo se cargan con `erallm`; `transformers` no puede leerlos directamente, lo que limita la integracion con ecosistemas habituales (vLLM, llama.cpp, Ollama, TGI).
- En Chat 152i macro KL, esta variante queda un 6,5 % por detras de Unsloth UD-Q4_K_XL (intervalo de confianza del 95 % [1,0233, 1,1116]), aunque ocupa 5,91 GiB menos en disco.
- La cuantizacion hereda los sesgos, capacidades y comportamiento de seguridad del modelo base Qwen4-35B-A3B; no se ha realizado un ajuste de seguridad adicional.
- No se han publicado evaluaciones de precision en tareas completas (benchmarks de razonamiento, codigo o matematicas) para esta cuantizacion v2, por lo que el impacto real de la cuantizacion en tareas downstream no esta verificado.
- Las mediciones de rendimiento en Apple Silicon Metal y de RSS pico no se han repetido para la v2; las cifras previas corresponden a exportaciones de la misma clase de tamano.
- El rendimiento CUDA solo se ha medido en una RTX 4090; no hay datos en A100, H100 ni otras GPUs.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia obligatoria del runtime `erallm` debe evaluarse para despliegues en produccion.
- Riesgo de alucinacion inherente al modelo base; no se dispone de informacion especifica sobre su magnitud en esta cuantizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-4.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3.3bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-3.3bpw
- Variante 6.1bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-6.1bpw
- Coleccion: https://huggingface.co/collections/erallm-dev/qwen4-35b-a3b-erallm-6b18bc2590b458908b93f589
- Sitio del proyecto: https://erallm.dev
- GitHub: https://github.com/erallm/erallm
- Release v0.1.5: https://github.com/erallm/erallm/releases/tag/v0.1.5
- ADR-0004 (superficie publica): https://github.com/erallm/erallm/blob/main/docs/adr/0004-single-brand-public-surface.md
- Paquete en crates.io: https://crates.io/crates/erallm
- Paquete en PyPI: https://pypi.org/project/erallm/
