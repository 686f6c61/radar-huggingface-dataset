# erallm-dev/Qwen4-35B-A3B-EraLLM-6.1bpw

## Resumen

Qwen4-35B-A3B-EraLLM-6.1bpw es una cuantizacion de 6,1430 bits por peso (bpw medidos) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por erallm-dev el 18 de diciembre de 2026. El checkpoint ocupa 40,33 GiB en disco y se distribuye en formato propio del runtime `erallm`, con shards Safetensors para los pesos no-PLE (25,86 GiB) y una tabla PLE (parameter lookup embedding) de 6 bits en contenedor `Q4PLES1` de 14,45 GiB.

La relevancia de esta variante radica en la relacion fidelidad/tamano: segun la model card, reduce un 5,4 % la KL sobre el conjunto Public 530k frente a ExLlamaV3 a 6,08 bpw siendo 5,72 GiB mas pequena, y un 3,2 % frente a GGUF Q8_0 siendo 15,54 GiB mas pequena, empatando en el macro de Chat dentro del intervalo de confianza del 95 %. Esta disenada para Apple Silicon con 64 GB o mas de memoria unificada (Metal) y para configuraciones CUDA de 32 GB o multi-GPU.

El modelo base es un transformer MoE de 35B parametros totales y 3B activos (denominacion A3B), multilingue y con licencia Apache-2.0. Al ser una cuantizacion, no anade capacidades nuevas: hereda las del modelo base y las expone a traves del runtime `erallm >= v0.1.5` (recomendado v0.2.0), que ofrece backend Metal, CUDA y una API HTTP compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), cuantizado con trellis-w15 y contenedor PLE `Q4PLES1` |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6,1430 bpw medidos; formato propietario `erallm` (trellis-w15, PLE de 6 bits, `lm_head` affine-8, RMSNorm zero-centred) |
| Idiomas soportados | Multilingue (sin lista detallada) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (8 shards no-PLE, 25,86 GiB) + contenedor PLE `Q4PLES1` (14,45 GiB); solo legible por `erallm`, no por `transformers` |
| Tamano en disco | 40,33 GiB (43,3 GB de repo) |
| Runtime minimo | `erallm >= v0.1.5` (recomendado v0.2.0) |
| Backends | Metal (Apple Silicon), CUDA (Linux NVIDIA, sm_89 por defecto) |
| Manifest | `78351087` |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE con 35B parametros totales y 3B activos. No se ha reentrenado ni ajustado: la model card no reporta datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF o DPO, por lo que esa informacion debe consultarse en la ficha del modelo base.

La innovacion tecnica reside en el esquema de compresion. Los pesos no-PLE se almacenan en 8 shards Safetensors con cuantizacion trellis-w15, mientras que la tabla PLE (parameter lookup embedding) se guarda en un contenedor `Q4PLES1` de 6 bits repartido en 8 shards, leible por mmap sin copia en Metal. El checkpoint usa pesos RMSNorm zero-centred (`norm_convention = "zero_centred"`), proyecciones densas de prefijo en BF16 y un `lm_head` con cuantizacion affine-8. Las metricas de fidelidad se midieron contra un profesor BF16 evaluado en FP32 (`base_fp32`, `TF32=off`), con reduccion FP64 sobre todo el vocabulario y enrutamiento Hard Top-8. El runtime `erallm` soporta decodificacion especulativa, aunque las cifras publicadas de la variante hermana en RTX 4090 se obtuvieron con `--speculative off`.

## Capacidades

- Generacion de texto conversacional y continuacion de prompt en modo texto.
- Razonamiento y resolucion de tareas multi-paso heredados del modelo base MoE.
- Generacion de codigo y matematicas (capacidades del modelo base; sin benchmarks publicados para esta cuantizacion).
- Soporte multilingue, segun la etiqueta `multilingual` de la model card.
- Servido mediante API HTTP compatible con OpenAI (`/v1/chat/completions`) a traves de `erallm serve`.
- Ejecucion en Apple Silicon (Metal) y en NVIDIA CUDA, con PLE residente en host en configuraciones CUDA.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo Apple Silicon: con 64 GB o mas de memoria unificada, el checkpoint se carga por mmap en Metal y permite ejecutar un MoE de 35B con calidad cercana a Q8_0 sin salir del equipo, util para prototipado y evaluacion offline.
- Servicio conversacional self-hosted: `erallm serve` expone una API compatible con OpenAI, de modo que una aplicacion existente puede apuntar a `http://localhost:8080/v1/chat/completions` sin cambiar el cliente.
- Evaluacion de fidelidad de cuantizaciones: al publicar KL sobre Public 530k y Chat 152i macro junto a variantes de 3,3, 4,2 y 5,1 bpw, el checkpoint sirve como referencia para medir el coste de comprimir un MoE de 35B.
- Despliegue en servidores CUDA de 32 GB o multi-GPU: el PLE se mantiene en host y los shards no-PLE en GPU, lo que permite servir el modelo en nodos con A100/H100 de 40-80 GB o en configuraciones de dos GPUs de 24 GB.
- Generacion de codigo y asistencia tecnica en entornos con requisitos de licencia permisiva: al ser Apache-2.0, puede integrarse en productos comerciales sin restricciones de uso.
- Procesamiento multilingue por lotes: el modelo base soporta varios idiomas, por lo que la cuantizacion es apta para tareas de traduccion, resumen o clasificacion en pipelines batch ejecutados en local.
- Comparacion de runtimes de cuantizacion: los datos de KL frente a ExLlamaV3 y GGUF Q8_0 permiten usar este checkpoint como banco de pruebas para decidir entre formatos en funcion de memoria disponible.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad (KL frente al profesor BF16) y de rendimiento en RTX 4090 para las variantes hermanas. No hay resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion; la model card indica que la evaluacion completa con EvalScope 1.15.1 esta pendiente.

| Variante | bpw medidos | Disco | KL Public 530k | KL Chat 152i macro | RTX 4090 CUDA (Hard) |
|---|---:|---:|---:|---:|---|
| 3.3bpw | 3,3030 | 21,70 GiB | 0,082364 | 0,069777 | 216,0 tok/s · 15,62 GiB VRAM |
| 4.2bpw | 4,2401 | 27,85 GiB | 0,047462 | 0,035512 | 213,7 tok/s · 19,11 GiB VRAM |
| 5.1bpw | 5,0988 | 33,48 GiB | 0,033720 | 0,024894 | 146,0 tok/s · 22,61 GiB VRAM |
| 6.1bpw (este repo) | 6,1430 | 40,33 GiB | 0,026333 | 0,017965 | >24 GiB VRAM (32+ GB GPU / 64+ GB Mac) |

Comparativas declaradas por el autor: -5,4 % de KL Public 530k frente a ExLlamaV3 a 6,08 bpw con 5,72 GiB menos de disco, y -3,2 % frente a GGUF Q8_0 con 15,54 GiB menos. Las cifras de RTX 4090 de las variantes hermanas se obtuvieron con `erallm v0.2.0` (commit `3bac096`), 40 capas, sin offload y con `--speculative off`, con prefill de 11,2k-12,6k tok/s (4,5x respecto a v0.1.5, que daba 2,5k-2,8k tok/s).

## Requisitos de hardware

- VRAM/RAM para esta variante: 40,33 GiB en disco; 25,86 GiB de shards no-PLE mas 14,45 GiB de tabla PLE.
- Apple Silicon: requiere 64 GB o mas de memoria unificada; Metal lee la tabla PLE de 14,45 GiB por mmap sin copia.
- CUDA: requiere GPU de 32 GB o mas (con PLE en host) o configuracion multi-GPU; los 25,86 GiB de shards no-PLE no caben en una GPU de 24 GB para offload completo.
- GPU de 24 GB (RTX 4090): no recomendada para 6.1bpw; el autor sugiere las variantes 5.1bpw (22,61 GiB VRAM, 146 tok/s), 4.2bpw (19,11 GiB VRAM, 213,7 tok/s) o 3.3bpw (15,62 GiB VRAM, 216,0 tok/s).
- Despliegue: exclusivamente mediante `erallm` (binarios macOS Metal y Linux CUDA, instalacion por crates.io, GitHub Releases o PyPI para herramientas Python). No es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI.
- Prefill estimado en variantes hermanas sobre RTX 4090: 11,2k-12,6k tok/s con `erallm v0.2.0` y decodificacion especulativa desactivada.
- Latencia y throughput de esta variante 6.1bpw: no disponibles; la model card indica que las mediciones en Metal y el pico de RSS del export v2 no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EraLLM-6.1bpw | 35B totales / 3B activos | no disponible | `erallm` (Safetensors + PLE `Q4PLES1`) | Apache-2.0 | Hugging Face, solo runtime `erallm` |
| Qwen4-35B-A3B-EraLLM-5.1bpw | 35B / 3B | no disponible | `erallm` | Apache-2.0 | Hugging Face, cabe en GPU de 24 GB |
| Qwen4-35B-A3B-EraLLM-4.2bpw | 35B / 3B | no disponible | `erallm` | Apache-2.0 | Hugging Face, 19,11 GiB VRAM en RTX 4090 |
| Qwen4-35B-A3B-EraLLM-3.3bpw | 35B / 3B | no disponible | `erallm` | Apache-2.0 | Hugging Face, 15,62 GiB VRAM en RTX 4090 |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | Safetensors BF16 | Apache-2.0 | Hugging Face, compatible con `transformers` |
| ExLlamaV3 6,08 bpw (referencia del autor) | 35B / 3B | no disponible | ExLlamaV3 | Apache-2.0 (modelo base) | No se enlaza repositorio concreto |
| GGUF Q8_0 (referencia del autor) | 35B / 3B | no disponible | GGUF | Apache-2.0 (modelo base) | No se enlaza repositorio concreto |

La comparativa se limita a variantes del mismo modelo base y a los dos formatos usados como referencia en la model card; no se dispone de datos de modelos de otros autores con los que contrastar.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo se cargan con `erallm >= v0.1.5`; versiones anteriores no pueden leer el checkpoint y `transformers` no lo soporta.
- Memoria: los 25,86 GiB de shards no-PLE exceden una GPU de 24 GB, lo que impide el offload completo en tarjetas como la RTX 4090.
- Evaluacion incompleta: no hay benchmarks de tareas (EvalScope 1.15.1 pendiente) ni mediciones actualizadas de latencia y RSS en Metal para el export v2.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion a 6,14 bpw introduce una KL de 0,026333 sobre Public 530k, que puede degradar tareas sensibles a la precision.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; deben evaluarse los del modelo base.
- Idioma: etiqueta generica `multilingual` sin lista de idiomas ni evaluacion por idioma.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar que el modelo base Qwen/Qwen4-35B-A3B mantiene la misma licencia y condiciones.
- Dependencia de un runtime joven: `erallm` esta en versiones v0.1.5/v0.2.0, por lo que la API y el formato pueden cambiar; la descarga nativa desde el Hub sin el CLI `hf` esta planificada pero no implementada.
- Trazabilidad: el checkpoint tiene 50 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-6.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3.3bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-3.3bpw
- Variante 4.2bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-4.2bpw
- Variante 5.1bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-5.1bpw
- Coleccion EraLLM para Qwen4-35B-A3B: https://huggingface.co/collections/erallm-dev/qwen4-35b-a3b-erallm-6b18bc2590b458908b93f589
- Sitio del runtime: https://erallm.dev
- Repositorio GitHub: https://github.com/erallm/erallm
- Releases de erallm: https://github.com/erallm/erallm/releases
- Crate en crates.io: https://crates.io/crates/erallm
- Paquete Python en PyPI: https://pypi.org/project/erallm/
- ADR-0004 (superficie publica): https://github.com/erallm/erallm/blob/main/docs/adr/0004-single-brand-public-surface.md
