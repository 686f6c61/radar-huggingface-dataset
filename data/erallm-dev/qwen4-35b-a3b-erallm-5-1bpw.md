# erallm-dev/Qwen4-35B-A3B-EraLLM-5.1bpw

## Resumen

Qwen4-35B-A3B-EraLLM-5.1bpw es una cuantizacion de 5,0988 bits por peso (bpw) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por erallm-dev el 21 de diciembre de 2026 y actualizada el 30 de diciembre de 2026. El checkpoint ocupa 33,48 GiB en disco y emplea cuantizacion trellis-coded (trellis-w15) junto con un contenedor PLE de 5 bits (Q4PLES1) para comprimir el modelo base manteniendo su fidelidad.

Su relevancia reside en que es la variante de mayor fidelidad de la familia EraLLM v2 que cabe integra en una unica GPU de 24 GB sin descarga a CPU: 21,50 GiB de VRAM maxima a 512 tokens y 21,83 GiB a 4k. Frente a referencias de disco comparable, el autor reporta una reduccion del 32,6 % en KL sobre el conjunto Public 530k y del 25,4 % en KL macro de chat respecto a Unsloth UD-Q4_K_XL (33,75 GiB), y del 40,3 % y 35,3 % respectivamente frente a ExLlamaV3 4.17bpw (38,28 GiB), con 4,80 GiB menos de disco.

Los pesos solo son legibles mediante el runtime propio `erallm` (version minima v0.1.5; recomendada v0.3.0), que expone una API HTTP compatible con OpenAI y soporta backends CUDA (NVIDIA) y Metal (Apple Silicon). Es un formato cerrado a su ecosistema: `transformers` no puede cargarlo directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B; 40 capas segun las pruebas del autor; convencion de normalizacion zero-centred RMSNorm |
| Parametros totales | 35B (segun el nombre del modelo base; no se detalla el desglose en la model card) |
| Parametros activos | 3B (A3B, segun el nombre del modelo base) |
| Longitud de contexto | No disponible de forma explicita; el autor reporta mediciones de VRAM a 512 y 4096 tokens |
| Tipos de cuantizacion | 5,0988 bpw medidos; trellis-coded (trellis-w15) y contenedor PLE de 5 bits Q4PLES1 |
| Idiomas soportados | Multilingue (sin listado de idiomas en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propio `erallm` (shards no-PLE de 21,39 GiB + PLE de 12,07 GiB); no compatible con transformers, GGUF ni safetensors |

Datos adicionales de la model card:

| Parametro | Valor |
|---|---|
| Tamano del repositorio | 35,9 GB (33,48 GiB en disco) |
| Hash de manifiesto | `a7cb3b23` |
| Runtime minimo | `erallm >= v0.1.5` (recomendado v0.3.0) |
| Backends | CUDA (Linux, Windows x64) y Metal (Apple Silicon) |
| Descargas y likes | 198 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 35B parametros totales y 3B activos por token. El checkpoint de EraLLM no es un modelo entrenado desde cero, sino una recuantizacion del base: conserva la topologia del original (40 capas, segun las ejecuciones nativas del autor) y modifica la representacion numerica de los pesos. En concreto, los pesos de normalizacion RMS se almacenan con una convencion zero-centred (`architecture.topology.norm_convention = "zero_centred"`) y las matrices del PLE (embedding de capas paralelas) se empaquetan en un contenedor Q4PLES1 de 5 bits. La cuantizacion usa codificacion trellis (esquema w15) en lugar de escalado por bloques clasico.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO) en la documentacion proporcionada. La evaluacion de la cuantizacion se realizo frente a un profesor BF16 evaluado en FP32 (`base_fp32`, TF32 desactivado), con reduccion FP64 sobre todo el vocabulario y enrutamiento Hard Top-8. El autor reporta mejoras en KL de 0,033720 en Public 530k y 0,024894 en KL macro de chat 152i.

## Capacidades

- Generacion de texto conversacional en modo chat y completado, con pipeline `text-generation`.
- Modelo multilingue (sin desglose de idiomas en la model card).
- El modelo base Qwen4-35B-A3B incorpora un patron MoE con 3B parametros activos, pensado para razonamiento y generacion general; la model card no detalla capacidades especificas como codigo, matematicas o tool calling, por lo que no se confirman en el checkpoint cuantizado.
- Servidor HTTP con API compatible con OpenAI (`/v1/chat/completions`) mediante `erallm serve`, lo que permite integrar el modelo en aplicaciones que ya hablan el protocolo de OpenAI.
- Decodificacion especulativa soportada por el runtime (desactivada en las mediciones publicadas con `--speculative off`).
- No se declaran capacidades multimodales (vision, audio) ni componentes de thinking mode en este checkpoint.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y desplegarse detras de una API compatible con OpenAI (`erallm serve`), de modo que el cliente existente no requiera cambios de integracion; su perfil multilingue cubre usuarios de distintos idiomas.
- Prototipado local con GPU de consumo: cabe en una RTX 4090 de 24 GB sin offload (21,50 GiB de pico a 512 tokens), lo que permite ejecutar un modelo de 35B en una estacion de trabajo individual, algo inviable con los pesos BF16.
- Generacion asistida en un pipeline interno: las 147,3 tok/s de decodificacion y 8,5k-10,0k tok/s de prefill medidas en RTX 4090 son suficientes para tareas de generacion de textos largos y resumenes con latencia interactiva.
- Investigacion sobre compresion de modelos: la familia de cuantizaciones de 3,3, 4,2, 5,1 y 6,1 bpw del mismo modelo permite estudiar la curva tasa-distorsion (bpw frente a KL) manteniendo el mismo base y el mismo runtime.
- Despliegue en Apple Silicon: con 48 GB o mas de memoria unificada, el backend Metal permite servir el modelo en Mac de gama alta sin NVIDIA; los Mac de 32 GB deben usar la variante 3.3bpw.
- Evaluacion de calidad de cuantizaciones en produccion: el autor publica metricas KL por variante, lo que permite fijar un umbral de fidelidad (por ejemplo, KL de chat inferior a 0,025) antes de decidir que cuantizacion llevar a un entorno real.
- Entorno de pruebas con presupuesto de VRAM limitado: la variante 3.3bpw del mismo repositorio ocupa 14,51 GiB de VRAM, lo que permite hacer pruebas rapidas y escalar despues a 5.1bpw.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas publicadas son de fidelidad de cuantizacion y de velocidad, que se resumen a continuacion.

| Variante EraLLM | bpw medido | Disco | KL Public 530k | KL macro chat 152i | RTX 4090: tok/s | VRAM pico |
|---|---:|---:|---:|---:|---:|---:|
| 3.3bpw | 3,3030 | 21,70 GiB | 0,082364 | 0,069777 | 215,6 | 14,51 GiB |
| 4.2bpw | 4,2401 | 27,85 GiB | 0,047462 | 0,035512 | 213,2 | 18,18 GiB |
| 5.1bpw (este) | 5,0988 | 33,48 GiB | 0,033720 | 0,024894 | 147,3 | 21,50 GiB |
| 6.1bpw | 6,1430 | 40,33 GiB | 0,026333 | 0,017965 | no cabe en 24 GB | >24 GiB |

| Comparativa de fidelidad citada por el autor | Tamaño en disco | Diferencia KL Public 530k | Diferencia KL macro chat |
|---|---:|---:|---:|
| EraLLM 5.1bpw frente a Unsloth UD-Q4_K_XL | 33,48 GiB frente a 33,75 GiB | -32,6 % | -25,4 % |
| EraLLM 5.1bpw frente a ExLlamaV3 4.17bpw | 33,48 GiB frente a 38,28 GiB | -40,3 % | -35,3 % |

Condiciones de medida: KL contra profesor BF16 evaluado en FP32, reduccion FP64 y enrutamiento Hard Top-8; velocidad medida con `erallm v0.3.0` (`93ac691`), ejecucion nativa de 40 capas sin offload, `--speculative off`, media de dos repeticiones en caliente, 128 tokens generados y VRAM total segun `nvidia-smi`.

## Requisitos de hardware

- VRAM estimada: 21,50 GiB como pico a 512 tokens y 21,83 GiB a 4096 tokens en RTX 4090, con 2,16 GiB de margen a 4k. Los shards no-PLE (21,39 GiB) residen en GPU y el PLE (12,07 GiB) se gestiona aparte.
- GPU recomendadas: para esta variante, cualquier GPU con 24 GB o mas, como RTX 4090, RTX 3090, RTX A6000 o L40S. No se dispone de mediciones para A100 u H100 en la model card.
- Compatibilidad con GPU de consumo: si, en RTX 4090 sin offload. Para GPUs de 16-20 GB existen las variantes 4.2bpw (18,18 GiB) y 3.3bpw (14,51 GiB) del mismo autor.
- Apple Silicon: backend Metal con 48 GB o mas de memoria unificada; los Mac de 32 GB deben usar 3.3bpw y los de 24 GB son insuficientes para cualquier variante. Los tiempos y el RSS en Metal estan pendientes de publicacion.
- Opciones de despliegue: exclusivamente `erallm` (v0.1.5 minimo, v0.3.0 recomendado), con ejecucion CLI (`erallm run`) y servidor HTTP compatible con OpenAI (`erallm serve`). No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 147,3 tok/s de decodificacion y 8,5k-10,0k tok/s de prefill en RTX 4090. La v0.3.0 reduce el pico de VRAM en 1,11 GiB respecto a v0.2.0 gracias a la fusion de slabs MoE, manteniendo paridad bit a bit en 9 de 9 hashes.
- Instalacion: `cargo install --locked erallm --features cuda` en Linux NVIDIA (arquitectura por defecto sm_89; fijar `CUDA_ARCH=sm_XX` para otras), `cargo install --locked erallm` en Apple Silicon, o descarga de binarios precompilados desde GitHub Releases (macOS Metal, Linux `-nocuda` y Windows x64 CUDA/`-nocuda`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EraLLM 5.1bpw (este) | 35B totales / 3B activos | no disponible | KL Public 530k 0,033720; KL chat 0,024894; 147,3 tok/s en 4090 | Apache-2.0 | Hugging Face, solo runtime `erallm` |
| EraLLM 4.2bpw (misma familia) | 35B totales / 3B activos | no disponible | KL Public 530k 0,047462; KL chat 0,035512; 213,2 tok/s | Apache-2.0 | Hugging Face, 27,85 GiB, 18,18 GiB VRAM |
| Unsloth UD-Q4_K_XL | Qwen4-35B-A3B cuantizado a 4 bits dinamico | no disponible | KL Public 530k y chat superiores entre un 25,4 % y un 32,6 % segun el autor | no disponible en esta busqueda | formato GGUF; 33,75 GiB |
| ExLlamaV3 4.17bpw | Qwen4-35B-A3B cuantizado a 4,17 bpw | no disponible | KL Public 530k y chat superiores entre un 35,3 % y un 40,3 % segun el autor | no disponible en esta busqueda | formato ExLlamaV3; 38,28 GiB |

No se dispone de comparativas de rendimiento de tareas (razonamiento, codigo, conocimiento) frente a los modelos base, ni de datos de otros modelos MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime `erallm`: los archivos no se cargan en `transformers`, llama.cpp, vLLM, Ollama ni TGI. Requiere `erallm >= v0.1.5` por la convencion de normalizacion zero-centred y el contenedor Q4PLES1; versiones anteriores fallan al cargar.
- Riesgo de alucinacion no evaluado: no hay resultados de benchmarks de calidad ni de fidelidad factual, solo metricas de KL frente al BF16, que miden la distorsion respecto al modelo original y no la correccion de las respuestas.
- Perdida de fidelidad inherente a la cuantizacion: KL Public 530k de 0,033720 y KL macro de chat de 0,024894 respecto al profesor BF16; el impacto en tareas concretas no esta medido.
- Idiomas: la model card declara "multilingual" sin listado, por lo que no se puede garantizar un comportamiento homogeneo fuera de los idiomas cubiertos por el modelo base.
- Longitud de contexto: no se declara de forma explicita; las unicas referencias son mediciones de VRAM a 512 y 4096 tokens.
- Soporte de tool calling, agentes y razonamiento multi-paso no documentado en el checkpoint.
- Restricciones de licencia: Apache-2.0, sin restricciones documentadas para uso comercial; no obstante, el modelo base Qwen4-35B-A3B se enlaza pero su licencia no aparece en la model card proporcionada, conviene verificarla antes de un despliegue comercial.
- Plataforma: en Apple Silicon los tiempos y el RSS estan pendientes de publicacion, por lo que no hay cifras de rendimiento validadas para Metal. En Windows, el soporte CUDA llega a partir de v0.3.0.
- Trazabilidad: el autor recomienda verificar el checkpoint con `erallm check` y la variante se identifica con el hash de manifiesto `a7cb3b23`.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-5.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3.3bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-3.3bpw
- Variante 4.2bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-4.2bpw
- Variante 6.1bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-6.1bpw
- Coleccion de la familia: https://huggingface.co/collections/erallm-dev/qwen4-35b-a3b-erallm-6b18bc2590b458908b93f589
- Web del proyecto: https://erallm.dev
- Repositorio GitHub: https://github.com/erallm/erallm
- Releases (binarios): https://github.com/erallm/erallm/releases
- ADR-0004 sobre superficie publica: https://github.com/erallm/erallm/blob/main/docs/adr/0004-single-brand-public-surface.md
- Crate en crates.io: https://crates.io/crates/erallm
- Paquete Python: https://pypi.org/project/erallm/
